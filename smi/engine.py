"""Pure deterministic BTC Strategic Market Intelligence v1.0 evaluation engine.

Pure Python 3 stdlib. Zero wall-clock reads, zero network calls, zero journal reads,
and zero mutation of upstream P02 metrics.json.
"""
from __future__ import annotations

from typing import Any

from smi.rules import (
    CONFIRMATION_HEURISTIC_TAG,
    DEFAULT_MAX_OPPOSING_DELTA_RATIO,
    EAC_REQUIRED_MINUTES,
    FAST_BAR_EXPIRY_S,
    FRESH_MAX_AGE_S,
    OI_SOURCE_STEP_S,
    REQUIRED_CCAM_TIMEFRAMES,
    SMI_PROMPT_VERSION,
    SMI_RULE_VERSION,
    SMI_SCHEMA_VERSION,
    STRUCTURE_MAX_AGE_S,
    VALIDATION_MODE,
    finite_float,
    finite_int,
    fmt_dual,
    fmt_myt,
    fmt_utc,
)


class _EvidenceRegistry:
    """Deduplicated structured evidence registry referenced by ID throughout the report."""

    def __init__(self) -> None:
        self._items: list[dict[str, Any]] = []
        self._by_path: dict[str, str] = {}

    def add(
        self,
        path: str,
        *,
        value: Any,
        unit: str = "",
        venue: str = "binance",
        instrument: str = "BTCUSDT",
        obs_ts: float | int | None = None,
        window: str | None = None,
        evidence_type: str = "Observed",
        method: str | None = None,
        quality: str = "OK",
    ) -> str:
        if path in self._by_path:
            return self._by_path[path]
        eid = f"ev_{len(self._items) + 1:02d}"
        self._by_path[path] = eid
        self._items.append({
            "id": eid,
            "path": path,
            "venue": venue,
            "instrument": instrument,
            "unit": unit,
            "value": value,
            "obs_ts": finite_int(obs_ts),
            "obs_utc": fmt_utc(obs_ts),
            "obs_myt": fmt_myt(obs_ts),
            "window": window,
            "evidence_type": evidence_type,
            "method": method,
            "quality": quality,
        })
        return eid

    def list(self) -> list[dict[str, Any]]:
        return self._items


def _get(obj: Any, *keys: str, default: Any = None) -> Any:
    cur = obj
    for k in keys:
        if not isinstance(cur, dict):
            return default
        cur = cur.get(k)
    return default if cur is None else cur


def _r(val: Any, dp: int = 2) -> float | None:
    fv = finite_float(val)
    return round(fv, dp) if fv is not None else None


def _fmt_price(val: Any) -> str:
    fv = finite_float(val)
    return f"{fv:,.2f}" if fv is not None else "UNAVAILABLE"


def _evaluate_pivots_direction(pivots: dict[str, Any] | None) -> tuple[str, str]:
    """Require >=2 confirmed highs and >=2 confirmed lows; classify Upward/Downward/Mixed."""
    if not isinstance(pivots, dict):
        return "Unknown", "Confirmed 4H pivots missing."
    highs = [finite_float(p.get("price")) for p in (pivots.get("highs") or []) if isinstance(p, dict)]
    lows = [finite_float(p.get("price")) for p in (pivots.get("lows") or []) if isinstance(p, dict)]
    highs = [h for h in highs if h is not None]
    lows = [l for l in lows if l is not None]
    if len(highs) < 3 or len(lows) < 3:
        return "Unknown", "Fewer than 2 confirmed pivot pairs available."
    hh = highs[-1] > highs[-2] > highs[-3]
    lh = highs[-1] < highs[-2] < highs[-3]
    hl = lows[-1] > lows[-2] > lows[-3]
    ll = lows[-1] < lows[-2] < lows[-3]
    if hh and hl:
        return "Upward", f"4H higher highs ({highs[-3]:,.0f} -> {highs[-2]:,.0f} -> {highs[-1]:,.0f}) and higher lows ({lows[-3]:,.0f} -> {lows[-2]:,.0f} -> {lows[-1]:,.0f})."
    if lh and ll:
        return "Downward", f"4H lower highs ({highs[-3]:,.0f} -> {highs[-2]:,.0f} -> {highs[-1]:,.0f}) and lower lows ({lows[-3]:,.0f} -> {lows[-2]:,.0f} -> {lows[-1]:,.0f})."
    return "Mixed / Transition", f"4H pivots mixed: highs [{highs[-3]:,.0f}, {highs[-2]:,.0f}, {highs[-1]:,.0f}], lows [{lows[-3]:,.0f}, {lows[-2]:,.0f}, {lows[-1]:,.0f}]."


