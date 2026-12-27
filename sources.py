"""BTC AI Navigator collectors — 100% self-reliant, pure stdlib, never raises.

Every collector returns a CollectResult with its own observation timestamp.
Closed UTC bars only for all klines; no forming candles enter indicators.
"""
import calendar
import json
import math
import os
import re
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime

UA = {"User-Agent": "Mozilla/5.0 (BTC-AI-Navigator/1.0)"}
TIMEOUT = 25


@dataclass
class CollectResult:
    name: str
    ok: bool
    stamp: int = 0
    rows: int = 0
    note: str = ""
    extra: dict = field(default_factory=dict)


def _get(url, timeout=TIMEOUT):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8", "replace"))


def _ms(v):
    return int(int(v) / 1000)


# ---------------------------------------------------------------- 1. KLINES (closed UTC bars only)

def binance_vision_klines(con, interval_api, interval_store, limit=750):
    """Binance Vision global market-data mirror — works from US GitHub runners.
    Includes exact quote_vol and taker_buy_base_vol for exact VWAP and Spot CVD.
    """
    from store import put_klines
    try:
        # Paginate if limit > 1000 is ever requested; single call handles up to 1000
        url = (
            "https://data-api.binance.vision/api/v3/klines"
            f"?symbol=BTCUSDT&interval={interval_api}&limit={min(limit, 1000)}"
        )
        d = _get(url)
        now_ms = int(time.time() * 1000)
        rows = []
        for c in d:
            open_ms = int(c[0])
            close_ms = int(c[6])
            # Drop the currently forming bar strictly
            if close_ms > now_ms:
                continue
            rows.append((
                open_ms // 1000,
                float(c[1]),
                float(c[2]),
                float(c[3]),
                float(c[4]),
                float(c[5]),
                float(c[7]),   # quote_vol (USDT)
                float(c[9]),   # taker_buy_base_vol (BTC)
            ))
        if not rows:
            return CollectResult(f"binance-vision-{interval_store}", False, note="no closed bars")
        put_klines(con, "binance", "BTCUSDT", interval_store, rows)
        return CollectResult(
            f"binance-vision-{interval_store}",
            True,
            rows[-1][0],
            len(rows),
            extra={"venue": "binance", "symbol": "BTCUSDT", "last_close": rows[-1][4]},
        )
    except Exception as e:
        return CollectResult(f"binance-vision-{interval_store}", False, note=f"{type(e).__name__}: {e}")


def okx_klines(con, interval, limit=300):
    """OKX spot candles failover (confirmed bars only, c[8] == '1')."""
    from store import put_klines
    try:
        d = _get(f"https://www.okx.com/api/v5/market/candles?instId=BTC-USDT&bar={interval}&limit={min(limit, 300)}")
        if d.get("code") != "0":
            return CollectResult(f"okx-{interval}", False, note=f"okx code {d.get('code')}")
        rows = [
            (_ms(c[0]), float(c[1]), float(c[2]), float(c[3]), float(c[4]), float(c[5]), float(c[7]) if len(c) > 7 else 0.0, 0.0)
            for c in d["data"]
            if len(c) < 9 or str(c[8]) == "1"
        ][::-1]
        if not rows:
            return CollectResult(f"okx-{interval}", False, note="no closed bars")
        put_klines(con, "okx", "BTC-USDT", interval, rows)
        return CollectResult(
            f"okx-{interval}",
            True,
            rows[-1][0],
            len(rows),
            extra={"venue": "okx", "symbol": "BTC-USDT", "last_close": rows[-1][4]},
        )
    except Exception as e:
        return CollectResult(f"okx-{interval}", False, note=f"{type(e).__name__}: {e}")


def coinbase_klines(con, granularity, interval, limit=300):
    """Coinbase spot candles failover — drops forming candle strictly."""
    from store import put_klines
    try:
        d = _get(f"https://api.exchange.coinbase.com/products/BTC-USD/candles?granularity={granularity}")
        cutoff = int(time.time())
        rows = []
        for r in d:
            ts = int(r[0])
            if ts + int(granularity) > cutoff:
                continue
            rows.append((ts, float(r[3]), float(r[2]), float(r[1]), float(r[4]), float(r[5]), 0.0, 0.0))
        rows.sort()
        rows = rows[-limit:]
        if not rows:
            return CollectResult(f"coinbase-{interval}", False, note="no closed bars")
        put_klines(con, "coinbase", "BTC-USD", interval, rows)
        return CollectResult(
            f"coinbase-{interval}",
            True,
            rows[-1][0],
            len(rows),
            extra={"venue": "coinbase", "symbol": "BTC-USD", "last_close": rows[-1][4]},
        )
    except Exception as e:
        return CollectResult(f"coinbase-{interval}", False, note=f"{type(e).__name__}: {e}")


def klines_with_failover(con, interval):
    """Binance Vision primary (exact taker_buy_vol + quote_vol), OKX/Coinbase failover."""
    plan = {
        "1Dutc": [
            ("binance", lambda: binance_vision_klines(con, "1d", "1Dutc", 450)),
            ("okx", lambda: okx_klines(con, "1Dutc", 300)),
            ("coinbase", lambda: coinbase_klines(con, 86400, "1Dutc", 300)),
        ],
        "4H": [
            ("binance", lambda: binance_vision_klines(con, "4h", "4H", 300)),
            ("okx", lambda: okx_klines(con, "4H", 300)),
        ],
        "1H": [
            ("binance", lambda: binance_vision_klines(con, "1h", "1H", 750)),
            ("okx", lambda: okx_klines(con, "1H", 300)),
            ("coinbase", lambda: coinbase_klines(con, 3600, "1H", 300)),
        ],
    }[interval]
    tried = []
    for venue, fn in plan:
        r = fn()
        if r.ok:
            return r
        tried.append(f"{venue}: {r.note[:40]}")
    return CollectResult(f"klines-{interval}", False, note="; ".join(tried))


# ---------------------------------------------------------------- 2. LIVE SPOT + L2 ORDER BOOKS

def live_spot_venues(con):
    """Same-session spot tickers across Coinbase, Kraken, OKX, and Binance Vision."""
    venues = {}
    notes = []
    ts_now = int(time.time())

    for name, fn in [
        ("coinbase", lambda: float(_get("https://api.exchange.coinbase.com/products/BTC-USD/ticker")["price"])),
        ("kraken", lambda: float(next(iter(_get("https://api.kraken.com/0/public/Ticker?pair=XBTUSD")["result"].values()))["c"][0])),
        ("okx", lambda: float(_get("https://www.okx.com/api/v5/market/ticker?instId=BTC-USDT")["data"][0]["last"])),
        ("binance", lambda: float(_get("https://data-api.binance.vision/api/v3/ticker/price?symbol=BTCUSDT")["price"])),
    ]:
        try:
            venues[name] = fn()
        except Exception as e:
            notes.append(f"{name}: {type(e).__name__}")

    return CollectResult(
        "live-spot",
        len(venues) >= 2,
        ts_now if venues else 0,
        len(venues),
        note="; ".join(notes),
        extra={"prices": venues, "ts": ts_now},
    )


def _book_metrics(bids, asks):
    """bids/asks: list of (price, qty_btc). Enforce valid, uncrossed book and full-side band coverage."""
    def _clean_side(rows):
        if not isinstance(rows, (list, tuple)) or not rows:
            return None
        levels = {}
        for row in rows:
            if not isinstance(row, (list, tuple)) or len(row) < 2:
                return None
            p = float(row[0])
            q = float(row[1])
            if not (p == p and q == q and p > 0 and q >= 0 and p < 1e9 and q < 1e9):
                return None
            if p in levels and levels[p] != q:
                return None  # conflicting duplicate price level
            levels[p] = q
        return levels if levels else None

    bid_map = _clean_side(bids)
    ask_map = _clean_side(asks)
    if not bid_map or not ask_map:
        return None
    best_bid = max(bid_map.keys())
    best_ask = min(ask_map.keys())
    if best_bid <= 0 or best_ask <= 0 or best_bid >= best_ask:
        return None  # crossed or invalid book
    min_bid = min(bid_map.keys())
    max_ask = max(ask_map.keys())
    mid = (best_bid + best_ask) / 2.0

    bands = {}
    for pct in (0.5, 1.0, 2.0):
        lo = mid * (1.0 - pct / 100.0)
        hi = mid * (1.0 + pct / 100.0)
        bid_ok = min_bid <= lo
        ask_ok = max_ask >= hi
        b_btc = sum(q for p, q in bid_map.items() if p >= lo) if bid_ok else None
        a_btc = sum(q for p, q in ask_map.items() if p <= hi) if ask_ok else None
        bands[pct] = {
            "bid_btc": b_btc,
            "ask_btc": a_btc,
            "coverage": {
                "mid": round(mid, 2),
                "lo": round(lo, 2),
                "hi": round(hi, 2),
                "min_bid": round(min_bid, 2),
                "max_ask": round(max_ask, 2),
                "bid_complete": bid_ok,
                "ask_complete": ask_ok,
            },
        }
    # Largest single resting price level within +-3%
    near_bids = [(p, q) for p, q in bid_map.items() if p >= mid * 0.97]
    near_asks = [(p, q) for p, q in ask_map.items() if p <= mid * 1.03]
    top_bid = max(near_bids, key=lambda x: x[1]) if near_bids else None
    top_ask = max(near_asks, key=lambda x: x[1]) if near_asks else None
    return {"mid": mid, "bands": bands, "top_bid": top_bid, "top_ask": top_ask}


def order_books(con):
    """Live L2 REST order-book snapshots (visible resting liquidity only, NOT liquidation estimates)."""
    ts_now = int(time.time())
    per_venue = {}
    notes = []

    # Coinbase L2
    try:
        d = _get("https://api.exchange.coinbase.com/products/BTC-USD/book?level=2")
        bids = [(float(x[0]), float(x[1])) for x in d.get("bids", [])]
        asks = [(float(x[0]), float(x[1])) for x in d.get("asks", [])]
        m = _book_metrics(bids, asks)
        if m:
            per_venue["coinbase"] = m
    except Exception as e:
        notes.append(f"coinbase: {type(e).__name__}")

    # OKX L2 (strictly books-full?sz=5000; no truncated books?sz=400 fallback)
    okx_endpoint = None
    try:
        d = _get("https://www.okx.com/api/v5/market/books-full?instId=BTC-USDT&sz=5000")
        cand = (d.get("data") or [{}])[0]
        if cand.get("bids") and cand.get("asks"):
            bids = [(float(x[0]), float(x[1])) for x in cand.get("bids", [])]
            asks = [(float(x[0]), float(x[1])) for x in cand.get("asks", [])]
            m = _book_metrics(bids, asks)
            if m:
                per_venue["okx"] = m
                okx_endpoint = "books-full"
            else:
                notes.append("okx: invalid/crossed book")
        else:
            notes.append("okx: empty books-full")
    except Exception as e:
        notes.append(f"okx: {type(e).__name__}")

    # Kraken Depth (top 500 levels)
    try:
        d = _get("https://api.kraken.com/0/public/Depth?pair=XBTUSD&count=500")
        res = next(iter((d.get("result") or {}).values()))
        bids = [(float(x[0]), float(x[1])) for x in res.get("bids", [])]
        asks = [(float(x[0]), float(x[1])) for x in res.get("asks", [])]
        m = _book_metrics(bids, asks)
        if m:
            per_venue["kraken"] = m
    except Exception as e:
        notes.append(f"kraken: {type(e).__name__}")

    # Binance Vision L2 Depth (5000 levels for full +-2% coverage)
    try:
        d = _get("https://data-api.binance.vision/api/v3/depth?symbol=BTCUSDT&limit=5000")
        bids = [(float(x[0]), float(x[1])) for x in d.get("bids", [])]
        asks = [(float(x[0]), float(x[1])) for x in d.get("asks", [])]
        m = _book_metrics(bids, asks)
        if m:
            per_venue["binance"] = m
    except Exception as e:
        notes.append(f"binance: {type(e).__name__}")

    if not per_venue:
        return CollectResult("order-books", False, note="; ".join(notes))

    # Aggregate per band ONLY across venues with full-side coverage on both bid and ask edges
    agg_bands = {}
    for pct in (0.5, 1.0, 2.0):
        covered_venues = []
        uncovered_venues = []
        for vname, vdata in per_venue.items():
            bd = vdata["bands"][pct]
            cov = bd["coverage"]
            if cov["bid_complete"] and cov["ask_complete"] and bd["bid_btc"] is not None and bd["ask_btc"] is not None:
                covered_venues.append(vname)
            else:
                uncovered_venues.append(vname)
        if covered_venues:
            b_tot = sum(per_venue[v]["bands"][pct]["bid_btc"] for v in covered_venues)
            a_tot = sum(per_venue[v]["bands"][pct]["ask_btc"] for v in covered_venues)
            imb = ((b_tot - a_tot) / (b_tot + a_tot) * 100.0) if (b_tot + a_tot) > 0 else None
        else:
            b_tot = a_tot = imb = None
        agg_bands[pct] = {
            "bid_btc": b_tot,
            "ask_btc": a_tot,
            "imb_pct": imb,
            "covered_venues": covered_venues,
            "uncovered_venues": uncovered_venues,
            "per_venue_coverage": {v: per_venue[v]["bands"][pct]["coverage"] for v in per_venue},
        }

    best_bid_wall = None
    best_ask_wall = None
    for vname, vdata in per_venue.items():
        if vdata["top_bid"] and (best_bid_wall is None or vdata["top_bid"][1] > best_bid_wall[1]):
            best_bid_wall = (vdata["top_bid"][0], vdata["top_bid"][1], vname)
        if vdata["top_ask"] and (best_ask_wall is None or vdata["top_ask"][1] > best_ask_wall[1]):
            best_ask_wall = (vdata["top_ask"][0], vdata["top_ask"][1], vname)

    return CollectResult(
        "order-books",
        True,
        ts_now,
        len(per_venue),
        note="; ".join(notes),
        extra={
            "venues": list(per_venue.keys()),
            "okx_endpoint_used": okx_endpoint,
            "bands": agg_bands,
            "top_bid_wall": best_bid_wall,
            "top_ask_wall": best_ask_wall,
        },
    )


