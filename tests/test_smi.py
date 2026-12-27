"""Acceptance & regression tests for BTC Strategic Market Intelligence v1.0 (pure Python stdlib)."""
from __future__ import annotations

import copy
import hashlib
import json
import pathlib
import sqlite3
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from smi.engine import _evaluate_zone_sequence, evaluate_packet  # noqa: E402
from smi.publish import append_journal_idempotent, evaluate_outcomes, run_publish  # noqa: E402
from smi.rules import SMI_RULE_VERSION, display_state_for_age  # noqa: E402

FIX_PATH = ROOT / "tests" / "fixtures" / "pack114_metrics.json"
PROMPT_PATH = ROOT / "prompts" / "btc-strategic-market-intelligence-v1.0.md"


def _load_pack114() -> tuple[dict, str, str]:
    raw = FIX_PATH.read_bytes()
    prompt_raw = PROMPT_PATH.read_bytes()
    return (
        json.loads(raw.decode("utf-8")),
        hashlib.sha256(raw).hexdigest(),
        hashlib.sha256(prompt_raw).hexdigest(),
    )


def _synth_zone(lo: float, hi: float, candles: list[dict], *, side: str = "below", ready_ts: int = 1000) -> dict:
    return {
        "zone_id": "synth_zone_1",
        "side": side,
        "lo": lo,
        "hi": hi,
        "zone_ready_ts": ready_ts,
        "candles": candles,
    }


def _bar(ts: int, o: float, h: float, l: float, c: float, delta: float | None) -> dict:
    return {"ts": ts, "o": o, "h": h, "l": l, "c": c, "vol_btc": 500.0, "delta_btc": delta}


def test_canonical_prompt_markers_and_header() -> None:
    text = PROMPT_PATH.read_text(encoding="utf-8")
    assert text.startswith("# BTC Strategic Market Intelligence v1.0")
    assert text.count("[LIVE DATA CONTEXT]") == 1
    assert text.count("[/LIVE DATA CONTEXT]") == 1
    assert text.rstrip().endswith("[/LIVE DATA CONTEXT]")
    assert "- As-of time and timezone —" in text
    assert "- Mode — AUTO" in text
    assert "- Current holding — Unspecified" in text


def test_pack114_acceptance_checks() -> None:
    m, m_sha, p_sha = _load_pack114()
    v = evaluate_packet(m, input_sha256=m_sha, prompt_sha256=p_sha, code_rev="test")

    # Identity & finite JSON
    raw_out = json.dumps(v, allow_nan=False)
    assert raw_out
    assert v["identity"]["pack_no"] == 114
    assert v["identity"]["analysis_cutoff_ts"] == 1798187183
    assert v["identity"]["timezone_display"] == "UTC / MYT (UTC+8)"

    # Safety gate preserved even though core_complete=True
    safe = v["safety"]
    assert safe["gate"] == "OBSERVATORY_ONLY"
    assert len(safe["eac_pending_events"]) == 1
    assert len(safe["eac_resolved_events"]) == 1
    assert safe["eac_pending_events"][0]["timeframe"] == "4h"
    assert safe["eac_pending_events"][0]["covered_minutes"] == 26
    assert safe["eac_resolved_events"][0]["timeframe"] == "1d"
    assert safe["eac_resolved_events"][0]["outcome"] == "held"
    assert safe["earliest_reassessment_ts"] == 1798189200  # 09:00 UTC / 17:00 MYT

    # Both position cases blocked
    assert v["positions"]["holding_btc"]["blocked_by_safety"] is True
    assert v["positions"]["waiting_usdt"]["blocked_by_safety"] is True
    assert v["positions"]["holding_btc"]["display_state"] == "Blocked · Observatory only"
    assert v["positions"]["waiting_usdt"]["display_state"] == "Blocked · Observatory only"

    # Overlapping 5m+15m flags -> single Early warning family (NOT crash/Elevated)
    assert v["summary"]["immediate_risk_level"] == "Early warning"

    # 15m OI misalignment caught & excluded from joint attribution
    ld = v["sections"]["liquidity_and_derivatives"]
    assert "15m" in ld["misaligned_windows"]
    by_win = {r["window"]: r for r in ld["matched_positioning"]}
    assert by_win["15m"]["alignment_status"] == "MISALIGNED"
    assert by_win["15m"]["joint_attribution_allowed"] is False
    assert by_win["1h"]["alignment_status"] == "ALIGNED"
    assert by_win["4h"]["alignment_status"] == "ALIGNED"
    assert by_win["24h"]["alignment_status"] == "ALIGNED"

    # Null sub-24H realized liquidations -> UNAVAILABLE (never 0)
    assert by_win["15m"]["liq_status"] == "UNAVAILABLE"
    assert by_win["15m"]["btc_liq_longs_usd"] is None
    assert ld["liquidations_24h"]["sub_24h_btc_realized"] == "UNAVAILABLE"

    # Missing cohorts explicitly UNAVAILABLE + Kote vs ETF named separately
    cf = v["sections"]["capital_flow_divergence"]
    assert cf["cohort_vs_etf_status"] == "UNAVAILABLE"
    assert cf["kote_7d_vs_etf_5d"]["verdict"] in ("Aligned bullish", "Aligned bearish", "Diverging", "Inconclusive")

    # 5-line readout order intact
    assert len(v["readout"]) == 5
    for idx in range(1, 6):
        assert v["readout"][idx - 1].startswith(f"{idx}. ")