def _evaluate_zone_sequence(
    zone_test: dict[str, Any] | None,
    *,
    role: str,
    spot_px: float | None,
    max_opposing_delta_ratio: float,
) -> dict[str, Any]:
    """Evaluate Section 5.3 candidate 1H break+hold confirmation directly on closed candles.

    Independent of sr_zones.py's span reset on zero-width (lo == hi) zones.
    role: 'support' (evaluating downside breakdown) or 'resistance' (evaluating upside reclaim).
    """
    base: dict[str, Any] = {
        "role": role,
        "zone_id": None,
        "lo": None,
        "hi": None,
        "zone_ready_ts": None,
        "pre_event_readiness": "unavailable",
        "state": "No setup",
        "met": [],
        "pending": [],
        "cancelled_by": [],
        "trigger_bar_ts": None,
        "confirm_bar_ts": None,
        "is_retest": False,
        "cum_delta_2bar_btc": None,
        "opposing_ratio_cap": max_opposing_delta_ratio,
        "heuristic_tag": CONFIRMATION_HEURISTIC_TAG,
        "detail": "",
    }
    if not isinstance(zone_test, dict):
        base["state"] = "No setup"
        base["detail"] = f"No priority {role} zone available."
        return base

    lo = finite_float(zone_test.get("lo"))
    hi = finite_float(zone_test.get("hi"))
    ready_ts = finite_int(zone_test.get("zone_ready_ts"))
    base.update({
        "zone_id": zone_test.get("zone_id"),
        "lo": lo,
        "hi": hi,
        "zone_ready_ts": ready_ts,
    })
    if lo is None or hi is None:
        base["state"] = "Inconclusive"
        base["detail"] = "Zone bounds missing."
        return base

    raw_candles = zone_test.get("candles") or []
    candles = sorted(
        (c for c in raw_candles if isinstance(c, dict) and finite_int(c.get("ts")) is not None),
        key=lambda c: int(c["ts"]),
    )
    if not candles:
        base["state"] = "No setup"
        base["pre_event_readiness"] = "not_triggered"
        base["pending"].append(f"No closed 1H interaction candles touching {role} [{lo:,.2f}, {hi:,.2f}].")
        base["detail"] = f"Priority {role} [{lo:,.2f}, {hi:,.2f}] is untouched in the latest 24H window."
        return base

    # Check consecutive 1H spacing on trailing candles
    def _is_break(close_px: float) -> bool:
        return (close_px < lo) if role == "support" else (close_px > hi)

    def _is_pre_side(close_px: float) -> bool:
        return (close_px >= lo) if role == "support" else (close_px <= hi)

    def _is_inside_or_back(close_px: float) -> bool:
        return (close_px >= lo) if role == "support" else (close_px <= hi)

    # Scan backwards for the most recent 3-bar sequence [pre, trigger, confirm]
    found_seq = None
    for i in range(len(candles) - 1, 1, -1):
        b0, b1, b2 = candles[i - 2], candles[i - 1], candles[i]
        t0, t1, t2 = int(b0["ts"]), int(b1["ts"]), int(b2["ts"])
        if t1 - t0 != 3600 or t2 - t1 != 3600:
            continue
        c0, c1, c2 = finite_float(b0.get("c")), finite_float(b1.get("c")), finite_float(b2.get("c"))
        if c0 is None or c1 is None or c2 is None:
            continue
        if _is_pre_side(c0) and _is_break(c1):
            found_seq = (i, b0, b1, b2)
            break

    if found_seq is None:
        # Check for single-bar break at very end (Early warning)
        if len(candles) >= 2:
            bp, bl = candles[-2], candles[-1]
            tp, tl = int(bp["ts"]), int(bl["ts"])
            cp, cl = finite_float(bp.get("c")), finite_float(bl.get("c"))
            if tl - tp == 3600 and cp is not None and cl is not None and _is_pre_side(cp) and _is_break(cl):
                if ready_ts is not None and ready_ts > tp:
                    base["state"] = "Inconclusive"
                    base["pre_event_readiness"] = "unverified"
                    base["detail"] = f"Zone ready_ts ({fmt_utc(ready_ts)}) post-dates trigger bar open ({fmt_utc(tp)})."
                    return base
                base["state"] = "Early warning"
                base["pre_event_readiness"] = "verified"
                base["trigger_bar_ts"] = tl
                base["met"].append(f"First closed 1H bar broke {role} [{lo:,.2f}, {hi:,.2f}] at {cl:,.2f}.")
                base["pending"].append("Second consecutive closed 1H hold + aligned 2-bar executed spot delta + quote check.")
                base["detail"] = f"First closed 1H close beyond {role}; confirmation pending next 1H close."
                return base
        base["state"] = "No setup"
        base["pre_event_readiness"] = "verified" if (ready_ts is not None and ready_ts <= int(candles[-1]["ts"])) else "unverified"
        base["detail"] = f"Observed candle touches on {role} [{lo:,.2f}, {hi:,.2f}] with no qualifying 2-bar break sequence."
        return base

    idx2, b0, b1, b2 = found_seq
    t1, t2 = int(b1["ts"]), int(b2["ts"])
    c1, c2 = float(b1["c"]), float(b2["c"])
    h2, l2 = finite_float(b2.get("h")), finite_float(b2.get("l"))
    d1, d2 = finite_float(b1.get("delta_btc")), finite_float(b2.get("delta_btc"))
    base["trigger_bar_ts"] = t1
    base["confirm_bar_ts"] = t2

    # Pre-event zone readiness check
    if ready_ts is None or ready_ts > t1:
        base["pre_event_readiness"] = "unverified"
        base["state"] = "Inconclusive"
        base["cancelled_by"].append(f"Zone readiness ({fmt_utc(ready_ts)}) not proven prior to trigger open ({fmt_utc(t1)}).")
        base["detail"] = "Pre-event zone readiness unverified; trigger withheld."
        return base
    base["pre_event_readiness"] = "verified"

    # Check if a later closed 1H bar invalidated the break
    if idx2 < len(candles) - 1:
        later_closes = [c for c in candles[idx2 + 1 :] if finite_float(c.get("c")) is not None]
        if later_closes and any(_is_inside_or_back(float(c["c"])) for c in later_closes):
            rec = next(c for c in later_closes if _is_inside_or_back(float(c["c"])))
            base["state"] = "Invalidated"
            base["cancelled_by"].append(f"Subsequent closed 1H bar ({fmt_utc(rec['ts'])}) closed back at {float(rec['c']):,.2f}.")
            base["detail"] = f"Prior {role} break cancelled by subsequent closed 1H recovery inside/beyond [{lo:,.2f}, {hi:,.2f}]."
            return base
        # Older sequence no longer on the latest confirmation bar -> dated context only
        base["state"] = "No setup"
        base["detail"] = f"Latest confirmation bar ({fmt_utc(t2)}) is not the newest closed 1H bar; retained as dated context only."
        return base

    # Check bar 2 close: if bar 2 returned inside/back -> Invalidated
    if not _is_break(c2):
        base["state"] = "Invalidated"
        base["cancelled_by"].append(f"Confirming 1H bar ({fmt_utc(t2)}) closed back at {c2:,.2f} inside/opposite [{lo:,.2f}, {hi:,.2f}].")
        base["detail"] = f"Failed {role} break — price returned on the very next closed 1H bar."
        return base

    base["met"].append(f"Two consecutive closed 1H bars held beyond {role} [{lo:,.2f}, {hi:,.2f}] ({c1:,.2f}, {c2:,.2f}).")
    if role == "support" and h2 is not None and h2 >= lo:
        base["is_retest"] = True
        base["met"].append(f"Retest held: bar 2 high {h2:,.2f} touched support edge {lo:,.2f} and closed below.")
    elif role == "resistance" and l2 is not None and l2 <= hi:
        base["is_retest"] = True
        base["met"].append(f"Retest held: bar 2 low {l2:,.2f} touched resistance edge {hi:,.2f} and closed above.")

    # Cumulative 2-bar executed spot delta + configurable opposing-flow cap (heuristic)
    if d1 is None or d2 is None:
        base["state"] = "Inconclusive"
        base["pending"].append("Executed Binance spot delta missing on break/confirm candles.")
        base["detail"] = "Price sequence held, but executed spot delta is unavailable."
        return base

    cum_d = round(d1 + d2, 4)
    base["cum_delta_2bar_btc"] = cum_d
    if role == "support":
        cum_ok = cum_d < 0.0
        opp_cap = abs(d1) * max_opposing_delta_ratio
        opp_ok = (d2 <= opp_cap) if d1 < 0 else (d2 < 0)
        flow_ok = cum_ok and opp_ok
        if not cum_ok:
            base["pending"].append(f"2-bar cumulative delta {cum_d:+,.2f} BTC is not negative (requires < 0).")
        elif not opp_ok:
            base["pending"].append(
                f"Confirming bar delta {d2:+,.2f} BTC opposes breakdown by > {max_opposing_delta_ratio:.0%} of |{d1:+,.2f}| ({CONFIRMATION_HEURISTIC_TAG})."
            )
    else:
        cum_ok = cum_d > 0.0
        opp_cap = abs(d1) * max_opposing_delta_ratio
        opp_ok = (d2 >= -opp_cap) if d1 > 0 else (d2 > 0)
        flow_ok = cum_ok and opp_ok
        if not cum_ok:
            base["pending"].append(f"2-bar cumulative delta {cum_d:+,.2f} BTC is not positive (requires > 0).")
        elif not opp_ok:
            base["pending"].append(
                f"Confirming bar delta {d2:+,.2f} BTC opposes reclaim by > {max_opposing_delta_ratio:.0%} of |{d1:+,.2f}| ({CONFIRMATION_HEURISTIC_TAG})."
            )

    if not flow_ok:
        base["state"] = "Inconclusive"
        base["detail"] = f"2-bar price break held, but executed spot delta did not confirm ({cum_d:+,.2f} BTC)."
        return base

    base["met"].append(f"2-bar cumulative Binance spot delta aligned: {cum_d:+,.2f} BTC (d1={d1:+,.2f}, d2={d2:+,.2f}; cap={max_opposing_delta_ratio:.0%} {CONFIRMATION_HEURISTIC_TAG}).")

    # Current quote must remain beyond broken boundary
    if spot_px is None:
        base["state"] = "Inconclusive"
        base["pending"].append("Current verified spot quote unavailable.")
        base["detail"] = "Closed 1H sequence confirmed, but live spot quote missing."
        return base

    if not _is_break(spot_px):
        base["state"] = "Inconclusive"
        base["pending"].append(f"Current spot quote {spot_px:,.2f} moved back inside/opposite [{lo:,.2f}, {hi:,.2f}]; awaiting next 1H close.")
        base["detail"] = "Confirmation suspended because current quote returned across the zone edge."
        return base

    base["met"].append(f"Verified spot quote {spot_px:,.2f} remains beyond {role} boundary.")
    base["state"] = "Confirmed conditions"
    base["detail"] = (
        f"Verified 2-bar closed 1H {'breakdown' if role == 'support' else 'reclaim'} "
        f"{'(retest held) ' if base['is_retest'] else ''}with aligned 2-bar spot delta {cum_d:+,.2f} BTC."
    )
    return base