# ---------------------------------------------------------------- 3. DERIVATIVES (OKX + Deribit + CMC)

def _filter_closed_okx_perp_taker(raw_rows, now_s, bar_sec=86400):
    """Filter OKX perp taker rows to strictly closed, aligned bars; dedup exact & quarantine conflicts."""
    offset = 28800 if bar_sec == 86400 else 0  # OKX 1D contract bars open at 00:00 SGT (16:00 UTC)
    slots = {}
    conflicts = set()
    for r in raw_rows or []:
        if not isinstance(r, (list, tuple)) or len(r) < 3:
            continue
        try:
            ms = int(r[0])
            sell = float(r[1])
            buy = float(r[2])
        except (TypeError, ValueError):
            continue
        if ms < 0 or ms % 1000 != 0:
            continue
        ts_s = ms // 1000
        if (ts_s + offset) % bar_sec != 0 or ts_s + bar_sec > now_s:
            continue
        if not (sell == sell and buy == buy and sell >= 0 and buy >= 0):
            continue
        vals = (sell, buy)
        if ts_s in conflicts:
            continue
        if ts_s in slots:
            if slots[ts_s] != vals:
                conflicts.add(ts_s)
                slots.pop(ts_s, None)
            continue
        slots[ts_s] = vals
    return [(t, slots[t][0], slots[t][1]) for t in sorted(slots.keys())]


def _filter_closed_okx_perp_taker_1h(raw_rows, now_s):
    """Filter OKX 1H perp taker rows to strictly closed 1h bars (ts + 3600 <= now_s), oldest -> newest."""
    return _filter_closed_okx_perp_taker(raw_rows, now_s, bar_sec=3600)


def _filter_closed_okx_oi(raw_rows, now_s, bar_sec=14400):
    """Filter OKX OI history to strictly closed, aligned bars; dedup exact & quarantine conflicts."""
    slots = {}
    conflicts = set()
    for r in raw_rows or []:
        if not isinstance(r, (list, tuple)) or len(r) < 4:
            continue
        try:
            ms = int(r[0])
            oi_btc = float(r[2])
            oi_usd = float(r[3])
        except (TypeError, ValueError):
            continue
        if ms < 0 or ms % 1000 != 0:
            continue
        ts_s = ms // 1000
        if ts_s % bar_sec != 0 or ts_s + bar_sec > now_s:
            continue
        if not (oi_btc == oi_btc and oi_usd == oi_usd and oi_btc >= 0 and oi_usd >= 0):
            continue
        vals = (oi_btc, oi_usd)
        if ts_s in conflicts:
            continue
        if ts_s in slots:
            if slots[ts_s] != vals:
                conflicts.add(ts_s)
                slots.pop(ts_s, None)
            continue
        slots[ts_s] = vals
    return [(t, slots[t][0], slots[t][1]) for t in sorted(slots.keys())]


def _filter_closed_okx_4h_oi(raw_rows, now_s):
    """Filter OKX 4H OI history to strictly closed, aligned 4h bars; dedup exact & quarantine conflicts."""
    return _filter_closed_okx_oi(raw_rows, now_s, bar_sec=14400)


def _parse_okx_funding_state(f_cur, hist_rows, now_s):
    """Separate OKX upcoming 8h forecast funding from settled realizedRate history with conflict guards."""
    forecast_pct = None
    interval_verified = False
    cur_ts = None
    if isinstance(f_cur, dict):
        try:
            cur_ms = int(f_cur["fundingTime"]) if f_cur.get("fundingTime") not in (None, "") else None
            nxt_ms = int(f_cur["nextFundingTime"]) if f_cur.get("nextFundingTime") not in (None, "") else None
            interval_verified = bool(cur_ms is not None and nxt_ms is not None and (nxt_ms - cur_ms) == 28800000)
            if f_cur.get("fundingRate") not in (None, ""):
                cand = float(f_cur["fundingRate"]) * 100.0
                if cand == cand and -1.0 <= cand <= 1.0:
                    forecast_pct = cand
            if f_cur.get("ts") not in (None, ""):
                cur_ts = min(_ms(f_cur["ts"]), now_s)
        except (TypeError, ValueError):
            forecast_pct = None
            interval_verified = False

    settled_map = {}
    conflicts = set()
    for r in hist_rows or []:
        if not isinstance(r, dict):
            continue
        try:
            ts_settled = _ms(r["fundingTime"])
        except (KeyError, TypeError, ValueError):
            continue
        if ts_settled > now_s or (ts_settled % 28800) != 0:
            continue
        raw_rate = r.get("realizedRate")
        if raw_rate in (None, ""):
            raw_rate = r.get("fundingRate")
        if raw_rate in (None, ""):
            continue
        try:
            rate_pct = float(raw_rate) * 100.0
        except (TypeError, ValueError):
            continue
        if not (rate_pct == rate_pct and -1.0 <= rate_pct <= 1.0):
            continue
        if ts_settled in conflicts:
            continue
        if ts_settled in settled_map:
            if abs(settled_map[ts_settled] - rate_pct) > 1e-12:
                conflicts.add(ts_settled)
                settled_map.pop(ts_settled, None)
            continue
        settled_map[ts_settled] = rate_pct

    settled_rows = sorted(settled_map.items())
    last_settled_ts = settled_rows[-1][0] if settled_rows else None
    last_settled_pct = settled_rows[-1][1] if settled_rows else None

    # Count consecutive settled 8h intervals backwards from latest valid settled slot
    consec = 0
    if last_settled_ts is not None:
        cursor = last_settled_ts
        while cursor in settled_map:
            consec += 1
            cursor -= 28800

    return {
        "funding_forecast_8h_pct": forecast_pct,
        "funding_interval_verified": interval_verified,
        "funding_pct": forecast_pct if interval_verified else None,
        "funding_ts": cur_ts,
        "settled_rows": settled_rows,
        "funding_last_settled_8h_pct": last_settled_pct,
        "funding_last_settled_ts": last_settled_ts,
        "funding_settled_consecutive_n": consec,
        "funding_settled_conflicts": len(conflicts),
    }