def test_determinism_and_no_wall_clock_drift() -> None:
    m, m_sha, p_sha = _load_pack114()
    v1 = evaluate_packet(m, input_sha256=m_sha, prompt_sha256=p_sha, code_rev="abc")
    v2 = evaluate_packet(copy.deepcopy(m), input_sha256=m_sha, prompt_sha256=p_sha, code_rev="abc")
    assert v1 == v2


def test_synthetic_support_breakdown_and_cumulative_delta() -> None:
    t0 = 1798174800
    # Invented support [100, 102], closes 103 -> 99 -> 98 (bar 2 high 101.5 = retest held)
    candles_ok = [
        _bar(t0, 104, 105, 102.5, 103.0, 10.0),
        _bar(t0 + 3600, 103, 103.2, 98.5, 99.0, -1200.0),
        _bar(t0 + 7200, 99, 101.5, 97.5, 98.0, 15.0),  # +15 BTC << 25% of 1200 -> combined -1185!
    ]
    res_cum = _evaluate_zone_sequence(_synth_zone(100, 102, candles_ok, ready_ts=t0 - 3600), role="support", spot_px=97.8, max_opposing_delta_ratio=0.25)
    assert res_cum["state"] == "Confirmed conditions"
    assert res_cum["is_retest"] is True
    assert res_cum["cum_delta_2bar_btc"] == -1185.0

    # Zero delta -> blocked (Inconclusive)
    candles_zero = [candles_ok[0], _bar(t0 + 3600, 103, 103.2, 98.5, 99.0, 0.0), _bar(t0 + 7200, 99, 101.5, 97.5, 98.0, 0.0)]
    res_zero = _evaluate_zone_sequence(_synth_zone(100, 102, candles_zero, ready_ts=t0 - 3600), role="support", spot_px=97.8, max_opposing_delta_ratio=0.25)
    assert res_zero["state"] == "Inconclusive"

    # Strong opposing delta on bar 2 (+400 > 25% of 1200 = 300) -> blocked (Inconclusive)
    candles_opp = [candles_ok[0], candles_ok[1], _bar(t0 + 7200, 99, 101.5, 97.5, 98.0, 400.0)]
    res_opp = _evaluate_zone_sequence(_synth_zone(100, 102, candles_opp, ready_ts=t0 - 3600), role="support", spot_px=97.8, max_opposing_delta_ratio=0.25)
    assert res_opp["state"] == "Inconclusive"

    # Bar 2 closes back at 101 inside zone -> Invalidated
    candles_inv = [candles_ok[0], candles_ok[1], _bar(t0 + 7200, 99, 101.5, 98.8, 101.0, -50.0)]
    res_inv = _evaluate_zone_sequence(_synth_zone(100, 102, candles_inv, ready_ts=t0 - 3600), role="support", spot_px=101.0, max_opposing_delta_ratio=0.25)
    assert res_inv["state"] == "Invalidated"

    # Quote returned back inside [100, 102] -> suspended (Inconclusive)
    res_q = _evaluate_zone_sequence(_synth_zone(100, 102, candles_ok, ready_ts=t0 - 3600), role="support", spot_px=101.0, max_opposing_delta_ratio=0.25)
    assert res_q["state"] == "Inconclusive"

    # Pre-event zone readiness violation -> unverified (Inconclusive)
    res_rdy = _evaluate_zone_sequence(_synth_zone(100, 102, candles_ok, ready_ts=t0 + 7200), role="support", spot_px=97.8, max_opposing_delta_ratio=0.25)
    assert res_rdy["pre_event_readiness"] == "unverified" and res_rdy["state"] == "Inconclusive"

    # Zero-width zone (lo == hi == 100) still confirms breakdown cleanly!
    res_zw = _evaluate_zone_sequence(_synth_zone(100, 100, candles_ok, ready_ts=t0 - 3600), role="support", spot_px=97.8, max_opposing_delta_ratio=0.25)
    assert res_zw["state"] == "Confirmed conditions"