def _unavailable_verdict(reason_code: str, message: str, *, input_sha256: str, prompt_sha256: str, code_rev: str | None, run_type: str, pack_no: int | None = None, built_ts: int | None = None) -> dict[str, Any]:
    return {
        "schema_version": SMI_SCHEMA_VERSION,
        "report_state": "UNAVAILABLE",
        "identity": {
            "smi_schema_version": SMI_SCHEMA_VERSION,
            "rule_version": SMI_RULE_VERSION,
            "prompt_version": SMI_PROMPT_VERSION,
            "validation_mode": VALIDATION_MODE,
            "code_rev": code_rev,
            "run_type": run_type,
            "pack_no": pack_no,
            "packet_schema_version": None,
            "built_ts": built_ts,
            "built_utc": fmt_utc(built_ts),
            "built_myt": fmt_myt(built_ts),
            "analysis_cutoff_ts": built_ts,
            "cutoff_utc": fmt_utc(built_ts),
            "cutoff_myt": fmt_myt(built_ts),
            "cutoff_display": fmt_dual(built_ts),
            "input_sha256": input_sha256,
            "prompt_sha256": prompt_sha256,
            "timezone_display": "UTC / MYT (UTC+8)",
        },
        "quality": {
            "report_state": "UNAVAILABLE",
            "critical_blockers": [reason_code],
            "optional_gaps": [],
            "fresh_until_ts": None,
            "valid_until_ts": None,
            "fresh_max_age_s": FRESH_MAX_AGE_S,
            "structure_max_age_s": STRUCTURE_MAX_AGE_S,
            "per_input_expiry": {},
        },
        "safety": {
            "gate": "OBSERVATORY_ONLY",
            "reason_codes": [reason_code],
            "upstream_operating_state": None,
            "ccam": {},
            "eac_status": "UNAVAILABLE",
            "eac_pending_events": [],
            "eac_resolved_events": [],
            "earliest_reassessment_ts": None,
            "earliest_reassessment_display": None,
            "usdt_peg_status": None,
            "venue_disruption_detected": None,
        },
        "summary": {
            "one_liner": f"SMI verdict unavailable: {message}",
            "error_code": reason_code,
        },
        "risks": {},
        "positions": {},
        "sections": {},
        "evidence": [],
        "readout": [
            f"1. Current regime and immediate risk — UNAVAILABLE ({reason_code}).",
            "2. If holding BTC — Blocked pending valid packet.",
            "3. If holding USDT — Blocked pending valid packet.",
            "4. What could prove this assessment wrong — Engine could not validate input.",
            "5. Next check — Re-run build after resolving the packet issue.",
        ],
    }


