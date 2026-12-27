"""Closed-bar intraday aggregation (1m/3m/5m/15m), F4 matched positioning table,
F8 crash evidence, F9 CCAM (6/24/144m), and F10 EAC (60m post-close clock).

Pure Python 3 stdlib. Zero fabricated data, zero future-candle contamination.
"""
from datetime import datetime, timedelta, timezone
import math

import compute as C


def _utc_str(ts):
    if ts is None:
        return None
    return datetime.fromtimestamp(int(ts), tz=timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


def _sgt_str(ts):
    if ts is None:
        return None
    dt = datetime.fromtimestamp(int(ts), tz=timezone.utc) + timedelta(hours=8)
    return dt.strftime("%Y-%m-%d %H:%M SGT")


def _r(val, dp=2):
    if val is None or isinstance(val, bool):
        return None
    try:
        fv = float(val)
    except (TypeError, ValueError):
        return None
    return round(fv, dp) if math.isfinite(fv) else None


def aggregate_1m_bars(bars_1m, minutes, end_ts=None):
    """Aggregate strictly closed, aligned, complete 1m bars into `minutes`-minute buckets.

    Drops any partial bucket (< `minutes` consecutive 1m bars) and any bucket still forming.
    Input bar tuple: (ts, o, h, l, c, v, qv, tbv[, trades]).
    """
    if minutes <= 0:
        return [], {"status": "invalid", "expected_bucket_sec": 0, "usable_buckets": 0, "dropped_partial": 0, "missing_minutes": 0}
    step = minutes * 60
    clean = {}
    conflicts = 0
    for b in bars_1m or []:
        ts = int(b[0])
        if ts % 60 != 0:
            continue
        if end_ts is not None and ts + 60 > int(end_ts):
            continue
        tup = tuple(b)
        if ts in clean:
            if clean[ts] != tup:
                conflicts += 1
                clean.pop(ts, None)
            continue
        clean[ts] = tup

    if not clean:
        return [], {"status": "conflict" if conflicts else "empty", "expected_bucket_sec": step, "usable_buckets": 0, "dropped_partial": 0, "missing_minutes": 0, "conflicts": conflicts}

    # Group strictly into aligned [b_ts, b_ts + step) buckets
    buckets = {}
    for ts, b in clean.items():
        b_ts = (ts // step) * step
        buckets.setdefault(b_ts, {})[ts] = b

    first_retained = min(clean.keys())
    last_retained = max(clean.keys())
    out = []
    dropped_partial = 0
    dropped_edge_partial = 0
    dropped_internal_gap = 0
    missing_minutes = 0
    for b_ts in sorted(buckets.keys()):
        if end_ts is not None and b_ts + step > int(end_ts):
            continue
        bmap = buckets[b_ts]
        req = [b_ts + i * 60 for i in range(minutes)]
        missing_here = [t for t in req if t not in bmap]
        if missing_here:
            dropped_partial += 1
            missing_minutes += len(missing_here)
            if all(t < first_retained for t in missing_here) or all(t > last_retained for t in missing_here):
                dropped_edge_partial += 1
            else:
                dropped_internal_gap += 1
            continue
        ordered = [bmap[t] for t in req]
        o = float(ordered[0][1])
        h = max(float(x[2]) for x in ordered)
        l = min(float(x[3]) for x in ordered)
        c = float(ordered[-1][4])
        v = sum(float(x[5]) for x in ordered)
        qv = sum(float(x[6]) for x in ordered if len(x) >= 7)
        tbv = sum(float(x[7]) for x in ordered if len(x) >= 8)
        tr = sum(int(x[8]) for x in ordered if len(x) >= 9 and x[8] is not None)
        out.append((b_ts, o, h, l, c, v, qv, tbv, tr))

    status = "complete" if out and dropped_internal_gap == 0 and conflicts == 0 else ("partial" if out else "empty")
    return out, {
        "status": status,
        "expected_bucket_sec": step,
        "usable_buckets": len(out),
        "dropped_partial": dropped_partial,
        "dropped_edge_partial": dropped_edge_partial,
        "dropped_internal_gap": dropped_internal_gap,
        "missing_minutes": missing_minutes,
        "conflicts": conflicts,
        "first_open_ts": out[0][0] if out else None,
        "last_close_ts": (out[-1][0] + step) if out else None,
    }


def _bar_flow_summary(bars, step_sec, has_taker=True, has_trades=True):
    """Return latest closed bar delta, volume, range, return, and trades summary."""
    if not bars:
        return None
    last = bars[-1]
    prev_c = float(bars[-2][4]) if len(bars) >= 2 else float(last[1])
    vol = float(last[5])
    qv = float(last[6]) if len(last) >= 7 else 0.0
    tbv = float(last[7]) if len(last) >= 8 else 0.0
    trades = (int(last[8]) if len(last) >= 9 and last[8] is not None else None) if has_trades else None
    buy_btc = tbv if has_taker and tbv > 0 else (tbv if has_taker and vol == 0 else None)
    sell_btc = (vol - buy_btc) if buy_btc is not None else None
    delta_btc = (buy_btc - sell_btc) if (buy_btc is not None and sell_btc is not None) else None
    ret_pct = ((float(last[4]) / prev_c) - 1.0) * 100.0 if prev_c > 0 else None
    o2c_pct = ((float(last[4]) / float(last[1])) - 1.0) * 100.0 if float(last[1]) > 0 else None
    rng_pct = ((float(last[2]) - float(last[3])) / float(last[1]) * 100.0) if float(last[1]) > 0 else None
    out = {
        "open_ts": int(last[0]),
        "close_ts": int(last[0]) + step_sec,
        "open_utc": _utc_str(last[0]),
        "close_utc": _utc_str(int(last[0]) + step_sec),
        "open": _r(last[1], 2),
        "high": _r(last[2], 2),
        "low": _r(last[3], 2),
        "close": _r(last[4], 2),
        "prev_close": _r(prev_c, 2),
        "volume_btc": _r(vol, 4),
        "quote_volume": _r(qv, 2),
        "taker_buy_btc": _r(buy_btc, 4),
        "taker_sell_btc": _r(sell_btc, 4),
        "signed_delta_btc": _r(delta_btc, 4),
        "trades": trades,
        "return_basis": "prev_close_to_close",
        "return_pct": _r(ret_pct, 4),
        "open_to_close_pct": _r(o2c_pct, 4),
        "range_pct": _r(rng_pct, 4),
    }
    if not has_trades:
        out["trades_reason"] = "UNAVAILABLE — OKX public candles endpoint does not report trade counts"
    return out


def _short_crash_metrics(bars, step_sec, has_taker=True):
    """F8: Short-window downside acceleration, ATR change, relative volume, aggressive sell share."""
    if len(bars) < 2:
        return None
    last = bars[-1]
    prev = bars[-2]
    o, h, l, c, v = float(last[1]), float(last[2]), float(last[3]), float(last[4]), float(last[5])
    ret_pct = ((c / float(prev[4])) - 1.0) * 100.0 if float(prev[4]) > 0 else None
    rng_pct = ((h - l) / o * 100.0) if o > 0 else None

    atr_cur = C.atr(bars, 14) if len(bars) >= 15 else None
    atr_prev = C.atr(bars[:-1], 14) if len(bars) >= 16 else None
    atr_chg_pct = ((atr_cur / atr_prev) - 1.0) * 100.0 if (atr_cur is not None and atr_prev and atr_prev > 0) else None

    base_vols = [float(b[5]) for b in bars[-21:-1]] if len(bars) >= 6 else []
    avg_base_vol = (sum(base_vols) / len(base_vols)) if base_vols else None
    rel_vol = (v / avg_base_vol) if (avg_base_vol and avg_base_vol > 0) else None

    sell_share_pct = None
    if has_taker and len(last) >= 8 and v > 0:
        tbv = float(last[7])
        sell_share_pct = max(0.0, min(100.0, (v - tbv) / v * 100.0))

    flags = []
    if ret_pct is not None and ret_pct <= -0.5:
        flags.append("downside_acceleration")
    if rel_vol is not None and rel_vol >= 2.5:
        flags.append("volume_spike")
    if atr_chg_pct is not None and atr_chg_pct >= 15.0:
        flags.append("atr_expansion")
    if sell_share_pct is not None and sell_share_pct >= 65.0:
        flags.append("aggressive_selling")

    return {
        "open_ts": int(last[0]),
        "close_ts": int(last[0]) + step_sec,
        "status": "EARLY_WARNING" if flags else "NORMAL",
        "basis": "closed_bar",
        "prev_close": _r(float(prev[4]), 2),
        "return_basis": "prev_close_to_close",
        "return_pct": _r(ret_pct, 4),
        "open_to_close_pct": _r(((c / o) - 1.0) * 100.0 if o > 0 else None, 4),
        "range_pct": _r(rng_pct, 4),
        "atr14": _r(atr_cur, 2),
        "atr14_prev": _r(atr_prev, 2),
        "atr14_change_pct": _r(atr_chg_pct, 2),
        "relative_volume": _r(rel_vol, 2),
        "baseline_bars": len(base_vols),
        "aggressive_sell_share_pct": _r(sell_share_pct, 2),
        "flags": flags,
    }


def evaluate_ccam(bin_1m_closed, bar_spec_list, now_ts, vol_mult=2.5, ret_thresh_pct=0.5, sell_share_thresh=65.0):
    """F9: Candle-Close Anomaly Monitoring (final 10% of closed 1H=6m, 4H=24m, 1D=144m)."""
    by_ts = {int(b[0]): b for b in bin_1m_closed or [] if int(b[0]) % 60 == 0 and int(b[0]) + 60 <= int(now_ts)}
    results = {}
    flagged_events = []

    for label, step_sec, tail_mins in bar_spec_list:
        close_ts = (int(now_ts) // step_sec) * step_sec
        start_tail = close_ts - tail_mins * 60
        req_slots = [start_tail + i * 60 for i in range(tail_mins)]
        present = [by_ts[t] for t in req_slots if t in by_ts]
        missing = [t for t in req_slots if t not in by_ts]

        if missing:
            results[label] = {
                "status": "UNASSESSED",
                "reason": f"missing {len(missing)}/{tail_mins} closed 1m bars in final 10% close window",
                "affected_close_ts": close_ts,
                "affected_close_utc": _utc_str(close_ts),
                "affected_close_sgt": _sgt_str(close_ts),
                "window_minutes": tail_mins,
                "covered_minutes": len(present),
                "missing_minutes": len(missing),
                "missing_sample_ts": missing[:5],
            }
            continue

        # Baseline: equal-length preceding window immediately before the final 10%
        base_slots = [start_tail - tail_mins * 60 + i * 60 for i in range(tail_mins)]
        base_bars = [by_ts[t] for t in base_slots if t in by_ts]

        o_tail = float(present[0][1])
        c_tail = float(present[-1][4])
        tail_ret_pct = ((c_tail / o_tail) - 1.0) * 100.0 if o_tail > 0 else 0.0
        tail_vol = sum(float(b[5]) for b in present)
        tail_tbv = sum(float(b[7]) for b in present)
        tail_delta = 2.0 * tail_tbv - tail_vol
        tail_sell_share = ((tail_vol - tail_tbv) / tail_vol * 100.0) if tail_vol > 0 else 50.0

        base_vol = sum(float(b[5]) for b in base_bars) if len(base_bars) == tail_mins else None
        rel_vol = (tail_vol / base_vol) if (base_vol and base_vol > 0) else None

        anomalies = []
        if abs(tail_ret_pct) >= ret_thresh_pct:
            anomalies.append("close_window_price_move")
        if rel_vol is not None and rel_vol >= vol_mult:
            anomalies.append("close_window_volume_spike")
        if tail_sell_share >= sell_share_thresh and tail_ret_pct < 0:
            anomalies.append("close_window_aggressive_selling")

        flagged = bool(anomalies)
        status = "ANOMALY_FLAGGED" if flagged else "NORMAL"
        results[label] = {
            "status": status,
            "affected_close_ts": close_ts,
            "affected_close_utc": _utc_str(close_ts),
            "affected_close_sgt": _sgt_str(close_ts),
            "window_minutes": tail_mins,
            "covered_minutes": len(present),
            "missing_minutes": 0,
            "baseline_covered_minutes": len(base_bars),
            "tail_return_pct": _r(tail_ret_pct, 4),
            "tail_volume_btc": _r(tail_vol, 4),
            "tail_delta_btc": _r(tail_delta, 4),
            "tail_sell_share_pct": _r(tail_sell_share, 2),
            "baseline_volume_btc": _r(base_vol, 4),
            "relative_volume": _r(rel_vol, 2),
            "thresholds": {"abs_ret_pct": ret_thresh_pct, "rel_vol_mult": vol_mult, "sell_share_pct": sell_share_thresh},
            "anomalies": anomalies,
        }
        if flagged:
            flagged_events.append({
                "timeframe": label,
                "anchor_close_ts": close_ts,
                "anchor_close_price": c_tail,
                "tail_return_pct": tail_ret_pct,
                "anomalies": anomalies,
            })

    return results, flagged_events


def evaluate_eac(bin_1m_closed, flagged_events, now_ts, horizon_min=60):
    """F10: Post-close Event-Anchored Clock (exact 60 consecutive closed 1m bars from anchor close).

    Never shifts start timestamp and never uses future bars.
    """
    by_ts = {int(b[0]): b for b in bin_1m_closed or [] if int(b[0]) % 60 == 0 and int(b[0]) + 60 <= int(now_ts)}
    if not flagged_events:
        return {
            "status": "NO_QUALIFYING_EVENT",
            "observatory_only": False,
            "horizon_minutes": horizon_min,
            "events": [],
        }

    events_out = []
    any_unresolved = False
    for ev in flagged_events:
        start_ts = int(ev["anchor_close_ts"])
        anchor_px = float(ev["anchor_close_price"])
        tail_ret = float(ev["tail_return_pct"])
        elapsed_max = max(0, min(horizon_min, (int(now_ts) - start_ts) // 60))
        req_slots = [start_ts + i * 60 for i in range(horizon_min)]
        elapsed_slots = req_slots[:elapsed_max]
        present = [by_ts[t] for t in elapsed_slots if t in by_ts]
        missing = [t for t in elapsed_slots if t not in by_ts]

        post_ret_pct = None
        post_delta = None
        outcome = "pending"
        if present:
            last_c = float(present[-1][4])
            post_ret_pct = ((last_c / anchor_px) - 1.0) * 100.0 if anchor_px > 0 else None
            post_vol = sum(float(b[5]) for b in present)
            post_tbv = sum(float(b[7]) for b in present)
            post_delta = 2.0 * post_tbv - post_vol

        if missing:
            state = "UNRESOLVED_GAP"
            any_unresolved = True
        elif elapsed_max < horizon_min:
            state = "PENDING"
            any_unresolved = True
        else:
            state = "RESOLVED"
            if post_ret_pct is not None:
                if (tail_ret < 0 and post_ret_pct > 0.1) or (tail_ret > 0 and post_ret_pct < -0.1):
                    outcome = "reversed"
                else:
                    outcome = "held"

        events_out.append({
            "timeframe": ev["timeframe"],
            "anchor_close_ts": start_ts,
            "anchor_close_utc": _utc_str(start_ts),
            "anchor_close_sgt": _sgt_str(start_ts),
            "window_start_ts": start_ts,
            "window_end_exclusive_ts": start_ts + horizon_min * 60,
            "anchor_price": _r(anchor_px, 2),
            "state": state,
            "outcome": outcome,
            "elapsed_minutes": elapsed_max,
            "covered_minutes": len(present),
            "missing_minutes": len(missing),
            "missing_timestamps": missing[:10],
            "post_return_pct": _r(post_ret_pct, 4),
            "post_cvd_btc": _r(post_delta, 4),
            "anomalies": ev.get("anomalies") or [],
        })

    return {
        "status": "OBSERVATORY_ONLY" if any_unresolved else "RESOLVED",
        "observatory_only": any_unresolved,
        "horizon_minutes": horizon_min,
        "events": events_out,
    }


def _bar_return_pct(bars, n, step, now_ts):
    win, cov = C.contiguous_window(bars, n, step, end_ts=now_ts)
    if not win or len(win) < 1:
        return None, cov["status"]
    first_o = float(win[0][1])
    last_c = float(win[-1][4])
    if first_o <= 0:
        return None, "invalid_open"
    return round((last_c / first_o - 1.0) * 100.0, 4), "ok"


def build_intraday_bundle(
    bin_1m,
    okx_1m,
    okx_taker_5m,
    okx_taker_15m,
    okx_oi_5m,
    okx_ex,
    bin_24hr,
    b_h1_closed,
    b_d1_closed,
    spot_cvd_btc,
    perp_cvd_btc,
    cg_btc_global,
    now_ts,
    okx_oi_1h=None,
    okx_oi_4h=None,
    prior_eac_events=None,
):
    """Build F1 (rolling 24H), F2 (1m/3m/5m/15m), F3 (short flow), F4 (matched table), F8, F9, F10."""
    bin_1m_closed = [b for b in (bin_1m or []) if int(b[0]) + 60 <= int(now_ts)]
    okx_1m_closed = [b for b in (okx_1m or []) if int(b[0]) + 60 <= int(now_ts)]

    # F1 — Exact rolling 24H Binance BTCUSDT spot range (ticker/24hr primary, 24x closed 1H fallback)
    rolling_24h = None
    if isinstance(bin_24hr, dict) and bin_24hr.get("high") is not None:
        rolling_24h = {
            "source": "binance_vision:ticker/24hr",
            "venue": "binance",
            "symbol": "BTCUSDT",
            "market_type": "spot",
            "quote_currency": "USDT",
            "start_ts": int(bin_24hr["open_ts"]) if bin_24hr.get("open_ts") else None,
            "end_ts": int(bin_24hr["close_ts"]) if bin_24hr.get("close_ts") else int(now_ts),
            "start_utc": _utc_str(bin_24hr.get("open_ts")),
            "end_utc": _utc_str(bin_24hr.get("close_ts") or now_ts),
            "high": _r(bin_24hr.get("high"), 2),
            "low": _r(bin_24hr.get("low"), 2),
            "last_price": _r(bin_24hr.get("last"), 2),
            "price_change_pct": _r(bin_24hr.get("price_change_pct"), 4),
            "volume_btc": _r(bin_24hr.get("volume_btc"), 4),
            "quote_volume_usdt": _r(bin_24hr.get("quote_volume_usdt"), 2),
            "trade_count": bin_24hr.get("trade_count"),
            "window_type": "rolling_24h_live_ticker",
        }
    else:
        w24, cov24 = C.contiguous_window(b_h1_closed, 24, 3600, end_ts=now_ts)
        if w24:
            rolling_24h = {
                "source": "binance_vision:klines_1h_24b",
                "venue": "binance",
                "symbol": "BTCUSDT",
                "market_type": "spot",
                "quote_currency": "USDT",
                "start_ts": int(w24[0][0]),
                "end_ts": int(w24[-1][0]) + 3600,
                "start_utc": _utc_str(w24[0][0]),
                "end_utc": _utc_str(int(w24[-1][0]) + 3600),
                "high": _r(max(float(b[2]) for b in w24), 2),
                "low": _r(min(float(b[3]) for b in w24), 2),
                "last_price": _r(w24[-1][4], 2),
                "price_change_pct": _r((float(w24[-1][4]) / float(w24[0][1]) - 1.0) * 100.0, 4) if float(w24[0][1]) > 0 else None,
                "volume_btc": _r(sum(float(b[5]) for b in w24), 4),
                "quote_volume_usdt": _r(sum(float(b[6]) for b in w24 if len(b) >= 7), 2),
                "trade_count": None,
                "window_type": "rolling_24h_closed_1h",
            }

    # F2 — Aligned closed 1m/3m/5m/15m bars (Binance spot + OKX perp)
    bin_3m, cov_b3 = aggregate_1m_bars(bin_1m_closed, 3, end_ts=now_ts)
    bin_5m, cov_b5 = aggregate_1m_bars(bin_1m_closed, 5, end_ts=now_ts)
    bin_15m, cov_b15 = aggregate_1m_bars(bin_1m_closed, 15, end_ts=now_ts)
    okx_3m, cov_o3 = aggregate_1m_bars(okx_1m_closed, 3, end_ts=now_ts)
    okx_5m, cov_o5 = aggregate_1m_bars(okx_1m_closed, 5, end_ts=now_ts)
    okx_15m, cov_o15 = aggregate_1m_bars(okx_1m_closed, 15, end_ts=now_ts)

    minute_summary = {
        "binance_spot": {
            "venue": "binance",
            "symbol": "BTCUSDT",
            "market_type": "spot",
            "bars_1m_stored": len(bin_1m_closed),
            "1m": _bar_flow_summary(bin_1m_closed, 60, has_taker=True),
            "3m": _bar_flow_summary(bin_3m, 180, has_taker=True),
            "5m": _bar_flow_summary(bin_5m, 300, has_taker=True),
            "15m": _bar_flow_summary(bin_15m, 900, has_taker=True),
            "coverage": {"3m": cov_b3, "5m": cov_b5, "15m": cov_b15},
        },
        "okx_perp": {
            "venue": "okx",
            "symbol": "BTC-USDT-SWAP",
            "market_type": "perpetual",
            "bars_1m_stored": len(okx_1m_closed),
            "1m": _bar_flow_summary(okx_1m_closed, 60, has_taker=False, has_trades=False),
            "3m": _bar_flow_summary(okx_3m, 180, has_taker=False, has_trades=False),
            "5m": _bar_flow_summary(okx_5m, 300, has_taker=False, has_trades=False),
            "15m": _bar_flow_summary(okx_15m, 900, has_taker=False, has_trades=False),
            "coverage": {"3m": cov_o3, "5m": cov_o5, "15m": cov_o15},
        },
    }

    # F3 — Short-TF aggressive buy/sell & CVD (Binance spot 1m/3m/5m/15m; OKX perp 5m/15m)
    def _okx_taker_delta(rows, step, n):
        win, cov = C.contiguous_window(rows, n, step, end_ts=now_ts)
        if not win:
            return None, cov["status"], None
        sell = sum(float(r[1]) for r in win)
        buy = sum(float(r[2]) for r in win)
        return {"sell_btc": _r(sell, 4), "buy_btc": _r(buy, 4), "signed_delta_btc": _r(buy - sell, 4), "open_ts": int(win[0][0]), "close_ts": int(win[-1][0]) + step}, "ok", buy - sell

    o5_d, o5_st, _ = _okx_taker_delta(okx_taker_5m, 300, 1)
    o15_d, o15_st, o15_val = _okx_taker_delta(okx_taker_15m, 900, 1)
    if o15_d is None and okx_taker_5m:
        o15_d, o15_st, o15_val = _okx_taker_delta(okx_taker_5m, 300, 3)

    short_tf_flow = {
        "anchor_note": "window-local net delta over closed aligned UTC bars; reset per window",
        "lead_venue": "UNKNOWN",
        "lead_venue_reason": "closed REST bar timestamps do not resolve sub-minute cross-venue execution order",
        "binance_spot": {
            "venue": "binance",
            "symbol": "BTCUSDT",
            "market_type": "spot",
            "units": "BTC",
            "1m": _bar_flow_summary(bin_1m_closed, 60, has_taker=True),
            "3m": _bar_flow_summary(bin_3m, 180, has_taker=True),
            "5m": _bar_flow_summary(bin_5m, 300, has_taker=True),
            "15m": _bar_flow_summary(bin_15m, 900, has_taker=True),
        },
        "okx_perp": {
            "venue": "okx",
            "symbol": "BTC-USDT-SWAP",
            "market_type": "perpetual",
            "units": "BTC",
            "1m": None,
            "1m_reason": "UNAVAILABLE — OKX public Rubik taker-volume-contract minimum period is 5m",
            "3m": None,
            "3m_reason": "UNAVAILABLE — OKX public Rubik taker-volume-contract minimum period is 5m",
            "5m": o5_d,
            "5m_status": o5_st,
            "15m": o15_d,
            "15m_status": o15_st,
        },
    }

    # F4 — Matched 15m / 1H / 4H / 24H positioning comparison table (strict close_ts alignment, no interpolation!)
    def _aligned_oi_window(oi_rows, target_start_close_ts, target_end_close_ts, step_sec, n_fallback):
        """Return (two_mark_window, alignment_status).

        OKX open-interest-history `ts` is open_ts representing bar close_ts = ts + step_sec.
        When price window timestamps exist, select the exact two marks matching both closes;
        never substitute shifted marks. When price window timestamps are absent (e.g. unit test
        with OI-only inputs), fall back to the latest contiguous window tagged UNVERIFIED.
        """
        if target_start_close_ts is not None and target_end_close_ts is not None:
            by_close = {}
            for r in (oi_rows or []):
                ts_r = int(r[0])
                if ts_r + int(step_sec) <= int(now_ts):
                    by_close[ts_r + int(step_sec)] = r
            st_row = by_close.get(int(target_start_close_ts))
            en_row = by_close.get(int(target_end_close_ts))
            if st_row is not None and en_row is not None:
                return [st_row, en_row], "ALIGNED"
            return [], "MISALIGNED"
        win, _ = C.contiguous_window(oi_rows, n_fallback, step_sec, end_ts=now_ts) if oi_rows else ([], {})
        return win, ("UNVERIFIED" if win and len(win) >= 2 else "UNAVAILABLE")

    def _oi_meta(win, step_sec, src_label, alignment_status="UNVERIFIED"):
        formula = "(oi_end_btc - oi_start_btc) / oi_start_btc * 100"
        if win and len(win) >= 2:
            st_ts, en_ts = int(win[0][0]), int(win[-1][0])
            st_b, en_b = float(win[0][1]), float(win[-1][1])
            st_u, en_u = float(win[0][2]), float(win[-1][2])
            return {
                "oi_start_ts": st_ts,
                "oi_end_ts": en_ts,
                "oi_start_close_ts": st_ts + int(step_sec),
                "oi_end_close_ts": en_ts + int(step_sec),
                "oi_ts_convention": "open_ts_represents_close_ts",
                "alignment_status": alignment_status,
                "oi_start_btc": _r(st_b, 3),
                "oi_end_btc": _r(en_b, 3),
                "oi_delta_btc": _r(en_b - st_b, 3),
                "oi_delta_usd": _r(en_u - st_u, 2),
                "oi_delta_pct": _r((en_b / st_b - 1.0) * 100.0, 3) if st_b > 0 else None,
                "oi_pct_formula": formula,
                "oi_units": "BTC/USD/pct",
                "oi_source": src_label,
                "oi_reason": None,
            }
        reason_st = "MISALIGNED" if alignment_status == "MISALIGNED" else "UNAVAILABLE"
        return {
            "oi_start_ts": None,
            "oi_end_ts": None,
            "oi_start_close_ts": None,
            "oi_end_close_ts": None,
            "oi_ts_convention": "open_ts_represents_close_ts",
            "alignment_status": reason_st,
            "oi_start_btc": None,
            "oi_end_btc": None,
            "oi_delta_btc": None,
            "oi_delta_usd": None,
            "oi_delta_pct": None,
            "oi_pct_formula": formula,
            "oi_units": "BTC/USD/pct",
            "oi_source": None,
            "oi_reason": (
                f"{reason_st} — {src_label} missing exact close-aligned OI marks for price window ({step_sec}s)"
            ),
        }

    p15_ret, _ = _bar_return_pct(bin_15m, 1, 900, now_ts)
    p1h_ret, _ = _bar_return_pct(b_h1_closed, 1, 3600, now_ts)
    p4h_ret, _ = _bar_return_pct(b_h1_closed, 4, 3600, now_ts)
    p24h_ret, _ = _bar_return_pct(b_h1_closed, 24, 3600, now_ts)

    def _px_span(bars, n, step_sec):
        if len(bars) < n:
            return None, None
        sub = bars[-n:]
        return int(sub[0][0]), int(sub[-1][0]) + int(step_sec)

    p15_st, p15_en = _px_span(bin_15m, 1, 900)
    p1h_st, p1h_en = _px_span(b_h1_closed, 1, 3600)
    p4h_st, p4h_en = _px_span(b_h1_closed, 4, 3600)
    p24h_st, p24h_en = _px_span(b_h1_closed, 24, 3600)

    w_oi5, a_oi5 = _aligned_oi_window(okx_oi_5m, p15_st, p15_en, 300, 4)
    w_oi1h, a_oi1h = _aligned_oi_window(okx_oi_1h, p1h_st, p1h_en, 3600, 2)
    w_oi4h, a_oi4h = _aligned_oi_window(okx_oi_4h, p4h_st, p4h_en, 14400, 2)
    w_oi24h, a_oi24h = _aligned_oi_window(okx_oi_4h, p24h_st, p24h_en, 14400, 7)

    b15_sum = _bar_flow_summary(bin_15m, 900, has_taker=True)
    okx_fr_fc = okx_ex.get("funding_forecast_8h_pct")
    okx_fr_st = okx_ex.get("funding_last_settled_8h_pct")
    okx_fr_ann = _r(okx_fr_fc * 3.0 * 365.0, 2) if okx_fr_fc is not None else None
    cg_liq_l = (cg_btc_global or {}).get("btc_liq_longs_24h_usd")
    cg_liq_s = (cg_btc_global or {}).get("btc_liq_shorts_24h_usd")

    matched_table = {
        "annualization_formula": "funding_rate_8h_pct * 3 * 365",
        "okx_funding_forecast_8h_pct": _r(okx_fr_fc, 6),
        "okx_funding_forecast_ann_pct": okx_fr_ann,
        "okx_funding_last_settled_8h_pct": _r(okx_fr_st, 6),
        "okx_funding_last_settled_ts": okx_ex.get("funding_last_settled_ts"),
        "windows": {
            "15m": {
                "price_start_ts": p15_st,
                "price_end_ts": p15_en,
                "price_return_basis": "open_to_close_of_window",
                "price_chg_pct": p15_ret,
                **_oi_meta(w_oi5, 300, "okx:open-interest-history(5m)", a_oi5),
                "spot_cvd_btc": b15_sum["signed_delta_btc"] if b15_sum else None,
                "perp_cvd_btc": _r(o15_val, 2) if o15_val is not None else None,
                "btc_liq_longs_usd": None,
                "btc_liq_shorts_usd": None,
                "liq_reason": "UNAVAILABLE — sub-24H realized BTC liquidations require paid API or 24/7 WebSocket recorder",
            },
            "1h": {
                "price_start_ts": p1h_st,
                "price_end_ts": p1h_en,
                "price_return_basis": "open_to_close_of_window",
                "price_chg_pct": p1h_ret,
                **_oi_meta(w_oi1h, 3600, "okx:open-interest-history(1H)", a_oi1h),
                "spot_cvd_btc": (spot_cvd_btc or {}).get("1h"),
                "perp_cvd_btc": (perp_cvd_btc or {}).get("1h"),
                "btc_liq_longs_usd": None,
                "btc_liq_shorts_usd": None,
                "liq_reason": "UNAVAILABLE — sub-24H realized BTC liquidations require paid API or 24/7 WebSocket recorder",
            },
            "4h": {
                "price_start_ts": p4h_st,
                "price_end_ts": p4h_en,
                "price_return_basis": "open_to_close_of_window",
                "price_chg_pct": p4h_ret,
                **_oi_meta(w_oi4h, 14400, "okx:open-interest-history(4H)", a_oi4h),
                "spot_cvd_btc": (spot_cvd_btc or {}).get("4h"),
                "perp_cvd_btc": (perp_cvd_btc or {}).get("4h"),
                "btc_liq_longs_usd": None,
                "btc_liq_shorts_usd": None,
                "liq_reason": "UNAVAILABLE — sub-24H realized BTC liquidations require paid API or 24/7 WebSocket recorder",
            },
            "24h": {
                "price_start_ts": p24h_st,
                "price_end_ts": p24h_en,
                "price_return_basis": "open_to_close_of_window",
                "price_chg_pct": p24h_ret,
                **_oi_meta(w_oi24h, 14400, "okx:open-interest-history(4H)", a_oi24h),
                "spot_cvd_btc": (spot_cvd_btc or {}).get("24h"),
                "perp_cvd_btc": (perp_cvd_btc or {}).get("24h"),
                "btc_liq_longs_usd": cg_liq_l,
                "btc_liq_shorts_usd": cg_liq_s,
                "liq_as_of_ts": (cg_btc_global or {}).get("ts"),
                "liq_window_type": "rolling_24h_live_snapshot" if cg_liq_l is not None else None,
                "liq_source": "coinglass:btc_all_venues_24h" if cg_liq_l is not None else None,
            },
        },
    }

    # F8 — Short-window crash evidence (closed bars)
    crash_evidence = {
        "1m": _short_crash_metrics(bin_1m_closed, 60, has_taker=True),
        "3m": _short_crash_metrics(bin_3m, 180, has_taker=True),
        "5m": _short_crash_metrics(bin_5m, 300, has_taker=True),
        "15m": _short_crash_metrics(bin_15m, 900, has_taker=True),
    }

    # F9 — CCAM (final 10% of closed 1H=6m, 4H=24m, 1D=144m)
    ccam, flagged = evaluate_ccam(bin_1m_closed, [("1h", 3600, 6), ("4h", 14400, 24), ("1d", 86400, 144)], now_ts)

    # F10 — Persistent & overlap-preserving post-close Event-Anchored Clock (60 consecutive closed 1m bars)
    ev_map = {}
    for ev in (prior_eac_events or []):
        try:
            a_ts = int(ev["anchor_close_ts"])
            if a_ts >= int(now_ts) - 24 * 3600 and a_ts <= int(now_ts):
                ev_map[(str(ev["timeframe"]), a_ts)] = dict(ev)
        except Exception:
            continue
    for ev in flagged:
        ev_map[(str(ev["timeframe"]), int(ev["anchor_close_ts"]))] = dict(ev)
    merged_flagged = [ev_map[k] for k in sorted(ev_map, key=lambda x: (x[1], x[0]))]

    eac = evaluate_eac(bin_1m_closed, merged_flagged, now_ts, horizon_min=60)

    return {
        "companion_history_file": "history_1m.json",
        "eac_retained_events": merged_flagged,
        "rolling_24h_spot": rolling_24h,
        "minute_bars_summary": minute_summary,
        "short_tf_flow": short_tf_flow,
        "matched_positioning_table": matched_table,
        "crash_evidence": crash_evidence,
        "ccam": ccam,
        "eac": eac,
    }
