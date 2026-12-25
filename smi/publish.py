"""Local file adapter, atomic publisher, monthly journal, and forward outcome evaluator.

CLI:
  python -m smi.publish [--metrics metrics.json] [--pack-json pack.json]
                        [--prompt prompts/btc-strategic-market-intelligence-v1.0.md]
                        [--out smi-verdict.json] [--db navigator.db]
                        [--journal-dir smi] [--replay] [--no-journal] [--isolate]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

from smi.engine import _unavailable_verdict, evaluate_packet
from smi.rules import (
    BENCHMARK_BASIS,
    ESTIMATED_PUB_BUFFER_S,
    OUTCOME_HORIZONS,
    SMI_RULE_VERSION,
    VALIDATION_MODE,
    finite_float,
    finite_int,
    fmt_myt,
    fmt_utc,
    month_key_utc,
)

ROOT = Path(__file__).resolve().parent.parent


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _git_rev() -> str | None:
    try:
        out = subprocess.check_output(
            ["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"],
            text=True,
            stderr=subprocess.DEVNULL,
            timeout=5,
        ).strip()
        return out or None
    except Exception:
        return None


def _atomic_write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = json.dumps(payload, indent=2, ensure_ascii=False, allow_nan=False) + "\n"
    fd, tmp_name = tempfile.mkstemp(prefix=".smi_", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(raw)
        os.replace(tmp_name, str(path))
    except Exception:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


def _read_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    rows: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            obj = json.loads(line)
            if isinstance(obj, dict):
                rows.append(obj)
        except json.JSONDecodeError:
            continue
    return rows


def _append_jsonl(path: Path, record: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    line = json.dumps(record, ensure_ascii=False, allow_nan=False, separators=(",", ":")) + "\n"
    with open(path, "a", encoding="utf-8", newline="\n") as f:
        f.write(line)


def build_journal_record(verdict: dict[str, Any]) -> dict[str, Any]:
    ident = verdict["identity"]
    summ = verdict["summary"]
    safe = verdict["safety"]
    pos = verdict["positions"]
    pz = (verdict.get("sections") or {}).get("structure_and_anomalies", {}).get("priority_zones", {})
    input_sha = str(ident.get("input_sha256") or "")
    rule_ver = str(ident.get("rule_version") or SMI_RULE_VERSION)
    assessment_id = hashlib.sha256(f"{input_sha}|{rule_ver}".encode("utf-8")).hexdigest()[:24]
    built_ts = finite_int(ident.get("built_ts"))
    est_avail_ts = (built_ts + ESTIMATED_PUB_BUFFER_S) if built_ts is not None else None
    return {
        "assessment_id": assessment_id,
        "pack_no": ident.get("pack_no"),
        "input_sha256": input_sha,
        "prompt_sha256": ident.get("prompt_sha256"),
        "rule_version": rule_ver,
        "code_rev": ident.get("code_rev"),
        "validation_mode": VALIDATION_MODE,
        "snapshot_built_ts": built_ts,
        "snapshot_built_utc": fmt_utc(built_ts),
        "snapshot_built_myt": fmt_myt(built_ts),
        "analysis_cutoff_ts": ident.get("analysis_cutoff_ts"),
        "estimated_available_ts": est_avail_ts,
        "estimated_available_utc": fmt_utc(est_avail_ts),
        "estimated_available_myt": fmt_myt(est_avail_ts),
        "verified_published_ts": None,
        "benchmark_basis": BENCHMARK_BASIS,
        "spot_ref_usd": summ.get("spot_ref_usd"),
        "spot_ts": summ.get("spot_ts"),
        "report_state": verdict.get("report_state"),
        "safety_gate": safe.get("gate"),
        "safety_reasons": list(safe.get("reason_codes") or []),
        "daily_bias": summ.get("daily_bias"),
        "h4_bias": summ.get("h4_bias"),
        "immediate_risk_level": summ.get("immediate_risk_level"),
        "holding_btc_state": (pos.get("holding_btc") or {}).get("display_state"),
        "holding_btc_raw": (pos.get("holding_btc") or {}).get("raw_state"),
        "waiting_usdt_state": (pos.get("waiting_usdt") or {}).get("display_state"),
        "waiting_usdt_raw": (pos.get("waiting_usdt") or {}).get("raw_state"),
        "priority_above": pz.get("above"),
        "priority_below": pz.get("below"),
        "evidence_ids": [e["id"] for e in (verdict.get("evidence") or [])],
        "readout": list(verdict.get("readout") or []),
    }


def append_journal_idempotent(journal_dir: Path, verdict: dict[str, Any]) -> tuple[bool, Path | None, str | None]:
    """Append assessment record to monthly journal-YYYY-MM.jsonl once per (input_sha256, rule_version)."""
    if verdict.get("report_state") == "UNAVAILABLE":
        return False, None, "skip_unavailable"
    rec = build_journal_record(verdict)
    cutoff_ts = finite_int(rec.get("analysis_cutoff_ts")) or finite_int(rec.get("snapshot_built_ts"))
    if cutoff_ts is None:
        return False, None, "missing_timestamp"
    jpath = journal_dir / f"journal-{month_key_utc(cutoff_ts)}.jsonl"

    # Scan existing monthly journal for idempotency & same-pack conflict detection
    existing = _read_jsonl(jpath)
    for row in existing:
        if row.get("assessment_id") == rec["assessment_id"]:
            return False, jpath, "already_recorded"
    same_pack_diff = any(
        row.get("pack_no") == rec["pack_no"] and row.get("input_sha256") != rec["input_sha256"]
        for row in existing
    )
    if same_pack_diff:
        rec["same_pack_hash_conflict"] = True
    _append_jsonl(jpath, rec)
    return True, jpath, None


def evaluate_outcomes(
    journal_dir: Path,
    db_path: Path,
    *,
    now_cutoff_ts: int,
) -> int:
    """Evaluate matured forward outcomes using strictly complete closed Binance 1H bars from navigator.db.

    Benchmark P0 is the opening price of the first full 1H bar with open_ts >= ceil_hour(estimated_available_ts).
    Never interpolates missing bars and never rewrites existing outcome records.
    """
    if not db_path.exists() or not journal_dir.exists():
        return 0
    journal_files = sorted(journal_dir.glob("journal-*.jsonl"))
    if not journal_files:
        return 0

    con = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    try:
        rows = con.execute(
            "SELECT ts, o, h, l, c FROM klines WHERE venue='binance' AND tf='1h' ORDER BY ts ASC"
        ).fetchall()
    except sqlite3.Error:
        con.close()
        return 0
    con.close()

    # Keep strictly closed 1H bars (ts + 3600 <= now_cutoff_ts)
    bars_1h: dict[int, tuple[float, float, float, float]] = {}
    for ts_i, o, h, l, c in rows:
        t = int(ts_i)
        if t + 3600 <= int(now_cutoff_ts):
            bars_1h[t] = (float(o), float(h), float(l), float(c))

    if not bars_1h:
        return 0

    # Load existing (assessment_id, horizon) pairs across all monthly outcome files
    done_keys: set[tuple[str, str]] = set()
    for of in sorted(journal_dir.glob("outcomes-*.jsonl")):
        for rec in _read_jsonl(of):
            aid = rec.get("assessment_id")
            hor = rec.get("horizon")
            if isinstance(aid, str) and isinstance(hor, str):
                done_keys.add((aid, hor))

    written = 0
    for jf in journal_files:
        for jr in _read_jsonl(jf):
            aid = jr.get("assessment_id")
            est_ts = finite_int(jr.get("estimated_available_ts"))
            if not isinstance(aid, str) or est_ts is None:
                continue
            p0_ts = ((est_ts + 3599) // 3600) * 3600
            if p0_ts not in bars_1h:
                continue
            p0_open = bars_1h[p0_ts][0]
            if not p0_open or p0_open <= 0:
                continue
            out_month = month_key_utc(p0_ts)
            opath = journal_dir / f"outcomes-{out_month}.jsonl"

            for h_label, h_bars in OUTCOME_HORIZONS:
                if (aid, h_label) in done_keys:
                    continue
                if p0_ts + h_bars * 3600 > int(now_cutoff_ts):
                    continue  # immature window — leave pending
                req_slots = [p0_ts + i * 3600 for i in range(h_bars)]
                if any(t not in bars_1h for t in req_slots):
                    continue  # incomplete window — never interpolate
                win = [bars_1h[t] for t in req_slots]
                end_close = win[-1][3]
                max_high = max(b[1] for b in win)
                min_low = min(b[2] for b in win)
                out_rec = {
                    "assessment_id": aid,
                    "pack_no": jr.get("pack_no"),
                    "rule_version": jr.get("rule_version"),
                    "horizon": h_label,
                    "horizon_hours": h_bars,
                    "benchmark_basis": BENCHMARK_BASIS,
                    "verified_published_ts": jr.get("verified_published_ts"),
                    "estimated_available_ts": est_ts,
                    "p0_bar_ts": p0_ts,
                    "p0_bar_utc": fmt_utc(p0_ts),
                    "p0_bar_myt": fmt_myt(p0_ts),
                    "end_close_ts": p0_ts + h_bars * 3600,
                    "end_close_utc": fmt_utc(p0_ts + h_bars * 3600),
                    "p0_open": round(p0_open, 2),
                    "end_close": round(end_close, 2),
                    "max_high": round(max_high, 2),
                    "min_low": round(min_low, 2),
                    "end_return_pct": round((end_close / p0_open - 1.0) * 100.0, 4),
                    "upside_excursion_pct": round((max_high / p0_open - 1.0) * 100.0, 4),
                    "downside_excursion_pct": round((min_low / p0_open - 1.0) * 100.0, 4),
                    "safety_gate": jr.get("safety_gate"),
                    "holding_btc_state": jr.get("holding_btc_state"),
                    "waiting_usdt_state": jr.get("waiting_usdt_state"),
                }
                _append_jsonl(opath, out_rec)
                done_keys.add((aid, h_label))
                written += 1

    return written


def run_publish(
    *,
    metrics_path: Path,
    pack_json_path: Path | None,
    prompt_path: Path,
    out_path: Path,
    db_path: Path,
    journal_dir: Path,
    replay: bool = False,
    no_journal: bool = False,
    isolate: bool = False,
) -> dict[str, Any]:
    input_sha = ""
    prompt_sha = ""
    code_rev = _git_rev()
    run_type = "replay" if replay else "live"
    try:
        raw_metrics = metrics_path.read_bytes()
        input_sha = _sha256_bytes(raw_metrics)
        metrics = json.loads(raw_metrics.decode("utf-8"))

        raw_prompt = prompt_path.read_bytes() if prompt_path.exists() else b""
        prompt_sha = _sha256_bytes(raw_prompt) if raw_prompt else ""
        if not raw_prompt:
            raise ValueError(f"canonical_prompt_missing:{prompt_path.name}")

        # Cross-check pack_no and built_ts against pack.json from the same run
        if pack_json_path is not None and pack_json_path.exists():
            pack_meta = json.loads(pack_json_path.read_text(encoding="utf-8"))
            if (
                finite_int(pack_meta.get("pack_no")) != finite_int(metrics.get("pack_no"))
                or finite_int(pack_meta.get("built_ts")) != finite_int(metrics.get("built_ts"))
            ):
                verdict = _unavailable_verdict(
                    "pack_metadata_mismatch",
                    f"pack.json ({pack_meta.get('pack_no')}, {pack_meta.get('built_ts')}) != metrics.json ({metrics.get('pack_no')}, {metrics.get('built_ts')}).",
                    input_sha256=input_sha,
                    prompt_sha256=prompt_sha,
                    code_rev=code_rev,
                    run_type=run_type,
                )
                _atomic_write_json(out_path, verdict)
                return verdict

        verdict = evaluate_packet(
            metrics,
            input_sha256=input_sha,
            prompt_sha256=prompt_sha,
            code_rev=code_rev,
            run_type=run_type,
        )
        _atomic_write_json(out_path, verdict)

        if not replay and not no_journal:
            try:
                appended, jpath, note = append_journal_idempotent(journal_dir, verdict)
                cutoff_ts = finite_int(verdict["identity"].get("analysis_cutoff_ts")) or finite_int(verdict["identity"].get("built_ts"))
                out_n = evaluate_outcomes(journal_dir, db_path, now_cutoff_ts=cutoff_ts) if cutoff_ts else 0
                print(f"SMI journal: appended={appended} ({note or 'ok'}) file={jpath.name if jpath else 'none'} outcomes_added={out_n}")
            except Exception as j_exc:
                # Surface journal failure separately without clobbering the verdict
                print(f"SMI WARNING: journal/outcome write failed: {type(j_exc).__name__}: {j_exc}", file=sys.stderr)
        return verdict
    except Exception as exc:
        if not isolate:
            raise
        safe_code = f"publish_error:{type(exc).__name__}"
        print(f"SMI WARNING: {safe_code}: {exc}", file=sys.stderr)
        fallback = _unavailable_verdict(
            safe_code,
            "SMI engine encountered an error; existing P02 feeds are unaffected.",
            input_sha256=input_sha,
            prompt_sha256=prompt_sha,
            code_rev=code_rev,
            run_type=run_type,
        )
        try:
            _atomic_write_json(out_path, fallback)
        except Exception:
            try:
                if out_path.exists():
                    out_path.unlink()
            except OSError:
                pass
        return fallback


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Publish BTC Strategic Market Intelligence v1.0 verdict and journal.")
    p.add_argument("--metrics", default=str(ROOT / "metrics.json"))
    p.add_argument("--pack-json", default=str(ROOT / "pack.json"))
    p.add_argument("--prompt", default=str(ROOT / "prompts" / "btc-strategic-market-intelligence-v1.0.md"))
    p.add_argument("--out", default=str(ROOT / "smi-verdict.json"))
    p.add_argument("--db", default=str(ROOT / "navigator.db"))
    p.add_argument("--journal-dir", default=str(ROOT / "smi"))
    p.add_argument("--replay", action="store_true")
    p.add_argument("--no-journal", action="store_true")
    p.add_argument("--isolate", action="store_true")
    args = p.parse_args(argv)

    verdict = run_publish(
        metrics_path=Path(args.metrics),
        pack_json_path=Path(args.pack_json) if args.pack_json else None,
        prompt_path=Path(args.prompt),
        out_path=Path(args.out),
        db_path=Path(args.db),
        journal_dir=Path(args.journal_dir),
        replay=args.replay,
        no_journal=args.no_journal,
        isolate=args.isolate,
    )
    ident = verdict["identity"]
    safe = verdict["safety"]
    print(
        f"SMI built PACK {ident.get('pack_no')} | state={verdict.get('report_state')} "
        f"| gate={safe.get('gate')} | reasons={safe.get('reason_codes')} "
        f"| run_type={ident.get('run_type')}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