def test_synthetic_resistance_reclaim_mirror() -> None:
    t0 = 1798174800
    candles = [
        _bar(t0, 98, 100, 97.5, 99.0, -10.0),
        _bar(t0 + 3600, 99, 103.5, 99.0, 103.0, 900.0),
        _bar(t0 + 7200, 103, 104.5, 101.5, 104.0, -50.0),  # retest low 101.5 <= 102, -50 within 25% of 900
    ]
    res = _evaluate_zone_sequence(_synth_zone(100, 102, candles, side="above", ready_ts=t0 - 3600), role="resistance", spot_px=104.2, max_opposing_delta_ratio=0.25)
    assert res["state"] == "Confirmed conditions"
    assert res["is_retest"] is True
    assert res["cum_delta_2bar_btc"] == 850.0


def test_safety_gate_locks_all_failure_modes() -> None:
    m, m_sha, p_sha = _load_pack114()
    # Clean baseline (resolve 4h EAC and clear upstream operating_state)
    clean = copy.deepcopy(m)
    clean["operating_state"] = "NORMAL"
    clean["intraday"]["eac"]["observatory_only"] = False
    clean["intraday"]["eac"]["status"] = "RESOLVED"
    clean["intraday"]["eac"]["events"][1].update({"state": "RESOLVED", "outcome": "held", "elapsed_minutes": 60, "covered_minutes": 60, "missing_minutes": 0})
    v_clear = evaluate_packet(clean, input_sha256=m_sha, prompt_sha256=p_sha)
    assert v_clear["safety"]["gate"] == "CLEAR"

    # EAC 59/60 -> LOCK
    c_59 = copy.deepcopy(clean)
    c_59["intraday"]["eac"]["events"][1]["covered_minutes"] = 59
    assert evaluate_packet(c_59, input_sha256=m_sha, prompt_sha256=p_sha)["safety"]["gate"] == "OBSERVATORY_ONLY"

    # Missing EAC event for flagged CCAM -> LOCK
    c_miss = copy.deepcopy(clean)
    c_miss["intraday"]["eac"]["events"] = [c_miss["intraday"]["eac"]["events"][0]]
    v_miss = evaluate_packet(c_miss, input_sha256=m_sha, prompt_sha256=p_sha)
    assert v_miss["safety"]["gate"] == "OBSERVATORY_ONLY"
    assert "eac_missing_for_flag:4h" in v_miss["safety"]["reason_codes"]

    # Unassessed CCAM -> LOCK
    c_un = copy.deepcopy(clean)
    c_un["intraday"]["ccam"]["1d"]["status"] = "UNASSESSED"
    assert "ccam_unassessed:1d" in evaluate_packet(c_un, input_sha256=m_sha, prompt_sha256=p_sha)["safety"]["reason_codes"]

    # USDT peg warning -> LOCK
    c_peg = copy.deepcopy(clean)
    c_peg["market_conditions"]["usdt_peg"]["status"] = "DEPEG_WARNING"
    assert "usdt_peg_degraded" in evaluate_packet(c_peg, input_sha256=m_sha, prompt_sha256=p_sha)["safety"]["reason_codes"]

    # Venue disruption -> LOCK
    c_ven = copy.deepcopy(clean)
    c_ven["market_conditions"]["venue_disruption_detected"] = True
    assert "venue_disruption" in evaluate_packet(c_ven, input_sha256=m_sha, prompt_sha256=p_sha)["safety"]["reason_codes"]


def test_three_display_state_thresholds() -> None:
    assert display_state_for_age(0) == "FRESH"
    assert display_state_for_age(900) == "FRESH"
    assert display_state_for_age(901) == "STRUCTURE ONLY"
    assert display_state_for_age(7200) == "STRUCTURE ONLY"
    assert display_state_for_age(7201) == "STALE"
    assert display_state_for_age(None) == "STALE"