def okx_derivs(con):
    """OKX funding (+100 historical 8h samples), OI (+4H history), perp basis, perp taker flow, top-trader L/S."""
    from store import put_funding_many, put_oi_many, put_perp_taker
    extra = {}
    notes = []
    stamp = 0
    now_s = int(time.time())

    # Current funding (upcoming forecast) + up to 300 settled 8h realizedRate intervals (~100 days!)
    try:
        f_cur = _get("https://www.okx.com/api/v5/public/funding-rate?instId=BTC-USDT-SWAP")["data"][0]
        existing_n = con.execute("SELECT COUNT(*) FROM funding WHERE venue='okx' AND (ts % 28800)=0").fetchone()[0]
        pages = 3 if existing_n < 270 else 1
        hist_raw = []
        after_ms = None
        for _ in range(pages):
            url = "https://www.okx.com/api/v5/public/funding-rate-history?instId=BTC-USDT-SWAP&limit=100"
            if after_ms:
                url += f"&after={after_ms}"
            batch = _get(url).get("data") or []
            if not batch:
                break
            hist_raw.extend(batch)
            oldest = min(int(r["fundingTime"]) for r in batch)
            if oldest == after_ms:
                break
            after_ms = oldest

        f_state = _parse_okx_funding_state(f_cur, hist_raw, now_s)
        if f_state["settled_rows"]:
            put_funding_many(con, "okx", "BTC-USDT-SWAP", f_state["settled_rows"])
        if f_state["funding_pct"] is not None:
            extra["funding_pct"] = f_state["funding_pct"]
        extra["funding_forecast_8h_pct"] = f_state["funding_forecast_8h_pct"]
        extra["funding_interval_verified"] = f_state["funding_interval_verified"]
        extra["funding_last_settled_8h_pct"] = f_state["funding_last_settled_8h_pct"]
        extra["funding_last_settled_ts"] = f_state["funding_last_settled_ts"]
        extra["funding_settled_consecutive_n"] = f_state["funding_settled_consecutive_n"]
        extra["funding_settled_conflicts"] = f_state["funding_settled_conflicts"]
        stamp = max(stamp, f_state["funding_ts"] or f_state["funding_last_settled_ts"] or 0)
    except Exception as e:
        notes.append(f"funding: {type(e).__name__}")

    # Current OI + perp/spot basis
    try:
        o_cur = _get("https://www.okx.com/api/v5/public/open-interest?instId=BTC-USDT-SWAP")["data"][0]
        oi_btc = float(o_cur.get("oiCcy") or 0.0)
        ots = min(_ms(o_cur.get("ts") or now_s * 1000), now_s)
        perp_px = float(_get("https://www.okx.com/api/v5/market/ticker?instId=BTC-USDT-SWAP")["data"][0]["last"])
        spot_px = float(_get("https://www.okx.com/api/v5/market/ticker?instId=BTC-USDT")["data"][0]["last"])
        put_oi_many(con, "okx", "BTC-USDT-SWAP", [(ots, oi_btc, oi_btc * perp_px)])
        extra["oi_btc"] = oi_btc
        extra["oi_usd"] = oi_btc * perp_px
        extra["perp_px"] = perp_px
        extra["basis_pct"] = (perp_px / spot_px - 1.0) * 100.0
        stamp = max(stamp, ots)
    except Exception as e:
        notes.append(f"oi-cur: {type(e).__name__}")

    # 4H OI history (strictly closed 4h bars for 4H & 24H OI delta)
    try:
        oh = _get("https://www.okx.com/api/v5/rubik/stat/contracts/open-interest-history?instId=BTC-USDT-SWAP&period=4H&limit=30")["data"]
        # [ts_ms, oi_contracts, oi_btc, oi_usd], newest first; drop any bar whose 4h window has not closed yet
        oh_rows = _filter_closed_okx_4h_oi(oh, now_s)
        con.execute(
            "DELETE FROM open_interest WHERE venue='okx' AND symbol='BTC-USDT-SWAP-4H' AND ts + 14400 > ?",
            (now_s,),
        )
        con.commit()
        if oh_rows:
            put_oi_many(con, "okx", "BTC-USDT-SWAP-4H", oh_rows)
        if len(oh_rows) >= 2 and (oh_rows[-1][0] - oh_rows[-2][0]) == 14400:
            extra["oi_4h_delta_btc"] = oh_rows[-1][1] - oh_rows[-2][1]
            extra["oi_4h_delta_pct"] = (oh_rows[-1][1] / oh_rows[-2][1] - 1.0) * 100.0 if oh_rows[-2][1] else None
        if len(oh_rows) >= 7 and (oh_rows[-1][0] - oh_rows[-7][0]) == 6 * 14400:
            extra["oi_24h_delta_btc"] = oh_rows[-1][1] - oh_rows[-7][1]
            extra["oi_24h_delta_pct"] = (oh_rows[-1][1] / oh_rows[-7][1] - 1.0) * 100.0 if oh_rows[-7][1] else None
    except Exception as e:
        notes.append(f"oi-hist: {type(e).__name__}")

    # Perp taker volume (1D, unit=0 -> BTC) -> Perp CVD 7D / 30D
    try:
        tv = _get("https://www.okx.com/api/v5/rubik/stat/taker-volume-contract?instId=BTC-USDT-SWAP&period=1D&unit=0&limit=35")["data"]
        # [ts_ms, sell_btc, buy_btc], newest first; drop any bar whose 24h window has not closed yet
        tv_rows = _filter_closed_okx_perp_taker(tv, now_s)
        con.execute(
            "DELETE FROM perp_taker WHERE venue='okx' AND symbol='BTC-USDT-SWAP' AND interval='1D' AND ts + 86400 > ?",
            (now_s,),
        )
        con.commit()
        if tv_rows:
            put_perp_taker(con, "okx", "BTC-USDT-SWAP", "1D", tv_rows)
    except Exception as e:
        notes.append(f"perp-taker: {type(e).__name__}")

    # Perp taker volume (1H, unit=0 -> BTC) -> Perp CVD 1H / 4H / 24H
    try:
        tv1h = _get("https://www.okx.com/api/v5/rubik/stat/taker-volume-contract?instId=BTC-USDT-SWAP&period=1H&unit=0&limit=48")["data"]
        # [ts_ms, sell_btc, buy_btc], newest first; drop any bar whose 1h window has not closed yet
        tv1h_rows = _filter_closed_okx_perp_taker_1h(tv1h, now_s)
        con.execute(
            "DELETE FROM perp_taker WHERE venue='okx' AND symbol='BTC-USDT-SWAP' AND interval='1H' AND ts + 3600 > ?",
            (now_s,),
        )
        con.commit()
        if tv1h_rows:
            put_perp_taker(con, "okx", "BTC-USDT-SWAP", "1H", tv1h_rows)
    except Exception as e:
        notes.append(f"perp-taker-1h: {type(e).__name__}")

    # Perp taker volume (5m & 15m, unit=0 -> BTC) -> F3/F4 short-TF Perp CVD
    for p_label, p_sec, p_lim in (("5m", 300, 24), ("15m", 900, 16)):
        try:
            tv_s = _get(
                f"https://www.okx.com/api/v5/rubik/stat/taker-volume-contract?instId=BTC-USDT-SWAP&period={p_label}&unit=0&limit={p_lim}"
            )["data"]
            tv_s_rows = _filter_closed_okx_perp_taker(tv_s, now_s, bar_sec=p_sec)
            con.execute(
                "DELETE FROM perp_taker WHERE venue='okx' AND symbol='BTC-USDT-SWAP' AND interval=? AND ts + ? > ?",
                (p_label, p_sec, now_s),
            )
            con.commit()
            if tv_s_rows:
                put_perp_taker(con, "okx", "BTC-USDT-SWAP", p_label, tv_s_rows)
        except Exception as e:
            notes.append(f"perp-taker-{p_label}: {type(e).__name__}")

    # 1H OI history (strictly closed 1H marks -> exact 1H OI delta in F4)
    try:
        oi1h = _get("https://www.okx.com/api/v5/rubik/stat/contracts/open-interest-history?instId=BTC-USDT-SWAP&period=1H&limit=8")["data"]
        oi1h_rows = _filter_closed_okx_oi(oi1h, now_s, bar_sec=3600)
        con.execute("DELETE FROM open_interest WHERE venue='okx' AND symbol='BTC-USDT-SWAP-1H' AND ts + 3600 > ?", (now_s,))
        con.commit()
        if oi1h_rows:
            put_oi_many(con, "okx", "BTC-USDT-SWAP-1H", oi1h_rows)
    except Exception as e:
        notes.append(f"oi-1h: {type(e).__name__}")

    # 5m OI history (strictly closed 5m marks -> exact 15m OI delta in F4; 3h headroom)
    try:
        oi5 = _get("https://www.okx.com/api/v5/rubik/stat/contracts/open-interest-history?instId=BTC-USDT-SWAP&period=5m&limit=36")["data"]
        oi5_rows = _filter_closed_okx_oi(oi5, now_s, bar_sec=300)
        con.execute("DELETE FROM open_interest WHERE venue='okx' AND symbol='BTC-USDT-SWAP-5M' AND ts + 300 > ?", (now_s,))
        con.commit()
        if oi5_rows:
            put_oi_many(con, "okx", "BTC-USDT-SWAP-5M", oi5_rows)
    except Exception as e:
        notes.append(f"oi-5m: {type(e).__name__}")

    # OKX 1m swap candles (closed flag c[8]=='1' only, limit=300 + gap-fill via history-candles)
    try:
        from store import put_minute_bars

        def _parse_okx_1m(raw_list):
            parsed = []
            for c in raw_list or []:
                if len(c) >= 9 and str(c[8]) != "1":
                    continue
                ts_s = _ms(c[0])
                if ts_s % 60 != 0 or ts_s + 60 > now_s:
                    continue
                vol_btc = float(c[6]) if len(c) > 6 else 0.0
                qv_usd = float(c[7]) if len(c) > 7 else 0.0
                parsed.append((ts_s, float(c[1]), float(c[2]), float(c[3]), float(c[4]), vol_btc, qv_usd, 0.0, 0))
            return parsed

        m1_d = _get("https://www.okx.com/api/v5/market/candles?instId=BTC-USDT-SWAP&bar=1m&limit=300")
        m1_by_ts = {}
        if m1_d.get("code") == "0":
            for row in _parse_okx_1m(m1_d.get("data")):
                m1_by_ts[row[0]] = row

        # Backfill any missing gap between prior DB high-water mark and oldest fetched bar (capped at 5 pages)
        if m1_by_ts:
            oldest_new = min(m1_by_ts.keys())
            prev_row = con.execute(
                "SELECT MAX(ts) FROM minute_bars WHERE venue='okx' AND symbol='BTC-USDT-SWAP' AND ts < ?",
                (oldest_new,),
            ).fetchone()
            prev_ts = int(prev_row[0]) if prev_row and prev_row[0] is not None else None
            if prev_ts is not None and (oldest_new - prev_ts) > 60 and (now_s - prev_ts) <= 24 * 3600:
                cursor_ms = oldest_new * 1000
                for _ in range(5):
                    bf_d = _get(
                        f"https://www.okx.com/api/v5/market/history-candles?instId=BTC-USDT-SWAP&bar=1m&after={cursor_ms}&limit=100"
                    )
                    if bf_d.get("code") != "0" or not bf_d.get("data"):
                        break
                    bf_rows = _parse_okx_1m(bf_d.get("data"))
                    if not bf_rows:
                        break
                    for row in bf_rows:
                        m1_by_ts[row[0]] = row
                    page_oldest = min(r[0] for r in bf_rows)
                    if page_oldest <= prev_ts + 60:
                        break
                    cursor_ms = page_oldest * 1000

        m1_rows = sorted(m1_by_ts.values())
        if m1_rows:
            put_minute_bars(con, "okx", "BTC-USDT-SWAP", m1_rows)
    except Exception as e:
        notes.append(f"okx-1m: {type(e).__name__}")

    # Top-trader long/short account ratio (4H)
    try:
        ls = _get("https://www.okx.com/api/v5/rubik/stat/contracts/long-short-account-ratio-contract-top-trader?instId=BTC-USDT-SWAP&period=4H&limit=5")["data"]
        if ls:
            ratio = float(ls[0][1])
            extra["top_ls_ratio"] = ratio
            extra["top_long_pct"] = (ratio / (1.0 + ratio)) * 100.0
    except Exception as e:
        notes.append(f"top-ls: {type(e).__name__}")

    return CollectResult("okx-derivs", bool(extra), stamp or now_s, len(extra), note="; ".join(notes), extra=extra)


def _compute_options_pc_and_max_pain(all_opt, near_expiry):
    """Compute all-expiry Put/Call OI ratio and near-expiry Max Pain strike from Deribit book summary."""
    put_oi = 0.0
    call_oi = 0.0
    near_strikes = {}
    for r in all_opt or []:
        parts = str(r.get("instrument_name", "")).split("-")
        if len(parts) < 4:
            continue
        opt_type = parts[3].upper()
        oi_c = float(r.get("open_interest") or 0.0)
        if oi_c <= 0:
            continue
        if opt_type == "P":
            put_oi += oi_c
        elif opt_type == "C":
            call_oi += oi_c
        if near_expiry and parts[1] == near_expiry:
            try:
                strike = float(parts[2])
            except ValueError:
                continue
            c_tot, p_tot = near_strikes.get(strike, (0.0, 0.0))
            if opt_type == "C":
                near_strikes[strike] = (c_tot + oi_c, p_tot)
            elif opt_type == "P":
                near_strikes[strike] = (c_tot, p_tot + oi_c)

    pc_ratio = (put_oi / call_oi) if call_oi > 0 else None
    max_pain = None
    if near_strikes:
        strikes = sorted(near_strikes.keys())
        best_payout = None
        for settle in strikes:
            payout = 0.0
            for k, (c_oi, p_oi) in near_strikes.items():
                if settle > k and c_oi > 0:
                    payout += (settle - k) * c_oi
                elif settle < k and p_oi > 0:
                    payout += (k - settle) * p_oi
            if best_payout is None or payout < best_payout:
                best_payout = payout
                max_pain = settle
    return {
        "put_call_oi_ratio": pc_ratio,
        "total_put_oi_contracts": put_oi if (put_oi + call_oi) > 0 else None,
        "total_call_oi_contracts": call_oi if (put_oi + call_oi) > 0 else None,
        "max_pain_usd": max_pain,
        "max_pain_expiry": near_expiry if max_pain is not None else None,
    }


