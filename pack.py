"""BTC AI Navigator pack composer — neutral, strictly-labelled market data brief.

Produces the data section (# PACK ...) only; run.py appends the fixed
BTC AI Trading Navigator prompt at the bottom so AIs read metrics first
and then independently execute Stages 1-3.

Zero opinion words. Every derived or estimated value is explicitly labelled.
"""
import json
import math
import pathlib
import time
from datetime import datetime, timedelta, timezone

import compute as C
import intraday as IDAY
import sr_zones as SRZ
import store as S

PACK_VERSION = "navigator v1.3"
TOLERANCE_H = {
    "structure": 6.0,
    "spot_flow": 2.0,
    "derivs": 2.0,
    "onchain": 72.0,  # CoinMetrics daily settles T-1/T-2 across split metrics; stamp uses oldest pillar
    "flows": 120.0,   # covers US 3-day holiday weekends + T+1 ETF settlement with min() pillar stamp
    "macro": 144.0,   # covers FRED 1-2 business-day lag across long weekends with min() pillar stamp
}


def dual(ts):
    if not ts:
        return "unstamped"
    dt = datetime.fromtimestamp(int(ts), tz=timezone.utc)
    sgt = dt + timedelta(hours=8)
    return f"{dt.strftime('%Y-%m-%d %H:%M:%S')} UTC / {sgt.strftime('%Y-%m-%d %H:%M:%S')} SGT"


def ymd(ts):
    if not ts:
        return "unstamped"
    return datetime.fromtimestamp(int(ts), tz=timezone.utc).strftime("%Y-%m-%d")