def test_monthly_journal_idempotency_replay_and_outcomes() -> None:
    m, m_sha, p_sha = _load_pack114()
    with tempfile.TemporaryDirectory() as td:
        tdir = pathlib.Path(td)
        jdir = tdir / "smi"
        out_p = tdir / "smi-verdict.json"
        db_p = tdir / "nav.db"
        con = sqlite3.connect(str(db_p))
        con.execute("CREATE TABLE klines (venue TEXT, tf TEXT, ts INTEGER, o REAL, h REAL, l REAL, c REAL)")
        # PACK 114 built_ts = 1798187183 (08:26:23 UTC) -> est_avail = 08:31:23 -> p0_bar_ts = 1798189200 (09:00 UTC)
        p0_ts = 1798189200
        for i in range(6):  # 6 consecutive closed 1H bars -> matures 1h and 4h (24h immature!)
            con.execute(
                "INSERT INTO klines VALUES ('binance','1h',?,?,?,?,?)",
                (p0_ts + i * 3600, 50000.0 + i * 100, 50500.0 + i * 100, 49800.0, 50100.0 + i * 100),
            )
        con.commit()
        con.close()

        # Replay mode never writes journal
        run_publish(metrics_path=FIX_PATH, pack_json_path=None, prompt_path=PROMPT_PATH, out_path=out_p, db_path=db_p, journal_dir=jdir, replay=True)
        assert not (jdir / "journal-2026-12.jsonl").exists()

        # Live write appends once; duplicate retry is idempotent
        v = evaluate_packet(m, input_sha256=m_sha, prompt_sha256=p_sha)
        ok1, jp, _ = append_journal_idempotent(jdir, v)
        ok2, _, note2 = append_journal_idempotent(jdir, v)
        assert ok1 is True and ok2 is False and note2 == "already_recorded"
        assert jp is not None and jp.name == "journal-2026-12.jsonl"
        row = json.loads(jp.read_text(encoding="utf-8").strip())
        assert row["verified_published_ts"] is None
        assert row["estimated_available_ts"] == 1798187183 + 300
        assert row["rule_version"] == SMI_RULE_VERSION

        # Evaluate outcomes at p0_ts + 5h -> only 1h and 4h mature!
        n1 = evaluate_outcomes(jdir, db_p, now_cutoff_ts=p0_ts + 5 * 3600)
        n2 = evaluate_outcomes(jdir, db_p, now_cutoff_ts=p0_ts + 5 * 3600)
        assert n1 == 2 and n2 == 0
        out_rows = [json.loads(ln) for ln in (jdir / "outcomes-2026-12.jsonl").read_text(encoding="utf-8").splitlines() if ln.strip()]
        assert {r["horizon"] for r in out_rows} == {"1h", "4h"}
        r1h = next(r for r in out_rows if r["horizon"] == "1h")
        assert r1h["p0_bar_ts"] == p0_ts and r1h["p0_open"] == 50000.0 and r1h["end_close"] == 50100.0
        assert r1h["end_return_pct"] == 0.2


def test_smi_leverage_alignment_note_and_internal_gaps() -> None:
    m, m_sha, p_sha = _load_pack114()
    c = copy.deepcopy(m)
    # Force 24h OI misalignment and internal OKX 15m gap
    c["intraday"]["matched_positioning_table"]["windows"]["24h"]["oi_start_ts"] += 3600
    c["intraday"]["minute_bars_summary"]["okx_perp"]["coverage"]["15m"]["dropped_internal_gap"] = 9
    v = evaluate_packet(c, input_sha256=m_sha, prompt_sha256=p_sha)
    assert "MISALIGNED" in v["risks"]["leverage_dependence"]["support"]
    assert "aligned 4H series" not in v["risks"]["leverage_dependence"]["support"]
    assert any("intraday_internal_gaps:okx_perp" in g and "15m:9" in g for g in v["quality"]["optional_gaps"])
    assert "full_horizon_note" in v["sections"]["capital_flow_divergence"]["kote_7d_vs_etf_5d"]


def main() -> int:
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    fails = 0
    for fn in tests:
        try:
            fn()
            print(f"  PASS {fn.__name__}")
        except Exception as exc:
            fails += 1
            print(f"  FAIL {fn.__name__}: {exc}")
    print(f"\n  {fails} failure(s) ({len(tests) - fails}/{len(tests)} passed)")
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
