"""BTC AI Navigator store — append-only SQLite (pure stdlib).

Stores closed UTC klines (with quote volume and spot taker-buy volume),
multi-venue funding & open interest, perp taker flow, macro series,
stablecoin supply, on-chain series, ETF flows, and build logs.
"""
import os
import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS klines (
  venue TEXT, symbol TEXT, interval TEXT, ts INTEGER,
  o REAL, h REAL, l REAL, c REAL, v REAL,
  qv REAL DEFAULT 0.0, tbv REAL DEFAULT 0.0,
  PRIMARY KEY (venue, symbol, interval, ts)
);
CREATE TABLE IF NOT EXISTS funding (
  venue TEXT, symbol TEXT, ts INTEGER, rate_pct REAL,
  PRIMARY KEY (venue, symbol, ts)
);
CREATE TABLE IF NOT EXISTS open_interest (
  venue TEXT, symbol TEXT, ts INTEGER, oi_btc REAL, oi_usd REAL,
  PRIMARY KEY (venue, symbol, ts)
);
CREATE TABLE IF NOT EXISTS perp_taker (
  venue TEXT, symbol TEXT, interval TEXT, ts INTEGER,
  sell_btc REAL, buy_btc REAL,
  PRIMARY KEY (venue, symbol, interval, ts)
);
CREATE TABLE IF NOT EXISTS macro (
  series_id TEXT, ts INTEGER, value REAL,
  PRIMARY KEY (series_id, ts)
);
CREATE TABLE IF NOT EXISTS stablecoin (
  asset TEXT, ts INTEGER, supply_usd REAL,
  PRIMARY KEY (asset, ts)
);
CREATE TABLE IF NOT EXISTS onchain (
  metric TEXT, ts INTEGER, value REAL,
  PRIMARY KEY (metric, ts)
);
CREATE TABLE IF NOT EXISTS etf_flows (
  source TEXT, ts INTEGER, netflow_usd REAL,
  PRIMARY KEY (source, ts)
);
CREATE TABLE IF NOT EXISTS builds (
  ts INTEGER PRIMARY KEY, status TEXT, pack_bytes INTEGER, notes TEXT
);
CREATE TABLE IF NOT EXISTS meta_kv (
  key TEXT PRIMARY KEY, value TEXT
);
CREATE TABLE IF NOT EXISTS snapshots (
  ts INTEGER PRIMARY KEY, data TEXT
);
"""


def connect(path=None):
    path = path or os.environ.get("NAVIGATOR_DB", "navigator.db")
    con = sqlite3.connect(path)
    con.executescript(SCHEMA)
    return con


def put_klines(con, venue, symbol, interval, rows):
    """rows: [(ts, o, h, l, c, v, qv, tbv)] — qv/tbv default to 0.0 if 6-tuples."""
    norm = []
    for r in rows:
        if len(r) == 6:
            norm.append((venue, symbol, interval, r[0], r[1], r[2], r[3], r[4], r[5], 0.0, 0.0))
        else:
            norm.append((venue, symbol, interval, r[0], r[1], r[2], r[3], r[4], r[5], r[6], r[7]))
    con.executemany(
        "INSERT OR IGNORE INTO klines VALUES (?,?,?,?,?,?,?,?,?,?,?)",
        norm,
    )
    con.commit()
    return len(norm)


def get_klines(con, venue, symbol, interval, limit=None):
    """Returns [(ts, o, h, l, c, v, qv, tbv)] ascending by ts."""
    if limit:
        rows = con.execute(
            "SELECT ts,o,h,l,c,v,qv,tbv FROM klines "
            "WHERE venue=? AND symbol=? AND interval=? ORDER BY ts DESC LIMIT ?",
            (venue, symbol, interval, int(limit)),
        ).fetchall()
        rows.reverse()
        return rows
    return con.execute(
        "SELECT ts,o,h,l,c,v,qv,tbv FROM klines "
        "WHERE venue=? AND symbol=? AND interval=? ORDER BY ts ASC",
        (venue, symbol, interval),
    ).fetchall()


def put_funding_many(con, venue, symbol, rows):
    """rows: [(ts, rate_pct)]"""
    con.executemany(
        "INSERT OR IGNORE INTO funding VALUES (?,?,?,?)",
        [(venue, symbol, ts, rate_pct) for ts, rate_pct in rows],
    )
    con.commit()
    return len(rows)


def put_oi_many(con, venue, symbol, rows):
    """rows: [(ts, oi_btc, oi_usd)]"""
    con.executemany(
        "INSERT OR IGNORE INTO open_interest VALUES (?,?,?,?,?)",
        [(venue, symbol, ts, oi_btc, oi_usd) for ts, oi_btc, oi_usd in rows],
    )
    con.commit()
    return len(rows)


def put_perp_taker(con, venue, symbol, interval, rows):
    """rows: [(ts, sell_btc, buy_btc)]"""
    con.executemany(
        "INSERT OR IGNORE INTO perp_taker VALUES (?,?,?,?,?,?)",
        [(venue, symbol, interval, ts, s, b) for ts, s, b in rows],
    )
    con.commit()
    return len(rows)


def get_perp_taker(con, venue, symbol, interval, limit=None):
    """Returns [(ts, sell_btc, buy_btc)] ascending by ts."""
    if limit:
        rows = con.execute(
            "SELECT ts, sell_btc, buy_btc FROM perp_taker "
            "WHERE venue=? AND symbol=? AND interval=? ORDER BY ts DESC LIMIT ?",
            (venue, symbol, interval, int(limit)),
        ).fetchall()
        rows.reverse()
        return rows
    return con.execute(
        "SELECT ts, sell_btc, buy_btc FROM perp_taker "
        "WHERE venue=? AND symbol=? AND interval=? ORDER BY ts ASC",
        (venue, symbol, interval),
    ).fetchall()


def put_macro(con, series_id, rows):
    con.executemany(
        "INSERT OR IGNORE INTO macro VALUES (?,?,?)",
        [(series_id, ts, v) for ts, v in rows],
    )
    con.commit()
    return len(rows)


def put_stablecoin_many(con, asset, rows):
    con.executemany(
        "INSERT OR IGNORE INTO stablecoin VALUES (?,?,?)",
        [(asset, ts, v) for ts, v in rows],
    )
    con.commit()
    return len(rows)


def put_onchain(con, metric, rows):
    con.executemany(
        "INSERT OR IGNORE INTO onchain VALUES (?,?,?)",
        [(metric, ts, v) for ts, v in rows],
    )
    con.commit()
    return len(rows)


def put_etf_flows(con, source, rows):
    con.executemany(
        "INSERT OR IGNORE INTO etf_flows VALUES (?,?,?)",
        [(source, ts, v) for ts, v in rows],
    )
    con.commit()
    return len(rows)


def record_build(con, ts, status, pack_bytes, notes=""):
    con.execute("INSERT OR REPLACE INTO builds VALUES (?,?,?,?)", (ts, status, pack_bytes, notes))
    con.commit()


def get_pack_no(con):
    row = con.execute("SELECT value FROM meta_kv WHERE key='pack_no'").fetchone()
    return int(row[0]) if row else 0


def set_pack_no(con, n):
    con.execute("INSERT OR REPLACE INTO meta_kv VALUES ('pack_no', ?)", (str(int(n)),))
    con.commit()


def put_snapshot(con, ts, payload_dict):
    import json as _json
    con.execute(
        "INSERT OR REPLACE INTO snapshots VALUES (?, ?)",
        (int(ts), _json.dumps(payload_dict, separators=(",", ":"))),
    )
    con.commit()


def get_snapshots(con, since_ts=0):
    """Returns [(ts, dict)] ascending by ts."""
    import json as _json
    rows = con.execute(
        "SELECT ts, data FROM snapshots WHERE ts >= ? ORDER BY ts ASC",
        (int(since_ts),),
    ).fetchall()
    out = []
    for ts, raw in rows:
        try:
            out.append((ts, _json.loads(raw)))
        except Exception:
            continue
    return out


def series(con, table, key_col, key_val, value_col, order="ASC", limit=None):
    q = f"SELECT ts, {value_col} FROM {table} WHERE {key_col}=? ORDER BY ts {order}"
    if limit:
        q += f" LIMIT {int(limit)}"
    return [(r[0], r[1]) for r in con.execute(q, (key_val,))]


def counts(con):
    tabs = (
        "klines",
        "funding",
        "open_interest",
        "perp_taker",
        "macro",
        "stablecoin",
        "onchain",
        "etf_flows",
    )
    return {t: con.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0] for t in tabs}