def _compute_per_expiry_options(all_opt, mark_rows, spot, near_expiry, largest_expiry, now_s):
    """T4: Build expiry-matched Deribit option summaries separating target expiry vs largest OI expiry."""
    by_exp = {}
    for r in all_opt or []:
        parts = str(r.get("instrument_name", "")).split("-")
        if len(parts) < 4:
            continue
        ex = parts[1]
        opt_type = parts[3].upper()
        if opt_type not in ("C", "P"):
            continue
        try:
            strike = float(parts[2])
        except ValueError:
            continue
        oi_c = float(r.get("open_interest") or 0.0)
        if oi_c <= 0:
            continue
        rec = by_exp.setdefault(ex, {"call_oi": 0.0, "put_oi": 0.0, "strikes": {}})
        c_s, p_s = rec["strikes"].get(strike, (0.0, 0.0))
        if opt_type == "C":
            rec["call_oi"] += oi_c
            rec["strikes"][strike] = (c_s + oi_c, p_s)
        else:
            rec["put_oi"] += oi_c
            rec["strikes"][strike] = (c_s, p_s + oi_c)

    if not by_exp:
        return []

    def _exp_ts(exp_s):
        try:
            return calendar.timegm(time.strptime(exp_s, "%d%b%y")) + 8 * 3600
        except ValueError:
            return None

    # Candidate material expiries: near (>=7 DTE target), largest overall OI, top 3 within 30d
    reasons_map = {}
    if near_expiry and near_expiry in by_exp:
        reasons_map.setdefault(near_expiry, []).append("target_7dte")
    if largest_expiry and largest_expiry in by_exp:
        reasons_map.setdefault(largest_expiry, []).append("largest_oi")
    cand_30 = []
    for ex, rec in by_exp.items():
        ets = _exp_ts(ex)
        if ets is None:
            continue
        dte_v = (ets - now_s) / 86400.0
        if 0.0 < dte_v <= 30.5:
            cand_30.append((ex, rec["call_oi"] + rec["put_oi"]))
    for ex, _ in sorted(cand_30, key=lambda x: -x[1])[:3]:
        reasons_map.setdefault(ex, []).append("upcoming_top_oi")

    iv_by_exp = {}
    for r in mark_rows or []:
        ex = str(r.get("instrument_name", "")).split("-")[1]
        if ex in reasons_map and r.get("mark_iv"):
            iv_by_exp.setdefault(ex, []).append(r)

    out = []
    for ex in sorted(reasons_map.keys(), key=lambda e: _exp_ts(e) or 9999999999):
        ets = _exp_ts(ex)
        if ets is None:
            continue
        rec = by_exp[ex]
        call_oi = rec["call_oi"]
        put_oi = rec["put_oi"]
        tot_oi = call_oi + put_oi
        pc = (put_oi / call_oi) if call_oi > 0 else None
        strikes = sorted(rec["strikes"].keys())
        max_pain = None
        if strikes:
            best_pay = None
            for settle in strikes:
                pay = 0.0
                for k, (co, po) in rec["strikes"].items():
                    if settle > k and co > 0:
                        pay += (settle - k) * co
                    elif settle < k and po > 0:
                        pay += (k - settle) * po
                if best_pay is None or pay < best_pay:
                    best_pay = pay
                    max_pain = settle
        atm_iv = None
        if spot and iv_by_exp.get(ex):
            atm_r = min(iv_by_exp[ex], key=lambda r: abs(r["strike"] - spot))
            atm_iv = round(float(atm_r["mark_iv"]), 2)
        top_strikes = sorted(
            rec["strikes"].items(),
            key=lambda kv: -(kv[1][0] + kv[1][1]),
        )[:5]
        out.append({
            "venue": "deribit",
            "expiry": ex,
            "expiry_ts": int(ets),
            "expiry_utc": datetime.fromtimestamp(int(ets), tz=timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
            "dte": round((ets - now_s) / 86400.0, 1),
            "selection_reasons": reasons_map[ex],
            "call_oi_contracts": round(call_oi, 1),
            "put_oi_contracts": round(put_oi, 1),
            "total_oi_contracts": round(tot_oi, 1),
            "put_call_oi_ratio": round(pc, 3) if pc is not None else None,
            "max_pain_usd": round(max_pain, 2) if max_pain is not None else None,
            "atm_iv_pct": atm_iv,
            "top_strikes": [
                {"strike": round(float(k), 2), "call_oi": round(v[0], 1), "put_oi": round(v[1], 1)}
                for k, v in top_strikes
            ],
        })
    return out


def deribit_derivs(con):
    """Deribit perpetual funding/OI + options ATM IV, wing spread, total OI, and DVOL (with 240D percentile)."""
    from store import put_funding_many, put_oi_many
    extra = {}
    notes = []
    now_s = int(time.time())

    # Perpetual funding + OI (second independent funding/OI venue!)
    try:
        dp = _get("https://www.deribit.com/api/v2/public/ticker?instrument_name=BTC-PERPETUAL")["result"]
        fr8 = float(dp["funding_8h"]) * 100.0
        idx_px = float(dp["index_price"])
        last_px = float(dp["last_price"])
        oi_usd = float(dp["open_interest"])
        oi_btc = oi_usd / idx_px if idx_px > 0 else 0.0
        ts_s = min(_ms(dp.get("timestamp") or now_s * 1000), now_s)
        put_funding_many(con, "deribit", "BTC-PERPETUAL", [(ts_s, fr8)])
        put_oi_many(con, "deribit", "BTC-PERPETUAL", [(ts_s, oi_btc, oi_usd)])
        extra["perp_funding_8h_pct"] = fr8
        extra["perp_oi_usd"] = oi_usd
        extra["perp_oi_btc"] = oi_btc
        extra["perp_basis_pct"] = (last_px / idx_px - 1.0) * 100.0 if idx_px > 0 else None
    except Exception as e:
        notes.append(f"perp: {type(e).__name__}")

    # Options summary (ATM IV, 0.75x put - 1.25x call wing spread, full option OI across all strikes)
    try:
        idx = _get("https://www.deribit.com/api/v2/public/get_index_price?index_name=btc_usd")
        spot = float(idx["result"]["index_price"])
        bs = _get("https://www.deribit.com/api/v2/public/get_book_summary_by_currency?currency=BTC&kind=option")
        all_opt = bs.get("result") or []

        # Aggregate OI across ALL option instruments first (including deep ITM/OTM rows without mark_iv)
        total_oi_contracts = 0.0
        oi_by_exp = {}
        for r in all_opt:
            parts = str(r.get("instrument_name", "")).split("-")
            if len(parts) < 4:
                continue
            oi_c = float(r.get("open_interest") or 0.0)
            total_oi_contracts += oi_c
            oi_by_exp[parts[1]] = oi_by_exp.get(parts[1], 0.0) + oi_c

        rows = []
        for r in all_opt:
            if not r.get("mark_iv"):
                continue
            parts = str(r.get("instrument_name", "")).split("-")
            try:
                strike = float(parts[2])
            except (IndexError, ValueError):
                continue
            r2 = dict(r)
            r2["strike"] = strike
            rows.append(r2)
        if rows:
            # Sort expiries chronologically by actual date rather than lexicographically
            def _exp_key(exp_s):
                try:
                    return time.strptime(exp_s, "%d%b%y")
                except ValueError:
                    return time.strptime("31DEC99", "%d%b%y")
            expiries = sorted({r["instrument_name"].split("-")[1] for r in rows}, key=_exp_key)
            # Choose nearest expiry with at least 7 days to keep wing IV spread comparable day-to-day
            near = expiries[-1]
            near_dte = None
            for ex in expiries:
                try:
                    # Deribit options expire at 08:00 UTC on expiry date
                    ex_ts = calendar.timegm(time.strptime(ex, "%d%b%y")) + 8 * 3600
                    dte_val = (ex_ts - now_s) / 86400.0
                    if dte_val >= 7.0:
                        near = ex
                        near_dte = round(dte_val, 1)
                        break
                except ValueError:
                    continue
            import compute as _C
            near_rows = [r for r in rows if r["instrument_name"].split("-")[1] == near]
            atm = min(near_rows, key=lambda r: abs(r["strike"] - spot))
            atm_iv = float(atm["mark_iv"])
            extra["atm_iv"] = atm_iv
            put_target, call_target = _C.bs_25d_strikes(spot, atm_iv, near_dte)
            skew_method = "approx_25d_bs"
            if put_target is None or call_target is None:
                put_target, call_target = spot * 0.85, spot * 1.15
                skew_method = "fixed_15pct_fallback"
            puts_pool = [r for r in near_rows if r["instrument_name"].endswith("P") and (r.get("open_interest") or 0) > 0]
            if not puts_pool:
                puts_pool = [r for r in near_rows if r["instrument_name"].endswith("P")]
            calls_pool = [r for r in near_rows if r["instrument_name"].endswith("C") and (r.get("open_interest") or 0) > 0]
            if not calls_pool:
                calls_pool = [r for r in near_rows if r["instrument_name"].endswith("C")]
            if puts_pool and calls_pool:
                put_w = min(puts_pool, key=lambda r: abs(r["strike"] - put_target))
                call_w = min(calls_pool, key=lambda r: abs(r["strike"] - call_target))
                extra["wing_skew"] = float(put_w["mark_iv"]) - float(call_w["mark_iv"])
                extra["skew_method"] = skew_method
                extra["skew_put_strike"] = float(put_w["strike"])
                extra["skew_put_iv"] = float(put_w["mark_iv"])
                extra["skew_put_oi"] = float(put_w.get("open_interest") or 0.0)
                extra["skew_call_strike"] = float(call_w["strike"])
                extra["skew_call_iv"] = float(call_w["mark_iv"])
                extra["skew_call_oi"] = float(call_w.get("open_interest") or 0.0)
            extra["oi_contracts"] = total_oi_contracts
            extra["expiry"] = near
            if near_dte is not None:
                extra["dte"] = near_dte
            pc_mp = _compute_options_pc_and_max_pain(all_opt, near)
            extra.update(pc_mp)

            # Top 3 upcoming expiries within 14.5 days by OI, displayed in chronological DTE order
            all_expiries = sorted(oi_by_exp.keys(), key=_exp_key)
            upcoming = []
            for ex in all_expiries:
                try:
                    ex_ts = calendar.timegm(time.strptime(ex, "%d%b%y")) + 8 * 3600
                    dte_v = (ex_ts - now_s) / 86400.0
                    if 0.0 < dte_v <= 14.5:
                        upcoming.append((ex, round(dte_v, 1), round(oi_by_exp.get(ex, 0.0))))
                except ValueError:
                    continue
            upcoming.sort(key=lambda x: -x[2])
            extra["upcoming_expiries"] = sorted(upcoming[:3], key=lambda x: x[1])
            if oi_by_exp:
                top_ex = max(oi_by_exp, key=lambda k: oi_by_exp[k])
                try:
                    top_dte = round((calendar.timegm(time.strptime(top_ex, "%d%b%y")) + 8 * 3600 - now_s) / 86400.0, 1)
                except ValueError:
                    top_dte = None
                extra["largest_expiry"] = (top_ex, top_dte, round(oi_by_exp[top_ex]))
            extra["per_expiry"] = _compute_per_expiry_options(
                all_opt,
                rows,
                spot,
                near,
                extra["largest_expiry"][0] if extra.get("largest_expiry") else None,
                now_s,
            )
    except Exception as e:
        notes.append(f"options: {type(e).__name__}")

    # DVOL current + 240D daily percentile
    try:
        now_ms = now_s * 1000
        start_ms = (now_s - 250 * 86400) * 1000
        dv = _get(
            "https://www.deribit.com/api/v2/public/get_volatility_index_data"
            f"?currency=BTC&start_timestamp={start_ms}&end_timestamp={now_ms}&resolution=1D"
        )["result"]["data"]
        vals = [float(r[4]) for r in dv if len(r) >= 5]
        if vals:
            cur = vals[-1]
            extra["dvol"] = cur
            if len(vals) >= 30:
                extra["dvol_pct_240d"] = 100.0 * sum(1 for x in vals if x <= cur) / len(vals)
                extra["dvol_n"] = len(vals)
    except Exception as e:
        notes.append(f"dvol: {type(e).__name__}")

    return CollectResult("deribit-derivs", bool(extra), now_s, len(extra), note="; ".join(notes), extra=extra)


def _parse_cmc_funding_avg_pct(payload):
    """Parse CMC market-wide 8h average funding rate in percent from current or legacy schema."""
    data = (payload or {}).get("data") or {}
    val = None
    if data.get("avgFundingRate") is not None:
        # CMC v3 overall endpoint returns a decimal rate (e.g. 0.00001404 -> 0.001404%)
        val = float(data["avgFundingRate"]) * 100.0
    elif (data.get("current") or {}).get("value") is not None:
        val = float(data["current"]["value"])
    if val is not None and -1.0 <= val <= 1.0:
        return val
    return None


def cmc_derivs_and_etf(con):
    """CoinMarketCap public endpoints: US Spot BTC ETF netflow (1D/5D/20D), estimated 24h liquidations & map levels."""
    from store import put_etf_flows
    extra = {}
    notes = []
    now_s = int(time.time())
    etf_stamp = 0

    # US Spot BTC ETF Netflow (chart has ~21 trading days)
    try:
        ch = _get("https://api.coinmarketcap.com/data-api/v3/etf/overview/netflow/chart?category=btc&range=30d&convertId=2781")
        pts = (ch.get("data") or {}).get("points") or []
        etf_rows = []
        for p in pts:
            v = p.get("btcValue") if p.get("btcValue") is not None else p.get("value")
            if v is None or not p.get("timestamp"):
                continue
            fv = float(v)
            if abs(fv) <= 1e-6:  # skip US market-holiday $0 placeholders so windows count trading days only
                continue
            ts_s = _ms(p["timestamp"]) if int(p["timestamp"]) > 1e11 else int(p["timestamp"])
            etf_rows.append((ts_s, fv))
        etf_rows.sort()
        if etf_rows:
            put_etf_flows(con, "cmc", etf_rows)
            etf_stamp = etf_rows[-1][0]
            extra["etf_stamp"] = etf_stamp
            extra["etf_1d"] = etf_rows[-1][1]
            if len(etf_rows) >= 5:
                extra["etf_5d"] = sum(v for _, v in etf_rows[-5:])
            if len(etf_rows) >= 20:
                extra["etf_20d"] = sum(v for _, v in etf_rows[-20:])
    except Exception as e:
        notes.append(f"etf: {type(e).__name__}")

    # Market-wide average funding rate
    try:
        fr = _get("https://api.coinmarketcap.com/data-api/v3/cryptocurrency/funding-rate/overall?marketCapRange.min=50000000")
        cur_pct = _parse_cmc_funding_avg_pct(fr)
        if cur_pct is not None:
            extra["cmc_funding_avg_pct"] = cur_pct
    except Exception as e:
        notes.append(f"funding-avg: {type(e).__name__}")

    # Estimated 24h liquidations summary
    try:
        ls = _get("https://api.coinmarketcap.com/data-api/v3/liquidations/summary?symbol=BTC").get("data") or {}
        if ls.get("total") is not None:
            extra["liq_total"] = float(ls["total"])
            extra["liq_longs"] = float(ls.get("longs") or 0.0)
            extra["liq_shorts"] = float(ls.get("shorts") or 0.0)
            extra["liq_chg_24h"] = float(ls.get("totalChange24h") or 0.0)
    except Exception as e:
        notes.append(f"liq-summary: {type(e).__name__}")

    # Estimated liquidation map key levels (24h & 7d) — strictly labeled ESTIMATED
    for rng, key in [("24h", "liq_map_24h"), ("7d", "liq_map_7d")]:
        try:
            lm = _get(
                "https://api.coinmarketcap.com/data-api/v3/liquidations/map/history"
                f"?exchangeId=8112&baseId=1&scope=token&convertId=2781&range={rng}"
            )
            cards = ((lm.get("data") or {}).get("cards") or {})
            if rng == "24h":
                kl = cards.get("keyLevels") or {}
                ab = cards.get("liquidityAboveBelow") or {}
                extra["liq_est_above_24h"] = float((kl.get("shorts") or {}).get("level")) if (kl.get("shorts") or {}).get("level") else None
                extra["liq_est_below_24h"] = float((kl.get("longs") or {}).get("level")) if (kl.get("longs") or {}).get("level") else None
                a_v = float(ab.get("above") or 0.0)
                b_v = float(ab.get("below") or 0.0)
                if a_v + b_v > 0:
                    extra["liq_est_above_share_pct"] = a_v / (a_v + b_v) * 100.0
            else:
                mag = (cards.get("largestMagnetZone") or {}).get("level")
                extra["liq_est_magnet_7d"] = float(mag) if mag else None
        except Exception as e:
            notes.append(f"{key}: {type(e).__name__}")

    return CollectResult("cmc", bool(extra), now_s, len(extra), note="; ".join(notes), extra=extra)


def _cg_num(val, lo=None, hi=None):
    """Coerce CoinGlass numeric value safely with optional inclusive range bounds."""
    if val is None or isinstance(val, bool):
        return None
    try:
        fv = float(val)
    except (TypeError, ValueError):
        return None
    if fv != fv or fv in (float("inf"), float("-inf")):
        return None
    if lo is not None and fv < lo:
        return None
    if hi is not None and fv > hi:
        return None
    return fv


def _parse_coinglass_btc_overview(html, now_s=None):
    """Parse BTC-only all-venue derivatives metrics from CoinGlass __NEXT_DATA__ blob."""
    if not html:
        return None
    now_s = int(now_s if now_s is not None else time.time())
    m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', html, re.S)
    if not m:
        return None
    try:
        blob = json.loads(m.group(1))
        snap = (((blob.get("props") or {}).get("pageProps") or {}).get("snap")) or {}
    except Exception:
        return None
    if not isinstance(snap, dict) or not snap:
        return None

    upd_raw = snap.get("updateTime")
    src_ts = now_s
    if upd_raw is not None:
        try:
            u = int(upd_raw)
            src_ts = u // 1000 if u > 10**11 else u
        except (TypeError, ValueError):
            return None
        if src_ts > now_s + 300:
            return None

    liq = snap.get("liquidation24h") or {}
    flow = snap.get("flow24h") or {}

    global_oi_usd = _cg_num(snap.get("openInterest"), 1e8, 1e12)
    global_oi_24h_pct = _cg_num(snap.get("oiChangePercent24h"), -95.0, 500.0)
    oi_mcap_pctl = _cg_num(snap.get("oiMcapPct"), 0.0, 100.0)
    btc_funding_8h_pct = _cg_num(snap.get("fundingRate"), -1.0, 1.0)
    btc_funding_ann_pct = _cg_num(snap.get("fundingRateAnnualized"), -5000.0, 5000.0)

    liq_long = _cg_num(liq.get("long"), 0.0, 5e10)
    liq_short = _cg_num(liq.get("short"), 0.0, 5e10)
    liq_total = None
    liq_short_share = None
    if liq_long is not None and liq_short is not None:
        tot = liq_long + liq_short
        if 0.0 <= tot <= 5e10:
            liq_total = round(tot, 2)
            liq_short_share = round(liq_short / tot * 100.0, 2) if tot > 0 else 0.0

    spot_vol = _cg_num(snap.get("spotVolUsd"), 0.0, 1e13)
    fut_vol = _cg_num(snap.get("futuresVolUsd"), 0.0, 1e13)
    fut_spot_ratio = None
    if spot_vol and fut_vol and spot_vol > 0:
        r = fut_vol / spot_vol
        if 0.0 < r <= 200.0:
            fut_spot_ratio = round(r, 2)

    spot_net_24h = _cg_num(flow.get("spotNet"), -1e11, 1e11)
    fut_net_24h = _cg_num(flow.get("futNet"), -1e11, 1e11)
    taker_buy_pct = _cg_num(flow.get("takerBuyPct"), 0.0, 100.0)

    if global_oi_usd is None and liq_total is None:
        return None

    return {
        "ts": src_ts,
        "global_oi_usd": global_oi_usd,
        "global_oi_24h_pct": global_oi_24h_pct,
        "oi_mcap_pctl": oi_mcap_pctl,
        "btc_funding_8h_pct": btc_funding_8h_pct,
        "btc_funding_ann_pct": btc_funding_ann_pct,
        "btc_liq_total_24h_usd": liq_total,
        "btc_liq_longs_24h_usd": round(liq_long, 2) if liq_long is not None else None,
        "btc_liq_shorts_24h_usd": round(liq_short, 2) if liq_short is not None else None,
        "btc_liq_short_share_pct": liq_short_share,
        "fut_spot_vol_ratio": fut_spot_ratio,
        "global_spot_net_24h_usd": spot_net_24h,
        "global_fut_net_24h_usd": fut_net_24h,
        "global_taker_buy_pct": taker_buy_pct,
    }


def coinglass_btc_overview(con):
    """Single-request CoinGlass BTC overview (__NEXT_DATA__): global BTC OI, BTC-only 24h liqs & funding."""
    url = "https://www.coinglass.com/currencies/BTC"
    try:
        req = urllib.request.Request(
            url,
            headers={
                "User-Agent": (
                    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                    "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
                ),
                "Accept": "text/html,application/xhtml+xml",
                "Accept-Language": "en-US,en;q=0.9",
            },
        )
        with urllib.request.urlopen(req, timeout=15) as resp:
            html = resp.read().decode("utf-8", errors="ignore")
        parsed = _parse_coinglass_btc_overview(html, now_s=int(time.time()))
        if not parsed:
            return CollectResult("coinglass-btc", False, note="overview __NEXT_DATA__ missing or invalid")
        return CollectResult("coinglass-btc", True, parsed["ts"], len(parsed), extra=parsed)
    except Exception as e:
        return CollectResult("coinglass-btc", False, note=f"{type(e).__name__}: {e}")


# ---------------------------------------------------------------- 4. ON-CHAIN (CoinMetrics)

CM_METRICS = ["CapMVRVCur", "CapMrktCurUSD", "PriceUSD", "AdrActCnt", "IssTotUSD"]


def coinmetrics(con, days=400):
    from store import put_onchain
    try:
        url = (
            "https://community-api.coinmetrics.io/v4/timeseries/asset-metrics"
            f"?assets=btc&metrics={','.join(CM_METRICS)}&frequency=1d&page_size={days}&sort=time"
        )
        d = _get(url)
        batch = d.get("data", [])
        counts, stamp = {}, 0
        for row in batch:
            ts = calendar.timegm(time.strptime(row["time"][:10], "%Y-%m-%d"))
            for m in CM_METRICS:
                if row.get(m) not in (None, ""):
                    put_onchain(con, m, [(ts, float(row[m]))])
                    counts[m] = counts.get(m, 0) + 1
                    stamp = max(stamp, ts)
        return CollectResult("coinmetrics", bool(counts), stamp, sum(counts.values()), extra={"counts": counts})
    except Exception as e:
        return CollectResult("coinmetrics", False, note=f"{type(e).__name__}: {e}")


ALGOROS_SOPR_URLS = {
    "sopr": ("AlgorosSOPR", "https://algoros.ai/metrics/sopr", 0.1, 10.0),
    "asopr": ("AlgorosASOPR", "https://algoros.ai/metrics/asopr", 0.1, 10.0),
    "sth_sopr": ("AlgorosSTHSOPR", "https://algoros.ai/metrics/sth-sopr", 0.1, 10.0),
    "lth_sopr": ("AlgorosLTHSOPR", "https://algoros.ai/metrics/lth-sopr", 0.1, 10.0),
    "sth_realized_price": ("AlgorosSTHRealizedPrice", "https://algoros.ai/metrics/sth-realized-price", 1000.0, 1000000.0),
    "mvrv_z_score": ("AlgorosMVRVZ", "https://algoros.ai/metrics/mvrv-z-score", -5.0, 20.0),
}


def _parse_algoros_page(html, now_s=None, min_val=0.1, max_val=10.0):
    """Parse (value, utc_ts) from an Algoros SSR metric page, returning (None, None) if invalid."""
    if not html:
        return None, None
    now_s = int(now_s if now_s is not None else time.time())
    m_val = re.search(
        r'<span class="label"[^>]*>(?:Today|As of\s+<time[^>]*datetime="(\d{4}-\d{2}-\d{2})"[^>]*>[^<]+</time>\s*UTC)</span>'
        r'\s*<span class="mono value"[^>]*>([^<]+)</span>',
        html,
    )
    if not m_val:
        return None, None
    m_ts = re.search(r"As of (\d{2}/\d{2}/\d{4}),\s*(\d{2}:\d{2})\s*UTC", html)
    label_date = m_val.group(1)
    if not m_ts and not label_date:
        return None, None
    try:
        raw = m_val.group(2).strip().replace("$", "").replace(",", "").replace("\u2212", "-")
        val = float(raw)
        if not (min_val <= val <= max_val):
            return None, None
        if m_ts:
            dt = datetime.strptime(f"{m_ts.group(1)} {m_ts.group(2)}", "%m/%d/%Y %H:%M").replace(tzinfo=timezone.utc)
        else:
            dt = datetime.strptime(label_date, "%Y-%m-%d").replace(tzinfo=timezone.utc)
        ts = int(dt.timestamp())
        if ts > now_s + 300:
            return None, None
        return val, ts
    except (ValueError, OverflowError):
        return None, None


def algoros_sopr(con):
    """Algoros own-node daily single-ledger on-chain suite (SOPR, STH cost basis, MVRV-Z; graceful None on layout change/block)."""
    from store import put_onchain
    now_s = int(time.time())
    extra = {}
    notes = []
    stamp = 0
    for field_name, (db_metric, url, min_v, max_v) in ALGOROS_SOPR_URLS.items():
        try:
            req = urllib.request.Request(
                url,
                headers={"User-Agent": "Mozilla/5.0 (compatible; BTC-AI-Navigator/1.1)"},
            )
            with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                html = r.read().decode("utf-8", "replace")
            val, ts = _parse_algoros_page(html, now_s=now_s, min_val=min_v, max_val=max_v)
            if val is not None and ts is not None:
                day_ts = (ts // 86400) * 86400
                put_onchain(con, db_metric, [(day_ts, val)])
                extra[field_name] = val
                stamp = max(stamp, ts)
            else:
                notes.append(f"{field_name}: parse")
        except Exception as e:
            notes.append(f"{field_name}: {type(e).__name__}")
    if stamp:
        extra["as_of_ts"] = stamp
    found = sum(1 for k in ALGOROS_SOPR_URLS if k in extra)
    return CollectResult("algoros-sopr", found > 0, stamp, found, note="; ".join(notes), extra=extra)


# ---------------------------------------------------------------- 5. STABLECOINS (DefiLlama full history)

def defillama_stablecoins(con):
    """Full daily peggedUSD stablecoin history -> instant 7D and 30D changes on Day 1."""
    from store import put_stablecoin_many
    try:
        d = _get("https://stablecoins.llama.fi/stablecoincharts/all", timeout=30)
        rows = []
        now_s = int(time.time())
        for item in d[-120:]:
            ts = int(item["date"])
            if ts > now_s:
                continue
            val = (item.get("totalCirculating") or {}).get("peggedUSD")
            if isinstance(val, (int, float)) and val > 0:
                rows.append((ts, float(val)))
        rows.sort()
        if not rows:
            return CollectResult("defillama", False, note="no peggedUSD rows parsed")
        put_stablecoin_many(con, "peggedUSD", rows)
        return CollectResult("defillama", True, rows[-1][0], len(rows), extra={"supply_usd": rows[-1][1]})
    except Exception as e:
        return CollectResult("defillama", False, note=f"{type(e).__name__}: {e}")


# ---------------------------------------------------------------- 6. MACRO (Yahoo same-day + FRED real yield)

YAHOO_MACRO = {
    "YF_TNX": ("%5ETNX", "US 10Y yield %"),
    "YF_DXY": ("DX-Y.NYB", "US Dollar Index (DXY)"),
    "YF_VIX": ("%5EVIX", "VIX"),
    "YF_SPX": ("%5EGSPC", "S&P 500"),
    "YF_GOLD": ("GC%3DF", "Gold futures USD/oz"),
}


def yahoo_macro(con):
    """Same-day / latest market-session daily series for 10Y yield, DXY, VIX, S&P 500, and Gold."""
    from store import put_macro
    got, fails, stamp = 0, [], 0
    latest_meta = {}
    for sid, (ticker, _label) in YAHOO_MACRO.items():
        try:
            rng = "2y" if sid == "YF_GOLD" else "4mo"
            url = f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}?range={rng}&interval=1d"
            d = _get(url)
            res = d["chart"]["result"][0]
            ts_list = res.get("timestamp") or []
            closes = (res.get("indicators", {}).get("quote") or [{}])[0].get("close") or []
            rows = []
            for t, c in zip(ts_list, closes):
                if t is None or c is None:
                    continue
                # Normalize each trading-day bar to UTC date midnight for clean alignment
                day_ts = (int(t) // 86400) * 86400
                rows.append((day_ts, float(c)))
            # Keep last entry per UTC day
            dedup = {}
            for dt_s, v in rows:
                dedup[dt_s] = v
            clean = sorted(dedup.items())
            if clean:
                put_macro(con, sid, clean)
                got += 1
                meta_obj = res.get("meta") or {}
                meta_t = int(meta_obj.get("regularMarketTime") or clean[-1][0])
                reg_period = ((meta_obj.get("currentTradingPeriod") or {}).get("regular") or {})
                reg_start = int(reg_period.get("start") or 0)
                reg_end = int(reg_period.get("end") or 0)
                now_yf = int(time.time())
                provisional = bool(reg_start and reg_end and reg_start <= now_yf < reg_end and reg_start <= meta_t <= reg_end)
                stamp = max(stamp, min(meta_t, now_yf))
                latest_meta[sid] = {
                    "ts": meta_t,
                    "val": clean[-1][1],
                    "provisional": provisional,
                    "last_day_ts": int(clean[-1][0]),
                }
            else:
                fails.append(f"{sid}: empty")
        except Exception as e:
            fails.append(f"{sid}: {type(e).__name__}")
    return CollectResult("yahoo-macro", got > 0, stamp, got, note="; ".join(fails), extra=latest_meta)


FRED_SERIES = {
    "DFII10": "US 10Y real yield %",
    "DGS10": "US 10Y yield % (FRED)",
    "DTWEXBGS": "Broad dollar index (FRED)",
    "VIXCLS": "VIX (FRED)",
    "SP500": "S&P 500 (FRED)",
    "WALCL": "Fed total assets (USD millions, weekly)",
    "WTREGEN": "US Treasury General Account (USD millions, weekly)",
    "RRPONTSYD": "ON RRP balance (USD billions, daily)",
    "BAMLH0A0HYM2": "US High Yield OAS credit spread %",
    "ECBDFR": "ECB deposit facility rate %",
    "DFEDTARL": "Fed funds target range lower bound %",
    "DFEDTARU": "Fed funds target range upper bound %",
    "CPIAUCSL": "US CPI All Urban Consumers index (SA, monthly)",
    "PCEPI": "US PCE price index (monthly)",
    "PCEPILFE": "US Core PCE price index (monthly)",
}


def fred_macro(con):
    """Official FRED API (requires free FRED_API_KEY secret) for US 10Y Real Yield + backup macro."""
    from store import put_macro
    key = os.environ.get("FRED_API_KEY", "").strip()
    if not key:
        return CollectResult("fred", False, note="no FRED_API_KEY set — US 10Y real yield unavailable")
    got, fails, stamp = 0, [], 0
    for sid in FRED_SERIES:
        try:
            url = (
                f"https://api.stlouisfed.org/fred/series/observations?series_id={sid}"
                f"&api_key={key}&file_type=json&sort_order=desc&limit=90"
            )
            d = _get(url)
            rows = []
            for o in d.get("observations", []):
                if o["value"] in (".", ""):
                    continue
                ts = calendar.timegm(time.strptime(o["date"], "%Y-%m-%d"))
                rows.append((ts, float(o["value"])))
            if rows:
                rows.sort()
                put_macro(con, sid, rows)
                got += 1
                stamp = max(stamp, rows[-1][0])
            else:
                fails.append(f"{sid}: empty")
        except Exception as e:
            fails.append(f"{sid}: {type(e).__name__}")
    return CollectResult("fred", got > 0, stamp, got, note="; ".join(fails))


# ---------------------------------------------------------------- 7. USD MACRO CALENDAR

FF_CALENDAR_URLS = (
    "https://nfs.faireconomy.media/ff_calendar_thisweek.json",
    "https://nfs.faireconomy.media/ff_calendar_nextweek.json",
)


def _parse_ff_calendar_events(raw_items):
    """Parse USD High/Medium impact macro events from ForexFactory JSON feed."""
    if not isinstance(raw_items, list):
        return []
    seen = set()
    events = []
    for item in raw_items:
        if not isinstance(item, dict):
            continue
        if (item.get("country") or "").upper() != "USD":
            continue
        impact = (item.get("impact") or "").strip().title()
        if impact not in ("High", "Medium"):
            continue
        title = (item.get("title") or "").strip()
        raw_dt = (item.get("date") or "").strip()
        if not (title and raw_dt):
            continue
        try:
            dt = datetime.fromisoformat(raw_dt)
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=timezone.utc)
            dt_utc = dt.astimezone(timezone.utc)
            ts = int(dt_utc.timestamp())
        except Exception:
            continue
        key = (ts, title)
        if key in seen:
            continue
        seen.add(key)
        events.append({
            "ts": ts,
            "utc": dt_utc.strftime("%Y-%m-%d %H:%M UTC"),
            "impact": impact,
            "title": title,
            "forecast": (item.get("forecast") or "").strip(),
            "previous": (item.get("previous") or "").strip(),
        })
    events.sort(key=lambda e: (e["ts"], 0 if e["impact"] == "High" else 1, e["title"]))
    return events


def usd_calendar(con):
    """Fetch upcoming USD High/Medium macro releases from ForexFactory (best-effort cached in meta_kv)."""
    now_s = int(time.time())
    all_raw = []
    errors = []
    primary_ok = False
    nextweek_ok = False
    for idx, url in enumerate(FF_CALENDAR_URLS):
        try:
            data = _get(url, timeout=15)
            if isinstance(data, list):
                all_raw.extend(data)
                if idx == 0:
                    primary_ok = True
                else:
                    nextweek_ok = True
            elif idx == 0:
                errors.append("thisweek: invalid JSON")
        except urllib.error.HTTPError as e:
            if idx == 0 or e.code != 404:
                errors.append(f"{'thisweek' if idx == 0 else 'nextweek'}: HTTP {e.code}")
        except Exception as e:
            errors.append(f"{'thisweek' if idx == 0 else 'nextweek'}: {type(e).__name__}")

    if not primary_ok and not all_raw:
        return CollectResult("usd-calendar", False, note="; ".join(errors) or "calendar unavailable")

    events = _parse_ff_calendar_events(all_raw)
    payload = {"fetched_ts": now_s, "events": events, "nextweek_ok": nextweek_ok}
    con.execute("INSERT OR REPLACE INTO meta_kv VALUES ('usd_calendar', ?)", (json.dumps(payload, ensure_ascii=False),))
    con.commit()
    return CollectResult(
        "usd-calendar",
        True,
        now_s,
        len(events),
        note="; ".join(errors),
        extra=payload,
    )


def fear_greed(con):
    """Alternative.me daily Crypto Fear & Greed Index (0-100, free keyless JSON)."""
    from store import put_macro
    try:
        now_s = int(time.time())
        d = _get("https://api.alternative.me/fng/?limit=7&format=json", timeout=15)
        items = d.get("data") or []
        rows = []
        latest_cls = None
        for idx, it in enumerate(items):
            val = int(it["value"])
            ts = int(it["timestamp"])
            if not (0 <= val <= 100) or ts > now_s + 300:
                continue
            rows.append((ts, float(val)))
            if idx == 0:
                latest_cls = (it.get("value_classification") or "").strip() or None
        if not rows:
            return CollectResult("fear-greed", False, note="empty")
        rows.sort()
        put_macro(con, "FNG", rows)
        latest_ts, latest_val = rows[-1]
        return CollectResult(
            "fear-greed",
            True,
            int(latest_ts),
            len(rows),
            extra={"value": int(latest_val), "classification": latest_cls, "ts": int(latest_ts)},
        )
    except Exception as e:
        return CollectResult("fear-greed", False, note=f"{type(e).__name__}: {e}")


# (chart_id, is_snapshot, [(json_field, extra_key, store_table, db_metric, min_val, max_val), ...])
KOTE_CHARTS = [
    ("exchange-netflow", False, [("exNetBtc", "exNetBtc", "onchain", "KoteExNetBtc", -2_000_000.0, 2_000_000.0)]),
    ("whale-to-exchange", False, [("whaleToExBtc", "whaleToExBtc", "onchain", "KoteWhaleToExBtc", 0.0, 2_000_000.0)]),
    ("exchange-whale-ratio", False, [("whaleRatio", "whaleRatio", "onchain", "KoteWhaleRatio", 0.0, 1.0)]),
    ("nupl", False, [("nupl", "nupl", "onchain", "KoteNUPL", -5.0, 1.0)]),
    ("supply-in-profit", True, [("profitPct", "profitPct", "onchain", "KoteSupplyProfitPct", 0.0, 100.0)]),
    ("realized-price-by-age", False, [("rp2yUsd", "rp2yUsd", "onchain", "KoteRP2YUsd", 100.0, 5_000_000.0)]),
    ("power-law-cycle", False, [
        ("deviationPct", "deviationPct", "macro", "KotePowerLawGapPct", -100.0, 2000.0),
        ("btcGoldZ52", "btcGoldZ52", "macro", "KoteBtcGoldZ52", -15.0, 15.0),
    ]),
]

KOTE_FIELD_BOUNDS = {
    fk: (lo, hi)
    for _, _, maps in KOTE_CHARTS
    for fk, _, _, _, lo, hi in maps
}


def _parse_kote_ts(raw_ts, now_s=None):
    """Parse Kote UTC date ('YYYY-MM-DD') or ISO timestamp to epoch int, rejecting future stamps."""
    if not raw_ts:
        return None
    now_s = int(now_s if now_s is not None else time.time())
    s = str(raw_ts).strip()
    try:
        if len(s) == 10 and s[4] == "-" and s[7] == "-":
            ts = int(calendar.timegm(time.strptime(s, "%Y-%m-%d")))
        else:
            dt = datetime.fromisoformat(s.replace("Z", "+00:00"))
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=timezone.utc)
            ts = int(dt.astimezone(timezone.utc).timestamp())
        return ts if ts <= now_s + 300 else None
    except Exception:
        return None