def ymd_hm(ts):
    if not ts:
        return "unstamped"
    return datetime.fromtimestamp(int(ts), tz=timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


def age_h(ts, now_ts):
    if not ts:
        return None
    return max(0.0, (now_ts - int(ts)) / 3600.0)


def fmt_usd(v, dp=2):
    if v is None:
        return "UNAVAILABLE"
    sign = "-" if v < 0 else ""
    av = abs(v)
    if av >= 1e9:
        return f"{sign}${av / 1e9:,.{dp}f}B"
    if av >= 1e6:
        return f"{sign}${av / 1e6:,.{dp}f}M"
    return f"{sign}${av:,.{dp}f}"


def fmt_signed_usd(v, dp=1):
    if v is None:
        return "UNAVAILABLE"
    sign = "+" if v > 0 else ("-" if v < 0 else "")
    av = abs(v)
    if av >= 1e9:
        return f"{sign}${av / 1e9:,.{dp}f}B"
    if av >= 1e6:
        return f"{sign}${av / 1e6:,.{dp}f}M"
    return f"{sign}${av:,.{dp}f}"


def fmt_signed(v, dp=2, suffix=""):
    if v is None:
        return "UNAVAILABLE"
    sign = "+" if v > 0 else ""
    return f"{sign}{v:,.{dp}f}{suffix}"


def _best_klines(con, interval):
    """Pick the venue with the freshest closed bars (preferring Binance Vision for taker_buy_vol)."""
    candidates = [
        ("binance", "BTCUSDT"),
        ("okx", "BTC-USDT"),
        ("coinbase", "BTC-USD"),
    ]
    best = []
    best_meta = None
    for venue, sym in candidates:
        rows = S.get_klines(con, venue, sym, interval)
        if not rows:
            continue
        if not best or rows[-1][0] > best[-1][0] or (rows[-1][0] == best[-1][0] and venue == "binance"):
            best = rows
            best_meta = (venue, sym)
    return best, best_meta


def _section_status(sec_id, stamp, has_lines, now_ts):
    if not has_lines or not stamp:
        return "MISSING", None
    ah = age_h(stamp, now_ts)
    tol = TOLERANCE_H.get(sec_id, 24.0)
    status = "OK" if ah <= tol else "STALE"
    return status, round(ah, 1)


def _num(v, dp=None):
    """Return finite float (optionally rounded) or None for safe JSON export."""
    if v is None or isinstance(v, bool):
        return None
    try:
        fv = float(v)
    except (TypeError, ValueError):
        return None
    if not math.isfinite(fv):
        return None
    return round(fv, dp) if dp is not None else fv


def _vp_bundle(vp, label=None, coverage=None, poc_migration=None):
    """Format a Volume Profile result into (metrics_dict, markdown_lines)."""
    if not vp:
        return None, []
    n_days = round(vp["bars"] / 24.0)
    lbl = label or f"{n_days}D"
    hvn_s = ", ".join(f"${x:,.0f}" for x in vp.get("hvns") or []) or "none"
    lvn_s = ", ".join(f"${x:,.0f}" for x in vp.get("lvns") or []) or "none"
    lines = [
        f"- Volume Profile {lbl} (DERIVED from {vp['bars']} closed 1H bars, $100 bins, 70% VA; hourly-bin approx): "
        f"POC ${vp['poc']:,.0f} · VAH ${vp['vah']:,.0f} · VAL ${vp['val']:,.0f}",
        f"- Volume Profile {lbl} interior nodes (DERIVED, $100 bins): HVN [{hvn_s}] · LVN [{lvn_s}]",
    ]
    meta = {
        "days": n_days,
        "bars": int(vp["bars"]),
        "bin_size_usd": 100.0,
        "va_pct": 0.70,
        "method": "uniform_bar_spread_1h_greedy_70va_100usd_bins",
        "approximation_note": SRZ.APPROX_NOTE,
        "poc": _num(vp["poc"], 2),
        "vah": _num(vp["vah"], 2),
        "val": _num(vp["val"], 2),
        "hvns": [_num(x, 2) for x in (vp.get("hvns") or [])],
        "lvns": [_num(x, 2) for x in (vp.get("lvns") or [])],
        "bins": [{"p": _num(b["p"], 2), "v": _num(b["v"], 2)} for b in (vp.get("bins") or [])],
        "input_btc": _num(vp.get("input_btc"), 6),
        "allocated_btc": _num(vp.get("allocated_btc"), 6),
        "volume_conservation_ok": bool(vp.get("volume_conservation_ok", True)),
        "coverage": coverage,
        "poc_migration": poc_migration,
    }
    return meta, lines


def _load_usd_calendar(con, extras, now_ts):
    """Load USD High/Medium calendar from live run or recent meta_kv store (<=48h tolerance)."""
    live_cal = extras.get("usd-calendar") or {}
    payload = None
    live_hit = False
    if live_cal.get("events") is not None and live_cal.get("fetched_ts"):
        payload = live_cal
        live_hit = True
    else:
        row = con.execute("SELECT value FROM meta_kv WHERE key='usd_calendar'").fetchone()
        if row and row[0]:
            try:
                payload = json.loads(row[0])
            except Exception:
                payload = None

    fetched_ts = int(payload["fetched_ts"]) if payload and payload.get("fetched_ts") else None
    if not payload or not fetched_ts or (now_ts - fetched_ts) > 48 * 3600:
        reason = "calendar unavailable or >48h stale"
        return {
            "status": "UNAVAILABLE",
            "fetched_ts": fetched_ts,
            "source": "ForexFactory",
            "reason": reason,
            "next_high_ts": None,
            "next_high_title": None,
            "next_high_minutes": None,
            "events": [],
        }, f"- USD Macro Calendar: UNAVAILABLE — {reason}"

    events = payload.get("events") or []
    upcoming = [e for e in events if e.get("ts", 0) >= now_ts - 3600]
    future_high = [e for e in events if e.get("ts", 0) >= now_ts and e.get("impact") == "High"]
    nxt = future_high[0] if future_high else None
    nxt_mins = round((nxt["ts"] - now_ts) / 60.0, 1) if nxt else None
    rollover = (not upcoming) and bool(events) and (payload.get("nextweek_ok") is False)
    if rollover:
        status = "WEEKEND_ROLLOVER"
        reason = "ending week complete; ForexFactory nextweek feed unavailable (404)"
        line = f"- USD Macro Calendar (ForexFactory, {status}): {reason}"
    else:
        status = "OK" if live_hit else "CARRIED"
        reason = None
        if nxt:
            line = (
                f"- USD Macro Calendar (ForexFactory, {status}): next High: {nxt['title']} "
                f"({nxt['utc']}, in {nxt_mins / 60.0:.1f}h) · upcoming High/Med: {len(upcoming)}"
            )
        else:
            line = f"- USD Macro Calendar (ForexFactory, {status}): no upcoming High event · upcoming High/Med: {len(upcoming)}"
    return {
        "status": status,
        "fetched_ts": fetched_ts,
        "source": "ForexFactory",
        "reason": reason,
        "next_high_ts": nxt["ts"] if nxt else None,
        "next_high_title": nxt["title"] if nxt else None,
        "next_high_minutes": nxt_mins,
        "events": upcoming[:20],
    }, line


def _load_catalyst_schedule(now_ts):
    """Read curated local macro/crypto catalyst schedule + shock flag deterministically vs now_ts."""
    cat_path = pathlib.Path(__file__).resolve().parent / "catalysts.json"
    if not cat_path.exists():
        return None, "- Catalyst schedule: UNAVAILABLE — local catalysts.json missing"
    try:
        raw = json.loads(cat_path.read_text(encoding="utf-8"))
    except Exception as e:
        return None, f"- Catalyst schedule: UNAVAILABLE — catalysts.json parse failed ({type(e).__name__})"

    shock = raw.get("shock_flag") or {}
    shock_obj = {
        "active": bool(shock.get("active", False)),
        "headline": str(shock.get("headline") or ""),
        "triggered_utc": shock.get("triggered_utc"),
    }
    upcoming = []
    for ev in raw.get("events") or []:
        ts_str = ev.get("timestamp_utc")
        if not ts_str:
            continue
        try:
            dt = datetime.fromisoformat(str(ts_str).replace("Z", "+00:00"))
            ev_ts = int(dt.timestamp())
        except Exception:
            continue
        if ev_ts <= now_ts:
            continue
        upcoming.append({
            "name": ev.get("name"),
            "tier": int(ev.get("tier") or 2),
            "category": ev.get("category") or "macro",
            "timestamp_utc": ts_str,
            "ts": ev_ts,
            "hours_to_event": round((ev_ts - now_ts) / 3600.0, 1),
        })
    upcoming.sort(key=lambda e: (e["ts"], e["tier"], str(e["name"])))
    shock_lbl = "ACTIVE" if shock_obj["active"] else "OFF"
    if upcoming:
        top = " · ".join(f"{e['name']} (T{e['tier']}, {e['timestamp_utc'][:10]}, +{e['hours_to_event']}h)" for e in upcoming[:3])
        line = f"- Catalyst schedule (curated local Tier 1/2, shock={shock_lbl}): {top}"
    else:
        line = f"- Catalyst schedule (curated local Tier 1/2, shock={shock_lbl}): no upcoming events"
    return {
        "status": "OK",
        "source": "curated_local",
        "shock_flag": shock_obj,
        "upcoming": upcoming,
    }, line


def build(con, extras=None, now_ts=None, pack_no=1):
    """Build deterministic data-only markdown + structured metadata dict."""
    extras = extras or {}
    now_ts = int(now_ts if now_ts is not None else time.time())
    flags = [
        "Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots",
        "Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books",
        "Two paid-only on-chain pillars (real-time SOPR and exchange netflow) remain declared as gaps — not zeros",
    ]
    sections_meta = []
    md_sections = []

    spot_ex = extras.get("live-spot") or {}
    books_ex = extras.get("order-books") or {}
    prices = spot_ex.get("prices") or {}
    live_spot_ref = None
    if prices:
        live_spot_ref = prices.get("binance") or prices.get("okx") or prices.get("coinbase") or next(iter(prices.values()))

    # ------------------------------------------------------------ 1. STRUCTURE
    d1, d1_src = _best_klines(con, "1Dutc")
    h4, h4_src = _best_klines(con, "4H")
    h1, h1_src = _best_klines(con, "1H")
    s1_lines = []
    s1_stamp = 0
    hi1d, lo1d = [], []
    m_d1 = None
    m_h4 = None
    m_h1 = None
    m_w1 = None
    m_vp = None
    m_vp7 = None
    m_vp24 = None
    m_anchored_vps = []
    m_sr_zones = None
    m_vp_conf = []
    m_zone_tests = []

    if d1:
        closes_1d = [b[4] for b in d1]
        last_1d = d1[-1]
        s1_stamp = max(s1_stamp, last_1d[0])
        sma50 = C.sma(closes_1d, 50)
        sma200 = C.sma(closes_1d, 200)
        ema21 = C.ema(closes_1d, 21)
        atr1d = C.atr(d1, 14)
        adx1d = C.adx(d1, 14)
        rsi1d = C.rsi(closes_1d, 14)
        rv30, rv30_pct = C.realized_vol_percentile(closes_1d, 30, 365)
        macd_1d = C.macd(closes_1d, 12, 26, 9)
        rsi_1d_ser = C.rsi_series(closes_1d, 14)
        divs_1d_rsi = C.detect_divergences(d1, rsi_1d_ser, 86400, osc_name="rsi14")
        divs_1d_macd = C.detect_divergences(d1, macd_1d["hist_series"], 86400, osc_name="macd_hist") if macd_1d else []
        divs_1d = sorted(divs_1d_rsi + divs_1d_macd, key=lambda d: d["confirm_ts"], reverse=True)[:4]
        ath_dd = C.ath_drawdown(d1)

        # T1: Synthesized closed Monday-UTC weekly bars -> 1W RSI, 1W MACD & divergences
        w1_bars = SRZ.synthesize_weekly_bars(d1, now_ts=now_ts)
        if w1_bars:
            w1_closes = [b[4] for b in w1_bars]
            w1_rsi_ser = C.rsi_series(w1_closes, 14)
            w1_rsi = w1_rsi_ser[-1] if w1_rsi_ser else None
            w1_macd = C.macd(w1_closes, 12, 26, 9)
            w1_divs_rsi = C.detect_divergences(w1_bars, w1_rsi_ser, 604800, osc_name="rsi14", max_bars_back=60)
            w1_divs_macd = C.detect_divergences(w1_bars, w1_macd["hist_series"], 604800, osc_name="macd_hist", max_bars_back=60) if w1_macd else []
            w1_divs = sorted(w1_divs_rsi + w1_divs_macd, key=lambda d: d["confirm_ts"], reverse=True)[:4]
            m_w1 = {
                "bars_closed": len(w1_bars),
                "last_open_ts": int(w1_bars[-1][0]),
                "last_close": _num(w1_closes[-1], 2),
                "rsi14": _num(w1_rsi, 1),
                "macd": {k: w1_macd[k] for k in ("params", "bars_used", "macd", "signal", "histogram")} if w1_macd else None,
                "divergences": w1_divs,
                "warmup_note": "synthesized strictly from complete 7-day Monday-UTC blocks in stored 1D history",
            }

        s1_lines.append(f"- Primary closed-bar venue: {d1_src[0]} {d1_src[1]} (stored: {len(d1)} 1D / {len(h4)} 4H / {len(h1)} 1H bars)")
        s1_lines.append(f"- Last closed 1D close: ${last_1d[4]:,.2f} · bar {dual(last_1d[0])}")
        dist200 = dist21 = live_dist200 = live_dist21 = None
        if sma50 and sma200 and ema21:
            dist200 = (last_1d[4] / sma200 - 1.0) * 100.0
            dist21 = (last_1d[4] / ema21 - 1.0) * 100.0
            s1_lines.append(f"- SMA50 / SMA200 / EMA21 (1D): ${sma50:,.2f} / ${sma200:,.2f} / ${ema21:,.2f}")
            dist_line = f"- Distance to SMA200 / EMA21 (1D close): {fmt_signed(dist200, 2, '%')} / {fmt_signed(dist21, 2, '%')}"
            if live_spot_ref:
                live_dist200 = (live_spot_ref / sma200 - 1.0) * 100.0
                live_dist21 = (live_spot_ref / ema21 - 1.0) * 100.0
                dist_line += f" · live spot: {fmt_signed(live_dist200, 2, '%')} / {fmt_signed(live_dist21, 2, '%')}"
            s1_lines.append(dist_line)
        atr1d_pct = None
        if atr1d is not None and adx1d is not None and rsi1d is not None:
            atr1d_pct = (atr1d / last_1d[4]) * 100.0 if last_1d[4] else 0.0
            s1_lines.append(f"- ATR14 (1D): ${atr1d:,.2f} ({atr1d_pct:.2f}% of close) · ADX14 (1D): {adx1d:.1f} · RSI14 (1D): {rsi1d:.1f}")
        if rv30 is not None:
            pct_s = f" ({rv30_pct:.1f}/100 of 1y)" if rv30_pct is not None else ""
            s1_lines.append(f"- Realised vol 30d (1D closes): {rv30:.1f}%{pct_s}")
        mom_parts = []
        if macd_1d:
            mom_parts.append(f"1D MACD(12,26,9) {macd_1d['macd']:+,.1f} / sig {macd_1d['signal']:+,.1f} / hist {macd_1d['histogram']:+,.1f}")
        if m_w1:
            w_bits = []
            if m_w1.get("rsi14") is not None:
                w_bits.append(f"RSI14 {m_w1['rsi14']:.1f}")
            if m_w1.get("macd"):
                w_bits.append(f"MACD hist {m_w1['macd']['histogram']:+,.1f}")
            if w_bits:
                mom_parts.append(f"1W ({m_w1['bars_closed']}w): " + " · ".join(w_bits))
            else:
                mom_parts.append(f"1W ({m_w1['bars_closed']}w): insufficient warmup for RSI14/MACD")
        if mom_parts:
            s1_lines.append("- Momentum (DERIVED closed 1D/1W): " + " · ".join(mom_parts))
        if ath_dd:
            s1_lines.append(
                f"- Stored-window drawdown ({ath_dd['window_bars']}d 1D bars): "
                f"{ath_dd['drawdown_from_peak_high_pct']:+.2f}% vs peak ${ath_dd['peak_high_usd']:,.0f} ({ymd(ath_dd['peak_high_ts'])})"
                f" · trough since peak ${ath_dd['trough_since_peak_usd']:,.0f} ({ymd(ath_dd['trough_since_peak_ts'])})"
            )

        # 1D Volume vs 9D SMA
        v_last = last_1d[5]
        v_sma9 = v_vs_sma9 = None
        if len(d1) >= 10:
            v_sma9 = sum(b[5] for b in d1[-10:-1]) / 9.0
            if v_sma9 > 0:
                v_vs_sma9 = v_last / v_sma9 * 100.0
                s1_lines.append(f"- Last closed 1D spot volume: {v_last:,.0f} BTC ({v_vs_sma9:.0f}% of prior 9D SMA {v_sma9:,.0f} BTC)")

        # 1D fractal pivots
        hi1d, lo1d = C.swing_pivots(d1[-90:], 2, 2)
        if hi1d or lo1d:
            hs = ", ".join(f"${p:,.0f} ({ymd(t)})" for t, p in hi1d[-3:]) or "none"
            ls = ", ".join(f"${p:,.0f} ({ymd(t)})" for t, p in lo1d[-3:]) or "none"
            s1_lines.append(f"- Observed 1D swing pivots (2-bar closed fractal): highs [{hs}] · lows [{ls}]")

        sl7 = C.swing_levels_7bar(d1, last_1d[4], lookback=120, floor_lookback=45, left_right=3)
        def _piv7(p):
            return {"ts": int(p[0]), "date": ymd(p[0]), "price": _num(p[1], 2)} if p else None
        lower_status = None
        upper_status = None
        upper_above_live = None
        if sl7:
            if sl7["upper_level"]:
                up_s = f"${sl7['upper_level'][1]:,.2f} ({ymd(sl7['upper_level'][0])})"
                upper_status = "OK"
                upper_above_live = bool(live_spot_ref is not None and sl7["upper_level"][1] > live_spot_ref)
            else:
                up_s = "NONE_ABOVE_CLOSE"
                upper_status = "NONE_ABOVE_CLOSE"
                upper_above_live = None
            if sl7["lower_level"]:
                lo_s = f"${sl7['lower_level'][1]:,.2f} ({ymd(sl7['lower_level'][0])})"
                lower_status = "OK"
            elif sl7["structural_floor"] and sl7["structural_floor"][1] < last_1d[4]:
                lo_s = f"NONE_ABOVE_FLOOR (floor ${sl7['structural_floor'][1]:,.2f} is nearest 7-bar low)"
                lower_status = "NONE_ABOVE_FLOOR"
            else:
                lo_s = "NONE_BELOW_CLOSE"
                lower_status = "NONE_BELOW_CLOSE"
            fl_s = f"${sl7['structural_floor'][1]:,.2f} ({ymd(sl7['structural_floor'][0])})" if sl7["structural_floor"] else "NONE"
            s1_lines.append(f"- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper {up_s} · lower {lo_s} · 45d structural floor {fl_s}")

        m_d1 = {
            "ts": int(last_1d[0]),
            "close": _num(last_1d[4], 2),
            "sma50": _num(sma50, 2),
            "sma200": _num(sma200, 2),
            "ema21": _num(ema21, 2),
            "dist_sma200_pct": _num(dist200, 2),
            "dist_ema21_pct": _num(dist21, 2),
            "live_dist_sma200_pct": _num(live_dist200, 2),
            "live_dist_ema21_pct": _num(live_dist21, 2),
            "atr14": _num(atr1d, 2),
            "atr14_pct": _num(atr1d_pct, 2),
            "adx14": _num(adx1d, 1),
            "rsi14": _num(rsi1d, 1),
            "rv30_pct": _num(rv30, 1),
            "rv30_1y_percentile": _num(rv30_pct, 1),
            "macd": {k: macd_1d[k] for k in ("params", "bars_used", "macd", "signal", "histogram")} if macd_1d else None,
            "divergences": divs_1d,
            "ath_drawdown_window": ath_dd,
            "volume_btc": _num(v_last, 2),
            "volume_sma9_btc": _num(v_sma9, 2),
            "volume_vs_sma9_pct": _num(v_vs_sma9, 1),
            "pivots": {
                "highs": [{"ts": int(t), "date": ymd(t), "price": _num(p, 2)} for t, p in hi1d[-3:]],
                "lows": [{"ts": int(t), "date": ymd(t), "price": _num(p, 2)} for t, p in lo1d[-3:]],
            },
            "swing_levels_7bar": (
                {
                    "method": "7-bar closed 1D fractal (L=3, R=3, 120d lookback)",
                    "upper_level": _piv7(sl7["upper_level"]),
                    "upper_level_status": upper_status,
                    "upper_is_above_live_spot": upper_above_live,
                    "lower_level": _piv7(sl7["lower_level"]),
                    "lower_level_status": lower_status,
                    "structural_floor": _piv7(sl7["structural_floor"]),
                    "swing_highs": [_piv7(p) for p in sl7["swing_highs"]],
                    "swing_lows": [_piv7(p) for p in sl7["swing_lows"]],
                }
                if sl7
                else None
            ),
        }

    if h4:
        closes_4h = [b[4] for b in h4]
        last_4h = h4[-1]
        s1_stamp = max(s1_stamp, last_4h[0])
        atr4h = C.atr(h4, 14)
        adx4h = C.adx(h4, 14)
        rsi4h = C.rsi(closes_4h, 14)
        s1_lines.append(
            f"- Last closed 4H close: ${last_4h[4]:,.2f} (bar {dual(last_4h[0])})"
            + (f" · ATR14 ${atr4h:,.2f} · ADX14 {adx4h:.1f} · RSI14 {rsi4h:.1f}" if None not in (atr4h, adx4h, rsi4h) else "")
        )
        r20 = None
        if len(h4) >= 20:
            w20 = h4[-20:]
            lo20 = min(b[3] for b in w20)
            hi20 = max(b[2] for b in w20)
            pos20 = (last_4h[4] - lo20) / (hi20 - lo20) * 100.0 if hi20 > lo20 else 50.0
            live_pos20 = max(0.0, min(100.0, (live_spot_ref - lo20) / (hi20 - lo20) * 100.0)) if live_spot_ref and hi20 > lo20 else None
            live20 = f" · live spot pos {live_pos20:.0f}%" if live_pos20 is not None else ""
            s1_lines.append(f"- Observed 4H range (20 closed bars): ${lo20:,.2f} – ${hi20:,.2f} · close pos {pos20:.0f}%{live20}")
            r20 = {"low": _num(lo20, 2), "high": _num(hi20, 2), "close_pos_pct": _num(pos20, 1), "live_pos_pct": _num(live_pos20, 1)}
        r60 = None
        if len(h4) >= 60:
            w60 = h4[-60:]
            lo60 = min(b[3] for b in w60)
            hi60 = max(b[2] for b in w60)
            pos60 = (last_4h[4] - lo60) / (hi60 - lo60) * 100.0 if hi60 > lo60 else 50.0
            live_pos60 = max(0.0, min(100.0, (live_spot_ref - lo60) / (hi60 - lo60) * 100.0)) if live_spot_ref and hi60 > lo60 else None
            live60 = f" · live spot pos {live_pos60:.0f}%" if live_pos60 is not None else ""
            s1_lines.append(f"- Observed 4H range (60 closed bars / 10d): ${lo60:,.2f} – ${hi60:,.2f} · close pos {pos60:.0f}%{live60}")
            r60 = {"low": _num(lo60, 2), "high": _num(hi60, 2), "close_pos_pct": _num(pos60, 1), "live_pos_pct": _num(live_pos60, 1)}
        hi4h, lo4h = C.swing_pivots(h4[-60:], 2, 2)
        if hi4h or lo4h:
            hs = ", ".join(f"${p:,.0f}" for _, p in hi4h[-3:]) or "none"
            ls = ", ".join(f"${p:,.0f}" for _, p in lo4h[-3:]) or "none"
            s1_lines.append(f"- Observed 4H swing pivots (last 60 closed bars): highs [{hs}] · lows [{ls}]")

        m_h4 = {
            "ts": int(last_4h[0]),
            "close": _num(last_4h[4], 2),
            "atr14": _num(atr4h, 2),
            "adx14": _num(adx4h, 1),
            "rsi14": _num(rsi4h, 1),
            "range_20": r20,
            "range_60": r60,
            "pivots": {
                "highs": [{"ts": int(t), "price": _num(p, 2)} for t, p in hi4h[-3:]],
                "lows": [{"ts": int(t), "price": _num(p, 2)} for t, p in lo4h[-3:]],
            },
        }

    if h1:
        last_1h = h1[-1]
        s1_stamp = max(s1_stamp, last_1h[0])
        atr1h = C.atr(h1, 14)
        s1_lines.append(
            f"- Last closed 1H close: ${last_1h[4]:,.2f} (bar {dual(last_1h[0])})"
            + (f" · ATR14 ${atr1h:,.2f}" if atr1h is not None else "")
        )
        # Derived Rolling VWAP (7D = 168h, 30D = 720h) from closed 1H bars
        vw7 = C.rolling_vwap(h1, 168)
        vw30 = C.rolling_vwap(h1, min(720, len(h1))) if len(h1) >= 480 else None
        if vw7 is not None or vw30 is not None:
            parts = []
            if vw7 is not None:
                parts.append(f"7D ${vw7:,.2f} ({fmt_signed((last_1h[4] / vw7 - 1.0) * 100.0, 2, '%')})")
            if vw30 is not None:
                n_days = round(min(720, len(h1)) / 24.0)
                parts.append(f"{n_days}D ${vw30:,.2f} ({fmt_signed((last_1h[4] / vw30 - 1.0) * 100.0, 2, '%')})")
            s1_lines.append(f"- Rolling VWAP (DERIVED from closed 1H bars): " + " · ".join(parts))

        # Derived Anchored VWAPs from exact closed 1H bar inside latest confirmed 1D swing high & low
        def _ymdh(ts_s):
            return datetime.fromtimestamp(int(ts_s), tz=timezone.utc).strftime("%Y-%m-%d %H:00Z")

        av_parts = []
        av_hi_meta = None
        av_lo_meta = None
        if hi1d:
            hts, hpx = hi1d[-1]
            day_h1 = [b for b in h1 if hts <= b[0] < hts + 86400]
            exact_hts = max(day_h1, key=lambda b: b[2])[0] if day_h1 else hts
            av_h = C.anchored_vwap(h1, exact_hts)
            if av_h is not None:
                av_hi_meta = {"anchor_ts": int(exact_hts), "pivot_price": _num(hpx, 2), "vwap": _num(av_h, 2)}
                av_parts.append(
                    f"from 1D swing high ${hpx:,.0f} ({_ymdh(exact_hts)}) ${av_h:,.2f} ({fmt_signed((last_1h[4] / av_h - 1.0) * 100.0, 2, '%')})"
                )
        if lo1d:
            lts, lpx = lo1d[-1]
            day_l1 = [b for b in h1 if lts <= b[0] < lts + 86400]
            exact_lts = min(day_l1, key=lambda b: b[3])[0] if day_l1 else lts
            av_l = C.anchored_vwap(h1, exact_lts)
            if av_l is not None:
                av_lo_meta = {"anchor_ts": int(exact_lts), "pivot_price": _num(lpx, 2), "vwap": _num(av_l, 2)}
                av_parts.append(
                    f"from 1D swing low ${lpx:,.0f} ({_ymdh(exact_lts)}) ${av_l:,.2f} ({fmt_signed((last_1h[4] / av_l - 1.0) * 100.0, 2, '%')})"
                )
        if av_parts:
            s1_lines.append("- Anchored VWAP (DERIVED from exact closed 1H extremum): " + " · ".join(av_parts))

        m_h1 = {
            "ts": int(last_1h[0]),
            "close": _num(last_1h[4], 2),
            "atr14": _num(atr1h, 2),
            "rolling_vwap_7d": _num(vw7, 2),
            "rolling_vwap_30d": _num(vw30, 2),
            "anchored_vwap_swing_high": av_hi_meta,
            "anchored_vwap_swing_low": av_lo_meta,
        }

        # Derived 30D + 7D + 24H Volume Profiles (POC / VAH / VAL + HVN / LVN + bins + POC migration) from contiguous closed 1H bars
        h1_closed = [b for b in h1 if int(b[0]) + 3600 <= now_ts]
        d1_closed = [b for b in d1 if int(b[0]) + 86400 <= now_ts]
        h4_closed = [b for b in h4 if int(b[0]) + 14400 <= now_ts]

        win30_n = min(720, len(h1_closed))
        win30, cov30 = C.contiguous_window(h1_closed, win30_n, 3600, end_ts=now_ts) if win30_n >= 168 else ([], {"status": "short", "expected": 720, "usable": len(h1_closed)})
        vp = C.volume_profile(win30, bin_size=100.0, va_pct=0.70) if cov30.get("status") == "complete" else None
        mig30 = SRZ.compute_poc_migration(h1_closed, win30_n, now_ts, current_poc=vp["poc"]) if vp else None
        m_vp, vp_lines = _vp_bundle(vp, label=f"{round(vp['bars'] / 24.0)}D" if vp else "30D", coverage=cov30, poc_migration=mig30)
        s1_lines.extend(vp_lines)

        win7, cov7 = C.contiguous_window(h1_closed, 168, 3600, end_ts=now_ts) if len(h1_closed) >= 168 else ([], {"status": "short", "expected": 168, "usable": len(h1_closed)})
        vp7 = C.volume_profile(win7, bin_size=100.0, va_pct=0.70) if cov7.get("status") == "complete" else None
        mig7 = SRZ.compute_poc_migration(h1_closed, 168, now_ts, current_poc=vp7["poc"]) if vp7 else None
        m_vp7, vp7_lines = _vp_bundle(vp7, label="7D", coverage=cov7, poc_migration=mig7)
        if m_vp7 and (not m_vp or m_vp["bars"] != m_vp7["bars"]):
            s1_lines.extend(vp7_lines)

        win24, cov24 = C.contiguous_window(h1_closed, 24, 3600, end_ts=now_ts) if len(h1_closed) >= 24 else ([], {"status": "short", "expected": 24, "usable": len(h1_closed)})
        vp24 = C.volume_profile(win24, bin_size=100.0, va_pct=0.70) if cov24.get("status") == "complete" else None
        mig24 = SRZ.compute_poc_migration(h1_closed, 24, now_ts, current_poc=vp24["poc"]) if vp24 else None
        m_vp24, _ = _vp_bundle(vp24, label="24H", coverage=cov24, poc_migration=mig24)
        if m_vp24:
            s1_lines.append(
                f"- Volume Profile 24H (DERIVED hourly-bin approx, {cov24['usable']}/24h closed 1H, $100 bins, 70% VA): "
                f"POC ${m_vp24['poc']:,.0f} · VAH ${m_vp24['vah']:,.0f} · VAL ${m_vp24['val']:,.0f}"
            )
        # Compact POC migration summary (24h rolling shift)
        mig_parts = []
        for lbl, mp in (("24H", mig24), ("7D", mig7), ("30D", mig30)):
            if mp and mp.get("24h_delta_usd") is not None:
                mig_parts.append(f"{lbl} {fmt_signed_usd(mp['24h_delta_usd'], 0)} ({mp['24h_bins']:+d} bins)")
        if mig_parts:
            s1_lines.append("- POC Migration (24h rolling shift, DERIVED hourly-bin approx): " + " · ".join(mig_parts))

        # T2: Event/Swing-Anchored Volume Profiles from confirmed 1D swing high/low exact 1H extrema
        if av_hi_meta:
            avp_hi = SRZ.build_anchored_vp(h1_closed, av_hi_meta["anchor_ts"], "swing_high_1d", f"confirmed 1D swing high ${av_hi_meta['pivot_price']:,.0f}")
            if avp_hi:
                m_anchored_vps.append(avp_hi)
        if av_lo_meta:
            avp_lo = SRZ.build_anchored_vp(h1_closed, av_lo_meta["anchor_ts"], "swing_low_1d", f"confirmed 1D swing low ${av_lo_meta['pivot_price']:,.0f}")
            if avp_lo:
                m_anchored_vps.append(avp_lo)
        if m_anchored_vps:
            avp_s = " · ".join(
                f"{a['anchor_label']} ({a['bars']}h, {a['coverage_pct']:.0f}% cov): POC ${a['poc']:,.0f} / VA ${a['val']:,.0f}-${a['vah']:,.0f}"
                for a in m_anchored_vps
            )
            s1_lines.append(f"- Anchored Volume Profiles (DERIVED hourly-bin approx): {avp_s}")

        # Spot-relative deduplicated S/R zones (1H/4H/1D/1W + derived VWAP/VP levels) + VP confluence
        ref_spot_sr = live_spot_ref or (h1_closed[-1][4] if h1_closed else (d1_closed[-1][4] if d1_closed else None))
        derived_sr = []
        h1_end_ts = int(h1_closed[-1][0]) + 3600 if h1_closed else now_ts
        if vw7 is not None:
            derived_sr.append({"frame": "1h", "method": "vwap_7d", "price": vw7, "origin_ts": h1_end_ts - 168 * 3600, "ready_ts": h1_end_ts})
        if vw30 is not None:
            derived_sr.append({"frame": "1h", "method": "vwap_30d", "price": vw30, "origin_ts": h1_end_ts - min(720, len(h1_closed)) * 3600, "ready_ts": h1_end_ts})
        if av_hi_meta:
            derived_sr.append({"frame": "1h", "method": "avwap_swing_high", "price": av_hi_meta["vwap"], "origin_ts": av_hi_meta["anchor_ts"], "ready_ts": h1_end_ts})
        if av_lo_meta:
            derived_sr.append({"frame": "1h", "method": "avwap_swing_low", "price": av_lo_meta["vwap"], "origin_ts": av_lo_meta["anchor_ts"], "ready_ts": h1_end_ts})
        for tag, mv in (("vp24h", m_vp24), ("vp7d", m_vp7), ("vp30d", m_vp)):
            if mv:
                for k in ("poc", "vah", "val"):
                    if mv.get(k) is not None:
                        derived_sr.append({"frame": "1h", "method": f"{tag}_{k}", "price": mv[k], "origin_ts": h1_end_ts - mv["bars"] * 3600, "ready_ts": h1_end_ts})

        m_sr_zones = SRZ.build_sr_zones(h1_closed, h4_closed, d1_closed, ref_spot_sr, derived_levels=derived_sr, atr14_1h=atr1h, now_ts=now_ts)
        if m_sr_zones:
            def _fmt_z(z):
                rng = f"${z['lo']:,.0f}" if z["lo"] == z["hi"] else f"${z['lo']:,.0f}-${z['hi']:,.0f}"
                return f"{rng} ({z['distance_pct']:.1f}%, {z['source_count']}src, {z['interaction']['latest_state']})"
            ab_s = ", ".join(_fmt_z(z) for z in m_sr_zones["above"][:2]) or "none"
            in_s = ", ".join(_fmt_z(z) for z in m_sr_zones["inside"][:1]) or "none"
            be_s = ", ".join(_fmt_z(z) for z in m_sr_zones["below"][:2]) or "none"
            s1_lines.append(
                f"- Spot-Relative S/R Zones (DERIVED closed {'/'.join(m_sr_zones['frames_included'])}, width ${m_sr_zones['cluster_width_usd']:,.0f}): "
                f"above [{ab_s}] · inside [{in_s}] · below [{be_s}]"
            )
            m_vp_conf = SRZ.compute_vp_confluence({"vp24h": m_vp24, "vp7d": m_vp7, "vp30d": m_vp}, m_sr_zones, ref_spot_sr, near_usd=100.0)
            if m_vp_conf:
                top_cf = " · ".join(
                    f"{c['profile'].upper()} {c['band']} ${c['price']:,.0f} ({c['zone_side']}, {c['relation']})"
                    for c in m_vp_conf[:4]
                )
                s1_lines.append(f"- VP <-> S/R Confluence (<= $100, hourly-bin approx): {top_cf}")
            m_zone_tests = SRZ.build_priority_zone_tests(m_sr_zones, h1_closed, pre_bars=3, post_bars=6)
            if m_zone_tests:
                zt_s = " · ".join(f"{z['side']}:${z['lo']:,.0f}-${z['hi']:,.0f}({z['retest_outcome']},{len(z['candles'])}b)" for z in m_zone_tests)
                s1_lines.append(f"- Priority Zone Test Evidence (closed 1H windows in JSON): {zt_s}")

    st1, ah1 = _section_status("structure", s1_stamp, bool(s1_lines), now_ts)
    sections_meta.append({"id": "structure", "title": "1 STRUCTURE · own closed UTC klines", "stamp": s1_stamp, "age_h": ah1, "status": st1})
    md_sections.append(("## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H", s1_lines))

    m_structure = {
        "venue": d1_src[0] if d1_src else None,
        "symbol": d1_src[1] if d1_src else None,
        "bars_stored": {"1d": len(d1), "4h": len(h4), "1h": len(h1)},
        "d1": m_d1,
        "h4": m_h4,
        "h1": m_h1,
        "w1": m_w1,
        "volume_profile": m_vp,
        "volume_profile_7d": m_vp7,
        "volume_profile_24h": m_vp24,
        "anchored_volume_profiles": m_anchored_vps,
        "sr_zones": m_sr_zones,
        "volume_profile_confluence": m_vp_conf,
        "priority_zone_tests": m_zone_tests,
    }

    # ------------------------------------------------------------ 2. SPOT LIQUIDITY & ORDER FLOW
    s2_lines = []
    s2_stamp = max(spot_ex.get("ts") or 0, books_ex.get("ts") or 0)

    cb_prem_bps = None
    spread_pct = None
    agree_bool = None
    prem_usd = None
    cb_24h_avg = None
    cb_7d_avg = None
    cb_24h_n = 0
    cb_7d_n = 0
    cb_roll_method = None
    b_h1 = S.get_klines(con, "binance", "BTCUSDT", "1H")
    cb_h1 = S.get_klines(con, "coinbase", "BTC-USD", "1H")
    if prices:
        vals = list(prices.values())
        spread_pct = (max(vals) - min(vals)) / min(vals) * 100.0 if min(vals) > 0 else 0.0
        agree_bool = spread_pct <= 0.15
        agree = "AGREE" if agree_bool else "DIVERGE"
        vp_str = " · ".join(f"{k} ${v:,.2f}" for k, v in sorted(prices.items()))
        s2_lines.append(f"- Live spot venues ({agree}, spread {spread_pct:.2f}% @ {dual(spot_ex.get('ts'))}): {vp_str}")
        if "coinbase" in prices and ("binance" in prices or "okx" in prices):
            ref_k = "binance" if "binance" in prices else "okx"
            prem_usd = prices["coinbase"] - prices[ref_k]
            cb_prem_bps = (prem_usd / prices[ref_k]) * 10000.0 if prices[ref_k] else 0.0
            s2_lines.append(f"- Coinbase premium (Coinbase USD vs {ref_k} USDT, live): {fmt_signed(prem_usd, 2, ' USD')} ({fmt_signed(cb_prem_bps, 2, ' bps')})")
            # Prefer continuous closed 1H Coinbase vs Binance klines when available (>=18 matched hours in last 24h)
            b_1h_map = {int(b[0]): b[4] for b in b_h1 if b[4] and b[4] > 0}
            cb_1h_map = {int(b[0]): b[4] for b in cb_h1 if b[4] and b[4] > 0}
            common_1h = sorted(set(b_1h_map) & set(cb_1h_map))
            latest_ts = common_1h[-1] if common_1h else 0
            w24 = [((cb_1h_map[t] / b_1h_map[t]) - 1.0) * 10000.0 for t in common_1h if t > latest_ts - 24 * 3600] if common_1h else []
            w7d = [((cb_1h_map[t] / b_1h_map[t]) - 1.0) * 10000.0 for t in common_1h if t > latest_ts - 168 * 3600] if common_1h else []
            if len(w24) >= 18 and (now_ts - latest_ts) <= 6 * 3600:
                cb_roll_method = "closed_1h_klines"
                cb_24h_n = len(w24)
                cb_24h_avg = sum(w24) / cb_24h_n
                roll_parts = [f"24H avg {fmt_signed(cb_24h_avg, 2, ' bps')} ({cb_24h_n}/24h closed 1H)"]
                cb_7d_n = len(w7d)
                cb_7d_avg = sum(w7d) / cb_7d_n
                roll_parts.append(f"7D avg {fmt_signed(cb_7d_avg, 2, ' bps')} ({cb_7d_n}/168h closed 1H)")
                s2_lines.append("- Coinbase premium rolling (DERIVED continuous closed 1H klines): " + " · ".join(roll_parts))
            else:
                cb_roll_method = "hourly_snapshots"
                # Fallback: rolling 24H / 7D Coinbase premium average (hourly-bucketed snapshots)
                snaps_7d = S.get_snapshots(con, now_ts - 7 * 86400)
                hourly_7d = {}
                hourly_24h = {}
                for t, d in snaps_7d:
                    v = d.get("cb_prem_bps")
                    if v is None or t > now_ts:
                        continue
                    hk = int(t) // 3600
                    hourly_7d[hk] = float(v)
                    if t >= now_ts - 86400:
                        hourly_24h[hk] = float(v)
                cur_hk = int(now_ts) // 3600
                hourly_7d[cur_hk] = float(cb_prem_bps)
                hourly_24h[cur_hk] = float(cb_prem_bps)
                cb_24h_n = len(hourly_24h)
                cb_7d_n = len(hourly_7d)
                roll_parts = []
                if cb_24h_n >= 4:
                    cb_24h_avg = sum(hourly_24h.values()) / cb_24h_n
                    roll_parts.append(f"24H avg {fmt_signed(cb_24h_avg, 2, ' bps')} ({cb_24h_n}h snaps)")
                if cb_7d_n >= 24:
                    cb_7d_avg = sum(hourly_7d.values()) / cb_7d_n
                    roll_parts.append(f"7D avg {fmt_signed(cb_7d_avg, 2, ' bps')} ({cb_7d_n}h snaps)")
                if roll_parts:
                    s2_lines.append("- Coinbase premium rolling (DERIVED hourly-bucketed snapshots): " + " · ".join(roll_parts))
    else:
        s2_lines.append("- Live spot venues: UNAVAILABLE — live ticker fetch did not return prices")

    # Executed Spot CVD & Taker Buy Ratio from strictly contiguous Binance Vision closed klines
    b_d1 = S.get_klines(con, "binance", "BTCUSDT", "1Dutc")
    b_h1_closed = [b for b in b_h1 if int(b[0]) + 3600 <= now_ts]
    b_d1_closed = [b for b in b_d1 if int(b[0]) + 86400 <= now_ts]
    w_s1h, _ = C.contiguous_window(b_h1_closed, 1, 3600, end_ts=now_ts)
    w_s4h, _ = C.contiguous_window(b_h1_closed, 4, 3600, end_ts=now_ts)
    w_s24h, _ = C.contiguous_window(b_h1_closed, 24, 3600, end_ts=now_ts)
    w_s7d, _ = C.contiguous_window(b_h1_closed, 168, 3600, end_ts=now_ts)
    w_s30d, _ = C.contiguous_window(b_d1_closed, 30, 86400, end_ts=now_ts)
    cvd_1h = C.spot_cvd(w_s1h, 1) if w_s1h else None
    cvd_4h = C.spot_cvd(w_s4h, 4) if w_s4h else None
    cvd_24h = C.spot_cvd(w_s24h, 24) if w_s24h else None
    cvd_7d = C.spot_cvd(w_s7d, 168) if w_s7d else None
    cvd_30d = C.spot_cvd(w_s30d, 30) if w_s30d else None
    tbr = net_1d = None
    if any(x is not None for x in (cvd_1h, cvd_4h, cvd_24h, cvd_7d, cvd_30d)):
        s2_stamp = max(s2_stamp, (b_h1_closed[-1][0] if b_h1_closed else 0))
        parts = []
        if cvd_1h is not None:
            parts.append(f"1H {fmt_signed(cvd_1h, 0, ' BTC')}")
        if cvd_4h is not None:
            parts.append(f"4H {fmt_signed(cvd_4h, 0, ' BTC')}")
        if cvd_24h is not None:
            parts.append(f"24H {fmt_signed(cvd_24h, 0, ' BTC')}")
        if cvd_7d is not None:
            parts.append(f"7D {fmt_signed(cvd_7d, 0, ' BTC')}")
        if cvd_30d is not None:
            parts.append(f"30D {fmt_signed(cvd_30d, 0, ' BTC')}")
        s2_lines.append("- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): " + " · ".join(parts))
        if b_d1_closed and b_d1_closed[-1][5] > 0 and b_d1_closed[-1][7] > 0:
            tbr = b_d1_closed[-1][7] / b_d1_closed[-1][5] * 100.0
            net_1d = 2.0 * b_d1_closed[-1][7] - b_d1_closed[-1][5]
            s2_lines.append(f"- Last closed 1D Spot Taker Buy Ratio (Binance): {tbr:.2f}% (net {fmt_signed(net_1d, 0, ' BTC')} on {ymd(b_d1_closed[-1][0])})")
    else:
        s2_lines.append("- Executed Spot CVD: UNAVAILABLE — Binance Vision taker-buy volume series missing")

    # Visible L2 Order-Book Depth & Imbalance (STRICTLY visible resting book, NOT liquidation estimates)
    m_l2 = None
    if books_ex.get("bands"):
        v_list = "+".join(books_ex.get("venues") or [])
        bands = books_ex["bands"]
        b_parts = []
        m_bands = {}
        for pct in (0.5, 1.0, 2.0):
            bd = bands[pct]
            cov_v = bd.get("covered_venues")
            uncov_v = bd.get("uncovered_venues") or []
            if bd.get("bid_btc") is not None and bd.get("ask_btc") is not None and bd.get("imb_pct") is not None:
                b_parts.append(
                    f"±{pct:.1f}%: bid {bd['bid_btc']:,.0f} vs ask {bd['ask_btc']:,.0f} BTC (imbalance {fmt_signed(bd['imb_pct'], 1, '%')})"
                )
            else:
                b_parts.append(f"±{pct:.1f}%: UNAVAILABLE — venue book depth short of band edge")
            m_bands[f"{pct:.1f}"] = {
                "bid_btc": _num(bd.get("bid_btc"), 3),
                "ask_btc": _num(bd.get("ask_btc"), 3),
                "imb_pct": _num(bd.get("imb_pct"), 2),
                "covered_venues": list(cov_v) if cov_v is not None else list(books_ex.get("venues") or []),
                "uncovered_venues": list(uncov_v),
                "coverage": bd.get("per_venue_coverage"),
            }
        ep_used = books_ex.get("okx_endpoint_used")
        ep_s = f" [okx:{ep_used}]" if ep_used else ""
        s2_lines.append(f"- Visible L2 Order-Book Depth ({v_list}{ep_s} REST snapshot — visible resting book only): " + " | ".join(b_parts))
        tb = books_ex.get("top_bid_wall")
        ta = books_ex.get("top_ask_wall")
        if tb and ta:
            s2_lines.append(
                f"- Largest visible resting levels within ±3%: bid ${tb[0]:,.0f} ({tb[1]:,.1f} BTC on {tb[2]}) · "
                f"ask ${ta[0]:,.0f} ({ta[1]:,.1f} BTC on {ta[2]})"
            )
        m_l2 = {
            "venues": list(books_ex.get("venues") or []),
            "okx_endpoint_used": ep_used,
            "bands": m_bands,
            "top_bid_wall": {"price": _num(tb[0], 2), "btc": _num(tb[1], 3), "venue": tb[2]} if tb else None,
            "top_ask_wall": {"price": _num(ta[0], 2), "btc": _num(ta[1], 3), "venue": ta[2]} if ta else None,
            "order_book_dynamics": {
                "status": "UNAVAILABLE",
                "reason": "stateless REST snapshot only; persistence, cancellations, and replenishment require a 24/7 WebSocket recorder",
            },
        }
    else:
        s2_lines.append("- Visible L2 Order-Book Depth: UNAVAILABLE — exchange book snapshots failed")

    st2, ah2 = _section_status("spot_flow", s2_stamp, bool(s2_lines), now_ts)
    sections_meta.append({"id": "spot_flow", "title": "2 SPOT FLOW & BOOK · executed + L2", "stamp": s2_stamp, "age_h": ah2, "status": st2})
    md_sections.append(("## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books", s2_lines))

    m_spot_flow = {
        "ts": int(s2_stamp) if s2_stamp else None,
        "venues": {k: _num(v, 2) for k, v in sorted(prices.items())} if prices else {},
        "live_spot_ref": _num(live_spot_ref, 2),
        "venue_spread_pct": _num(spread_pct, 4),
        "venues_agree": agree_bool,
        "coinbase_premium_usd": _num(prem_usd, 2),
        "coinbase_premium_bps": _num(cb_prem_bps, 2),
        "coinbase_premium_24h_avg_bps": _num(cb_24h_avg, 2),
        "coinbase_premium_7d_avg_bps": _num(cb_7d_avg, 2),
        "coinbase_premium_24h_samples": cb_24h_n if prices and cb_prem_bps is not None else 0,
        "coinbase_premium_7d_samples": cb_7d_n if prices and cb_prem_bps is not None else 0,
        "coinbase_premium_rolling_method": cb_roll_method,
        "spot_cvd_btc": {
            "1h": _num(cvd_1h, 2),
            "4h": _num(cvd_4h, 2),
            "24h": _num(cvd_24h, 2),
            "7d": _num(cvd_7d, 2),
            "30d": _num(cvd_30d, 2),
        },
        "spot_cvd_venue": "binance",
        "last_1d_taker_buy_ratio_pct": _num(tbr, 2),
        "last_1d_net_taker_btc": _num(net_1d, 2),
        "l2_order_book": m_l2,
    }

    # ------------------------------------------------------------ 3. DERIVATIVES & POSITIONING
    s3_lines = []
    okx_ex = extras.get("okx-derivs") or {}
    der_ex = extras.get("deribit-derivs") or {}
    cmc_ex = extras.get("cmc") or {}
    cg_ex = extras.get("coinglass-btc") or {}
    s3_stamp = max(okx_ex.get("ts") or 0, der_ex.get("ts") or 0, cmc_ex.get("ts") or 0)

    # Multi-venue funding (explicitly noting forecast vs settled on OKX)
    f_parts = []
    if okx_ex.get("funding_pct") is not None:
        fr = okx_ex["funding_pct"]
        stl_note = ""
        if okx_ex.get("funding_last_settled_8h_pct") is not None:
            stl_note = f", last settled {fmt_signed(okx_ex['funding_last_settled_8h_pct'], 4, '%')}"
        f_parts.append(f"OKX {fmt_signed(fr, 4, '%')} forecast (ann {fmt_signed(fr * 3 * 365, 1, '%')}{stl_note})")
    if der_ex.get("perp_funding_8h_pct") is not None:
        dfr = der_ex["perp_funding_8h_pct"]
        f_parts.append(f"Deribit {fmt_signed(dfr, 4, '%')} (ann {fmt_signed(dfr * 3 * 365, 1, '%')})")
    if cg_ex.get("btc_funding_8h_pct") is not None:
        cgf = cg_ex["btc_funding_8h_pct"]
        cga = cg_ex.get("btc_funding_ann_pct")
        ann_s = f" (ann {fmt_signed(cga, 1, '%')})" if cga is not None else ""
        f_parts.append(f"CoinGlass BTC-only avg {fmt_signed(cgf, 4, '%')}{ann_s}")
    if cmc_ex.get("cmc_funding_avg_pct") is not None:
        f_parts.append(f"CMC all-crypto avg (mcap >= $50M) {fmt_signed(cmc_ex['cmc_funding_avg_pct'], 4, '%')}")
    if f_parts:
        s3_lines.append("- Funding rate (8h): " + " · ".join(f_parts))
    else:
        s3_lines.append("- Funding rate (8h): UNAVAILABLE — venue funding endpoints failed")

    # OKX funding percentile against rolling 270 settled 8h intervals (exact 90 days)
    okx_f_hist = S.series(con, "funding", "venue", "okx", "rate_pct", limit=270)
    pct_f = None
    if okx_f_hist:
        cur_f = okx_ex.get("funding_pct", okx_f_hist[-1][1])
        if len(okx_f_hist) >= 90:
            pct_f = C.percentile_of(okx_f_hist, cur_f, min_points=30)
            s3_lines.append(f"- OKX funding percentile: {pct_f:.1f}/100 ({len(okx_f_hist)} settled 8h intervals = {len(okx_f_hist)/3:.1f} days)")
        else:
            s3_lines.append(f"- OKX funding percentile: INSUFFICIENT HISTORY — {len(okx_f_hist)} samples in store, need 90")

    # Multi-venue OI + 4H/24H OI Delta
    oi_parts = []
    if okx_ex.get("oi_btc") is not None:
        oi_parts.append(f"OKX {okx_ex['oi_btc']:,.0f} BTC ({fmt_usd(okx_ex['oi_usd'])})")
    if der_ex.get("perp_oi_usd") is not None:
        oi_parts.append(f"Deribit {der_ex['perp_oi_btc']:,.0f} BTC ({fmt_usd(der_ex['perp_oi_usd'])})")
    if oi_parts:
        s3_lines.append("- Perpetual Open Interest: " + " · ".join(oi_parts))
    if cg_ex.get("global_oi_usd") is not None:
        cg_oi_details = []
        if cg_ex.get("global_oi_24h_pct") is not None:
            cg_oi_details.append(f"24H {fmt_signed(cg_ex['global_oi_24h_pct'], 2, '%')}")
        if cg_ex.get("oi_mcap_pctl") is not None:
            cg_oi_details.append(f"OI/MCap 1Y pctl {cg_ex['oi_mcap_pctl']:.1f}")
        if cg_ex.get("fut_spot_vol_ratio") is not None:
            cg_oi_details.append(f"Fut/Spot vol {cg_ex['fut_spot_vol_ratio']:.2f}x")
        det_s = f" ({' · '.join(cg_oi_details)})" if cg_oi_details else ""
        s3_lines.append(f"- Global BTC Futures OI (CoinGlass all-venues): {fmt_usd(cg_ex['global_oi_usd'])}{det_s}")
    if (
        cg_ex.get("global_spot_net_24h_usd") is not None
        or cg_ex.get("global_fut_net_24h_usd") is not None
        or cg_ex.get("global_taker_buy_pct") is not None
    ):
        gf_parts = []
        if cg_ex.get("global_spot_net_24h_usd") is not None:
            gf_parts.append(f"Spot {fmt_signed_usd(cg_ex['global_spot_net_24h_usd'], 1)}")
        if cg_ex.get("global_fut_net_24h_usd") is not None:
            gf_parts.append(f"Futures {fmt_signed_usd(cg_ex['global_fut_net_24h_usd'], 1)}")
        if cg_ex.get("global_taker_buy_pct") is not None:
            gf_parts.append(f"Taker Buy {cg_ex['global_taker_buy_pct']:.1f}%")
        s3_lines.append("- Global 24H Venue Netflow (CoinGlass BTC): " + " · ".join(gf_parts))
    if okx_ex.get("oi_4h_delta_btc") is not None or okx_ex.get("oi_24h_delta_btc") is not None:
        d_parts = []
        if okx_ex.get("oi_4h_delta_btc") is not None:
            d_parts.append(f"4H {fmt_signed(okx_ex['oi_4h_delta_btc'], 0, ' BTC')} ({fmt_signed(okx_ex['oi_4h_delta_pct'], 2, '%')})")
        if okx_ex.get("oi_24h_delta_btc") is not None:
            d_parts.append(f"24H {fmt_signed(okx_ex['oi_24h_delta_btc'], 0, ' BTC')} ({fmt_signed(okx_ex['oi_24h_delta_pct'], 2, '%')})")
        s3_lines.append("- OKX OI change (settled 4H marks): " + " · ".join(d_parts))

    # Perp basis
    b_parts = []
    if okx_ex.get("basis_pct") is not None:
        b_parts.append(f"OKX perp vs OKX spot {fmt_signed(okx_ex['basis_pct'], 3, '%')} (perp ${okx_ex['perp_px']:,.2f})")
    if der_ex.get("perp_basis_pct") is not None:
        b_parts.append(f"Deribit perp vs index {fmt_signed(der_ex['perp_basis_pct'], 3, '%')}")
    if b_parts:
        s3_lines.append("- Perp basis: " + " · ".join(b_parts))

    # Perp CVD (OKX strictly closed, contiguous 1H and 1D bars, BTC)
    pt_1h_raw = [r for r in S.get_perp_taker(con, "okx", "BTC-USDT-SWAP", "1H") if r[0] + 3600 <= now_ts]
    pt_1d_raw = [r for r in S.get_perp_taker(con, "okx", "BTC-USDT-SWAP", "1D") if r[0] + 86400 <= now_ts]
    w_p1h, _ = C.contiguous_window(pt_1h_raw, 1, 3600, end_ts=now_ts)
    w_p4h, _ = C.contiguous_window(pt_1h_raw, 4, 3600, end_ts=now_ts)
    w_p24h, _ = C.contiguous_window(pt_1h_raw, 24, 3600, end_ts=now_ts)
    w_p7d, _ = C.contiguous_window(pt_1d_raw, 7, 86400, end_ts=now_ts)
    w_p30d, _ = C.contiguous_window(pt_1d_raw, 30, 86400, end_ts=now_ts)
    p1h = sum(b - s for _, s, b in w_p1h) if w_p1h else None
    p4h = sum(b - s for _, s, b in w_p4h) if w_p4h else None
    p24h = sum(b - s for _, s, b in w_p24h) if w_p24h else None
    p7 = sum(b - s for _, s, b in w_p7d) if w_p7d else None
    p30 = sum(b - s for _, s, b in w_p30d) if w_p30d else None
    p_parts = []
    if p1h is not None:
        p_parts.append(f"1H {fmt_signed(p1h, 0, ' BTC')}")
    if p4h is not None:
        p_parts.append(f"4H {fmt_signed(p4h, 0, ' BTC')}")
    if p24h is not None:
        p_parts.append(f"24H {fmt_signed(p24h, 0, ' BTC')}")
    if p7 is not None:
        p_parts.append(f"7D {fmt_signed(p7, 0, ' BTC')}")
    if p30 is not None:
        p_parts.append(f"30D {fmt_signed(p30, 0, ' BTC')}")
    if p_parts:
        s3_lines.append("- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1H/1D bars): " + " · ".join(p_parts))

    # Top-trader L/S ratio
    if okx_ex.get("top_ls_ratio") is not None:
        s3_lines.append(f"- OKX top-trader L/S account ratio (4H): {okx_ex['top_ls_ratio']:.2f} ({okx_ex['top_long_pct']:.1f}% long accounts)")

    # Deribit Options & DVOL
    var_prem = None
    if der_ex.get("dvol") is not None:
        rv30_cur = C.realized_vol([b[4] for b in d1], 30) if d1 else None
        if rv30_cur is not None:
            var_prem = der_ex["dvol"] - rv30_cur
        vp_s = f" · IV−RV30 spread (DVOL − RV30d) {fmt_signed(var_prem, 2, ' vol pts')}" if var_prem is not None else ""
        pct_s = f" ({der_ex['dvol_pct_240d']:.1f}/100 of {der_ex.get('dvol_n', 240)}d)" if der_ex.get("dvol_pct_240d") is not None else ""
        dvol_ts_s = f" [current-day snapshot @ {ymd_hm(der_ex['ts'])}]" if der_ex.get("ts") else ""
        s3_lines.append(f"- Deribit DVOL (30d implied vol{dvol_ts_s}): {der_ex['dvol']:.2f}%{pct_s}{vp_s}")
    if der_ex.get("atm_iv") is not None:
        dte_s = f" · {der_ex['dte']:.1f} DTE" if der_ex.get("dte") is not None else ""
        if der_ex.get("skew_put_strike") and der_ex.get("skew_call_strike"):
            skew_txt = (
                f"25d approx skew (P ${der_ex['skew_put_strike']:,.0f} [OI {der_ex.get('skew_put_oi', 0):,.0f}] − "
                f"C ${der_ex['skew_call_strike']:,.0f} [OI {der_ex.get('skew_call_oi', 0):,.0f}]): "
                f"{fmt_signed(der_ex['wing_skew'], 1, ' vol pts')}"
            )
        else:
            skew_txt = f"wing IV spread (0.75x put − 1.25x call): {fmt_signed(der_ex['wing_skew'], 1, ' vol pts')}"
        s3_lines.append(
            f"- Deribit options ({der_ex.get('expiry', '?')}{dte_s}, >=7 DTE target): ATM IV {der_ex['atm_iv']:.1f}% · "
            f"{skew_txt} · total option OI {der_ex['oi_contracts']:,.0f} contracts"
        )
        opt_extra_parts = []
        if der_ex.get("put_call_oi_ratio") is not None:
            opt_extra_parts.append(f"Put/Call OI ratio {der_ex['put_call_oi_ratio']:.3f}")
        if der_ex.get("max_pain_usd") is not None:
            opt_extra_parts.append(f"max pain ${der_ex['max_pain_usd']:,.0f} ({der_ex.get('max_pain_expiry', '?')})")
        if opt_extra_parts:
            s3_lines.append("- Deribit options positioning (DERIVED from live book summary): " + " · ".join(opt_extra_parts))
    if der_ex.get("upcoming_expiries"):
        up_s = " · ".join(f"{ex} ({dte:.1f}d): {oi:,d}" for ex, dte, oi in der_ex["upcoming_expiries"])
        lg = der_ex.get("largest_expiry")
        lg_s = f" | largest overall: {lg[0]} ({lg[1]:.1f}d, {lg[2]:,d} contracts)" if lg and lg[1] is not None else ""
        s3_lines.append(f"- Upcoming Deribit option expiries (next 14D OI contracts): {up_s}{lg_s}")
    if der_ex.get("per_expiry"):
        pe_s = " · ".join(
            f"{p['expiry']}({p['dte']:.1f}d): OI {p['total_oi_contracts']:,.0f}, P/C {p['put_call_oi_ratio']:.2f}, MP ${p['max_pain_usd']:,.0f}"
            for p in der_ex["per_expiry"][:4]
            if p.get("put_call_oi_ratio") is not None and p.get("max_pain_usd") is not None
        )
        if pe_s:
            s3_lines.append(f"- Per-expiry Deribit summary (target vs largest kept separate): {pe_s}")

    # Liquidations (CoinGlass BTC-only all-venues + CMC market-wide estimate, separate from visible L2 book)
    if cg_ex.get("btc_liq_total_24h_usd") is not None and cg_ex["btc_liq_total_24h_usd"] > 0:
        ct = cg_ex["btc_liq_total_24h_usd"]
        cl = cg_ex.get("btc_liq_longs_24h_usd") or 0.0
        cs = cg_ex.get("btc_liq_shorts_24h_usd") or 0.0
        s3_lines.append(
            f"- BTC-Only Liquidations 24H (CoinGlass all-venues): {fmt_usd(ct, 1)} "
            f"(longs {fmt_usd(cl, 1)} / {cl / ct * 100.0:.0f}% · shorts {fmt_usd(cs, 1)})"
        )
    if cmc_ex.get("liq_total") is not None and cmc_ex["liq_total"] > 0:
        lt = cmc_ex["liq_total"]
        ll = cmc_ex.get("liq_longs", 0.0)
        ls = cmc_ex.get("liq_shorts", 0.0)
        lchg = cmc_ex.get("liq_chg_24h", 0.0)
        s3_lines.append(
            f"- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): {fmt_usd(lt, 1)} "
            f"(longs {fmt_usd(ll, 1)} / {ll / lt * 100.0:.0f}% · shorts {fmt_usd(ls, 1)} · 24H {fmt_signed(lchg, 1, '%')})"
        )
    else:
        s3_lines.append("- All-Crypto Liquidations 24H: UNAVAILABLE — CMC summary endpoint failed")

    if cmc_ex.get("liq_est_above_24h") or cmc_ex.get("liq_est_below_24h"):
        parts = []
        if cmc_ex.get("liq_est_above_24h"):
            parts.append(f"24H shorts cluster ~${cmc_ex['liq_est_above_24h']:,.0f}")
        if cmc_ex.get("liq_est_below_24h"):
            parts.append(f"24H longs cluster ~${cmc_ex['liq_est_below_24h']:,.0f}")
        if cmc_ex.get("liq_est_magnet_7d"):
            parts.append(f"7D magnet ~${cmc_ex['liq_est_magnet_7d']:,.0f}")
        if cmc_ex.get("liq_est_above_share_pct") is not None:
            parts.append(f"{cmc_ex['liq_est_above_share_pct']:.1f}% above spot")
        s3_lines.append("- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): " + " · ".join(parts))

    st3, ah3 = _section_status("derivs", s3_stamp, bool(s3_lines), now_ts)
    sections_meta.append({"id": "derivs", "title": "3 DERIVS · OKX + Deribit + CMC + CoinGlass", "stamp": s3_stamp, "age_h": ah3, "status": st3})
    md_sections.append(("## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC + CoinGlass", s3_lines))

    lg_raw = der_ex.get("largest_expiry")
    m_derivs = {
        "ts": int(s3_stamp) if s3_stamp else None,
        "funding_8h_pct": {
            "okx": _num(okx_ex.get("funding_pct"), 6),
            "deribit": _num(der_ex.get("perp_funding_8h_pct"), 6),
            "coinglass_btc_avg": _num(cg_ex.get("btc_funding_8h_pct"), 6),
            "cmc_avg": _num(cmc_ex.get("cmc_funding_avg_pct"), 6),
            "cmc_avg_scope": "all_crypto_mcap_gte_50m",
        },
        "okx_funding_percentile_90d": _num(pct_f, 1),
        "okx_funding_samples": len(okx_f_hist),
        "okx_funding_forecast_8h_pct": _num(okx_ex.get("funding_forecast_8h_pct"), 6),
        "okx_funding_interval_verified": okx_ex.get("funding_interval_verified"),
        "okx_funding_last_settled_8h_pct": _num(okx_ex.get("funding_last_settled_8h_pct"), 6),
        "okx_funding_last_settled_ts": int(okx_ex["funding_last_settled_ts"]) if okx_ex.get("funding_last_settled_ts") else None,
        "okx_funding_settled_consecutive_n": okx_ex.get("funding_settled_consecutive_n"),
        "okx_funding_settled_conflicts": okx_ex.get("funding_settled_conflicts"),
        "open_interest": {
            "okx_btc": _num(okx_ex.get("oi_btc"), 3),
            "okx_usd": _num(okx_ex.get("oi_usd"), 2),
            "deribit_btc": _num(der_ex.get("perp_oi_btc"), 3),
            "deribit_usd": _num(der_ex.get("perp_oi_usd"), 2),
            "coinglass_global_usd": _num(cg_ex.get("global_oi_usd"), 2),
            "coinglass_global_24h_pct": _num(cg_ex.get("global_oi_24h_pct"), 4),
            "coinglass_oi_mcap_pctl": _num(cg_ex.get("oi_mcap_pctl"), 2),
            "okx_4h_delta_btc": _num(okx_ex.get("oi_4h_delta_btc"), 3),
            "okx_4h_delta_pct": _num(okx_ex.get("oi_4h_delta_pct"), 3),
            "okx_24h_delta_btc": _num(okx_ex.get("oi_24h_delta_btc"), 3),
            "okx_24h_delta_pct": _num(okx_ex.get("oi_24h_delta_pct"), 3),
        },
        "basis_pct": {
            "okx": _num(okx_ex.get("basis_pct"), 4),
            "deribit": _num(der_ex.get("perp_basis_pct"), 4),
        },
        "okx_perp_price": _num(okx_ex.get("perp_px"), 2),
        "perp_cvd_btc": {
            "1h": _num(p1h, 2),
            "4h": _num(p4h, 2),
            "24h": _num(p24h, 2),
            "7d": _num(p7, 2),
            "30d": _num(p30, 2),
        },
        "okx_top_trader": (
            {"ls_ratio": _num(okx_ex.get("top_ls_ratio"), 3), "long_pct": _num(okx_ex.get("top_long_pct"), 2)}
            if okx_ex.get("top_ls_ratio") is not None
            else None
        ),
        "options": {
            "dvol": _num(der_ex.get("dvol"), 2),
            "dvol_percentile": _num(der_ex.get("dvol_pct_240d"), 1),
            "dvol_window_days": der_ex.get("dvol_n") if der_ex.get("dvol") is not None else None,
            "variance_premium": _num(var_prem, 2),
            "iv_rv_spread_vol_pts": _num(var_prem, 2),
            "iv_rv_spread_units": "vol_pts",
            "target_expiry": der_ex.get("expiry"),
            "dte": _num(der_ex.get("dte"), 1),
            "atm_iv": _num(der_ex.get("atm_iv"), 2),
            "wing_skew": _num(der_ex.get("wing_skew"), 2),
            "skew_method": der_ex.get("skew_method"),
            "skew_put_strike": _num(der_ex.get("skew_put_strike"), 2),
            "skew_put_iv": _num(der_ex.get("skew_put_iv"), 2),
            "skew_put_oi": _num(der_ex.get("skew_put_oi"), 1),
            "skew_call_strike": _num(der_ex.get("skew_call_strike"), 2),
            "skew_call_iv": _num(der_ex.get("skew_call_iv"), 2),
            "skew_call_oi": _num(der_ex.get("skew_call_oi"), 1),
            "total_oi_contracts": _num(der_ex.get("oi_contracts"), 0),
            "put_call_oi_ratio": _num(der_ex.get("put_call_oi_ratio"), 3),
            "total_put_oi_contracts": _num(der_ex.get("total_put_oi_contracts"), 0),
            "total_call_oi_contracts": _num(der_ex.get("total_call_oi_contracts"), 0),
            "max_pain_usd": _num(der_ex.get("max_pain_usd"), 2),
            "max_pain_expiry": der_ex.get("max_pain_expiry"),
            "upcoming_expiries": [
                {"expiry": ex, "dte": _num(dte, 1), "oi_contracts": int(oi)}
                for ex, dte, oi in (der_ex.get("upcoming_expiries") or [])
            ],
            "largest_expiry": (
                {"expiry": lg_raw[0], "dte": _num(lg_raw[1], 1), "oi_contracts": int(lg_raw[2])}
                if lg_raw and lg_raw[1] is not None
                else None
            ),
            "per_expiry": der_ex.get("per_expiry") or [],
        },
        "liquidations_estimated_cmc": {
            "scope": "all_crypto",
            "scope_per_field": {
                "total_24h_usd": "all_crypto",
                "longs_24h_usd": "all_crypto",
                "shorts_24h_usd": "all_crypto",
                "change_24h_pct": "all_crypto",
                "shorts_cluster_24h": "btc_model_estimate",
                "longs_cluster_24h": "btc_model_estimate",
                "magnet_7d": "btc_model_estimate",
                "above_share_pct": "btc_model_estimate",
            },
            "btc_model_map_horizons_unavailable": ["30d"],
            "total_24h_usd": _num(cmc_ex.get("liq_total"), 2) if cmc_ex.get("liq_total") and cmc_ex["liq_total"] > 0 else None,
            "longs_24h_usd": _num(cmc_ex.get("liq_longs"), 2) if cmc_ex.get("liq_total") and cmc_ex["liq_total"] > 0 else None,
            "shorts_24h_usd": _num(cmc_ex.get("liq_shorts"), 2) if cmc_ex.get("liq_total") and cmc_ex["liq_total"] > 0 else None,
            "change_24h_pct": _num(cmc_ex.get("liq_chg_24h"), 2) if cmc_ex.get("liq_total") and cmc_ex["liq_total"] > 0 else None,
            "shorts_cluster_24h": _num(cmc_ex.get("liq_est_above_24h"), 2),
            "longs_cluster_24h": _num(cmc_ex.get("liq_est_below_24h"), 2),
            "magnet_7d": _num(cmc_ex.get("liq_est_magnet_7d"), 2),
            "above_share_pct": _num(cmc_ex.get("liq_est_above_share_pct"), 2),
        },
        "coinglass_btc_global": (
            {
                "source": "coinglass",
                "scope": "btc_all_venues",
                "ts": int(cg_ex["ts"]) if cg_ex.get("ts") else None,
                "global_oi_usd": _num(cg_ex.get("global_oi_usd"), 2),
                "global_oi_24h_pct": _num(cg_ex.get("global_oi_24h_pct"), 4),
                "oi_mcap_pctl": _num(cg_ex.get("oi_mcap_pctl"), 2),
                "btc_funding_8h_pct": _num(cg_ex.get("btc_funding_8h_pct"), 6),
                "btc_funding_ann_pct": _num(cg_ex.get("btc_funding_ann_pct"), 4),
                "btc_liq_total_24h_usd": _num(cg_ex.get("btc_liq_total_24h_usd"), 2),
                "btc_liq_longs_24h_usd": _num(cg_ex.get("btc_liq_longs_24h_usd"), 2),
                "btc_liq_shorts_24h_usd": _num(cg_ex.get("btc_liq_shorts_24h_usd"), 2),
                "btc_liq_short_share_pct": _num(cg_ex.get("btc_liq_short_share_pct"), 2),
                "fut_spot_vol_ratio": _num(cg_ex.get("fut_spot_vol_ratio"), 2),
                "global_spot_net_24h_usd": _num(cg_ex.get("global_spot_net_24h_usd"), 2),
                "global_fut_net_24h_usd": _num(cg_ex.get("global_fut_net_24h_usd"), 2),
                "global_taker_buy_pct": _num(cg_ex.get("global_taker_buy_pct"), 2),
            }
            if cg_ex.get("global_oi_usd") is not None or cg_ex.get("btc_liq_total_24h_usd") is not None
            else None
        ),
    }

    # ------------------------------------------------------------ 4. ON-CHAIN & VALUATION
    s4_lines = []
    cm_price = S.series(con, "onchain", "metric", "PriceUSD", "value")
    cm_mvrv = S.series(con, "onchain", "metric", "CapMVRVCur", "value")
    cm_adr = S.series(con, "onchain", "metric", "AdrActCnt", "value")
    cm_iss = S.series(con, "onchain", "metric", "IssTotUSD", "value")
    cm_stamps = [s[-1][0] for s in (cm_price, cm_mvrv, cm_adr, cm_iss) if s]
    s4_stamp = min(cm_stamps) if cm_stamps else 0

    p30 = m30 = rp = rp_mult = live_rp_mult = live_rp_pct = rp_ts = rp_input_price = rp_input_mvrv = a30 = i30 = None
    if cm_price:
        p30 = C.pct_change(cm_price, 30)
        s4_lines.append(f"- Price (CoinMetrics 1D, as of {ymd(cm_price[-1][0])}): ${cm_price[-1][1]:,.2f}" + (f" · 30d {fmt_signed(p30, 1, '%')}" if p30 is not None else ""))
    if cm_mvrv:
        m30 = C.pct_change(cm_mvrv, 30)
        s4_lines.append(f"- MVRV (CoinMetrics, as of {ymd(cm_mvrv[-1][0])}): {cm_mvrv[-1][1]:.3f}" + (f" · 30d {fmt_signed(m30, 1, '%')}" if m30 is not None else ""))
    if cm_price and cm_mvrv:
        price_by_ts = dict(cm_price)
        mvrv_by_ts = dict(cm_mvrv)
        common_ts = sorted(set(price_by_ts) & set(mvrv_by_ts))
        if common_ts and mvrv_by_ts[common_ts[-1]] > 0:
            rp_ts = common_ts[-1]
            rp_input_price = price_by_ts[rp_ts]
            rp_input_mvrv = mvrv_by_ts[rp_ts]
            rp = rp_input_price / rp_input_mvrv
            rp_mult = rp_input_price / rp
            s4_lines.append(
                f"- Realised price: ${rp:,.2f} (DERIVED: {ymd(rp_ts)} CoinMetrics close ${rp_input_price:,.2f} / MVRV {rp_input_mvrv:.4f} — realised cap itself is not in free tier)"
            )
            if live_spot_ref and rp > 0:
                live_rp_mult = live_spot_ref / rp
                live_rp_pct = (live_spot_ref / rp - 1.0) * 100.0
                s4_lines.append(f"- Live spot / derived realised: {live_rp_mult:.2f}x ({fmt_signed(live_rp_pct, 2, '%')}) (vs {ymd(rp_ts)} derived realised ${rp:,.2f})")
            else:
                s4_lines.append(f"- Price / derived realised: {rp_mult:.2f}x (same-day {ymd(rp_ts)} basis)")
    if cm_adr:
        a30 = C.pct_change(cm_adr, 30)
        s4_lines.append(f"- Active addresses: {cm_adr[-1][1]:,.0f}" + (f" · 30d {fmt_signed(a30, 1, '%')}" if a30 is not None else ""))
    if cm_iss:
        i30 = C.pct_change(cm_iss, 30)
        s4_lines.append(f"- Issuance to miners (USD): {fmt_usd(cm_iss[-1][1], 1)}" + (f" · 30d {fmt_signed(i30, 1, '%')}" if i30 is not None else ""))

    # Algoros own-node single-ledger daily suite (SOPR + STH cost basis + MVRV-Z; live extras first, DB fallback for --rebuild)
    alg_ex = extras.get("algoros-sopr") or {}
    alg_sopr_keys = (
        ("sopr", "SOPR", "AlgorosSOPR"),
        ("asopr", "aSOPR", "AlgorosASOPR"),
        ("sth_sopr", "STH-SOPR", "AlgorosSTHSOPR"),
        ("lth_sopr", "LTH-SOPR", "AlgorosLTHSOPR"),
    )
    alg_other_keys = (
        ("sth_realized_price", "AlgorosSTHRealizedPrice"),
        ("mvrv_z_score", "AlgorosMVRVZ"),
    )
    all_alg_keys = [(k, dbm) for k, _, dbm in alg_sopr_keys] + list(alg_other_keys)
    alg_vals = {k: alg_ex.get(k) for k, _ in all_alg_keys}
    sopr_ts = alg_ex.get("as_of_ts") or alg_ex.get("ts")
    if any(alg_vals.get(k) is None for k, _ in all_alg_keys) or not sopr_ts:
        db_sopr_ts = 0
        for k, dbm in all_alg_keys:
            rows = S.series(con, "onchain", "metric", dbm, "value", limit=1)
            if rows:
                if alg_vals.get(k) is None:
                    alg_vals[k] = rows[-1][1]
                db_sopr_ts = max(db_sopr_ts, rows[-1][0])
        if not sopr_ts:
            sopr_ts = db_sopr_ts

    alg_fresh = bool(sopr_ts) and int(sopr_ts) <= now_ts + 300 and (now_ts - int(sopr_ts)) <= 72 * 3600
    sopr_fresh = alg_fresh and alg_vals.get("sopr") is not None
    if sopr_fresh:
        sopr_parts = [f"{lbl} {alg_vals[k]:.3f}" for k, lbl, _ in alg_sopr_keys if alg_vals.get(k) is not None]
        s4_lines.append(
            f"- SOPR suite (Algoros own-node current-day snapshot, single ledger, as of {ymd_hm(sopr_ts)}): " + " · ".join(sopr_parts)
        )
        gaps_list = ["exchange_netflow"]
        flags[2] = "SOPR suite (SOPR/aSOPR/STH/LTH) uses Algoros single-ledger daily node; exchange netflow remains UNAVAILABLE — paid on-chain tier only"
    else:
        s4_lines.append("- SOPR / STH-SOPR: UNAVAILABLE — Algoros daily SOPR page unreachable or stale (>72h)")
        gaps_list = ["sopr", "sth_sopr", "exchange_netflow"]

    sth_rp = alg_vals.get("sth_realized_price") if alg_fresh else None
    mvrv_z = alg_vals.get("mvrv_z_score") if alg_fresh else None
    if sth_rp is not None:
        dist_s = f" (live spot {fmt_signed((live_spot_ref / sth_rp - 1.0) * 100.0, 1, '%')} vs basis)" if live_spot_ref and sth_rp > 0 else ""
        s4_lines.append(f"- STH Cost Basis / Realized Price (Algoros current-day snapshot, as of {ymd_hm(sopr_ts)}): ${sth_rp:,.0f}{dist_s}")
    if mvrv_z is not None:
        s4_lines.append(f"- MVRV Z-Score (Algoros current-day snapshot, as of {ymd_hm(sopr_ts)}): {mvrv_z:.2f}")

    if not sopr_fresh:
        for k, _, _ in alg_sopr_keys:
            alg_vals[k] = None
        if not alg_fresh:
            sopr_ts = None

    # Kote Charts on-chain metrics (live extras["kote"] first, SQLite fallback for --rebuild, freshness + range guard)
    kote_ex = extras.get("kote") or {}

    def _load_kote_val(ex_key, tbl, db_metric, lo=-1e18, hi=1e18):
        max_age_s = (120 if tbl == "macro" else 72) * 3600
        v = kote_ex.get(ex_key)
        ts_v = kote_ex.get(f"{ex_key}_ts") or kote_ex.get("ts")
        if v is not None and not (lo <= float(v) <= hi):
            v, ts_v = None, None
        if v is None or not ts_v:
            rows = S.series(con, tbl, "metric" if tbl == "onchain" else "series_id", db_metric, "value", limit=10)
            valid_rows = [(int(rt), float(rv)) for rt, rv in rows if rv is not None and lo <= float(rv) <= hi]
            if valid_rows:
                ts_v, v = valid_rows[-1]
        if v is not None and ts_v and int(ts_v) <= now_ts + 300 and (now_ts - int(ts_v)) <= max_age_s and lo <= float(v) <= hi:
            return float(v), int(ts_v)
        return None, None

    ex_net_btc, ex_net_ts = _load_kote_val("exNetBtc", "onchain", "KoteExNetBtc", -2_000_000.0, 2_000_000.0)
    whale_to_ex, whale_to_ex_ts = _load_kote_val("whaleToExBtc", "onchain", "KoteWhaleToExBtc", 0.0, 2_000_000.0)
    whale_ratio, whale_ratio_ts = _load_kote_val("whaleRatio", "onchain", "KoteWhaleRatio", 0.0, 1.0)
    kote_nupl, kote_nupl_ts = _load_kote_val("nupl", "onchain", "KoteNUPL", -5.0, 1.0)
    supply_profit_pct, supply_profit_ts = _load_kote_val("profitPct", "onchain", "KoteSupplyProfitPct", 0.0, 100.0)
    rp_2y_usd, rp_2y_ts = _load_kote_val("rp2yUsd", "onchain", "KoteRP2YUsd", 100.0, 5_000_000.0)
    kote_closed_stamps = [t for t in (ex_net_ts, whale_to_ex_ts, whale_ratio_ts, kote_nupl_ts, rp_2y_ts) if t]
    kote_daily_ts = min(kote_closed_stamps) if kote_closed_stamps else supply_profit_ts

    # B2: 7-day closed-UTC exchange netflow series from stored Kote history
    ex_net_rows = S.series(con, "onchain", "metric", "KoteExNetBtc", "value", limit=7)
    ex_net_series_7d = [{"ts": int(t), "date": ymd(t), "netflow_btc": _num(v, 2)} for t, v in ex_net_rows]
    ex_net_7d_sum = sum(v for _, v in ex_net_rows) if len(ex_net_rows) == 7 else None
    ex_net_meta = {
        "source": "kotecharts",
        "sign_convention": "positive = net inflow to exchanges; negative = net outflow from exchanges",
        "days_in_series": len(ex_net_series_7d),
        "reserves_status": "UNAVAILABLE — exchange reserve totals and inflow/outflow split require paid tier",
    }
    if ex_net_btc is not None:
        s7_txt = f" · 7D sum {fmt_signed(ex_net_7d_sum, 2, ' BTC')}" if ex_net_7d_sum is not None else f" · 7D series {len(ex_net_series_7d)}/7d stored"
        s4_lines.append(f"- Exchange netflow (Kote Charts closed UTC, as of {ymd(ex_net_ts)}): {fmt_signed(ex_net_btc, 2, ' BTC')}{s7_txt}")
        gaps_list = [g for g in gaps_list if g != "exchange_netflow"]
    else:
        s4_lines.append("- Exchange netflow: UNAVAILABLE — Kote Charts exchange-netflow missing or stale (>72h)")

    w_parts = []
    if whale_to_ex is not None:
        w_parts.append(f"Whale→Exchange {whale_to_ex:,.2f} BTC ({ymd(whale_to_ex_ts)})")
    if whale_ratio is not None:
        w_parts.append(f"Whale Ratio {whale_ratio:.3f} ({ymd(whale_ratio_ts)})")
    if w_parts:
        s4_lines.append("- Exchange whale flow (Kote Charts closed UTC): " + " · ".join(w_parts))
    else:
        s4_lines.append("- Exchange whale flow (Kote Charts): UNAVAILABLE — whale-to-exchange / whale-ratio missing or stale (>72h)")

    v_parts = []
    if kote_nupl is not None:
        v_parts.append(f"NUPL {kote_nupl:.3f} ({ymd(kote_nupl_ts)})")
    if supply_profit_pct is not None:
        v_parts.append(f"Supply in Profit {supply_profit_pct:.1f}% ({ymd(supply_profit_ts)})")
    if rp_2y_usd is not None:
        v_parts.append(f"2Y Realized Price ${rp_2y_usd:,.0f} ({ymd(rp_2y_ts)})")
    if v_parts:
        s4_lines.append("- Holder valuation (Kote Charts): " + " · ".join(v_parts))
    else:
        s4_lines.append("- Holder valuation (Kote Charts NUPL / Profit% / 2Y RP): UNAVAILABLE — Kote feeds missing or stale (>72h)")

    for gap_name, gap_val in (
        ("whale_to_exchange_btc", whale_to_ex),
        ("exchange_whale_ratio", whale_ratio),
        ("nupl", kote_nupl),
        ("supply_in_profit_pct", supply_profit_pct),
        ("rp_2y_usd", rp_2y_usd),
    ):
        if gap_val is None and gap_name not in gaps_list:
            gaps_list.append(gap_name)

    if cm_mvrv:
        s4_lines.append(f"- History in store: {len(cm_mvrv)} daily rows (CoinMetrics settles ~T-1 day)")

    st4, ah4 = _section_status("onchain", s4_stamp, bool(cm_mvrv), now_ts)
    sections_meta.append({"id": "onchain", "title": "4 ON-CHAIN · CoinMetrics + Algoros + Kote", "stamp": s4_stamp, "age_h": ah4, "status": st4})
    md_sections.append(("## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote", s4_lines))

    m_onchain = {
        "ts": int(s4_stamp) if s4_stamp else None,
        "coinmetrics_ts": int(s4_stamp) if s4_stamp else None,
        "price_ts": int(cm_price[-1][0]) if cm_price else None,
        "mvrv_ts": int(cm_mvrv[-1][0]) if cm_mvrv else None,
        "realised_price_ts": int(rp_ts) if rp_ts else None,
        "algoros_ts": int(sopr_ts) if alg_fresh and sopr_ts else None,
        "price_usd": _num(cm_price[-1][1], 2) if cm_price else None,
        "price_30d_pct": _num(p30, 2),
        "mvrv": _num(cm_mvrv[-1][1], 4) if cm_mvrv else None,
        "mvrv_30d_pct": _num(m30, 2),
        "mvrv_z_score": _num(mvrv_z, 2),
        "realised_price_derived_usd": _num(rp, 2),
        "realised_price_input_price_usd": _num(rp_input_price, 2),
        "realised_price_input_mvrv": _num(rp_input_mvrv, 4),
        "realised_price_formula": "coinmetrics_price_usd(t) / coinmetrics_mvrv(t)",
        "price_to_realised_basis_ts": int(rp_ts) if rp_ts else None,
        "price_to_realised_ratio": _num(rp_mult, 4),
        "live_spot_to_realised_ratio": _num(live_rp_mult, 4),
        "live_spot_vs_realised_pct": _num(live_rp_pct, 2),
        "sth_realized_price_usd": _num(sth_rp, 2),
        "active_addresses": _num(cm_adr[-1][1], 0) if cm_adr else None,
        "active_addresses_30d_pct": _num(a30, 2),
        "miner_issuance_usd": _num(cm_iss[-1][1], 2) if cm_iss else None,
        "miner_issuance_30d_pct": _num(i30, 2),
        "sopr": _num(alg_vals.get("sopr"), 4),
        "asopr": _num(alg_vals.get("asopr"), 4),
        "sth_sopr": _num(alg_vals.get("sth_sopr"), 4),
        "lth_sopr": _num(alg_vals.get("lth_sopr"), 4),
        "sopr_source": "algoros" if sopr_fresh else None,
        "sopr_ts": int(sopr_ts) if alg_fresh and sopr_ts else None,
        "exchange_netflow": _num(ex_net_btc, 2),
        "exchange_netflow_source": "kote" if ex_net_btc is not None else None,
        "exchange_netflow_ts": ex_net_ts,
        "exchange_netflow_series_7d": ex_net_series_7d,
        "exchange_netflow_7d_sum_btc": _num(ex_net_7d_sum, 2),
        "exchange_netflow_meta": ex_net_meta,
        "whale_to_exchange_btc": _num(whale_to_ex, 2),
        "exchange_whale_ratio": _num(whale_ratio, 4),
        "nupl": _num(kote_nupl, 4),
        "supply_in_profit_pct": _num(supply_profit_pct, 2),
        "supply_in_profit_ts": supply_profit_ts,
        "rp_2y_usd": _num(rp_2y_usd, 2),
        "kote_daily_ts": kote_daily_ts,
    }

    # ------------------------------------------------------------ 5. CAPITAL FLOWS
    s5_lines = []
    etf_rows = [r for r in S.series(con, "etf_flows", "source", "cmc", "netflow_usd") if abs(r[1]) > 1e-6]
    st_rows = S.series(con, "stablecoin", "asset", "peggedUSD", "supply_usd")
    flow_stamps = [t for t in ((etf_rows[-1][0] if etf_rows else 0), (st_rows[-1][0] if st_rows else 0)) if t]
    s5_stamp = min(flow_stamps) if flow_stamps else 0

    e1 = e5 = e20 = None
    w20_start = w20_end = None
    if etf_rows:
        e1 = etf_rows[-1][1]
        e5 = sum(v for _, v in etf_rows[-5:]) if len(etf_rows) >= 5 else None
        e20 = sum(v for _, v in etf_rows[-20:]) if len(etf_rows) >= 20 else None
        e_parts = [f"1D {fmt_signed_usd(e1, 1)} (as of {ymd(etf_rows[-1][0])})"]
        if e5 is not None:
            e_parts.append(f"5D {fmt_signed_usd(e5, 1)}")
        if e20 is not None:
            w20_start = ymd(etf_rows[-20][0])
            w20_end = ymd(etf_rows[-1][0])
            e_parts.append(f"20D {fmt_signed_usd(e20, 1)} (20 trading days: {w20_start} to {w20_end}, $0 holiday rows excluded)")
        else:
            e_parts.append(f"20D INSUFFICIENT HISTORY — {len(etf_rows)} trading days in store, need 20")
        s5_lines.append("- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): " + " · ".join(e_parts))
    else:
        s5_lines.append("- US Spot BTC ETF Netflow: UNAVAILABLE — CMC ETF endpoint did not return rows")

    cur_st = c7_pct = c30_pct = c7_usd = c30_usd = None
    if st_rows:
        cur_st = st_rows[-1][1]
        c7_pct = C.pct_change(st_rows, 7)
        c30_pct = C.pct_change(st_rows, 30)
        c7_usd = (cur_st - st_rows[-8][1]) if len(st_rows) >= 8 else None
        c30_usd = (cur_st - st_rows[-31][1]) if len(st_rows) >= 31 else None
        st_parts = [f"{fmt_usd(cur_st, 2)} (as of {ymd(st_rows[-1][0])})"]
        if c7_pct is not None and c7_usd is not None:
            st_parts.append(f"7D {fmt_signed(c7_pct, 2, '%')} ({fmt_signed_usd(c7_usd, 2)})")
        if c30_pct is not None and c30_usd is not None:
            st_parts.append(f"30D {fmt_signed(c30_pct, 2, '%')} ({fmt_signed_usd(c30_usd, 2)})")
        elif len(st_rows) < 31:
            st_parts.append(f"30D INSUFFICIENT HISTORY — {len(st_rows)} rows in store, need 31")
        s5_lines.append("- Stablecoin supply (pegged USD, DefiLlama daily): " + " · ".join(st_parts))
    else:
        s5_lines.append("- Stablecoin supply (DefiLlama): UNAVAILABLE — DefiLlama stablecoin chart failed")

    st5, ah5 = _section_status("flows", s5_stamp, bool(etf_rows or st_rows), now_ts)
    sections_meta.append({"id": "flows", "title": "5 FLOWS · ETF + Stablecoins", "stamp": s5_stamp, "age_h": ah5, "status": st5})
    md_sections.append(("## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins", s5_lines))

    m_flows = {
        "ts": int(s5_stamp) if s5_stamp else None,
        "us_spot_etf_netflow_usd": {
            "ts": int(etf_rows[-1][0]) if etf_rows else None,
            "source": "cmc",
            "excludes": ["MSBT"],
            "1d": _num(e1, 2),
            "5d": _num(e5, 2),
            "20d": _num(e20, 2),
            "trading_days_20d": 20 if e20 is not None else None,
            "window_20d_start": w20_start,
            "window_20d_end": w20_end,
        },
        "stablecoin_pegged_usd": {
            "ts": int(st_rows[-1][0]) if st_rows else None,
            "supply_usd": _num(cur_st, 2),
            "change_7d_pct": _num(c7_pct, 3),
            "change_7d_usd": _num(c7_usd, 2),
            "change_30d_pct": _num(c30_pct, 3),
            "change_30d_usd": _num(c30_usd, 2),
        },
    }

    # ------------------------------------------------------------ 6. MACRO
    s6_lines = []
    macro_stamps = []
    yf_meta = extras.get("yahoo-macro") or {}

    def _macro_line(label, sid_primary, sid_fallback=None, dp=2, unit=""):
        rows = S.series(con, "macro", "series_id", sid_primary, "value")
        src = "Yahoo" if sid_primary.startswith("YF_") else "FRED"
        if not rows and sid_fallback:
            rows = S.series(con, "macro", "series_id", sid_fallback, "value")
            src = "FRED"
        if not rows:
            s6_lines.append(f"- {label}: UNAVAILABLE — macro series missing")
            return None, None
        ts_last, val_last = rows[-1]
        yf_entry = yf_meta.get(sid_primary) or {}
        eff_ts = yf_entry.get("ts") or ts_last
        is_prov = bool(yf_entry.get("provisional")) and src == "Yahoo"
        macro_stamps.append(eff_ts)
        c5 = C.pct_change(rows, 5)
        c5_s = f" · 5d {fmt_signed(c5, 2, '%')}" if c5 is not None else ""
        prov_s = ", provisional intraday" if is_prov else ""
        s6_lines.append(f"- {label} ({src}, as of {ymd(ts_last)}{prov_s}): {val_last:,.{dp}f}{unit}{c5_s}")
        out_m = {"ts": int(ts_last), "value": _num(val_last, dp), "change_5d_pct": _num(c5, 2), "source": src}
        if is_prov:
            out_m["provisional"] = True
        return rows, out_m

    _, m_us10y = _macro_line("US 10Y yield", "YF_TNX", "DGS10", dp=2, unit="%")
    _, m_real10y = _macro_line("US 10Y real yield (DFII10)", "DFII10", None, dp=2, unit="%")
    _, m_dxy = _macro_line("US Dollar Index (DXY)", "YF_DXY", "DTWEXBGS", dp=2)
    _, m_vix = _macro_line("VIX", "YF_VIX", "VIXCLS", dp=2)
    spx_rows, m_spx = _macro_line("S&P 500", "YF_SPX", "SP500", dp=2)

    # T01 / T04 FRED Liquidity & Credit series (WALCL/WTREGEN in $M, RRPONTSYD in $B)
    def _latest_fred(sid):
        rows = S.series(con, "macro", "series_id", sid, "value")
        return rows[-1] if rows else (None, None)

    walcl_ts, walcl_m = _latest_fred("WALCL")
    tga_ts, tga_m = _latest_fred("WTREGEN")
    rrp_ts, rrp_b = _latest_fred("RRPONTSYD")
    hy_ts, hy_oas = _latest_fred("BAMLH0A0HYM2")
    ecb_ts, ecb_dfr = _latest_fred("ECBDFR")
    net_liq_b = None
    if walcl_m is not None and tga_m is not None and rrp_b is not None:
        net_liq_b = (walcl_m - tga_m) / 1000.0 - rrp_b
    liq_parts = []
    if net_liq_b is not None:
        liq_parts.append(f"US Net Liq ${net_liq_b:,.1f}B (DERIVED: WALCL−TGA−RRP)")
    if walcl_m is not None:
        liq_parts.append(f"WALCL ${walcl_m / 1000.0:,.1f}B ({ymd(walcl_ts)})")
    if tga_m is not None:
        liq_parts.append(f"TGA ${tga_m / 1000.0:,.1f}B ({ymd(tga_ts)})")
    if rrp_b is not None:
        liq_parts.append(f"RRP ${rrp_b:,.1f}B ({ymd(rrp_ts)})")
    if ecb_dfr is not None:
        liq_parts.append(f"ECB DFR {ecb_dfr:.2f}% ({ymd(ecb_ts)})")
    if hy_oas is not None:
        liq_parts.append(f"HY OAS {hy_oas:.2f}% ({ymd(hy_ts)})")
    if liq_parts:
        s6_lines.append("- Liquidity & Credit (FRED): " + " · ".join(liq_parts))
    else:
        s6_lines.append("- Liquidity & Credit (FRED): UNAVAILABLE — WALCL/TGA/RRP/HY/ECB series not yet stored")
    m_liq_credit = {
        "net_liquidity_usd_b": _num(net_liq_b, 2),
        "walcl_usd_b": _num(walcl_m / 1000.0 if walcl_m is not None else None, 2),
        "walcl_ts": int(walcl_ts) if walcl_ts else None,
        "tga_usd_b": _num(tga_m / 1000.0 if tga_m is not None else None, 2),
        "tga_ts": int(tga_ts) if tga_ts else None,
        "rrp_usd_b": _num(rrp_b, 2),
        "rrp_ts": int(rrp_ts) if rrp_ts else None,
        "hy_oas_pct": _num(hy_oas, 2),
        "hy_oas_ts": int(hy_ts) if hy_ts else None,
        "ecb_dfr_pct": _num(ecb_dfr, 2),
        "ecb_dfr_ts": int(ecb_ts) if ecb_ts else None,
    }

    # B4: FRED Fed target range & latest CPI/PCE inflation (YoY/MoM from stored monthly series; no consensus on free FRED)
    def _fred_infl(sid):
        rows = S.series(con, "macro", "series_id", sid, "value")
        if not rows:
            return None
        ts_c, v_c = rows[-1]
        mom = ((v_c / rows[-2][1]) - 1.0) * 100.0 if len(rows) >= 2 and rows[-2][1] else None
        yoy = ((v_c / rows[-13][1]) - 1.0) * 100.0 if len(rows) >= 13 and rows[-13][1] else None
        prior_yoy = ((rows[-2][1] / rows[-14][1]) - 1.0) * 100.0 if len(rows) >= 14 and rows[-14][1] else None
        return {
            "ts": int(ts_c),
            "date": ymd(ts_c),
            "index_value": _num(v_c, 3),
            "mom_pct": _num(mom, 2),
            "yoy_pct": _num(yoy, 2),
            "prior_yoy_pct": _num(prior_yoy, 2),
            "consensus": None,
            "consensus_note": "UNAVAILABLE on free FRED API",
        }

    ft_l_ts, ft_l = _latest_fred("DFEDTARL")
    ft_u_ts, ft_u = _latest_fred("DFEDTARU")
    cpi_obj = _fred_infl("CPIAUCSL")
    pce_obj = _fred_infl("PCEPI")
    cpce_obj = _fred_infl("PCEPILFE")
    m_policy_infl = {
        "fed_target_lower_pct": _num(ft_l, 2),
        "fed_target_upper_pct": _num(ft_u, 2),
        "fed_target_ts": int(max(ft_l_ts or 0, ft_u_ts or 0)) or None,
        "cpi_headline": cpi_obj,
        "pce_headline": pce_obj,
        "pce_core": cpce_obj,
        "rate_expectations_note": "UNAVAILABLE — market-implied Fed funds probabilities require paid/CME feed",
    }
    pi_parts = []
    if ft_l is not None and ft_u is not None:
        pi_parts.append(f"Fed target {ft_l:.2f}-{ft_u:.2f}% ({ymd(max(ft_l_ts or 0, ft_u_ts or 0))})")
    if cpi_obj and cpi_obj.get("yoy_pct") is not None:
        pi_parts.append(f"CPI YoY {cpi_obj['yoy_pct']:.2f}% (prior {cpi_obj['prior_yoy_pct']:.2f}%, {cpi_obj['date']})" if cpi_obj.get("prior_yoy_pct") is not None else f"CPI YoY {cpi_obj['yoy_pct']:.2f}% ({cpi_obj['date']})")
    if cpce_obj and cpce_obj.get("yoy_pct") is not None:
        pi_parts.append(f"Core PCE YoY {cpce_obj['yoy_pct']:.2f}% ({cpce_obj['date']})")
    if pi_parts:
        s6_lines.append("- Fed Policy & Inflation (FRED published actuals, no consensus): " + " · ".join(pi_parts))

    # Derived 60D BTC-SPX correlation aligned by closed UTC date (exclude open/provisional SPX day)
    m_corr = None
    if spx_rows and d1:
        btc_by_day = {(b[0] // 86400) * 86400: b[4] for b in d1}
        spx_by_day = {(t // 86400) * 86400: v for t, v in spx_rows}
        spx_yf = yf_meta.get("YF_SPX") or {}
        if spx_yf.get("provisional") and spx_yf.get("last_day_ts"):
            spx_by_day.pop((int(spx_yf["last_day_ts"]) // 86400) * 86400, None)
        common_days = sorted(set(btc_by_day) & set(spx_by_day))
        if len(common_days) >= 22:
            btc_r = [btc_by_day[common_days[i]] / btc_by_day[common_days[i - 1]] - 1.0 for i in range(1, len(common_days))]
            spx_r = [spx_by_day[common_days[i]] / spx_by_day[common_days[i - 1]] - 1.0 for i in range(1, len(common_days))]
            win = min(60, len(btc_r))
            corr = C.correlation(btc_r[-win:], spx_r[-win:], min_points=20)
            if corr is not None:
                s6_lines.append(f"- BTC–SPX correlation ({win}d closed daily returns, DERIVED): {fmt_signed(corr, 2)}")
                m_corr = {"window_days": int(win), "value": _num(corr, 4)}

    m_usd_cal, cal_line = _load_usd_calendar(con, extras, now_ts)
    s6_lines.append(cal_line)
    m_cat_sched, cat_line = _load_catalyst_schedule(now_ts)
    s6_lines.append(cat_line)

    # Crypto Fear & Greed Index (Alternative.me daily, live extra first, DB fallback for --rebuild)
    fg_ex = extras.get("fear-greed") or {}
    fg_val = fg_ex.get("value")
    fg_cls = fg_ex.get("classification")
    fg_ts = fg_ex.get("ts")
    if fg_val is None or not fg_ts:
        fng_rows = S.series(con, "macro", "series_id", "FNG", "value", limit=1)
        if fng_rows:
            fg_ts, fg_val = int(fng_rows[-1][0]), int(round(fng_rows[-1][1]))
    m_fear_greed = None
    if fg_val is not None and fg_ts and int(fg_ts) <= now_ts + 300 and (now_ts - int(fg_ts)) <= 72 * 3600:
        if not macro_stamps:
            macro_stamps.append(int(fg_ts))
        cls_s = f" ({fg_cls})" if fg_cls else ""
        s6_lines.append(f"- Crypto Fear & Greed Index (Alternative.me daily, as of {ymd(fg_ts)}): {int(fg_val)}/100{cls_s}")
        m_fear_greed = {"ts": int(fg_ts), "value": int(fg_val), "classification": fg_cls, "source": "alternative.me"}
    else:
        s6_lines.append("- Crypto Fear & Greed Index: UNAVAILABLE — Alternative.me feed missing or stale (>72h)")

    # Kote Charts cycle overlay (Power-Law deviation% + BTC/Gold 52w Z-score with DERIVED closed BTC/Gold fallback if upstream z-score is out of bounds)
    power_law_gap_pct, pl_ts = _load_kote_val("deviationPct", "macro", "KotePowerLawGapPct", -100.0, 2000.0)
    btc_gold_z52, gold_ts = _load_kote_val("btcGoldZ52", "macro", "KoteBtcGoldZ52", -15.0, 15.0)
    btc_gold_z52_src = "kote" if btc_gold_z52 is not None else None
    if btc_gold_z52 is None and d1:
        gold_rows = S.series(con, "macro", "series_id", "YF_GOLD", "value")
        if gold_rows:
            btc_by_day = {(b[0] // 86400) * 86400: b[4] for b in d1 if b[4] and b[4] > 0}
            gold_by_day = {(t // 86400) * 86400: v for t, v in gold_rows if v and v > 0}
            common_gold_days = sorted(set(btc_by_day) & set(gold_by_day))
            if len(common_gold_days) >= 180 and (now_ts - common_gold_days[-1]) <= 120 * 3600:
                win_g = min(252, len(common_gold_days))
                ratios = [btc_by_day[dt_k] / gold_by_day[dt_k] for dt_k in common_gold_days[-win_g:]]
                mu_g = sum(ratios) / len(ratios)
                var_g = sum((x - mu_g) ** 2 for x in ratios) / len(ratios)
                if var_g > 0:
                    z_val = (ratios[-1] - mu_g) / (var_g ** 0.5)
                    if -15.0 <= z_val <= 15.0:
                        btc_gold_z52 = z_val
                        gold_ts = int(common_gold_days[-1])
                        btc_gold_z52_src = "derived_252d_btc_yahoo_gold"

    cycle_stamps = [t for t in (pl_ts, gold_ts) if t]
    cycle_ts = min(cycle_stamps) if cycle_stamps else None
    cycle_has = power_law_gap_pct is not None or btc_gold_z52 is not None
    if cycle_has:
        c_parts = []
        if power_law_gap_pct is not None:
            c_parts.append(f"Power-Law Gap {fmt_signed(power_law_gap_pct, 2, '%')} (Kote Charts, {ymd(pl_ts)})")
        if btc_gold_z52 is not None:
            z_lbl = f"DERIVED 252d closed BTC/Gold, {ymd(gold_ts)}" if btc_gold_z52_src != "kote" else f"Kote Charts, {ymd(gold_ts)}"
            c_parts.append(f"BTC/Gold Z52 {fmt_signed(btc_gold_z52, 2)} ({z_lbl})")
        s6_lines.append("- Power-Law Cycle & BTC/Gold Z52: " + " · ".join(c_parts))
    else:
        s6_lines.append("- Power-Law Cycle & BTC/Gold Z52: UNAVAILABLE — Kote Charts cycle feed missing or stale (>120h)")

    for gap_name, gap_val in (("power_law_gap_pct", power_law_gap_pct), ("btc_gold_z52", btc_gold_z52)):
        if gap_val is None and gap_name not in gaps_list:
            gaps_list.append(gap_name)

    if sopr_fresh and ex_net_btc is not None:
        if not any(g in gaps_list for g in ("whale_to_exchange_btc", "exchange_whale_ratio", "nupl", "supply_in_profit_pct", "rp_2y_usd", "power_law_gap_pct", "btc_gold_z52")):
            flags[2] = "SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)"
        else:
            flags[2] = "SOPR suite uses Algoros single-ledger daily node; exchange netflow uses Kote Charts — partial/missing metrics remain declared in gaps"

    s6_stamp = min(macro_stamps) if macro_stamps else 0
    st6, ah6 = _section_status("macro", s6_stamp, bool(macro_stamps), now_ts)
    sections_meta.append({"id": "macro", "title": "6 MACRO · Yahoo + FRED", "stamp": s6_stamp, "age_h": ah6, "status": st6})
    md_sections.append(("## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)", s6_lines))

    m_macro = {
        "ts": int(s6_stamp) if s6_stamp else None,
        "us10y": m_us10y,
        "real10y": m_real10y,
        "dxy": m_dxy,
        "vix": m_vix,
        "spx": m_spx,
        "liquidity_and_credit": m_liq_credit,
        "policy_and_inflation": m_policy_infl,
        "btc_spx_corr": m_corr,
        "usd_calendar": m_usd_cal,
        "catalyst_schedule": m_cat_sched,
        "fear_greed": m_fear_greed,
        "power_law_gap_pct": _num(power_law_gap_pct, 2),
        "btc_gold_z52": _num(btc_gold_z52, 2),
        "btc_gold_z52_source": btc_gold_z52_src,
        "cycle_source": "kote" if power_law_gap_pct is not None else btc_gold_z52_src,
        "cycle_ts": cycle_ts,
    }

    # ------------------------------------------------------------ 7. COMPARABILITY
    s7_lines = [
        "- Closed-bar convention: all kline-derived technicals, VWAP, Volume Profile, Spot CVD, and pivot highs/lows use CLOSED UTC bars only; live tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots.",
        "- Volume Profile approximation: DERIVED by spreading each closed 1H bar's volume uniformly across its high–low $100 bins with a single-bin greedy 70% Value Area (may differ slightly from exchange/1m profiles).",
        "- RV30 & Valuation methods (B5): RV30 uses annualised sample stdev of 30 daily log returns (sqrt(365), %); percentile spans up to 365 rolling 1D windows; MVRV-Z uses Algoros own-node; Power-Law deviation uses Kote Charts closed UTC; drawdown scope equals stored 1D history only.",
        "- Order book vs liquidations: Section 2 L2 depth reflects visible resting exchange orders; Section 3 liquidation clusters are CoinMarketCap model ESTIMATES — never conflate them.",
        "- On-chain price vs venue spot: CoinMetrics daily series settles ~T-1 day; never treat CoinMetrics vs live spot as a venue premium.",
        "- On-chain ledger separation: CoinMetrics, Algoros, and Kote Charts (kotecharts.com, non-commercial attribution) are independent indexers with distinct cohort rules — never blend thresholds across vendors.",
        "- Macro dates: Yahoo Finance reflects latest/current US market session (provisional while market is open); FRED DFII10 (real yield) carries FRED's natural 1-2 business-day publication lag.",
    ]
    md_sections.append(("## 7 COMPARABILITY & METHODOLOGY", s7_lines))

    # ------------------------------------------------------------ 8. NETWORK & PLUMBING (mempool.space + blockstream.info)
    net_ex = extras.get("network") or {}
    s8_lines = []
    m_network = None
    if net_ex.get("status") in ("OK", "PARTIAL"):
        fees = net_ex.get("fees_sat_vb")
        mp_o = net_ex.get("mempool")
        mn_o = net_ex.get("mining")
        tc_o = net_ex.get("tip_canary") or {}
        if fees:
            s8_lines.append(
                f"- Priority fees (mempool.space, sat/vB): fast {fees['fastest']} · 30m {fees['half_hour']} · "
                f"1h {fees['hour']} · economy {fees['economy']} · min {fees['minimum']}"
            )
        if mp_o:
            s8_lines.append(
                f"- Mempool backlog (mempool.space): {mp_o['tx_count']:,d} txs · {mp_o['vsize_mb']:.2f} vMB · "
                f"total fees {mp_o['total_fee_btc']:.4f} BTC"
            )
        if mn_o:
            m_parts = []
            if mn_o.get("hashrate_eh_s_latest") is not None:
                h_s = f"{mn_o['hashrate_eh_s_latest']:,.1f} EH/s"
                if mn_o.get("hashrate_eh_s_30d_change_pct") is not None:
                    h_s += f" (30d {fmt_signed(mn_o['hashrate_eh_s_30d_change_pct'], 2, '%')})"
                m_parts.append(f"hashrate {h_s}")
            if mn_o.get("difficulty_progress_pct") is not None:
                d_s = f"epoch {mn_o['difficulty_progress_pct']:.1f}% · est retarget {fmt_signed(mn_o.get('difficulty_est_change_pct'), 2, '%')} · {mn_o.get('difficulty_remaining_blocks', 0)} blocks left"
                if mn_o.get("avg_block_time_sec") is not None:
                    d_s += f" · avg block {mn_o['avg_block_time_sec']:.0f}s"
                m_parts.append(d_s)
            if m_parts:
                s8_lines.append("- Mining & difficulty (mempool.space): " + " · ".join(m_parts))
        if tc_o.get("mempool_height") is not None or tc_o.get("blockstream_height") is not None:
            if tc_o.get("split_alert") is True:
                tip_lbl = f"DIVERGENCE ALERT (height_diff={tc_o.get('height_diff')}, match={tc_o.get('hashes_match')})"
            elif tc_o.get("split_alert") is False:
                tip_lbl = "MATCH" if tc_o.get("hashes_match") else f"diff={tc_o.get('height_diff')} (within 1 block propagation)"
            else:
                tip_lbl = "PARTIAL — single explorer responded"
            s8_lines.append(
                f"- Tip canary (L13, mempool.space vs blockstream.info): "
                f"{tc_o.get('mempool_height')} vs {tc_o.get('blockstream_height')} · {tip_lbl}"
            )
        m_network = {
            "ts": int(net_ex.get("ts") or now_ts),
            "source": net_ex.get("source") or "mempool.space + blockstream.info",
            "status": net_ex.get("status"),
            "fees_sat_vb": fees,
            "mempool": mp_o,
            "mining": mn_o,
            "tip_canary": tc_o,
        }
        md_sections.append(("## 8 NETWORK & PLUMBING · mempool.space + blockstream.info", s8_lines))
    else:
        s8_lines.append("- Bitcoin network & tip canary: UNAVAILABLE — mempool.space / blockstream.info not fetched")
        md_sections.append(("## 8 NETWORK & PLUMBING · mempool.space + blockstream.info", s8_lines))

    # ------------------------------------------------------------ 24H SNAPSHOT DELTA
    l2_imb_1 = (books_ex.get("bands") or {}).get(1.0, {}).get("imb_pct")
    snap_now = {
        "spot": live_spot_ref,
        "cb_prem_bps": cb_prem_bps,
        "cvd_24h": cvd_24h,
        "okx_funding": okx_ex.get("funding_pct"),
        "okx_oi_btc": okx_ex.get("oi_btc"),
        "deribit_oi_btc": der_ex.get("perp_oi_btc"),
        "dvol": der_ex.get("dvol"),
        "wing_skew": der_ex.get("wing_skew"),
        "l2_imb_1pct": l2_imb_1,
        "etf_1d": etf_rows[-1][1] if etf_rows else None,
    }
    prior_snaps = [x for x in S.get_snapshots(con, now_ts - 48 * 3600) if x[0] < now_ts - 60]
    cand_24h = [x for x in prior_snaps if 18 * 3600 <= (now_ts - x[0]) <= 36 * 3600]
    delta_lines = []
    m_delta = None
    delta_heading = "## 24H DELTA · trajectory vs. prior stored pack"
    if cand_24h:
        ref_ts, ref_d = min(cand_24h, key=lambda x: abs((now_ts - x[0]) - 86400))
        hrs = (now_ts - ref_ts) / 3600.0
        if abs(hrs - 24.0) > 2.0:
            delta_heading = f"## PACK SNAPSHOT DELTA ({hrs:.1f}h window) · trajectory vs. prior stored pack"
        dp = []
        m_delta = {"ref_ts": int(ref_ts), "hours_ago": round(hrs, 2)}
        if snap_now["spot"] and ref_d.get("spot"):
            spot_pct = (snap_now["spot"] / ref_d["spot"] - 1.0) * 100.0
            dp.append(f"spot {fmt_signed(spot_pct, 2, '%')}")
            m_delta["spot_pct"] = _num(spot_pct, 3)
        if snap_now["cb_prem_bps"] is not None and ref_d.get("cb_prem_bps") is not None:
            dp.append(f"CB prem {fmt_signed(ref_d['cb_prem_bps'], 1)} → {fmt_signed(snap_now['cb_prem_bps'], 1, ' bps')}")
            m_delta["cb_prem_prev_bps"] = _num(ref_d["cb_prem_bps"], 2)
            m_delta["cb_prem_now_bps"] = _num(snap_now["cb_prem_bps"], 2)
        if snap_now["cvd_24h"] is not None and ref_d.get("cvd_24h") is not None:
            dp.append(f"24H Spot CVD {fmt_signed(ref_d['cvd_24h'], 0)} → {fmt_signed(snap_now['cvd_24h'], 0, ' BTC')}")
            m_delta["cvd_24h_prev_btc"] = _num(ref_d["cvd_24h"], 2)
            m_delta["cvd_24h_now_btc"] = _num(snap_now["cvd_24h"], 2)
        if snap_now["okx_funding"] is not None and ref_d.get("okx_funding") is not None:
            dp.append(f"OKX funding {fmt_signed(ref_d['okx_funding'], 4, '%')} → {fmt_signed(snap_now['okx_funding'], 4, '%')}")
            m_delta["okx_funding_prev_pct"] = _num(ref_d["okx_funding"], 6)
            m_delta["okx_funding_now_pct"] = _num(snap_now["okx_funding"], 6)
        if snap_now["okx_oi_btc"] is not None and ref_d.get("okx_oi_btc") is not None:
            oi_d = snap_now["okx_oi_btc"] - ref_d["okx_oi_btc"]
            dp.append(f"OKX OI {fmt_signed(oi_d, 0, ' BTC')}")
            m_delta["okx_oi_delta_btc"] = _num(oi_d, 3)
        if snap_now["dvol"] is not None and ref_d.get("dvol") is not None:
            dvol_d = snap_now["dvol"] - ref_d["dvol"]
            dp.append(f"DVOL {fmt_signed(dvol_d, 2, ' pts')}")
            m_delta["dvol_delta_pts"] = _num(dvol_d, 2)
        if snap_now["wing_skew"] is not None and ref_d.get("wing_skew") is not None:
            ws_d = snap_now["wing_skew"] - ref_d["wing_skew"]
            dp.append(f"wing skew {fmt_signed(ws_d, 1, ' pts')}")
            m_delta["wing_skew_delta_pts"] = _num(ws_d, 2)
        if snap_now["l2_imb_1pct"] is not None and ref_d.get("l2_imb_1pct") is not None:
            dp.append(f"L2 ±1% imb {fmt_signed(ref_d['l2_imb_1pct'], 1, '%')} → {fmt_signed(snap_now['l2_imb_1pct'], 1, '%')}")
            m_delta["l2_imb_1pct_prev"] = _num(ref_d["l2_imb_1pct"], 2)
            m_delta["l2_imb_1pct_now"] = _num(snap_now["l2_imb_1pct"], 2)
        delta_lines.append(f"- vs. stored pack {hrs:.1f}h ago ({dual(ref_ts)}): " + " · ".join(dp))
    else:
        span_h = ((now_ts - prior_snaps[0][0]) / 3600.0) if prior_snaps else 0.0
        delta_lines.append(
            f"- INSUFFICIENT HISTORY — {len(prior_snaps)} prior snapshots stored (span {span_h:.1f}h), "
            "need >=18h for 24H pack delta (accumulates automatically on hourly runs)"
        )

    # ------------------------------------------------------------ 9. INTRADAY & MARKET CONDITIONS (F1-F4, F8-F11)
    bin_1m_rows = S.get_minute_bars(con, "binance", "BTCUSDT", limit=2880)
    okx_1m_rows = S.get_minute_bars(con, "okx", "BTC-USDT-SWAP", limit=2880)
    okx_t5m = S.get_perp_taker(con, "okx", "BTC-USDT-SWAP", "5m")
    okx_t15m = S.get_perp_taker(con, "okx", "BTC-USDT-SWAP", "15m")
    okx_oi5m = [(r[0], r[1], r[2]) for r in con.execute(
        "SELECT ts, oi_btc, oi_usd FROM open_interest WHERE venue='okx' AND symbol='BTC-USDT-SWAP-5M' ORDER BY ts ASC"
    ).fetchall()]
    okx_oi1h = [(r[0], r[1], r[2]) for r in con.execute(
        "SELECT ts, oi_btc, oi_usd FROM open_interest WHERE venue='okx' AND symbol='BTC-USDT-SWAP-1H' ORDER BY ts ASC"
    ).fetchall()]
    okx_oi4h = [(r[0], r[1], r[2]) for r in con.execute(
        "SELECT ts, oi_btc, oi_usd FROM open_interest WHERE venue='okx' AND symbol='BTC-USDT-SWAP-4H' ORDER BY ts ASC"
    ).fetchall()]
    prior_eac_events = []
    eac_kv = con.execute("SELECT value FROM meta_kv WHERE key='eac_events'").fetchone()
    if eac_kv and eac_kv[0]:
        try:
            loaded_eac = json.loads(eac_kv[0])
            if isinstance(loaded_eac, list):
                prior_eac_events = loaded_eac
        except Exception:
            prior_eac_events = []
    b1m_ex = extras.get("binance-1m") or {}
    mc_ex = extras.get("market-conditions") or {}
    cg_global_obj = m_derivs.get("coinglass_btc_global")

    m_intraday = IDAY.build_intraday_bundle(
        bin_1m_rows,
        okx_1m_rows,
        okx_t5m,
        okx_t15m,
        okx_oi5m,
        okx_ex,
        b1m_ex.get("ticker_24hr"),
        b_h1_closed,
        b_d1_closed,
        m_spot_flow["spot_cvd_btc"],
        m_derivs["perp_cvd_btc"],
        cg_global_obj,
        now_ts,
        okx_oi_1h=okx_oi1h,
        okx_oi_4h=okx_oi4h,
        prior_eac_events=prior_eac_events,
    )
    eac_events_persist = m_intraday.pop("eac_retained_events", [])
    m_market_conditions = {
        "usdt_peg": mc_ex.get("usdt_peg") or {"status": "UNAVAILABLE", "reason": "USDT/USD ticker not fetched", "venues": {}},
        "news_headlines": mc_ex.get("news_headlines") or [],
        "news_sources_ok": mc_ex.get("news_sources_ok") or [],
        "news_note": mc_ex.get("news_note") or "public RSS not fetched; inactive local shock_flag does not prove zero news",
        "venue_spot_spread_pct": _num(spread_pct, 4),
        "venue_disruption_detected": bool(spread_pct is not None and spread_pct > 0.5),
    }

    s9_lines = []
    r24 = m_intraday.get("rolling_24h_spot")
    if r24:
        s9_lines.append(
            f"- Rolling 24H Binance BTCUSDT ({r24['window_type']}): ${r24['low']:,.2f} – ${r24['high']:,.2f} "
            f"(chg {fmt_signed(r24['price_change_pct'], 2, '%')} · vol {r24['volume_btc']:,.1f} BTC)"
        )
    mt_w = (m_intraday.get("matched_positioning_table") or {}).get("windows") or {}
    mt_parts = []
    for wk in ("15m", "1h", "4h", "24h"):
        row = mt_w.get(wk) or {}
        if row.get("price_chg_pct") is not None or row.get("spot_cvd_btc") is not None:
            px_s = fmt_signed(row.get("price_chg_pct"), 2, "%") if row.get("price_chg_pct") is not None else "n/a"
            sc_s = fmt_signed(row.get("spot_cvd_btc"), 0) if row.get("spot_cvd_btc") is not None else "n/a"
            pc_s = fmt_signed(row.get("perp_cvd_btc"), 0) if row.get("perp_cvd_btc") is not None else "n/a"
            mt_parts.append(f"{wk}: px {px_s} / sCVD {sc_s} / pCVD {pc_s}")
    if mt_parts:
        s9_lines.append("- Matched Window Summary (Binance spot / OKX perp): " + " | ".join(mt_parts))
    ccam_obj = m_intraday.get("ccam") or {}
    eac_obj = m_intraday.get("eac") or {}
    ccam_s = " · ".join(f"{k.upper()}={v['status']}" for k, v in ccam_obj.items())
    s9_lines.append(f"- Candle-Close Anomaly Monitor (CCAM 6m/24m/144m): {ccam_s} · EAC={eac_obj.get('status')}")
    peg = m_market_conditions["usdt_peg"]
    if peg.get("venues"):
        p_s = " · ".join(f"{v} ${d['price']:.5f} ({d['deviation_bps']:+.1f} bps)" for v, d in sorted(peg["venues"].items()))
        s9_lines.append(f"- USDT/USD Peg Canary ({peg['status']}): {p_s}")
    else:
        s9_lines.append("- USDT/USD Peg Canary: UNAVAILABLE — USDT/USD quotes not fetched")
    if m_market_conditions["news_headlines"]:
        top_n = " | ".join(f"[{h['source']}] {h['title'][:75]}" for h in m_market_conditions["news_headlines"][:2])
        s9_lines.append(f"- Latest RSS Headlines (event time unknown; pub time in JSON): {top_n}")
    md_sections.append(("## 9 INTRADAY RISK, CCAM/EAC & MARKET CONDITIONS · F1–F11", s9_lines))

    # ------------------------------------------------------------ D1/D2/D3/D4/D5 HEADER, STATUS REASONS & SOURCE REGISTRY
    _GAP_OWNER = {
        "sopr": "onchain",
        "sth_sopr": "onchain",
        "asopr": "onchain",
        "lth_sopr": "onchain",
        "sth_realized_price": "onchain",
        "mvrv_z_score": "onchain",
        "exchange_netflow": "onchain",
        "whale_to_exchange_btc": "onchain",
        "exchange_whale_ratio": "onchain",
        "nupl": "onchain",
        "supply_in_profit_pct": "onchain",
        "rp_2y_usd": "onchain",
        "power_law_gap_pct": "macro",
        "btc_gold_z52": "macro",
    }
    status_reasons = []
    for s in sections_meta:
        sid = s["id"]
        tol = float(TOLERANCE_H.get(sid, 24.0))
        sec_gaps = [g for g in gaps_list if _GAP_OWNER.get(g) == sid]
        coll_st = s["status"]
        s["max_age_h"] = tol
        s["expires_ts"] = int(s["stamp"] + tol * 3600) if s.get("stamp") else None
        s["collection_status"] = coll_st
        s["freshness_status"] = "OK" if coll_st == "OK" else coll_st
        s["section_gaps"] = sec_gaps
        s["gap_count"] = len(sec_gaps)
        if coll_st == "OK" and sec_gaps:
            s["completeness_status"] = "INCOMPLETE"
            s["status"] = "DEGRADED"
            status_reasons.append({
                "code": "SECTION_GAPS",
                "section": sid,
                "fields": sec_gaps,
                "last_success_ts": s.get("stamp"),
                "impact": f"missing optional/on-chain fields in {sid}; core data remains usable",
            })
        elif coll_st != "OK":
            s["completeness_status"] = "INCOMPLETE"
            status_reasons.append({
                "code": f"SECTION_{coll_st}",
                "section": sid,
                "fields": [],
                "last_success_ts": s.get("stamp"),
                "impact": f"section {sid} is {coll_st} relative to {tol:.1f}h freshness limit",
            })
        else:
            s["completeness_status"] = "COMPLETE"

    cal_st = (m_usd_cal or {}).get("status")
    cal_ok = cal_st in ("OK", "CARRIED")
    if not cal_ok:
        status_reasons.append({
            "code": f"CALENDAR_{cal_st or 'UNAVAILABLE'}",
            "section": "macro",
            "fields": ["macro.usd_calendar"],
            "last_success_ts": (m_usd_cal or {}).get("fetched_ts"),
            "impact": (m_usd_cal or {}).get("reason") or "upcoming USD macro calendar incomplete or stale",
        })

    # D1: Surface CCAM unassessed windows separately from active alert state (EAC OBSERVATORY_ONLY)
    ccam_unassessed = [k for k, v in (m_intraday.get("ccam") or {}).items() if v.get("status") == "UNASSESSED"]
    if ccam_unassessed:
        status_reasons.append({
            "code": "CCAM_UNASSESSED",
            "section": "intraday",
            "fields": [f"intraday.ccam.{k}" for k in ccam_unassessed],
            "last_success_ts": (m_intraday.get("rolling_24h_spot") or {}).get("end_ts"),
            "impact": "missing closed 1m bars in CCAM tail window; unassessed rather than zero",
        })
    operating_state = "OBSERVATORY_ONLY" if (m_intraday.get("eac") or {}).get("observatory_only") else "NORMAL"
    feature_coverage = {
        "intraday_1m": {
            "binance_bars": len(bin_1m_rows),
            "okx_bars": len(okx_1m_rows),
            "companion_file": "history_1m.json",
        },
        "ccam": {k: v.get("status") for k, v in (m_intraday.get("ccam") or {}).items()},
        "eac": {
            "status": (m_intraday.get("eac") or {}).get("status"),
            "observatory_only": bool((m_intraday.get("eac") or {}).get("observatory_only")),
            "active_events": len((m_intraday.get("eac") or {}).get("events") or []),
        },
        "usdt_peg": (m_market_conditions.get("usdt_peg") or {}).get("status"),
        "news_rss": {
            "sources_ok": m_market_conditions.get("news_sources_ok") or [],
            "count": len(m_market_conditions.get("news_headlines") or []),
        },
        "usd_calendar": cal_st,
    }

    core_complete = all(s["collection_status"] == "OK" for s in sections_meta)
    full_complete = core_complete and (not gaps_list) and cal_ok
    if all(s["collection_status"] == "MISSING" for s in sections_meta):
        hub_status = "OFFLINE"
    elif (not full_complete) or any(s["status"] != "OK" for s in sections_meta):
        hub_status = "DEGRADED"
    else:
        hub_status = "OK"
    valid_stamps = [s["stamp"] for s in sections_meta if s["stamp"]]
    newest_ts = max(valid_stamps) if valid_stamps else now_ts
    oldest_ts = min(valid_stamps) if valid_stamps else now_ts

    # D2: True min/max observation timestamps across ALL metric groups (clamped <= now_ts)
    obs_pairs = [(int(s["stamp"]), f"section:{s['id']}") for s in sections_meta if s.get("stamp")]
    for lbl, t_cand in (
        ("spot_flow", m_spot_flow.get("ts")),
        ("derivs", m_derivs.get("ts")),
        ("derivs.coinglass_btc_global", (m_derivs.get("coinglass_btc_global") or {}).get("ts")),
        ("onchain.price", m_onchain.get("price_ts")),
        ("onchain.mvrv", m_onchain.get("mvrv_ts")),
        ("onchain.algoros", m_onchain.get("algoros_ts")),
        ("onchain.exchange_netflow", m_onchain.get("exchange_netflow_ts")),
        ("onchain.kote_daily", m_onchain.get("kote_daily_ts")),
        ("flows.etf", (m_flows.get("us_spot_etf_netflow_usd") or {}).get("ts")),
        ("flows.stablecoin", (m_flows.get("stablecoin_pegged_usd") or {}).get("ts")),
        ("macro.us10y", (m_macro.get("us10y") or {}).get("ts")),
        ("macro.real10y", (m_macro.get("real10y") or {}).get("ts")),
        ("macro.dxy", (m_macro.get("dxy") or {}).get("ts")),
        ("macro.vix", (m_macro.get("vix") or {}).get("ts")),
        ("macro.spx", (m_macro.get("spx") or {}).get("ts")),
        ("macro.walcl", (m_macro.get("liquidity_and_credit") or {}).get("walcl_ts")),
        ("macro.tga", (m_macro.get("liquidity_and_credit") or {}).get("tga_ts")),
        ("macro.rrp", (m_macro.get("liquidity_and_credit") or {}).get("rrp_ts")),
        ("macro.hy_oas", (m_macro.get("liquidity_and_credit") or {}).get("hy_oas_ts")),
        ("macro.ecb_dfr", (m_macro.get("liquidity_and_credit") or {}).get("ecb_dfr_ts")),
        ("macro.fed_target", (m_macro.get("policy_and_inflation") or {}).get("fed_target_ts")),
        ("macro.cpi_headline", ((m_macro.get("policy_and_inflation") or {}).get("cpi_headline") or {}).get("ts")),
        ("macro.pce_headline", ((m_macro.get("policy_and_inflation") or {}).get("pce_headline") or {}).get("ts")),
        ("macro.pce_core", ((m_macro.get("policy_and_inflation") or {}).get("pce_core") or {}).get("ts")),
        ("macro.fear_greed", (m_macro.get("fear_greed") or {}).get("ts")),
        ("macro.cycle", m_macro.get("cycle_ts")),
        ("network", (m_network or {}).get("ts")),
        ("intraday.rolling_24h_spot", (m_intraday.get("rolling_24h_spot") or {}).get("end_ts")),
    ):
        if t_cand and 0 < int(t_cand) <= now_ts:
            obs_pairs.append((int(t_cand), lbl))
    for vn, vd in ((m_market_conditions.get("usdt_peg") or {}).get("venues") or {}).items():
        vt = (vd or {}).get("ts")
        if vt and 0 < int(vt) <= now_ts:
            obs_pairs.append((int(vt), f"market_conditions.usdt_peg.{vn}"))

    if obs_pairs:
        true_oldest_ts, oldest_obs_source = min(obs_pairs, key=lambda x: x[0])
        true_newest_ts, newest_obs_source = max(obs_pairs, key=lambda x: x[0])
    else:
        true_oldest_ts, oldest_obs_source = oldest_ts, None
        true_newest_ts, newest_obs_source = newest_ts, None
    built_str = dual(now_ts)

    # D4: Exact closed-1H 24h interval change separate from snapshot-to-snapshot delta
    interval_delta_24h = None
    w_d24, _ = C.contiguous_window(b_h1_closed, 24, 3600, end_ts=now_ts)
    if w_d24:
        interval_delta_24h = {
            "basis": "exact_24_closed_1h_binance_bars",
            "start_ts": int(w_d24[0][0]),
            "end_ts": int(w_d24[-1][0]) + 3600,
            "spot_pct": _num((float(w_d24[-1][4]) / float(w_d24[0][1]) - 1.0) * 100.0, 3) if float(w_d24[0][1]) > 0 else None,
            "spot_cvd_btc": m_spot_flow["spot_cvd_btc"]["24h"],
        }
    if isinstance(m_delta, dict):
        elapsed_sec = int(now_ts - int(m_delta["ref_ts"])) if m_delta.get("ref_ts") is not None else None
        hrs_d = m_delta.get("hours_ago")
        m_delta["elapsed_sec"] = elapsed_sec
        m_delta["exact_24h_match"] = bool(elapsed_sec is not None and elapsed_sec == 86400)
        m_delta["within_1h_tolerance"] = bool(elapsed_sec is not None and abs(elapsed_sec - 86400) <= 3600)
        m_delta["elapsed_label"] = f"{hrs_d:.1f}h snapshot delta ({elapsed_sec}s)" if (hrs_d is not None and elapsed_sec is not None) else "unknown"

    # D3: Compact source registry separating USD vs USDT and documenting formulas/cadence
    source_registry = [
        {"group": "structure", "venue": "binance", "symbol": "BTCUSDT", "market_type": "spot", "quote_currency": "USDT", "units": "USDT/BTC", "cadence": "closed_1h_4h_1d", "epistemic_class": "OBSERVED/DERIVED", "endpoint_or_formula": "data-api.binance.vision/api/v3/klines"},
        {"group": "spot_flow.cvd", "venue": "binance", "symbol": "BTCUSDT", "market_type": "spot", "quote_currency": "USDT", "units": "BTC", "cadence": "closed_1m_1h_1d", "epistemic_class": "OBSERVED", "endpoint_or_formula": "2 * taker_buy_base - volume_btc"},
        {"group": "spot_flow.cb_prem", "venue": "coinbase_vs_binance", "symbol": "BTC-USD vs BTCUSDT", "market_type": "spot", "quote_currency": "USD_vs_USDT_unadjusted", "units": "USD/bps", "cadence": "live_and_1h", "epistemic_class": "DERIVED", "endpoint_or_formula": "(coinbase_usd - binance_usdt) / binance_usdt * 10000"},
        {"group": "derivs.okx", "venue": "okx", "symbol": "BTC-USDT-SWAP", "market_type": "perpetual", "quote_currency": "USDT", "units": "BTC/USD/pct", "cadence": "live_and_closed_5m_15m_1h_4h_1d", "epistemic_class": "OBSERVED/DERIVED", "endpoint_or_formula": "okx/api/v5/public+rubik"},
        {"group": "derivs.coinglass", "venue": "coinglass_all_venues", "symbol": "BTC", "market_type": "derivatives_agg", "quote_currency": "USD", "units": "USD/pct", "cadence": "live_snapshot", "epistemic_class": "MODEL_OR_AGG", "endpoint_or_formula": "coinglass.com/currencies/BTC __NEXT_DATA__"},
        {"group": "onchain.coinmetrics", "venue": "coinmetrics", "symbol": "BTC", "market_type": "onchain", "quote_currency": "USD", "units": "USD/ratio/count", "cadence": "daily_t_minus_1", "epistemic_class": "OBSERVED/DERIVED", "endpoint_or_formula": "realised_price = price_usd(t) / mvrv(t)"},
        {"group": "onchain.algoros", "venue": "algoros", "symbol": "BTC", "market_type": "onchain", "quote_currency": "USD/ratio", "units": "ratio/USD", "cadence": "daily", "epistemic_class": "OBSERVED", "endpoint_or_formula": "algoros.ai/metrics/* own-node SSR"},
        {"group": "onchain.kote", "venue": "kotecharts", "symbol": "BTC", "market_type": "onchain", "quote_currency": "BTC/USD/pct", "units": "BTC/USD/pct", "cadence": "daily_closed_utc", "epistemic_class": "OBSERVED", "endpoint_or_formula": "kotecharts.com/api/v1/public/charts/*"},
        {"group": "flows.etf", "venue": "cmc", "symbol": "US_SPOT_BTC_ETF", "market_type": "etf_netflow", "quote_currency": "USD", "units": "USD", "cadence": "trading_days", "epistemic_class": "OBSERVED", "endpoint_or_formula": "cmc etf overview chart (excludes MSBT)"},
        {"group": "macro", "venue": "yahoo_fred", "symbol": "TNX/DFII10/DXY/VIX/SPX/WALCL/TGA/RRP/HY/ECB", "market_type": "macro", "quote_currency": "USD/pct", "units": "index/pct/USD_B", "cadence": "daily_or_weekly", "epistemic_class": "OBSERVED/DERIVED", "endpoint_or_formula": "net_liq = (WALCL - TGA)/1000 - RRP"},
    ]

    derived_provenance = {
        "realised_price": {
            "formula": "coinmetrics_price_usd(t) / coinmetrics_mvrv(t)",
            "basis_ts": int(rp_ts) if rp_ts else None,
            "input_price_usd": _num(rp_input_price, 2),
            "input_mvrv": _num(rp_input_mvrv, 4),
            "output_usd": _num(rp, 2),
        },
        "iv_rv_spread_vol_pts": {
            "formula": "deribit_dvol_pct - binance_1d_rv30_pct",
            "input_dvol": _num(der_ex.get("dvol"), 2),
            "input_rv30_pct": _num(rv30_cur, 2) if der_ex.get("dvol") is not None else None,
            "output_vol_pts": _num(var_prem, 2),
        },
        "coinbase_premium_bps": {
            "formula": "(coinbase_btc_usd - binance_btcusdt) / binance_btcusdt * 10000",
            "quote_adjustment": "unadjusted USD vs USDT",
            "output_bps": _num(cb_prem_bps, 2),
        },
    }

    kote_src_stamps = [t for t in (kote_daily_ts, pl_ts if power_law_gap_pct is not None else None) if t]
    kote_src_ts = min(kote_src_stamps) if kote_src_stamps else 0
    kote_missing_any = any(v is None for v in (ex_net_btc, whale_to_ex, whale_ratio, kote_nupl, supply_profit_pct, rp_2y_usd, power_law_gap_pct))
    kote_src_token = (
        f"kote {dual(kote_src_ts)} {'PARTIAL' if kote_missing_any else 'OK'}"
        if kote_src_ts
        else "kote UNAVAILABLE — key missing or feed stale"
    )
    flags_with_gaps = list(flags) + [f"Gaps: {', '.join(gaps_list)}" if gaps_list else "Gaps: none"]
    ccam_flag_s = " · ".join(f"{k.upper()}={v.get('status')}" for k, v in (m_intraday.get("ccam") or {}).items())
    flags_with_gaps.append(
        f"Operating state: {operating_state} (EAC={(m_intraday.get('eac') or {}).get('status')}) · CCAM coverage: {ccam_flag_s}"
    )
    if status_reasons:
        flags_with_gaps.append("Status reasons: " + "; ".join(f"{r['code']}({r['section']})" for r in status_reasons))

    header = [
        f"# PACK {int(pack_no)} · built {built_str} · {PACK_VERSION} · {'COMPLETE' if full_complete else 'PARTIAL'}",
        "",
        "## SOURCES",
        "- " + " · ".join(f"{s['id']} {dual(s['stamp'])} {s['status']}" for s in sections_meta) + f" · {kote_src_token}",
        "",
        "## FLAGS",
        *[f"- {f}" for f in flags_with_gaps],
        "",
        delta_heading,
        *delta_lines,
    ]

    body_parts = ["\n".join(header)]
    for title, lines in md_sections:
        body_parts.append(title + "\n" + "\n".join(lines))

    snaps_week = S.get_snapshots(con, now_ts - 7 * 86400)
    snap_gaps_h = sorted((snaps_week[i][0] - snaps_week[i - 1][0]) / 3600.0 for i in range(1, len(snaps_week)) if snaps_week[i][0] > snaps_week[i - 1][0])
    med_gap_h = None
    if snap_gaps_h:
        mid_i = len(snap_gaps_h) // 2
        med_gap_h = snap_gaps_h[mid_i] if len(snap_gaps_h) % 2 else (snap_gaps_h[mid_i - 1] + snap_gaps_h[mid_i]) / 2.0
    m_cadence = {
        "snapshots_7d": len(snaps_week),
        "median_gap_h": round(med_gap_h, 2) if med_gap_h is not None else None,
        "expected_max_age_h": 2.0,
    }

    data_md = "\n\n".join(body_parts).strip() + "\n"
    metrics = {
        "schema_version": "1.0",
        "source": "BTC-AI-Navigator",
        "pack_no": int(pack_no),
        "pack_version": PACK_VERSION,
        "built": built_str,
        "built_ts": now_ts,
        "as_of": dual(oldest_ts),
        "as_of_ts": oldest_ts,
        "oldest_section_as_of": dual(oldest_ts),
        "oldest_section_as_of_ts": oldest_ts,
        "as_of_note": "legacy as_of/as_of_ts equal min(sections[*].stamp) (oldest pillar); use analysis_cutoff_ts for packet cutoff and sections[*].stamp for per-section freshness",
        "newest_ts": newest_ts,
        "oldest_obs_ts": true_oldest_ts,
        "oldest_obs_source": oldest_obs_source,
        "newest_obs_ts": true_newest_ts,
        "newest_obs_source": newest_obs_source,
        "section_stamp_range": {"oldest_ts": oldest_ts, "newest_ts": newest_ts},
        "observation_time_range": {"oldest_ts": true_oldest_ts, "oldest_source": oldest_obs_source, "newest_ts": true_newest_ts, "newest_source": newest_obs_source},
        "analysis_cutoff_ts": now_ts,
        "bar_timing_note": "open_ts stored in closed bar objects; close_ts = open_ts + interval_sec",
        "complete": full_complete,
        "core_complete": core_complete,
        "full_complete": full_complete,
        "hub_status": hub_status,
        "completeness_scope_note": "sections[*].completeness_status reflects pillar freshness and mapped section gaps; full_complete and hub_status also gate on macro.usd_calendar availability",
        "operating_state": operating_state,
        "feature_coverage": feature_coverage,
        "status_reasons": status_reasons,
        "build_cadence": m_cadence,
        "source_registry": source_registry,
        "derived_provenance": derived_provenance,
        "sections": sections_meta,
        "flags": flags_with_gaps,
        "gaps": gaps_list,
        "structure": m_structure,
        "spot_flow": m_spot_flow,
        "derivs": m_derivs,
        "onchain": m_onchain,
        "flows": m_flows,
        "macro": m_macro,
        "network": m_network,
        "intraday": m_intraday,
        "market_conditions": m_market_conditions,
        "interval_delta_24h": interval_delta_24h,
        "delta_24h": m_delta,
    }
    meta = {
        "pack_no": int(pack_no),
        "pack_version": PACK_VERSION,
        "built": built_str,
        "built_ts": now_ts,
        "as_of": dual(oldest_ts),
        "as_of_ts": oldest_ts,
        "newest_ts": newest_ts,
        "complete": full_complete,
        "core_complete": core_complete,
        "full_complete": full_complete,
        "hub_status": hub_status,
        "operating_state": operating_state,
        "eac_events_persist": eac_events_persist,
        "build_cadence": m_cadence,
        "sections": sections_meta,
        "flags": flags_with_gaps,
        "store": S.counts(con),
        "snapshot": snap_now,
        "metrics": metrics,
    }
    return data_md, meta
