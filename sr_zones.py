"""Spot-relative deduplicated S/R zones, closed-bar interaction state, and VP confluence.

Pure Python 3 stdlib. Operates exclusively on closed UTC bars from BTC-AI-Navigator's
own SQLite store (1H, 4H, 1D, plus derived 1W) with zero external dependencies.
"""
from datetime import datetime, timedelta, timezone
import hashlib

import compute as C

STEP = {"1h": 3600, "4h": 14400, "1d": 86400, "1w": 604800}
APPROX_NOTE = "hourly-bin candle approximation; individual trade distribution unknown"


def _utc_str(ts):
    if ts is None:
        return None
    return datetime.fromtimestamp(int(ts), tz=timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


def _sgt_str(ts):
    if ts is None:
        return None
    dt = datetime.fromtimestamp(int(ts), tz=timezone.utc) + timedelta(hours=8)
    return dt.strftime("%Y-%m-%d %H:%M SGT")


def synthesize_weekly_bars(d1_bars, now_ts=None):
    """Build closed Monday-00:00-UTC weekly bars from strictly complete 7-day daily blocks."""
    offset = 4 * 86400  # epoch 1970-01-01 was Thursday; shift to Monday 00:00 UTC
    day_map = {}
    for b in d1_bars or []:
        ts = int(b[0])
        if now_ts is not None and ts + 86400 > int(now_ts):
            continue
        if ts % 86400 == 0:
            day_map[ts] = b
    if len(day_map) < 7:
        return []
    first_d = min(day_map.keys())
    last_d = max(day_map.keys())
    start_w = first_d - ((first_d - offset) % 604800)
    if start_w < first_d:
        start_w += 604800
    weekly = []
    w_ts = start_w
    while w_ts + 604800 <= last_d + 86400:
        if now_ts is not None and w_ts + 604800 > int(now_ts):
            break
        days = [day_map.get(w_ts + i * 86400) for i in range(7)]
        if all(d is not None for d in days):
            weekly.append((
                w_ts,
                float(days[0][1]),
                max(float(d[2]) for d in days),
                min(float(d[3]) for d in days),
                float(days[-1][4]),
                sum(float(d[5]) for d in days),
                sum(float(d[6]) for d in days if len(d) >= 7),
                sum(float(d[7]) for d in days if len(d) >= 8),
            ))
        w_ts += 604800
    return weekly


def _add_7bar_pivots(points, bars, frame, lookback):
    """Extract 7-bar (L=3, R=3) closed pivots verifying zero missing slots inside each neighborhood."""
    step = STEP[frame]
    by_ts = {int(b[0]): b for b in bars or []}
    if len(by_ts) < 7:
        return
    ordered_ts = sorted(by_ts.keys())[-lookback:]
    for ts in ordered_ts:
        neighborhood = [by_ts.get(ts + off * step) for off in range(-3, 4)]
        if any(b is None for b in neighborhood):
            continue
        center = neighborhood[3]
        hi = float(center[2])
        lo = float(center[3])
        ready_ts = ts + 4 * step
        others = neighborhood[:3] + neighborhood[4:]
        if all(hi >= float(o[2]) for o in others) and any(hi > float(o[2]) for o in others):
            points.append({
                "key": f"{frame}/pivot_high/{ts}",
                "frame": frame,
                "method": "pivot_high",
                "price": round(hi, 2),
                "origin_ts": ts,
                "ready_ts": ready_ts,
            })
        if all(lo <= float(o[3]) for o in others) and any(lo < float(o[3]) for o in others):
            points.append({
                "key": f"{frame}/pivot_low/{ts}",
                "frame": frame,
                "method": "pivot_low",
                "price": round(lo, 2),
                "origin_ts": ts,
                "ready_ts": ready_ts,
            })


def _add_range_points(points, bars, frame, name, count):
    if not bars or len(bars) < count:
        return
    step = STEP[frame]
    sub = bars[-count:]
    end_ts = int(sub[-1][0]) + step
    hi_bar = max(sub, key=lambda b: float(b[2]))
    lo_bar = min(sub, key=lambda b: float(b[3]))
    points.append({
        "key": f"{frame}/{name}_high/{int(hi_bar[0])}",
        "frame": frame,
        "method": f"{name}_high",
        "price": round(float(hi_bar[2]), 2),
        "origin_ts": int(hi_bar[0]),
        "ready_ts": end_ts,
    })
    points.append({
        "key": f"{frame}/{name}_low/{int(lo_bar[0])}",
        "frame": frame,
        "method": f"{name}_low",
        "price": round(float(lo_bar[3]), 2),
        "origin_ts": int(lo_bar[0]),
        "ready_ts": end_ts,
    })


def _zone_side(price, lo, hi):
    if price > hi:
        return 1
    if price < lo:
        return -1
    return 0


def classify_zone_interactions(lo, hi, ready_ts, h1_bars, failure_horizon=8):
    """Replay closed 1H bars (>= ready_ts) against a zone to separate crossing, wick rejection, breach, and retest."""
    eligible = [b for b in h1_bars if int(b[0]) >= int(ready_ts)]
    visits = 0
    wick_rejections = 0
    confirmed_breaches = 0
    failed_breaches = 0
    retests = 0
    latest_state = "untested"
    last_event_ts = None

    touching = False
    approach = 0
    broken_ts = None
    broken_dir = 0
    rejected_this_visit = False

    for idx, bar in enumerate(eligible):
        ts = int(bar[0])
        o, h, l, c = float(bar[1]), float(bar[2]), float(bar[3]), float(bar[4])
        prev_c = float(eligible[idx - 1][4]) if idx > 0 else None
        before = _zone_side(prev_c, lo, hi) if prev_c is not None else 0
        opened = _zone_side(o, lo, hi)
        closed = _zone_side(c, lo, hi)
        hit = (l <= hi) and (h >= lo)
        span = (l < lo) and (h > hi)
        gap = bool(before != 0 and opened == -before)

        if hit:
            if not touching:
                visits += 1
                rejected_this_visit = False
                approach = before
                latest_state = "crossing"
                last_event_ts = ts

        if gap or span:
            broken_ts = None
            broken_dir = 0
            approach = 0
            if hit:
                latest_state = "crossing"
                last_event_ts = ts
            touching = hit
            continue

        retested_this_bar = False
        if broken_ts is not None:
            age = (ts - broken_ts) // 3600
            if closed == -broken_dir:
                if age <= failure_horizon:
                    failed_breaches += 1
                    latest_state = "failed_breach"
                    last_event_ts = ts
                broken_ts = None
                broken_dir = 0
                approach = 0
            elif hit and not touching and before == closed == broken_dir and opened == broken_dir and age > 0:
                retests += 1
                retested_this_bar = True
                latest_state = "retest"
                last_event_ts = ts

        if hit and closed != 0 and approach != 0 and not retested_this_bar:
            if closed == approach and not rejected_this_visit:
                wick_rejections += 1
                rejected_this_visit = True
                latest_state = "wick_rejection"
                last_event_ts = ts
            elif closed == -approach and broken_ts is None:
                confirmed_breaches += 1
                broken_ts = ts
                broken_dir = closed
                approach = 0
                latest_state = "confirmed_breach"
                last_event_ts = ts

        touching = hit

    return {
        "latest_state": latest_state,
        "visits": visits,
        "wick_rejections": wick_rejections,
        "confirmed_breaches": confirmed_breaches,
        "failed_breaches": failed_breaches,
        "retests": retests,
        "last_event_ts": last_event_ts,
        "last_event_utc": _utc_str(last_event_ts),
        "last_event_sgt": _sgt_str(last_event_ts),
    }


def build_sr_zones(h1_closed, h4_closed, d1_closed, ref_spot, derived_levels=None, atr14_1h=None, now_ts=None):
    """Build ATR-clustered, source-deduplicated S/R zones strictly ranked relative to ref_spot."""
    if ref_spot is None or ref_spot <= 0:
        return None
    w1_closed = synthesize_weekly_bars(d1_closed, now_ts=now_ts)

    raw_points = []
    _add_7bar_pivots(raw_points, h1_closed, "1h", 72)
    _add_7bar_pivots(raw_points, h4_closed, "4h", 60)
    _add_7bar_pivots(raw_points, d1_closed, "1d", 120)
    _add_7bar_pivots(raw_points, w1_closed, "1w", 24)

    _add_range_points(raw_points, d1_closed, "1d", "prev1d", 1)
    _add_range_points(raw_points, h4_closed, "4h", "range20", 20)
    _add_range_points(raw_points, d1_closed, "1d", "range45", 45)
    _add_range_points(raw_points, d1_closed, "1d", "range120", 120)
    _add_range_points(raw_points, w1_closed, "1w", "prev1w", 1)

    for lvl in derived_levels or []:
        if lvl and lvl.get("price") is not None and float(lvl["price"]) > 0:
            raw_points.append({
                "key": f"{lvl['frame']}/{lvl['method']}/{int(lvl['origin_ts'])}",
                "frame": lvl["frame"],
                "method": lvl["method"],
                "price": round(float(lvl["price"]), 2),
                "origin_ts": int(lvl["origin_ts"]),
                "ready_ts": int(lvl.get("ready_ts") or lvl["origin_ts"]),
            })

    # Deduplicate by canonical source key
    dedup = {}
    for p in raw_points:
        if p["price"] > 0:
            dedup[p["key"]] = p
    points = sorted(dedup.values(), key=lambda x: (x["price"], x["key"]))

    if atr14_1h is not None and atr14_1h > 0:
        width = min(250.0, max(5.0, round(0.25 * float(atr14_1h), 2)))
    else:
        width = 100.0

    # Cluster points within `width` of the cluster's lower edge
    groups = []
    for p in points:
        if not groups or round(p["price"] - groups[-1][0]["price"], 2) > width:
            groups.append([])
        groups[-1].append(p)

    replay_h1 = list(h1_closed[-24:]) if h1_closed else []
    above, inside, below = [], [], []
    all_zones = []

    for g in groups:
        keys = sorted({p["key"] for p in g})
        frames = sorted({p["frame"] for p in g})
        lo = round(min(p["price"] for p in g), 2)
        hi = round(max(p["price"] for p in g), 2)
        mid = round((lo + hi) / 2.0, 2)
        ready_ts = max(p["ready_ts"] for p in g)
        zone_id = hashlib.sha256("|".join(keys).encode("utf-8")).hexdigest()[:16]

        inter = classify_zone_interactions(lo, hi, ready_ts, replay_h1)
        if lo > ref_spot:
            side = "above"
            dist_usd = round(lo - ref_spot, 2)
        elif hi < ref_spot:
            side = "below"
            dist_usd = round(ref_spot - hi, 2)
        else:
            side = "inside"
            dist_usd = 0.0

        zone = {
            "zone_id": zone_id,
            "side": side,
            "lo": lo,
            "hi": hi,
            "mid": mid,
            "distance_usd": dist_usd,
            "distance_pct": round((dist_usd / ref_spot) * 100.0, 2),
            "source_count": len(keys),
            "frames": frames,
            "sources": keys,
            "ready_ts": ready_ts,
            "interaction": inter,
        }
        all_zones.append(zone)
        if side == "above":
            above.append(zone)
        elif side == "below":
            below.append(zone)
        else:
            inside.append(zone)

    above.sort(key=lambda z: (z["distance_usd"], -z["source_count"], z["zone_id"]))
    below.sort(key=lambda z: (z["distance_usd"], -z["source_count"], z["zone_id"]))
    inside.sort(key=lambda z: (-z["source_count"], z["zone_id"]))

    return {
        "method": "closed_1h_4h_1d_1w_atr_cluster_v1",
        "reference_spot_usd": round(float(ref_spot), 2),
        "cluster_width_usd": width,
        "frames_included": ["1h", "4h", "1d", "1w"] if w1_closed else ["1h", "4h", "1d"],
        "total_points": len(points),
        "total_zones": len(all_zones),
        "above": above,
        "inside": inside,
        "below": below,
        "all_zones": all_zones,
    }


def compute_poc_migration(h1_closed, window_bars, now_ts, bin_size=100.0, va_pct=0.70, current_poc=None):
    """Compute rolling 1h and 24h POC shifts using strictly contiguous lagged hourly windows."""
    if not h1_closed or window_bars <= 0:
        return {"1h_delta_usd": None, "1h_delta_pct": None, "1h_bins": None, "24h_delta_usd": None, "24h_delta_pct": None, "24h_bins": None}
    latest_ts = int(h1_closed[-1][0])
    out = {}
    for lag_h in (1, 24):
        lag_end_ts = latest_ts - lag_h * 3600 + 3600
        prev_win, prev_cov = C.contiguous_window(h1_closed, window_bars, 3600, end_ts=lag_end_ts)
        prev_vp = C.volume_profile(prev_win, bin_size=bin_size, va_pct=va_pct) if prev_cov["status"] == "complete" else None
        if current_poc is not None and prev_vp is not None and prev_vp["poc"] > 0:
            delta = current_poc - prev_vp["poc"]
            out[f"{lag_h}h_delta_usd"] = round(delta, 2)
            out[f"{lag_h}h_delta_pct"] = round(delta / prev_vp["poc"] * 100.0, 3)
            out[f"{lag_h}h_bins"] = int(round(delta / bin_size))
        else:
            out[f"{lag_h}h_delta_usd"] = None
            out[f"{lag_h}h_delta_pct"] = None
            out[f"{lag_h}h_bins"] = None
    return out


def compute_vp_confluence(vp_map, sr_zones_result, ref_spot, near_usd=100.0):
    """Join 24H/7D/30D Volume Profile bands against deduplicated S/R zones within <= near_usd."""
    if not sr_zones_result or not vp_map:
        return []
    zones = sr_zones_result.get("all_zones") or []
    hits = []
    for tag, vp in vp_map.items():
        if not vp:
            continue
        bands = [
            ("POC", vp.get("poc")),
            ("VAH", vp.get("vah")),
            ("VAL", vp.get("val")),
        ]
        for h in vp.get("hvns") or []:
            bands.append(("HVN", h))
        for l in vp.get("lvns") or []:
            bands.append(("LVN", l))
        for kind, price in bands:
            if price is None:
                continue
            pf = float(price)
            for z in zones:
                dist = max(0.0, float(z["lo"]) - pf, pf - float(z["hi"]))
                if dist <= near_usd:
                    hits.append({
                        "profile": tag,
                        "band": kind,
                        "price": round(pf, 2),
                        "zone_id": z["zone_id"],
                        "zone_side": z["side"],
                        "zone_lo": z["lo"],
                        "zone_hi": z["hi"],
                        "distance_usd": round(dist, 2),
                        "relation": "overlap" if dist == 0.0 else "near",
                        "dist_from_spot_usd": round(abs(pf - ref_spot), 2) if ref_spot else None,
                    })
    hits.sort(key=lambda x: (x["dist_from_spot_usd"] if x["dist_from_spot_usd"] is not None else 1e9, x["distance_usd"], x["profile"], x["band"]))
    return hits


def build_anchored_vp(h1_closed, anchor_ts, label, reason, bin_size=100.0, va_pct=0.70):
    """T2: Volume Profile anchored from a confirmed swing/event timestamp through latest closed 1H bar."""
    if not h1_closed or not anchor_ts:
        return None
    sub = [b for b in h1_closed if int(b[0]) >= int(anchor_ts)]
    if len(sub) < 24:
        return None
    vp = C.volume_profile(sub, bin_size=bin_size, va_pct=va_pct)
    if not vp:
        return None
    span_h = max(1, int((int(sub[-1][0]) + 3600 - int(sub[0][0])) // 3600))
    cov_pct = round(min(100.0, len(sub) / span_h * 100.0), 1)
    return {
        "anchor_label": label,
        "anchor_reason": reason,
        "anchor_ts": int(anchor_ts),
        "anchor_utc": _utc_str(anchor_ts),
        "bars": len(sub),
        "expected_hours": span_h,
        "coverage_pct": cov_pct,
        "bin_size_usd": bin_size,
        "va_pct": va_pct,
        "poc": round(float(vp["poc"]), 2),
        "vah": round(float(vp["vah"]), 2),
        "val": round(float(vp["val"]), 2),
        "hvns": [round(float(x), 2) for x in (vp.get("hvns") or [])],
        "lvns": [round(float(x), 2) for x in (vp.get("lvns") or [])],
        "method": "uniform_bar_spread_1h_greedy_70va_100usd_bins",
        "approximation_note": APPROX_NOTE,
    }


def build_priority_zone_tests(sr_zones_result, h1_closed, pre_bars=3, post_bars=6):
    """T3: Reproducible closed-1H candle & flow evidence around closest priority S/R zones."""
    if not sr_zones_result or not h1_closed:
        return []
    picks = []
    if sr_zones_result.get("above"):
        picks.append(sr_zones_result["above"][0])
    if sr_zones_result.get("inside"):
        picks.append(sr_zones_result["inside"][0])
    if sr_zones_result.get("below"):
        picks.append(sr_zones_result["below"][0])

    idx_by_ts = {int(b[0]): i for i, b in enumerate(h1_closed)}
    out = []
    for z in picks:
        inter = z.get("interaction") or {}
        ev_ts = inter.get("last_event_ts")
        candles = []
        if ev_ts is not None and int(ev_ts) in idx_by_ts:
            ci = idx_by_ts[int(ev_ts)]
            lo_i = max(0, ci - pre_bars)
            hi_i = min(len(h1_closed), ci + post_bars + 1)
            for j in range(lo_i, hi_i):
                b = h1_closed[j]
                ts_b, o, h, l, c, v = int(b[0]), float(b[1]), float(b[2]), float(b[3]), float(b[4]), float(b[5])
                tbv = float(b[7]) if len(b) >= 8 else 0.0
                delta = (2.0 * tbv - v) if tbv > 0 else None
                z_lo, z_hi = float(z["lo"]), float(z["hi"])
                body_lo, body_hi = min(o, c), max(o, c)
                if z_lo <= c <= z_hi:
                    wvc = "close_inside"
                elif body_lo <= z_hi and body_hi >= z_lo:
                    wvc = "body_cross"
                elif l <= z_hi and h >= z_lo:
                    wvc = "wick_only"
                else:
                    wvc = "clear"
                candles.append({
                    "ts": ts_b,
                    "utc": _utc_str(ts_b),
                    "rel_idx": j - ci,
                    "o": round(o, 2),
                    "h": round(h, 2),
                    "l": round(l, 2),
                    "c": round(c, 2),
                    "vol_btc": round(v, 3),
                    "delta_btc": round(delta, 3) if delta is not None else None,
                    "wick_vs_close": wvc,
                })
        out.append({
            "zone_id": z["zone_id"],
            "side": z["side"],
            "lo": z["lo"],
            "hi": z["hi"],
            "zone_ready_ts": z.get("ready_ts"),
            "zone_ready_utc": _utc_str(z.get("ready_ts")),
            "retest_outcome": inter.get("latest_state"),
            "last_event_ts": ev_ts,
            "last_event_utc": _utc_str(ev_ts),
            "confirm_observable_ts": (int(ev_ts) + 3600) if ev_ts is not None else None,
            "confirm_observable_utc": _utc_str(int(ev_ts) + 3600) if ev_ts is not None else None,
            "visits": inter.get("visits", 0),
            "wick_rejections": inter.get("wick_rejections", 0),
            "confirmed_breaches": inter.get("confirmed_breaches", 0),
            "failed_breaches": inter.get("failed_breaches", 0),
            "retests": inter.get("retests", 0),
            "candles": candles,
        })
    return out