def _extract_kote_series(payload, field_key, now_s=None, bounds=None):
    """Extract all closed non-null (day_ts, value) points from a Kote Charts daily series payload."""
    now_s = int(now_s if now_s is not None else time.time())
    bounds_map = KOTE_FIELD_BOUNDS if bounds is None else bounds
    if not isinstance(payload, dict) or payload.get("success") is False:
        return []
    data = payload.get("data") if isinstance(payload.get("data"), dict) else payload
    if not isinstance(data, dict):
        return []
    series = data.get("series")
    if not isinstance(series, list):
        return []
    b = bounds_map.get(field_key) if bounds_map else None
    slots = {}
    for pt in series:
        if not isinstance(pt, dict) or pt.get("partial") is True:
            continue
        raw_t = pt.get("t") or pt.get("date") or pt.get("timestamp")
        ts = _parse_kote_ts(raw_t, now_s=now_s)
        if ts is None:
            continue
        if isinstance(raw_t, str) and len(raw_t.strip()) == 10 and ts + 86400 > now_s:
            continue
        val = pt.get(field_key)
        if val is None or isinstance(val, bool):
            continue
        try:
            fv = float(val)
        except (TypeError, ValueError):
            continue
        if not math.isfinite(fv):
            continue
        if b is not None and not (b[0] <= fv <= b[1]):
            continue
        slots[(ts // 86400) * 86400] = fv
    return sorted(slots.items())


def _extract_kote_latest(payload, field_keys, now_s=None, bounds=None):
    """Extract latest closed non-null numeric fields from a Kote Charts series or snapshot payload."""
    now_s = int(now_s if now_s is not None else time.time())
    bounds_map = KOTE_FIELD_BOUNDS if bounds is None else bounds
    if not isinstance(payload, dict) or payload.get("success") is False:
        return {}
    data = payload.get("data") if isinstance(payload.get("data"), dict) else payload
    if not isinstance(data, dict):
        return {}

    def _in_bounds(fk, fv):
        if not math.isfinite(fv):
            return False
        b = bounds_map.get(fk) if bounds_map else None
        if b is not None and not (b[0] <= fv <= b[1]):
            return False
        return True

    out = {}
    series = data.get("series")
    if isinstance(series, list):
        for pt in reversed(series):
            if not isinstance(pt, dict) or pt.get("partial") is True:
                continue
            raw_t = pt.get("t") or pt.get("date") or pt.get("timestamp")
            ts = _parse_kote_ts(raw_t, now_s=now_s)
            if ts is None:
                continue
            # Daily YYYY-MM-DD series bars only close once their full 24h UTC window completes
            if isinstance(raw_t, str) and len(raw_t.strip()) == 10 and ts + 86400 > now_s:
                continue
            for fk in field_keys:
                if fk in out:
                    continue
                val = pt.get(fk)
                if val is None or isinstance(val, bool):
                    continue
                try:
                    fv = float(val)
                except (TypeError, ValueError):
                    continue
                if _in_bounds(fk, fv):
                    out[fk] = (fv, ts)
            if len(out) == len(field_keys):
                break
        return out

    # Snapshot shape (e.g., supply-in-profit) or items list
    snap_candidates = [data]
    for sub_k in ("snapshot", "latest"):
        if isinstance(data.get(sub_k), dict):
            snap_candidates.insert(0, data[sub_k])
    if isinstance(data.get("items"), list) and data["items"] and isinstance(data["items"][-1], dict):
        snap_candidates.insert(0, data["items"][-1])

    fallback_ts = (
        _parse_kote_ts(data.get("completeThrough"), now_s=now_s)
        or _parse_kote_ts(data.get("lastT"), now_s=now_s)
        or _parse_kote_ts(data.get("asOf"), now_s=now_s)
    )
    for cand in snap_candidates:
        ts = _parse_kote_ts(cand.get("t") or cand.get("date") or cand.get("asOf") or cand.get("lastT"), now_s=now_s) or fallback_ts
        if ts is None:
            continue
        for fk in field_keys:
            if fk in out:
                continue
            val = cand.get(fk)
            if val is None or isinstance(val, bool):
                continue
            try:
                fv = float(val)
            except (TypeError, ValueError):
                continue
            if _in_bounds(fk, fv):
                out[fk] = (fv, ts)
    return out


def kote_onchain(con):
    """Kote Charts on-chain & cycle metrics (requires free KOTE_API_KEY secret; graceful None when absent/error)."""
    from store import put_macro, put_onchain

    key = os.getenv("KOTE_API_KEY", "").strip()
    if not key:
        return CollectResult("kote", False, note="no KOTE_API_KEY set — Kote Charts fields unavailable")

    now_s = int(time.time())
    from_day = (datetime.fromtimestamp(now_s, tz=timezone.utc) - timedelta(days=30)).strftime("%Y-%m-%d")
    headers = {"X-API-Key": key, "User-Agent": UA["User-Agent"]}

    extra = {}
    notes = []
    stamp = 0
    onchain_stamps = []
    cycle_stamps = []

    for idx, (chart_id, is_snapshot, mappings) in enumerate(KOTE_CHARTS):
        if idx > 0:
            time.sleep(0.4)  # Stay well below Kote's 3 req/s rate limit
        url = f"https://kotecharts.com/api/v1/public/charts/{chart_id}"
        if not is_snapshot:
            url += f"?from={from_day}&granularity=day"

        payload = None
        for attempt in range(2):
            try:
                req = urllib.request.Request(url, headers=headers)
                with urllib.request.urlopen(req, timeout=15) as r:
                    payload = json.loads(r.read().decode("utf-8", "replace"))
                break
            except urllib.error.HTTPError as e:
                if e.code == 429 and attempt == 0:
                    retry_after = float(e.headers.get("Retry-After") or 1.2)
                    time.sleep(min(max(retry_after, 0.5), 5.0))
                    continue
                notes.append(f"{chart_id}: HTTP {e.code}")
                break
            except Exception as e:
                notes.append(f"{chart_id}: {type(e).__name__}")
                break

        if not payload:
            continue

        extracted = _extract_kote_latest(payload, [m[0] for m in mappings], now_s=now_s)
        for fk, ex_k, tbl, db_metric, _lo, _hi in mappings:
            if fk not in extracted:
                notes.append(f"{chart_id}.{fk}: empty_or_out_of_range")
                continue
            val, ts = extracted[fk]
            day_ts = (ts // 86400) * 86400
            if tbl == "onchain":
                full_series = _extract_kote_series(payload, fk, now_s=now_s) if not is_snapshot else []
                put_onchain(con, db_metric, full_series if full_series else [(day_ts, val)])
                if not is_snapshot:
                    onchain_stamps.append(ts)
            else:
                put_macro(con, db_metric, [(day_ts, val)])
                cycle_stamps.append(ts)
            extra[ex_k] = val
            extra[f"{ex_k}_ts"] = ts
            stamp = max(stamp, ts)

    if extra.get("exNetBtc_ts"):
        extra["exchange_netflow_ts"] = extra["exNetBtc_ts"]
    if onchain_stamps:
        extra["kote_daily_ts"] = min(onchain_stamps)
    elif extra.get("profitPct_ts"):
        extra["kote_daily_ts"] = extra["profitPct_ts"]
    if cycle_stamps:
        extra["cycle_ts"] = min(cycle_stamps)

    found = sum(1 for _, _, maps in KOTE_CHARTS for _, ex_k, _, _, _, _ in maps if ex_k in extra)
    return CollectResult("kote", found > 0, stamp, found, note="; ".join(notes), extra=extra)


# ---------------------------------------------------------------- 8. BITCOIN NETWORK & TIP CANARY (mempool.space + blockstream.info)

def _get_text(url, timeout=15):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace").strip()


def _eval_tip_canary(mp_height, mp_hash, bs_height, bs_hash):
    """Compare mempool.space and blockstream.info tips; flag split only when both respond."""
    out = {
        "mempool_height": int(mp_height) if mp_height is not None else None,
        "mempool_hash": str(mp_hash).strip().lower() if mp_hash else None,
        "blockstream_height": int(bs_height) if bs_height is not None else None,
        "blockstream_hash": str(bs_hash).strip().lower() if bs_hash else None,
        "height_diff": None,
        "hashes_match": None,
        "split_alert": None,
    }
    if (
        out["mempool_height"] is not None
        and out["blockstream_height"] is not None
        and out["mempool_hash"]
        and out["blockstream_hash"]
    ):
        diff = abs(out["mempool_height"] - out["blockstream_height"])
        same_hash = out["mempool_hash"] == out["blockstream_hash"]
        out["height_diff"] = diff
        out["hashes_match"] = same_hash
        out["split_alert"] = bool(diff >= 2 or (diff == 0 and not same_hash))
    return out


def mempool_and_tip_canary(con):
    """Zero-key mempool.space fees/backlog/hashrate/difficulty + blockstream.info L13 chain-split canary."""
    now_s = int(time.time())
    notes = []
    fees = None
    mempool_obj = None
    mining = None
    mp_h = mp_hash = bs_h = bs_hash = None

    try:
        f = _get("https://mempool.space/api/v1/fees/recommended", timeout=15)
        if isinstance(f, dict) and f.get("fastestFee") is not None:
            fees = {
                "fastest": int(f["fastestFee"]),
                "half_hour": int(f.get("halfHourFee") or f["fastestFee"]),
                "hour": int(f.get("hourFee") or f["fastestFee"]),
                "economy": int(f.get("economyFee") or f["fastestFee"]),
                "minimum": int(f.get("minimumFee") or 1),
            }
    except Exception as e:
        notes.append(f"fees: {type(e).__name__}")

    try:
        mp = _get("https://mempool.space/api/mempool", timeout=15)
        if isinstance(mp, dict) and mp.get("count") is not None:
            mempool_obj = {
                "tx_count": int(mp["count"]),
                "vsize_mb": round(float(mp.get("vsize") or 0.0) / 1_000_000.0, 2),
                "total_fee_btc": round(float(mp.get("total_fee") or 0.0) / 100_000_000.0, 4),
            }
    except Exception as e:
        notes.append(f"mempool: {type(e).__name__}")

    mining_d = {}
    try:
        da = _get("https://mempool.space/api/v1/difficulty-adjustment", timeout=15)
        if isinstance(da, dict) and da.get("progressPercent") is not None:
            retarget_ms = da.get("estimatedRetargetDate")
            retarget_iso = None
            if retarget_ms:
                retarget_iso = datetime.fromtimestamp(float(retarget_ms) / 1000.0, tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
            t_avg = da.get("timeAvg")
            mining_d.update({
                "difficulty_progress_pct": round(float(da["progressPercent"]), 2),
                "difficulty_est_change_pct": round(float(da.get("difficultyChange") or 0.0), 2),
                "difficulty_remaining_blocks": int(da.get("remainingBlocks") or 0),
                "difficulty_retarget_eta_utc": retarget_iso,
                "avg_block_time_sec": round(float(t_avg) / 1000.0, 1) if t_avg else None,
            })
    except Exception as e:
        notes.append(f"difficulty: {type(e).__name__}")

    try:
        hr = _get("https://mempool.space/api/v1/mining/hashrate/1m", timeout=15)
        if isinstance(hr, dict) and hr.get("currentHashrate"):
            cur_eh = float(hr["currentHashrate"]) / 1e18
            pts = hr.get("hashrates") or []
            chg_30d = None
            if len(pts) >= 2 and float(pts[0].get("avgHashrate") or 0.0) > 0:
                h0 = float(pts[0]["avgHashrate"])
                h1 = float(pts[-1]["avgHashrate"])
                chg_30d = round(((h1 / h0) - 1.0) * 100.0, 2)
            mining_d.update({
                "hashrate_eh_s_latest": round(cur_eh, 2),
                "hashrate_eh_s_30d_change_pct": chg_30d,
            })
    except Exception as e:
        notes.append(f"hashrate: {type(e).__name__}")

    if mining_d:
        mining = mining_d

    try:
        h_s = _get_text("https://mempool.space/api/blocks/tip/height", timeout=12)
        if h_s.isdigit():
            mp_h = int(h_s)
        hs = _get_text("https://mempool.space/api/blocks/tip/hash", timeout=12)
        if len(hs) == 64:
            mp_hash = hs
    except Exception as e:
        notes.append(f"tip-mempool: {type(e).__name__}")

    try:
        h_s = _get_text("https://blockstream.info/api/blocks/tip/height", timeout=12)
        if h_s.isdigit():
            bs_h = int(h_s)
        hs = _get_text("https://blockstream.info/api/blocks/tip/hash", timeout=12)
        if len(hs) == 64:
            bs_hash = hs
    except Exception as e:
        notes.append(f"tip-blockstream: {type(e).__name__}")

    canary = _eval_tip_canary(mp_h, mp_hash, bs_h, bs_hash)
    any_ok = bool(fees or mempool_obj or mining or canary["mempool_height"] is not None or canary["blockstream_height"] is not None)
    all_ok = bool(fees and mempool_obj and mining and canary["split_alert"] is not None)
    status = "OK" if all_ok else ("PARTIAL" if any_ok else "UNAVAILABLE")
    extra = {
        "source": "mempool.space + blockstream.info",
        "status": status,
        "fees_sat_vb": fees,
        "mempool": mempool_obj,
        "mining": mining,
        "tip_canary": canary,
        "notes": notes,
    }
    count = sum(1 for x in (fees, mempool_obj, mining, canary["mempool_height"], canary["blockstream_height"]) if x is not None)
    return CollectResult("network", any_ok, now_s if any_ok else 0, count, note="; ".join(notes), extra=extra)


# ---------------------------------------------------------------- 9. INTRADAY 1M + ROLLING 24H + USDT PEG + NEWS (F1/F2/F11)

def binance_intraday_1m(con, limit=1000):
    """Collect closed Binance Vision 1m BTCUSDT spot bars (w/ taker buy + trade count), 1D CCAM backfill, and rolling 24hr ticker."""
    from store import put_minute_bars
    now_s = int(time.time())
    now_ms = now_s * 1000
    extra = {}
    notes = []
    stamp = 0
    rows_n = 0

    def _parse_bin_1m(raw_list):
        parsed = []
        for k in raw_list or []:
            open_ms = int(k[0])
            close_ms = int(k[6])
            if close_ms > now_ms:
                continue  # strictly drop forming 1m candle
            ts_s = open_ms // 1000
            if ts_s % 60 != 0:
                continue
            parsed.append((
                ts_s,
                float(k[1]), float(k[2]), float(k[3]), float(k[4]),
                float(k[5]), float(k[7]), float(k[9]), int(k[8]),
            ))
        parsed.sort()
        return parsed

    try:
        d = _get(f"https://data-api.binance.vision/api/v3/klines?symbol=BTCUSDT&interval=1m&limit={int(limit)}")
        rows = _parse_bin_1m(d)
        if rows:
            put_minute_bars(con, "binance", "BTCUSDT", rows)
            rows_n = len(rows)
            stamp = rows[-1][0]
            extra["bars_1m_fetched"] = rows_n
            extra["last_1m_ts"] = stamp
    except Exception as e:
        notes.append(f"1m: {type(e).__name__}")

    # F9: Ensure exact 1D CCAM tail (144m) + preceding baseline (144m) = 288 closed 1m bars exist
    try:
        day_close = (now_s // 86400) * 86400
        win_start = day_close - 288 * 60
        have_n = con.execute(
            "SELECT COUNT(*) FROM minute_bars WHERE venue='binance' AND symbol='BTCUSDT' AND ts >= ? AND ts < ?",
            (win_start, day_close),
        ).fetchone()[0]
        if have_n < 288:
            bf_url = (
                "https://data-api.binance.vision/api/v3/klines?symbol=BTCUSDT&interval=1m"
                f"&startTime={win_start * 1000}&endTime={day_close * 1000 - 1}&limit=500"
            )
            bf_rows = _parse_bin_1m(_get(bf_url))
            if bf_rows:
                put_minute_bars(con, "binance", "BTCUSDT", bf_rows)
                extra["ccam_1d_backfilled"] = len(bf_rows)
    except Exception as e:
        notes.append(f"1m-1d-backfill: {type(e).__name__}")

    try:
        t24 = _get("https://data-api.binance.vision/api/v3/ticker/24hr?symbol=BTCUSDT")
        if t24 and t24.get("highPrice") is not None:
            extra["ticker_24hr"] = {
                "open_ts": _ms(t24.get("openTime")) if t24.get("openTime") else None,
                "close_ts": _ms(t24.get("closeTime")) if t24.get("closeTime") else now_s,
                "high": float(t24["highPrice"]),
                "low": float(t24["lowPrice"]),
                "last": float(t24["lastPrice"]),
                "price_change_pct": float(t24["priceChangePercent"]),
                "volume_btc": float(t24["volume"]),
                "quote_volume_usdt": float(t24["quoteVolume"]),
                "trade_count": int(t24["count"]) if t24.get("count") is not None else None,
            }
            stamp = max(stamp, now_s)
    except Exception as e:
        notes.append(f"24hr: {type(e).__name__}")

    return CollectResult("binance-1m", bool(extra), stamp, rows_n, note="; ".join(notes), extra=extra)


def _parse_rss_headlines(xml_bytes, source_name, retrieved_ts, max_items=6):
    """Parse RSS XML items cleanly into source-linked, timestamped headline dicts."""
    if not xml_bytes:
        return []
    try:
        root = ET.fromstring(xml_bytes)
    except Exception:
        return []
    items = []
    for node in root.findall(".//item")[:max_items]:
        title = (node.findtext("title") or "").strip()
        link = (node.findtext("link") or "").strip()
        pub_raw = (node.findtext("pubDate") or "").strip()
        if not title:
            continue
        pub_ts = None
        pub_utc = None
        if pub_raw:
            try:
                dt = parsedate_to_datetime(pub_raw)
                if dt.tzinfo is None:
                    dt = dt.replace(tzinfo=timezone.utc)
                dt_utc = dt.astimezone(timezone.utc)
                pub_ts = int(dt_utc.timestamp())
                if pub_ts > int(retrieved_ts) + 300:
                    pub_ts = None
                else:
                    pub_utc = dt_utc.strftime("%Y-%m-%d %H:%M UTC")
            except Exception:
                pub_ts = None
        items.append({
            "source": source_name,
            "title": title,
            "url": link,
            "event_ts": None,  # RSS exposes publication time only, not underlying event time
            "published_ts": pub_ts,
            "published_utc": pub_utc,
            "retrieved_ts": int(retrieved_ts),
        })
    return items


def usdt_peg_and_news(con):
    """Collect USDT/USD stability quotes (Coinbase + Kraken) and timestamped RSS headlines."""
    now_s = int(time.time())
    notes = []
    usdt_quotes = {}

    try:
        cb = _get("https://api.exchange.coinbase.com/products/USDT-USD/ticker", timeout=12)
        if cb.get("price") is not None:
            px = float(cb["price"])
            if 0.5 <= px <= 1.5:
                usdt_quotes["coinbase"] = {
                    "price": round(px, 6),
                    "deviation_bps": round((px - 1.0) * 10000.0, 2),
                    "ts": now_s,
                }
    except Exception as e:
        notes.append(f"cb-usdt: {type(e).__name__}")

    try:
        kr = _get("https://api.kraken.com/0/public/Ticker?pair=USDTUSD", timeout=12)
        res = next(iter((kr.get("result") or {}).values()))
        px = float(res["c"][0])
        if 0.5 <= px <= 1.5:
            usdt_quotes["kraken"] = {
                "price": round(px, 6),
                "deviation_bps": round((px - 1.0) * 10000.0, 2),
                "ts": now_s,
            }
    except Exception as e:
        notes.append(f"kr-usdt: {type(e).__name__}")

    peg_warn = any(abs(v["price"] - 1.0) > 0.0025 for v in usdt_quotes.values()) if usdt_quotes else None

    headlines = []
    rss_ok_sources = []
    for src_name, rss_url in (
        ("CoinDesk", "https://www.coindesk.com/arc/outboundfeeds/rss/"),
        ("Cointelegraph", "https://cointelegraph.com/rss"),
        ("CryptoSlate", "https://cryptoslate.com/feed/"),
        ("Decrypt", "https://decrypt.co/feed"),
    ):
        try:
            req = urllib.request.Request(rss_url, headers=UA)
            with urllib.request.urlopen(req, timeout=12) as resp:
                xml_b = resp.read()
            got_items = _parse_rss_headlines(xml_b, src_name, now_s, max_items=5)
            if got_items:
                headlines.extend(got_items)
                rss_ok_sources.append(src_name)
        except Exception as e:
            notes.append(f"rss-{src_name.lower()}: {type(e).__name__}")

    headlines.sort(key=lambda x: x.get("published_ts") or 0, reverse=True)
    src_lbl = " + ".join(rss_ok_sources) if rss_ok_sources else "none"
    extra = {
        "usdt_peg": {
            "status": "DEPEG_WARNING" if peg_warn else ("OK" if usdt_quotes else "UNAVAILABLE"),
            "threshold_bps": 25.0,
            "venues": usdt_quotes,
        },
        "news_headlines": headlines[:10],
        "news_sources_ok": rss_ok_sources,
        "news_note": f"public RSS headlines ({src_lbl}); inactive local shock_flag alone does not prove zero news",
    }
    ok = bool(usdt_quotes or headlines)
    return CollectResult("market-conditions", ok, now_s if ok else 0, len(usdt_quotes) + len(headlines), note="; ".join(notes), extra=extra)