def evaluate_packet(
    metrics: dict[str, Any],
    *,
    input_sha256: str,
    prompt_sha256: str,
    code_rev: str | None = None,
    run_type: str = "live",
    max_opposing_delta_ratio: float = DEFAULT_MAX_OPPOSING_DELTA_RATIO,
) -> dict[str, Any]:
    """Evaluate a validated P02 metrics.json dictionary deterministically."""
    if not isinstance(metrics, dict):
        return _unavailable_verdict("invalid_packet_type", "metrics.json root is not an object.", input_sha256=input_sha256, prompt_sha256=prompt_sha256, code_rev=code_rev, run_type=run_type)

    schema_ver = metrics.get("schema_version")
    pack_no = finite_int(metrics.get("pack_no"))
    built_ts = finite_int(metrics.get("built_ts"))
    cutoff_ts = finite_int(metrics.get("analysis_cutoff_ts")) or built_ts
    if schema_ver != "1.0" or pack_no is None or pack_no < 1 or built_ts is None or cutoff_ts is None:
        return _unavailable_verdict(
            "invalid_identity",
            f"Incompatible packet identity (schema={schema_ver!r}, pack_no={pack_no!r}, built_ts={built_ts!r}).",
            input_sha256=input_sha256,
            prompt_sha256=prompt_sha256,
            code_rev=code_rev,
            run_type=run_type,
            pack_no=pack_no,
            built_ts=built_ts,
        )

    ev = _EvidenceRegistry()
    critical_blockers: list[str] = []
    optional_gaps: list[str] = []
    safety_reasons: list[str] = []

    # ── Priority 1: Spot quote, identity, and per-input expiry ────────────────
    sf = metrics.get("spot_flow") or {}
    bin_spot = finite_float(_get(sf, "venues", "binance"))
    ref_spot = bin_spot if bin_spot is not None else finite_float(sf.get("live_spot_ref"))
    spot_ts = finite_int(sf.get("ts"))
    spot_src = "spot_flow.venues.binance" if bin_spot is not None else "spot_flow.live_spot_ref"
    spot_ev = ev.add(
        spot_src,
        value=_r(ref_spot, 2),
        unit="USD/USDT",
        venue="binance",
        instrument="BTCUSDT",
        obs_ts=spot_ts,
        window="live_snapshot",
        evidence_type="Observed",
        quality="OK" if ref_spot is not None else "UNAVAILABLE",
    )
    if ref_spot is None or ref_spot <= 0:
        critical_blockers.append("spot_quote_missing")
        safety_reasons.append("critical_evidence_missing:spot_quote")

    intr = metrics.get("intraday") or {}
    roll_24 = intr.get("rolling_24h_spot") or {}
    r24_lo = finite_float(roll_24.get("low"))
    r24_hi = finite_float(roll_24.get("high"))
    r24_end_ts = finite_int(roll_24.get("end_ts"))
    r24_last = finite_float(roll_24.get("last_price"))
    r24_ev = ev.add(
        "intraday.rolling_24h_spot",
        value={"low": _r(r24_lo, 2), "high": _r(r24_hi, 2), "last_price": _r(r24_last, 2)},
        unit="USDT",
        venue="binance",
        instrument="BTCUSDT",
        obs_ts=r24_end_ts,
        window="rolling_24h_live_ticker",
        evidence_type="Observed",
        quality="OK" if (r24_lo is not None and r24_hi is not None) else "UNAVAILABLE",
    )
    if r24_lo is None or r24_hi is None:
        optional_gaps.append("rolling_24h_range_missing")

    # ── Priority 2: Hard safety gates (upstream, CCAM, EAC, USDT, venue) ─────
    up_op_state = metrics.get("operating_state")
    hub_status = metrics.get("hub_status")
    core_complete = metrics.get("core_complete")
    full_complete = metrics.get("full_complete")
    status_reasons = metrics.get("status_reasons") or []
    gaps = metrics.get("gaps") or []

    if up_op_state == "OBSERVATORY_ONLY":
        safety_reasons.append("upstream_observatory_only")
    if core_complete is False:
        critical_blockers.append("core_incomplete")
        safety_reasons.append("core_incomplete")

    ccam = intr.get("ccam") or {}
    ccam_summary: dict[str, Any] = {}
    flagged_tfs: list[str] = []
    for tf in REQUIRED_CCAM_TIMEFRAMES:
        c_row = ccam.get(tf)
        if not isinstance(c_row, dict):
            ccam_summary[tf] = {"status": "UNASSESSED", "covered_minutes": 0, "window_minutes": None, "anomalies": []}
            safety_reasons.append(f"ccam_unassessed:{tf}")
            continue
        st_c = str(c_row.get("status") or "UNASSESSED")
        ccam_summary[tf] = {
            "status": st_c,
            "affected_close_ts": finite_int(c_row.get("affected_close_ts")),
            "affected_close_utc": fmt_utc(c_row.get("affected_close_ts")),
            "affected_close_myt": fmt_myt(c_row.get("affected_close_ts")),
            "covered_minutes": finite_int(c_row.get("covered_minutes")) or 0,
            "window_minutes": finite_int(c_row.get("window_minutes")),
            "missing_minutes": finite_int(c_row.get("missing_minutes")) or 0,
            "tail_return_pct": _r(c_row.get("tail_return_pct"), 4),
            "relative_volume": _r(c_row.get("relative_volume"), 2),
            "anomalies": list(c_row.get("anomalies") or []),
        }
        ev.add(
            f"intraday.ccam.{tf}",
            value=st_c,
            unit="status",
            venue="binance",
            instrument="BTCUSDT",
            obs_ts=c_row.get("affected_close_ts"),
            window=f"final_{c_row.get('window_minutes')}m_of_{tf}",
            evidence_type="Calculated",
            method="close_window_anomaly_monitor",
            quality="OK" if st_c in ("NORMAL", "ANOMALY_FLAGGED") else "UNAVAILABLE",
        )
        if st_c == "UNASSESSED":
            safety_reasons.append(f"ccam_unassessed:{tf}")
        elif st_c == "ANOMALY_FLAGGED":
            flagged_tfs.append(tf)

    eac = intr.get("eac") or {}
    eac_events_raw = eac.get("events") if isinstance(eac.get("events"), list) else []
    eac_status = str(eac.get("status") or "UNAVAILABLE")
    pending_events: list[dict[str, Any]] = []
    resolved_events: list[dict[str, Any]] = []
    event_by_tf_close: dict[tuple[str, int | None], dict[str, Any]] = {}

    for er in eac_events_raw:
        if not isinstance(er, dict):
            continue
        tf_e = str(er.get("timeframe") or "")
        anc_ts = finite_int(er.get("anchor_close_ts"))
        w_start = finite_int(er.get("window_start_ts")) or anc_ts
        w_end = finite_int(er.get("window_end_exclusive_ts")) or ((anc_ts + EAC_REQUIRED_MINUTES * 60) if anc_ts is not None else None)
        state_e = str(er.get("state") or "UNKNOWN")
        cov_m = finite_int(er.get("covered_minutes")) or 0
        miss_m = finite_int(er.get("missing_minutes")) or 0
        elap_m = finite_int(er.get("elapsed_minutes")) or 0
        entry = {
            "timeframe": tf_e,
            "anchor_close_ts": anc_ts,
            "anchor_close_utc": fmt_utc(anc_ts),
            "anchor_close_myt": fmt_myt(anc_ts),
            "window_start_ts": w_start,
            "window_end_exclusive_ts": w_end,
            "window_end_exclusive_utc": fmt_utc(w_end),
            "window_end_exclusive_myt": fmt_myt(w_end),
            "anchor_price": _r(er.get("anchor_price"), 2),
            "state": state_e,
            "outcome": str(er.get("outcome") or "pending"),
            "elapsed_minutes": elap_m,
            "covered_minutes": cov_m,
            "missing_minutes": miss_m,
            "post_return_pct": _r(er.get("post_return_pct"), 4),
            "post_cvd_btc": _r(er.get("post_cvd_btc"), 4),
            "anomalies": list(er.get("anomalies") or []),
        }
        event_by_tf_close[(tf_e, anc_ts)] = entry
        if state_e == "RESOLVED" and cov_m >= EAC_REQUIRED_MINUTES and miss_m == 0:
            resolved_events.append(entry)
        else:
            pending_events.append(entry)
            reason = f"eac_unresolved:{tf_e}"
            if reason not in safety_reasons:
                safety_reasons.append(reason)

    # Ensure every flagged CCAM window has a matching EAC event
    for tf_f in flagged_tfs:
        f_close = ccam_summary[tf_f].get("affected_close_ts")
        if (tf_f, f_close) not in event_by_tf_close:
            r_miss = f"eac_missing_for_flag:{tf_f}"
            if r_miss not in safety_reasons:
                safety_reasons.append(r_miss)

    # Check contradictory upstream EAC aggregate state
    if eac.get("observatory_only") is True and "upstream_eac_observatory_only" not in safety_reasons:
        safety_reasons.append("upstream_eac_observatory_only")

    mc = metrics.get("market_conditions") or {}
    peg = mc.get("usdt_peg") or {}
    peg_status = str(peg.get("status") or "UNAVAILABLE")
    peg_ev = ev.add(
        "market_conditions.usdt_peg.status",
        value=peg_status,
        unit="status",
        venue="coinbase+kraken",
        instrument="USDT/USD",
        obs_ts=spot_ts,
        window="live_snapshot",
        evidence_type="Observed",
        quality="OK" if peg_status == "OK" else ("CONFLICTING" if peg_status != "UNAVAILABLE" else "UNAVAILABLE"),
    )
    if peg_status != "OK":
        safety_reasons.append("usdt_peg_degraded" if peg_status != "UNAVAILABLE" else "usdt_peg_unverified")

    venue_disrupted = mc.get("venue_disruption_detected")
    venue_spread = finite_float(mc.get("venue_spot_spread_pct"))
    venue_ev = ev.add(
        "market_conditions.venue_disruption_detected",
        value=venue_disrupted,
        unit="bool",
        venue="binance+coinbase+kraken+okx",
        instrument="BTC",
        obs_ts=spot_ts,
        window="live_snapshot",
        evidence_type="Calculated",
        quality="OK" if venue_disrupted is False else ("CONFLICTING" if venue_disrupted is True else "UNAVAILABLE"),
    )
    if venue_disrupted is True:
        safety_reasons.append("venue_disruption")

    # De-duplicate safety reasons preserving order
    seen_sr: set[str] = set()
    ordered_reasons: list[str] = []
    for r in safety_reasons:
        if r not in seen_sr:
            seen_sr.add(r)
            ordered_reasons.append(r)

    gate = "OBSERVATORY_ONLY" if ordered_reasons else "CLEAR"
    earliest_reassess_ts = (
        max((e["window_end_exclusive_ts"] for e in pending_events if e.get("window_end_exclusive_ts") is not None), default=None)
        if pending_events
        else None
    )

    # ── Priority 3: Immediate deterioration / fast crash evidence ─────────────
    crash_raw = intr.get("crash_evidence") or {}
    fast_items: dict[str, Any] = {}
    per_input_expiry: dict[str, Any] = {
        "spot_quote": {
            "obs_ts": spot_ts,
            "expires_ts": (spot_ts + FRESH_MAX_AGE_S) if spot_ts is not None else None,
            "max_age_s": FRESH_MAX_AGE_S,
        }
    }
    short_sell_tfs: list[str] = []
    crash_ev_ids: list[str] = []
    for tf_k in ("1m", "3m", "5m", "15m"):
        cr = crash_raw.get(tf_k)
        if not isinstance(cr, dict):
            continue
        c_ts = finite_int(cr.get("close_ts"))
        flags_k = list(cr.get("flags") or [])
        exp_k = (c_ts + FAST_BAR_EXPIRY_S[tf_k]) if c_ts is not None else None
        per_input_expiry[f"crash_{tf_k}"] = {"obs_ts": c_ts, "expires_ts": exp_k, "max_age_s": FAST_BAR_EXPIRY_S[tf_k]}
        fast_items[tf_k] = {
            "status": str(cr.get("status") or "UNKNOWN"),
            "close_ts": c_ts,
            "close_utc": fmt_utc(c_ts),
            "close_myt": fmt_myt(c_ts),
            "expires_ts": exp_k,
            "return_pct": _r(cr.get("return_pct"), 4),
            "open_to_close_pct": _r(cr.get("open_to_close_pct"), 4),
            "range_pct": _r(cr.get("range_pct"), 4),
            "atr14_change_pct": _r(cr.get("atr14_change_pct"), 2),
            "relative_volume": _r(cr.get("relative_volume"), 2),
            "aggressive_sell_share_pct": _r(cr.get("aggressive_sell_share_pct"), 2),
            "flags": flags_k,
        }
        cid = ev.add(
            f"intraday.crash_evidence.{tf_k}",
            value={"status": cr.get("status"), "flags": flags_k, "ret_pct": cr.get("return_pct"), "sell_share_pct": cr.get("aggressive_sell_share_pct")},
            unit="flags+pct",
            venue="binance",
            instrument="BTCUSDT",
            obs_ts=c_ts,
            window=f"closed_{tf_k}",
            evidence_type="Calculated",
            method="closed_bar_crash_evidence",
        )
        crash_ev_ids.append(cid)
        if flags_k:
            short_sell_tfs.append(tf_k)

    # ── Priority 4: Regime, S/R zones, and candidate 1H sequence ──────────────
    st = metrics.get("structure") or {}
    d1 = st.get("d1") or {}
    h4 = st.get("h4") or {}
    h1 = st.get("h1") or {}
    w1 = st.get("w1") or {}

    d1_close = finite_float(d1.get("close"))
    d1_sma50 = finite_float(d1.get("sma50"))
    d1_sma200 = finite_float(d1.get("sma200"))
    d1_ema21 = finite_float(d1.get("ema21"))
    d1_ts = finite_int(d1.get("ts"))
    d1_ev = ev.add(
        "structure.d1.close",
        value=_r(d1_close, 2),
        unit="USDT",
        obs_ts=d1_ts,
        window="closed_1d",
        evidence_type="Observed",
        quality="OK" if d1_close is not None else "UNAVAILABLE",
    )
    ev.add("structure.d1.sma50", value=_r(d1_sma50, 2), unit="USDT", obs_ts=d1_ts, window="closed_1d", evidence_type="Calculated")
    ev.add("structure.d1.sma200", value=_r(d1_sma200, 2), unit="USDT", obs_ts=d1_ts, window="closed_1d", evidence_type="Calculated")
    ema21_ev = ev.add("structure.d1.ema21", value=_r(d1_ema21, 2), unit="USDT", obs_ts=d1_ts, window="closed_1d", evidence_type="Calculated")

    if d1_close is None or d1_sma50 is None or d1_sma200 is None:
        daily_bias = "Unknown"
        daily_note = "Insufficient closed 1D moving-average baselines."
    elif d1_close > d1_sma50 > d1_sma200:
        daily_bias = "Upward"
        daily_note = f"1D close {_fmt_price(d1_close)} > SMA50 {_fmt_price(d1_sma50)} > SMA200 {_fmt_price(d1_sma200)}."
    elif d1_close < d1_sma50 < d1_sma200:
        daily_bias = "Downward"
        daily_note = f"1D close {_fmt_price(d1_close)} < SMA50 {_fmt_price(d1_sma50)} < SMA200 {_fmt_price(d1_sma200)}."
    else:
        daily_bias = "Mixed"
        daily_note = f"1D close {_fmt_price(d1_close)}, SMA50 {_fmt_price(d1_sma50)}, SMA200 {_fmt_price(d1_sma200)}."

    h4_bias, h4_note = _evaluate_pivots_direction(h4.get("pivots"))

    sr = st.get("sr_zones") or {}
    above_zones = sr.get("above") or []
    inside_zones = sr.get("inside") or []
    below_zones = sr.get("below") or []
    nearest_above = above_zones[0] if above_zones else None
    nearest_below = below_zones[0] if below_zones else None
    pzt_list = st.get("priority_zone_tests") or []
    pzt_by_side = {str(p.get("side")): p for p in pzt_list if isinstance(p, dict)}

    res_seq = _evaluate_zone_sequence(pzt_by_side.get("above"), role="resistance", spot_px=ref_spot, max_opposing_delta_ratio=max_opposing_delta_ratio)
    sup_seq = _evaluate_zone_sequence(pzt_by_side.get("below"), role="support", spot_px=ref_spot, max_opposing_delta_ratio=max_opposing_delta_ratio)

    # Independent corroboration for immediate risk escalation
    support_broken = sup_seq["state"] in ("Confirmed conditions", "Early warning") and sup_seq["pre_event_readiness"] == "verified"
    has_atr_accel = any(
        ("downside_accel" in (v.get("flags") or []) and "atr_expand" in (v.get("flags") or []))
        for v in fast_items.values()
    )
    if not fast_items:
        imm_risk_level = "Unknown"
        imm_risk_note = "Short-timeframe crash evidence unavailable."
    elif support_broken and short_sell_tfs:
        imm_risk_level = "Elevated"
        imm_risk_note = f"Short-window selling ({', '.join(short_sell_tfs)}) corroborated by independent support break evidence."
    elif short_sell_tfs or has_atr_accel:
        imm_risk_level = "Early warning"
        imm_risk_note = (
            f"Overlapping {', '.join(short_sell_tfs)} aggressive-selling flags count as one early-warning family. Crash unconfirmed."
            if short_sell_tfs
            else "Short-window downside acceleration with ATR expansion; crash unconfirmed."
        )
    else:
        imm_risk_level = "No warning observed"
        imm_risk_note = "No active 1m/3m/5m/15m crash flags in the latest completed bars."

    # ── Priority 5: Liquidity & Derivatives Positioning (strict OI alignment) ─
    l2 = sf.get("l2_order_book") or {}
    l2_bands_out: list[dict[str, Any]] = []
    for bk in ("0.5", "1.0", "2.0"):
        b = _get(l2, "bands", bk)
        if not isinstance(b, dict):
            continue
        l2_bands_out.append({
            "band_pct": f"±{bk}%",
            "bid_btc": _r(b.get("bid_btc"), 2),
            "ask_btc": _r(b.get("ask_btc"), 2),
            "imbalance_pct": _r(b.get("imb_pct"), 2),
            "covered_venues": list(b.get("covered_venues") or []),
            "uncovered_venues": list(b.get("uncovered_venues") or []),
            "note": "Displayed REST snapshot only; persistence/withdrawal requires time sequence.",
        })

    mpt = intr.get("matched_positioning_table") or {}
    mpt_windows = mpt.get("windows") or {}
    pos_rows: list[dict[str, Any]] = []
    misaligned_windows: list[str] = []
    for wk in ("15m", "1h", "4h", "24h"):
        w = mpt_windows.get(wk)
        if not isinstance(w, dict):
            pos_rows.append({"window": wk, "alignment_status": "UNAVAILABLE"})
            continue
        ps, pe = finite_int(w.get("price_start_ts")), finite_int(w.get("price_end_ts"))
        os_ts, oe_ts = finite_int(w.get("oi_start_ts")), finite_int(w.get("oi_end_ts"))
        oi_src = str(w.get("oi_source") or "")
        step_s = OI_SOURCE_STEP_S.get(oi_src)
        if None in (ps, pe, os_ts, oe_ts) or step_s is None:
            align_st = "UNVERIFIED"
            aligned_oi_start = aligned_oi_end = None
        else:
            aligned_oi_start = os_ts + step_s
            aligned_oi_end = oe_ts + step_s
            if aligned_oi_start == ps and aligned_oi_end == pe:
                align_st = "ALIGNED"
            else:
                align_st = "MISALIGNED"
                misaligned_windows.append(wk)

        pos_rows.append({
            "window": wk,
            "price_chg_pct": _r(w.get("price_chg_pct"), 4),
            "price_start_utc": fmt_utc(ps),
            "price_end_utc": fmt_utc(pe),
            "oi_start_btc": _r(w.get("oi_start_btc"), 3),
            "oi_end_btc": _r(w.get("oi_end_btc"), 3),
            "oi_delta_btc": _r(w.get("oi_delta_btc"), 3),
            "oi_delta_usd": _r(w.get("oi_delta_usd"), 2),
            "oi_delta_pct": _r(w.get("oi_delta_pct"), 3),
            "oi_source": oi_src,
            "oi_start_utc_raw": fmt_utc(os_ts),
            "oi_end_utc_raw": fmt_utc(oe_ts),
            "aligned_oi_start_utc": fmt_utc(aligned_oi_start),
            "aligned_oi_end_utc": fmt_utc(aligned_oi_end),
            "alignment_status": align_st,
            "joint_attribution_allowed": align_st == "ALIGNED",
            "spot_cvd_btc": _r(w.get("spot_cvd_btc"), 2),
            "perp_cvd_btc": _r(w.get("perp_cvd_btc"), 2),
            "btc_liq_longs_usd": _r(w.get("btc_liq_longs_usd"), 2),
            "btc_liq_shorts_usd": _r(w.get("btc_liq_shorts_usd"), 2),
            "liq_status": "OK" if w.get("btc_liq_longs_usd") is not None else "UNAVAILABLE",
            "liq_note": w.get("liq_reason") or w.get("liq_window_type"),
        })
        ev.add(
            f"intraday.matched_positioning_table.windows.{wk}",
            value={"px_pct": w.get("price_chg_pct"), "oi_delta_btc": w.get("oi_delta_btc"), "alignment": align_st},
            unit="pct+BTC",
            venue="binance+okx",
            instrument="BTC",
            obs_ts=pe,
            window=wk,
            evidence_type="Calculated",
            quality="OK" if align_st == "ALIGNED" else "MISALIGNED",
        )

    derivs = metrics.get("derivs") or {}
    opt = derivs.get("options") or {}
    cg = derivs.get("coinglass_btc_global") or {}
    cmc_liq = derivs.get("liquidations_estimated_cmc") or {}
    funding_ev = ev.add(
        "derivs.funding_8h_pct.okx",
        value=_r(derivs.get("okx_funding_forecast_8h_pct"), 6),
        unit="pct_8h",
        venue="okx",
        instrument="BTC-USDT-SWAP",
        obs_ts=derivs.get("ts"),
        window="next_8h_forecast",
        evidence_type="Observed",
    )

    # ── Priority 6: Capital Flow Divergence (honest cohort gap + Kote vs ETF) ─
    onchain = metrics.get("onchain") or {}
    flows = metrics.get("flows") or {}
    macro = metrics.get("macro") or {}
    etf = flows.get("us_spot_etf_netflow_usd") or {}
    stable = flows.get("stablecoin_pegged_usd") or {}
    kote_7d = finite_float(onchain.get("exchange_netflow_7d_sum_btc"))
    etf_5d = finite_float(etf.get("5d"))
    etf_1d = finite_float(etf.get("1d"))
    etf_20d = finite_float(etf.get("20d"))

    ev.add("onchain.exchange_netflow_7d_sum_btc", value=_r(kote_7d, 2), unit="BTC", venue="kote_charts", instrument="BTC", obs_ts=onchain.get("exchange_netflow_ts"), window="7d", evidence_type="Calculated")
    ev.add("flows.us_spot_etf_netflow_usd.5d", value=_r(etf_5d, 2), unit="USD", venue="cmc", instrument="US_SPOT_BTC_ETF", obs_ts=etf.get("ts"), window="5_trading_days", evidence_type="Observed")

    if kote_7d is None or etf_5d is None:
        kote_etf_verdict = "Inconclusive"
        kote_etf_note = "Missing either Kote 7D exchange netflow sum or US Spot ETF 5D netflow."
    elif kote_7d < 0 and etf_5d > 0:
        kote_etf_verdict = "Aligned bullish"
        kote_etf_note = f"Kote 7D net outflow ({kote_7d:+,.2f} BTC) aligns with US Spot ETF 5D inflow ({etf_5d/1e6:+,.1f}M USD)."
    elif kote_7d > 0 and etf_5d < 0:
        kote_etf_verdict = "Aligned bearish"
        kote_etf_note = f"Kote 7D net inflow ({kote_7d:+,.2f} BTC) aligns with US Spot ETF 5D outflow ({etf_5d/1e6:+,.1f}M USD)."
    else:
        kote_etf_verdict = "Diverging"
        kote_etf_note = f"Kote 7D netflow ({kote_7d:+,.2f} BTC) and ETF 5D netflow ({etf_5d/1e6:+,.1f}M USD) point in opposite directions."

    if kote_7d is None:
        optional_gaps.append("kote_7d_netflow_missing")
    optional_gaps.extend([
        "onchain_cohorts_10_100_1k_10k_unavailable",
        "exchange_reserves_split_unavailable",
        "per_fund_etf_reporters_unavailable",
        "macro_consensus_and_cme_fedwatch_unavailable",
        "sub_24h_realized_btc_liquidations_unavailable",
        "l2_book_dynamics_time_sequence_unavailable",
    ])
    if misaligned_windows:
        optional_gaps.append(f"oi_price_misaligned:{','.join(misaligned_windows)}")

    mbs = intr.get("minute_bars_summary") or {}
    for v_name in ("binance_spot", "okx_perp"):
        cov_map = (mbs.get(v_name) or {}).get("coverage") or {}
        gap_tfs = [
            f"{tf}:{int(cv.get('dropped_internal_gap', 0))}"
            for tf, cv in cov_map.items()
            if isinstance(cv, dict) and (cv.get("dropped_internal_gap") or 0) > 0
        ]
        if gap_tfs:
            optional_gaps.append(f"intraday_internal_gaps:{v_name}({','.join(gap_tfs)})")

    # ── Priority 7: Scenarios, Risks, Positions & 5-Line Readout ──────────────
    def _risk(level: str, support: str, counterpoint: str, eids: list[str]) -> dict[str, Any]:
        return {"level": level, "support": support, "counterpoint": counterpoint, "evidence_ids": eids}

    cvd_24 = finite_float(_get(sf, "spot_cvd_btc", "24h"))
    cvd_30d = finite_float(_get(sf, "spot_cvd_btc", "30d"))
    oi_24_pct = finite_float(_get(derivs, "open_interest", "okx_24h_delta_pct"))
    okx_fr_pctl = finite_float(derivs.get("okx_funding_percentile_90d"))
    row_24h = next((r for r in pos_rows if r.get("window") == "24h"), {})
    oi_24_align = row_24h.get("alignment_status")
    oi_24_align_label = (
        "aligned 4H series"
        if oi_24_align == "ALIGNED"
        else f"4H settled series — {oi_24_align or 'UNVERIFIED'} vs 24H price window"
    )

    risks = {
        "spot_demand": _risk(
            "Moderate" if (cvd_24 is not None and cvd_24 > 0 and (cvd_30d or 0) <= 0) else ("Firm" if (cvd_24 or 0) > 0 and (cvd_30d or 0) > 0 else ("Weak" if (cvd_24 or 0) < 0 else "Unknown")),
            f"24H Binance Spot CVD {cvd_24:+,.2f} BTC." if cvd_24 is not None else "24H Spot CVD unavailable.",
            f"30D Spot CVD remains {cvd_30d:+,.2f} BTC." if cvd_30d is not None else "30D Spot CVD unavailable.",
            [spot_ev],
        ),
        "leverage_dependence": _risk(
            "Elevated" if (oi_24_pct is not None and abs(oi_24_pct) >= 4.0) else ("Moderate" if oi_24_pct is not None else "Unknown"),
            f"OKX 24H OI change {oi_24_pct:+.3f}% ({oi_24_align_label})." if oi_24_pct is not None else "OKX OI delta unavailable.",
            f"OKX 90D funding percentile is {okx_fr_pctl:.1f}/100 (not overheated)." if okx_fr_pctl is not None else "Funding percentile unavailable.",
            [funding_ev],
        ),
        "distribution": _risk(
            "Early warning" if short_sell_tfs else "Unknown",
            f"Aggressive selling flags active on {', '.join(short_sell_tfs)}." if short_sell_tfs else "No active short-window distribution flag.",
            f"Kote 7D exchange netflow is {kote_7d:+,.2f} BTC (T-1 daily context)." if kote_7d is not None else "7D exchange netflow unavailable.",
            crash_ev_ids,
        ),
        "bull_trap": _risk(
            "Elevated" if (daily_bias == "Downward" and short_sell_tfs) else ("Moderate" if daily_bias == "Downward" else "Low"),
            f"Daily bias is {daily_bias} while short-window selling emerged below resistance." if daily_bias == "Downward" else "Higher-timeframe bias not downward.",
            f"Last closed 1D close {_fmt_price(d1_close)} sits above EMA21 {_fmt_price(d1_ema21)}." if (d1_close and d1_ema21 and d1_close > d1_ema21) else "1D close is below EMA21.",
            [d1_ev, ema21_ev, *crash_ev_ids],
        ),
        "bear_trap": _risk(
            "Moderate" if (okx_fr_pctl is not None and okx_fr_pctl < 25.0) else "Low",
            f"Negative/low funding percentile ({okx_fr_pctl:.1f}/100) raises short-squeeze sensitivity." if okx_fr_pctl is not None else "Funding percentile unavailable.",
            f"20D US Spot ETF netflow remains {etf_20d/1e9:+.2f}B USD." if etf_20d is not None else "20D ETF netflow unavailable.",
            [funding_ev],
        ),
        "crash_risk": _risk(
            imm_risk_level,
            imm_risk_note,
            "No confirmed multi-bar support breakdown with ATR expansion + long liquidation cascade.",
            crash_ev_ids,
        ),
        "btc_holding_risk": _risk(
            "Elevated" if (daily_bias == "Downward" and imm_risk_level in ("Early warning", "Elevated")) else ("Moderate" if daily_bias == "Downward" else "Normal"),
            f"Daily bias {daily_bias}; 30D realised vol {_r(d1.get('rv30_pct'), 1)}%." if d1.get("rv30_pct") is not None else f"Daily bias {daily_bias}.",
            f"Nearest below support is {_fmt_price(nearest_below.get('lo'))}–{_fmt_price(nearest_below.get('hi'))}." if nearest_below else "No below support zone.",
            [d1_ev],
        ),
        "usdt_peg": _risk("OK" if peg_status == "OK" else peg_status, f"Coinbase/Kraken USDT peg status: {peg_status}.", "Threshold 25 bps.", [peg_ev]),
        "venue_integrity": _risk(
            "OK" if venue_disrupted is False else ("Disrupted" if venue_disrupted is True else "Unknown"),
            f"Cross-venue spread {_r(venue_spread, 4)}% (disruption={venue_disrupted}).",
            "Snapshot check only; continuous monitoring not provided.",
            [venue_ev],
        ),
    }

    is_locked = gate == "OBSERVATORY_ONLY"
    btc_case = {
        "raw_state": sup_seq["state"],
        "display_state": "Blocked · Observatory only" if is_locked else sup_seq["state"],
        "blocked_by_safety": is_locked,
        "block_reasons": ordered_reasons if is_locked else [],
        "met": sup_seq["met"],
        "pending": sup_seq["pending"],
        "cancelled_by": sup_seq["cancelled_by"],
        "sequence": sup_seq,
        "next_observation": (
            f"Fresh packet verifying remaining EAC minutes (earliest {fmt_dual(earliest_reassess_ts)})."
            if is_locked and earliest_reassess_ts
            else (f"Monitor closed 1H acceptance relative to support [{_fmt_price(nearest_below.get('lo'))}, {_fmt_price(nearest_below.get('hi'))}]." if nearest_below else "Monitor next closed 1H candle.")
        ),
    }
    usdt_case = {
        "raw_state": res_seq["state"],
        "display_state": "Blocked · Observatory only" if is_locked else res_seq["state"],
        "blocked_by_safety": is_locked,
        "block_reasons": ordered_reasons if is_locked else [],
        "met": res_seq["met"],
        "pending": res_seq["pending"],
        "cancelled_by": res_seq["cancelled_by"],
        "sequence": res_seq,
        "next_observation": (
            f"Fresh packet verifying remaining EAC minutes (earliest {fmt_dual(earliest_reassess_ts)})."
            if is_locked and earliest_reassess_ts
            else (f"Monitor closed 1H acceptance relative to resistance [{_fmt_price(nearest_above.get('lo'))}, {_fmt_price(nearest_above.get('hi'))}]." if nearest_above else "Monitor next closed 1H candle.")
        ),
    }

    # Scenarios table (1-4 weeks + 1-3 months extension)
    next_up_after = above_zones[1] if len(above_zones) > 1 else None
    next_dn_after = below_zones[1] if len(below_zones) > 1 else None
    scenarios = [
        {
            "scenario": "Bullish reclaim or squeeze",
            "setup": f"Test of resistance [{_fmt_price(nearest_above.get('lo'))}, {_fmt_price(nearest_above.get('hi'))}]" if nearest_above else "UNAVAILABLE",
            "trigger": "Two consecutive closed 1H bars strictly above H (retest optional)." if nearest_above else "UNAVAILABLE",
            "flow_confirmation": "Positive 2-bar cumulative Binance spot delta (opposing bar-2 cap 25%, unvalidated heuristic).",
            "invalidation": "Closed 1H return back inside or below the zone.",
            "next_zone": f"[{_fmt_price(next_up_after.get('lo'))}, {_fmt_price(next_up_after.get('hi'))}]" if next_up_after else "UNAVAILABLE",
            "extension_1_3m": "Sustained daily closes above SMA50 and SMA200 with positive multi-week ETF + stablecoin expansion.",
            "evidence_ids": [spot_ev, d1_ev],
        },
        {
            "scenario": "Range compression or failed sweep",
            "setup": "Price rotates between nearest priority support and resistance without sustained acceptance.",
            "trigger": "Excursion beyond edge followed by closed 1H return inside the prior zone.",
            "flow_confirmation": "Opposite executed spot delta on return bar.",
            "invalidation": "Verified 2-bar sustained break of either boundary.",
            "next_zone": "Opposite boundary of current range.",
            "extension_1_3m": "Multi-week contraction in RV30 with flat POC migration.",
            "evidence_ids": [spot_ev, d1_ev],
        },
        {
            "scenario": "Bearish structural breakdown",
            "setup": f"Test of support [{_fmt_price(nearest_below.get('lo'))}, {_fmt_price(nearest_below.get('hi'))}]" if nearest_below else "UNAVAILABLE",
            "trigger": "Two consecutive closed 1H bars strictly below L (retest optional)." if nearest_below else "UNAVAILABLE",
            "flow_confirmation": "Negative 2-bar cumulative Binance spot delta (opposing bar-2 cap 25%, unvalidated heuristic).",
            "invalidation": "Closed 1H recovery back inside or above the zone.",
            "next_zone": f"[{_fmt_price(next_dn_after.get('lo'))}, {_fmt_price(next_dn_after.get('hi'))}]" if next_dn_after else "UNAVAILABLE",
            "extension_1_3m": "Daily breakdown below 45d structural floor with negative ETF + stablecoin contraction.",
            "evidence_ids": [spot_ev, d1_ev, *crash_ev_ids],
        },
    ]

    # One-liner summary & 5-line readout (exact Appendix A order)
    tension = (
        f"1D close ({_fmt_price(d1_close)}) is {'above' if (d1_close and d1_ema21 and d1_close > d1_ema21) else 'below'} EMA21 ({_fmt_price(d1_ema21)}) while {', '.join(short_sell_tfs)} showed aggressive selling"
        if (d1_close and d1_ema21 and short_sell_tfs)
        else (f"4H structure is {h4_bias} inside a {daily_bias} daily bias")
    )
    one_liner = (
        f"Daily bias {daily_bias.lower()} (4H {h4_bias.lower()}); BTCUSDT {_fmt_price(ref_spot)} "
        f"(24H {_fmt_price(r24_lo)}–{_fmt_price(r24_hi)}). {tension}."
    )
    strongest_counterpoint = (
        f"24H Spot CVD is {cvd_24:+,.2f} BTC and 1D close held above EMA21 {_fmt_price(d1_ema21)}."
        if (cvd_24 is not None and cvd_24 > 0 and d1_close and d1_ema21 and d1_close > d1_ema21)
        else (f"Daily bias remains {daily_bias} below SMA200 {_fmt_price(d1_sma200)}." if daily_bias == "Downward" else "Slow and fast evidence remain mixed.")
    )
    next_check = (
        f"Next packet after {fmt_dual(earliest_reassess_ts)} to verify pending EAC window (clock alone cannot unlock)."
        if earliest_reassess_ts
        else (f"Next closed 1H candle vs. [{_fmt_price(nearest_below.get('lo'))}, {_fmt_price(nearest_above.get('hi'))}]." if (nearest_below and nearest_above) else "Next scheduled packet build.")
    )

    readout = [
        f"1. Current regime and immediate risk — Daily {daily_bias}, 4H {h4_bias}; immediate risk: {imm_risk_level} ({'OBSERVATORY ONLY' if is_locked else 'gate clear'}).",
        f"2. If holding BTC — {'Defensive assessment blocked by ' + ', '.join(ordered_reasons) + '.' if is_locked else btc_case['display_state'] + ': ' + btc_case['sequence']['detail']}",
        f"3. If holding USDT — {'Re-entry assessment blocked by ' + ', '.join(ordered_reasons) + '.' if is_locked else usdt_case['display_state'] + ': ' + usdt_case['sequence']['detail']}",
        f"4. What could prove this assessment wrong — {strongest_counterpoint}",
        f"5. Next check — {next_check} Missing: wallet cohorts, sub-24H liqs, L2 dynamics. Confidence: qualitative only (observation/validation mode).",
    ]

    report_state = "UNAVAILABLE" if critical_blockers else ("PARTIAL" if optional_gaps else "AVAILABLE")
    fresh_until_ts = cutoff_ts + FRESH_MAX_AGE_S
    valid_until_ts = cutoff_ts + STRUCTURE_MAX_AGE_S

    st_30d_pct = finite_float(stable.get("change_30d_pct"))
    full_horizon_parts = []
    if etf_20d is not None:
        full_horizon_parts.append(f"ETF 20D {etf_20d/1e9:+.2f}B USD")
    if st_30d_pct is not None:
        full_horizon_parts.append(f"stablecoins 30D {st_30d_pct:+.2f}%")
    if cvd_30d is not None:
        full_horizon_parts.append(f"30D spot CVD {cvd_30d:+,.0f} BTC")
    full_horizon_note = (
        f"Short-window verdict only; broader context: {', '.join(full_horizon_parts)}."
        if full_horizon_parts
        else "Short-window verdict only."
    )

    # Sections payload
    sections = {
        "capital_flow_divergence": {
            "cohort_vs_etf_status": "UNAVAILABLE",
            "cohort_vs_etf_reason": "Wallet cohorts (10–100, 100–1,000, 1,000–10,000 BTC) and exchange reserves are unavailable on free feeds.",
            "kote_7d_vs_etf_5d": {"verdict": kote_etf_verdict, "note": kote_etf_note, "full_horizon_note": full_horizon_note, "kote_7d_netflow_btc": _r(kote_7d, 2), "etf_1d_usd": _r(etf_1d, 2), "etf_5d_usd": _r(etf_5d, 2), "etf_20d_usd": _r(etf_20d, 2), "etf_excludes": list(etf.get("excludes") or [])},
            "stablecoins": {"supply_usd": _r(stable.get("supply_usd"), 2), "change_7d_pct": _r(stable.get("change_7d_pct"), 3), "change_30d_pct": _r(stable.get("change_30d_pct"), 3)},
            "onchain_ledgers": {
                "coinmetrics_mvrv": _r(onchain.get("mvrv"), 4),
                "derived_realised_price_usd": _r(onchain.get("realised_price_derived_usd"), 2),
                "algoros_sth_rp_usd": _r(onchain.get("sth_realized_price_usd"), 2),
                "algoros_mvrv_z": _r(onchain.get("mvrv_z_score"), 2),
                "kote_nupl": _r(onchain.get("nupl"), 4),
                "kote_supply_in_profit_pct": _r(onchain.get("supply_in_profit_pct"), 2),
            },
            "macro_context": {
                "rv30_pct": _r(d1.get("rv30_pct"), 1),
                "dxy": _r(_get(macro, "dxy", "value"), 2),
                "us10y_pct": _r(_get(macro, "us10y", "value"), 2),
                "real10y_pct": _r(_get(macro, "real10y", "value"), 2),
                "net_liquidity_usd_b": _r(_get(macro, "liquidity_and_credit", "net_liquidity_usd_b"), 2),
                "hy_oas_pct": _r(_get(macro, "liquidity_and_credit", "hy_oas_pct"), 2),
                "fed_target": f"{_get(macro, 'policy_and_inflation', 'fed_target_lower_pct')}%–{_get(macro, 'policy_and_inflation', 'fed_target_upper_pct')}%",
                "cpi_yoy_pct": _r(_get(macro, "policy_and_inflation", "cpi_headline", "yoy_pct"), 2),
                "pce_core_yoy_pct": _r(_get(macro, "policy_and_inflation", "pce_core", "yoy_pct"), 2),
                "fear_greed": finite_int(_get(macro, "fear_greed", "value")),
                "upcoming_catalysts": [c.get("name") for c in (_get(macro, "catalyst_schedule", "upcoming") or [])[:3] if isinstance(c, dict)],
                "calendar_note": "CALENDAR_WEEKEND_ROLLOVER" if any(isinstance(r, dict) and r.get("code") == "CALENDAR_WEEKEND_ROLLOVER" for r in status_reasons) else None,
            },
        },
        "liquidity_and_derivatives": {
            "l2_displayed_depth": l2_bands_out,
            "matched_positioning": pos_rows,
            "misaligned_windows": misaligned_windows,
            "funding": {
                "okx_forecast_8h_pct": _r(derivs.get("okx_funding_forecast_8h_pct"), 6),
                "okx_forecast_ann_pct": _r(mpt.get("okx_funding_forecast_ann_pct"), 2),
                "okx_last_settled_8h_pct": _r(derivs.get("okx_funding_last_settled_8h_pct"), 6),
                "okx_90d_pctl": _r(okx_fr_pctl, 1),
                "formula": "funding_rate_8h_pct * 3 * 365 (not expected return)",
            },
            "liquidations_24h": {
                "coinglass_btc_total_usd": _r(cg.get("btc_liq_total_24h_usd"), 2),
                "coinglass_btc_longs_usd": _r(cg.get("btc_liq_longs_24h_usd"), 2),
                "coinglass_btc_shorts_usd": _r(cg.get("btc_liq_shorts_24h_usd"), 2),
                "cmc_all_crypto_total_usd": _r(cmc_liq.get("total_24h_usd"), 2),
                "cmc_scope": cmc_liq.get("scope"),
                "sub_24h_btc_realized": "UNAVAILABLE",
            },
            "options": {
                "dvol": _r(opt.get("dvol"), 2),
                "target_expiry": opt.get("target_expiry"),
                "dte": _r(opt.get("dte"), 1),
                "atm_iv": _r(opt.get("atm_iv"), 2),
                "wing_skew_vol_pts": _r(opt.get("wing_skew"), 2),
                "skew_method": opt.get("skew_method"),
                "total_oi_contracts": _r(opt.get("total_oi_contracts"), 1),
                "put_call_oi_ratio": _r(opt.get("put_call_oi_ratio"), 3),
                "max_pain_usd": _r(opt.get("max_pain_usd"), 2),
            },
        },
        "structure_and_anomalies": {
            "daily_bias": daily_bias,
            "daily_note": daily_note,
            "h4_bias": h4_bias,
            "h4_note": h4_note,
            "d1_indicators": {
                "close": _r(d1_close, 2),
                "sma50": _r(d1_sma50, 2),
                "sma200": _r(d1_sma200, 2),
                "ema21": _r(d1_ema21, 2),
                "rsi14": _r(d1.get("rsi14"), 1),
                "adx14": _r(d1.get("adx14"), 1),
                "macd": d1.get("macd"),
                "stored_window_drawdown": d1.get("ath_drawdown_window"),
            },
            "w1_indicators": {"rsi14": _r(w1.get("rsi14"), 1), "macd": w1.get("macd")},
            "volume_profiles": {
                "24h": {"poc": _r(_get(st, "volume_profile_24h", "poc"), 2), "vah": _r(_get(st, "volume_profile_24h", "vah"), 2), "val": _r(_get(st, "volume_profile_24h", "val"), 2)},
                "7d": {"poc": _r(_get(st, "volume_profile_7d", "poc"), 2), "vah": _r(_get(st, "volume_profile_7d", "vah"), 2), "val": _r(_get(st, "volume_profile_7d", "val"), 2)},
                "30d": {"poc": _r(_get(st, "volume_profile", "poc"), 2), "vah": _r(_get(st, "volume_profile", "vah"), 2), "val": _r(_get(st, "volume_profile", "val"), 2)},
                "note": "Hourly-bin candle approximation; individual trade distribution unknown.",
            },
            "priority_zones": {
                "above": {"zone_id": nearest_above.get("zone_id"), "lo": nearest_above.get("lo"), "hi": nearest_above.get("hi"), "distance_pct": nearest_above.get("distance_pct"), "frames": nearest_above.get("frames")} if nearest_above else None,
                "inside_count": len(inside_zones),
                "below": {"zone_id": nearest_below.get("zone_id"), "lo": nearest_below.get("lo"), "hi": nearest_below.get("hi"), "distance_pct": nearest_below.get("distance_pct"), "frames": nearest_below.get("frames")} if nearest_below else None,
            },
            "ccam": ccam_summary,
            "eac_pending": pending_events,
            "eac_resolved": resolved_events,
            "crash_evidence": fast_items,
        },
        "forward_scenarios": {
            "horizon": "1–4 weeks (extensions 1–3 months)",
            "scenarios": scenarios,
            "leading_case": "None assigned — safety gate active." if is_locked else "No uncalibrated ranking assigned in observation/validation mode.",
        },
        "capital_protection": {
            "immediate_risk_level": imm_risk_level,
            "immediate_risk_note": imm_risk_note,
            "risks": risks,
            "holding_btc": btc_case,
            "waiting_usdt": usdt_case,
        },
    }

    return {
        "schema_version": SMI_SCHEMA_VERSION,
        "report_state": report_state,
        "identity": {
            "smi_schema_version": SMI_SCHEMA_VERSION,
            "rule_version": SMI_RULE_VERSION,
            "prompt_version": SMI_PROMPT_VERSION,
            "validation_mode": VALIDATION_MODE,
            "code_rev": code_rev,
            "run_type": run_type,
            "pack_no": pack_no,
            "packet_schema_version": schema_ver,
            "built_ts": built_ts,
            "built_utc": fmt_utc(built_ts),
            "built_myt": fmt_myt(built_ts),
            "analysis_cutoff_ts": cutoff_ts,
            "cutoff_utc": fmt_utc(cutoff_ts),
            "cutoff_myt": fmt_myt(cutoff_ts),
            "cutoff_display": fmt_dual(cutoff_ts),
            "input_sha256": input_sha256,
            "prompt_sha256": prompt_sha256,
            "timezone_display": "UTC / MYT (UTC+8)",
        },
        "quality": {
            "report_state": report_state,
            "upstream_hub_status": hub_status,
            "upstream_core_complete": core_complete,
            "upstream_full_complete": full_complete,
            "upstream_gaps": list(gaps),
            "upstream_status_reasons": status_reasons,
            "critical_blockers": critical_blockers,
            "optional_gaps": optional_gaps,
            "fresh_until_ts": fresh_until_ts,
            "valid_until_ts": valid_until_ts,
            "fresh_max_age_s": FRESH_MAX_AGE_S,
            "structure_max_age_s": STRUCTURE_MAX_AGE_S,
            "per_input_expiry": per_input_expiry,
        },
        "safety": {
            "gate": gate,
            "reason_codes": ordered_reasons,
            "upstream_operating_state": up_op_state,
            "ccam": ccam_summary,
            "eac_status": eac_status,
            "eac_pending_events": pending_events,
            "eac_resolved_events": resolved_events,
            "earliest_reassessment_ts": earliest_reassess_ts,
            "earliest_reassessment_display": fmt_dual(earliest_reassess_ts),
            "usdt_peg_status": peg_status,
            "venue_disruption_detected": venue_disrupted,
        },
        "summary": {
            "one_liner": one_liner,
            "spot_ref_usd": _r(ref_spot, 2),
            "spot_ts": spot_ts,
            "spot_utc": fmt_utc(spot_ts),
            "spot_myt": fmt_myt(spot_ts),
            "rolling_24h_low": _r(r24_lo, 2),
            "rolling_24h_high": _r(r24_hi, 2),
            "rolling_24h_end_ts": r24_end_ts,
            "rolling_24h_last_price": _r(r24_last, 2),
            "daily_bias": daily_bias,
            "h4_bias": h4_bias,
            "immediate_risk_level": imm_risk_level,
            "immediate_risk_note": imm_risk_note,
            "strongest_counterpoint": strongest_counterpoint,
            "next_check": next_check,
        },
        "risks": risks,
        "positions": {
            "holding_btc": btc_case,
            "waiting_usdt": usdt_case,
        },
        "sections": sections,
        "evidence": ev.list(),
        "readout": readout,
    }
