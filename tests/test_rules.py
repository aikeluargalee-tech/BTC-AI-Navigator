"""Integrity, accuracy, and honesty rules for BTC AI Navigator. Fails CI rather than warning."""
import json
import pathlib
import re
import sys
import tempfile
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

FORBIDDEN_HOST = "aikeluargalee-tech" + ".github" + ".io"


def _data_section():
    p = ROOT / "pack.md"
    if not p.exists():
        return None
    text = p.read_text(encoding="utf-8").replace("\r\n", "\n")
    marker = "\n\n---\n\n# BTC AI Trading Navigator"
    assert marker in text, "pack.md must place data first and '# BTC AI Trading Navigator' after '---'"
    return text.split(marker, 1)[0]


def test_no_circular_own_artifacts():
    """Engine code must never read from our own published GitHub Pages repos."""
    bad = []
    for p in ROOT.rglob("*"):
        if p.is_dir() or p.suffix not in (".py", ".yml", ".yaml", ".html"):
            continue
        if "__pycache__" in str(p) or p.name == "test_rules.py":
            continue
        txt = p.read_text(encoding="utf-8", errors="ignore")
        if FORBIDDEN_HOST in txt:
            bad.append(str(p.relative_to(ROOT)))
    assert not bad, f"Circular dependency on own published GitHub Pages: {bad}"


def test_data_first_prompt_second():
    p = ROOT / "pack.md"
    if not p.exists():
        return
    text = p.read_text(encoding="utf-8").replace("\r\n", "\n")
    assert re.match(r"^# PACK \d+ ·", text), "pack.md must start directly with '# PACK <N> ·' (no top prompt)"
    assert "\n\n---\n\n# BTC AI Trading Navigator\n" in text, "Navigator prompt must appear after data section"
    assert text.strip().endswith("If no attractive opportunity exists, NO TRADE is the correct answer."), (
        "pack.md must end with the verbatim Navigator prompt"
    )
    pq = ROOT / "pack-quick.md"
    if pq.exists():
        qtext = pq.read_text(encoding="utf-8").replace("\r\n", "\n")
        assert re.match(r"^# PACK \d+ ·", qtext), "pack-quick.md must start with '# PACK <N> ·'"
        assert "\n\n---\n\n# BTC AI Trading Navigator — Quick Cockpit\n" in qtext, "Quick prompt must follow data"
        assert qtext.split("\n\n---\n\n# BTC AI Trading Navigator", 1)[0] == text.split("\n\n---\n\n# BTC AI Trading Navigator", 1)[0], (
            "pack-quick.md and pack.md must share byte-identical data sections"
        )


def test_every_unavailable_has_a_reason():
    data = _data_section()
    if data is None:
        return
    for line in data.splitlines():
        if "UNAVAILABLE" in line:
            after = line.split("UNAVAILABLE", 1)[1]
            assert "—" in after or "-" in after, f"UNAVAILABLE with no reason: {line[:100]}"


def test_no_judgement_words_in_data():
    data = _data_section()
    if data is None:
        return
    banned = (
        "bullish", "bearish", "cheap", "expensive", "overbought", "oversold",
        "likely", "suggests", "we expect", "should buy", "should sell",
    )
    hits = [ln for ln in data.splitlines() if any(w in ln.lower() for w in banned)]
    assert not hits, f"Judgement words found in data section: {hits[:3]}"


def test_no_future_stamps():
    p = ROOT / "pack.json"
    if not p.exists():
        return
    meta = json.loads(p.read_text(encoding="utf-8"))
    now = time.time() + 300
    bad = [(s["id"], s["stamp"]) for s in meta["sections"] if s.get("stamp") and s["stamp"] > now]
    assert not bad, f"Future timestamps in pack.json: {bad}"


def test_pack_deterministic():
    db = ROOT / "navigator.db"
    if not db.exists():
        return
    import pack as _pack
    import store as _store
    con = _store.connect(str(db))
    md1, _ = _pack.build(con, {}, now_ts=1796210000, pack_no=1)
    md2, _ = _pack.build(con, {}, now_ts=1796210000, pack_no=1)
    con.close()
    assert md1 == md2, "pack.build() is not deterministic"


def test_okx_funding_settled_8h_only():
    """OKX funding rows in navigator.db must be pure settled 8h intervals (ts % 28800 == 0)."""
    db = ROOT / "navigator.db"
    if not db.exists():
        return
    import store as _store
    con = _store.connect(str(db))
    bad = con.execute("SELECT ts FROM funding WHERE venue='okx' AND (ts % 28800) != 0").fetchall()
    con.close()
    assert not bad, f"Non-8h OKX funding timestamps polluting distribution: {bad[:5]}"


def test_store_upsert_and_rolling_limit():
    """Daily/intraday series must overwrite preliminary ticks and series(limit=N) must return newest N ascending."""
    import store as _store
    with tempfile.TemporaryDirectory() as td:
        con = _store.connect(str(pathlib.Path(td) / "test.db"))
        _store.put_macro(con, "YF_DXY", [(1000, 104.10)])
        _store.put_macro(con, "YF_DXY", [(1000, 104.85)])
        _store.put_etf_flows(con, "cmc", [(2000, -100.0)])
        _store.put_etf_flows(con, "cmc", [(2000, -320.5)])
        assert _store.series(con, "macro", "series_id", "YF_DXY", "value") == [(1000, 104.85)], "macro upsert failed"
        assert _store.series(con, "etf_flows", "source", "cmc", "netflow_usd") == [(2000, -320.5)], "etf upsert failed"

        _store.put_funding_many(con, "okx", "BTC-USDT-SWAP", [(i * 28800, float(i)) for i in range(1, 11)])
        last3 = _store.series(con, "funding", "venue", "okx", "rate_pct", order="ASC", limit=3)
        assert [v for _, v in last3] == [8.0, 9.0, 10.0], f"series(limit=3) returned oldest instead of newest: {last3}"
        con.close()


def test_volume_profile_true_extrema():
    """Unimodal bell must not invent shoulder HVNs; bimodal profile must find secondary peak + valley LVN."""
    import compute as _compute

    # 1. Pure unimodal bell centered at $60,050 across 30 bars
    unimodal = []
    for i in range(30):
        # Concentrated around 60,000, tapering smoothly outward
        unimodal.append((i * 3600, 60000.0, 60200.0, 59900.0, 60050.0, 100.0))
        unimodal.append((i * 3600 + 1, 60000.0, 61000.0, 59000.0, 60050.0, 40.0))
        unimodal.append((i * 3600 + 2, 60000.0, 62000.0, 58000.0, 60050.0, 20.0))
    vp1 = _compute.volume_profile(unimodal, bin_size=100.0)
    assert vp1 is not None
    assert vp1["hvns"] == [], f"Unimodal profile invented fake shoulder HVNs: {vp1['hvns']}"

    # 2. Bimodal profile: heavy cluster around $58,000 and primary cluster around $62,000, thin air pocket at $60,000
    bimodal = []
    for i in range(30):
        bimodal.append((i * 3600, 62000.0, 62300.0, 61800.0, 62050.0, 200.0))
        bimodal.append((i * 3600 + 1, 58000.0, 58300.0, 57800.0, 58050.0, 140.0))
        bimodal.append((i * 3600 + 2, 60000.0, 62500.0, 57500.0, 60000.0, 10.0))
    vp2 = _compute.volume_profile(bimodal, bin_size=100.0)
    assert vp2 is not None
    assert any(57700 <= x <= 58400 for x in vp2["hvns"]), f"Missed bimodal secondary HVN near 58k: {vp2}"
    assert any(59000 <= x <= 61000 for x in vp2["lvns"]), f"Missed bimodal interior valley LVN near 60k: {vp2}"


def test_standard_data_feed_exports():
    """data.md and metrics.json must export prompt-free, schema-versioned standard feeds matching pack.json."""
    dm = ROOT / "data.md"
    mj = ROOT / "metrics.json"
    pj = ROOT / "pack.json"
    if not (dm.exists() and mj.exists() and pj.exists()):
        return

    data_text = dm.read_text(encoding="utf-8").replace("\r\n", "\n")
    assert re.match(r"^# PACK \d+ ·", data_text), "data.md must start with '# PACK <N> ·'"
    assert "# BTC AI Trading Navigator" not in data_text, "data.md must be prompt-free"
    expected_data = _data_section()
    if expected_data is not None:
        assert data_text == expected_data.strip() + "\n", "data.md must match pack.md data section exactly"

    metrics_raw = mj.read_text(encoding="utf-8")
    assert "BTC AI Trading Navigator" not in metrics_raw, "metrics.json must be prompt-free"
    metrics = json.loads(metrics_raw)
    pack_meta = json.loads(pj.read_text(encoding="utf-8"))

    assert metrics.get("schema_version") == "1.0", f"Unexpected schema_version: {metrics.get('schema_version')}"
    assert metrics.get("source") == "BTC-AI-Navigator", f"Unexpected source: {metrics.get('source')}"
    assert metrics.get("pack_no") == pack_meta.get("pack_no"), "metrics.json pack_no mismatch with pack.json"
    assert isinstance(metrics.get("build_cadence"), dict), "Missing build_cadence in metrics.json"

    for domain in ("structure", "spot_flow", "derivs", "onchain", "flows", "macro"):
        assert domain in metrics and isinstance(metrics[domain], dict), f"Missing domain in metrics.json: {domain}"

    assert "coinmetrics_ts" in metrics["onchain"], "Missing coinmetrics_ts key in onchain"
    assert "algoros_ts" in metrics["onchain"], "Missing algoros_ts key in onchain"
    assert "sth_realized_price_usd" in metrics["onchain"], "Missing sth_realized_price_usd key in onchain"
    assert "mvrv_z_score" in metrics["onchain"], "Missing mvrv_z_score key in onchain"
    for kote_key in (
        "exchange_netflow_source",
        "exchange_netflow_ts",
        "whale_to_exchange_btc",
        "exchange_whale_ratio",
        "nupl",
        "supply_in_profit_pct",
        "rp_2y_usd",
        "kote_daily_ts",
    ):
        assert kote_key in metrics["onchain"], f"Missing {kote_key} key in onchain"

    gaps = metrics.get("gaps") or []
    ex_net = metrics["onchain"].get("exchange_netflow")
    if ex_net is None:
        assert "exchange_netflow" in gaps, "When onchain.exchange_netflow is null, 'exchange_netflow' must be in gaps"
    else:
        assert isinstance(ex_net, (int, float)), f"Invalid onchain.exchange_netflow: {ex_net}"
        assert metrics["onchain"].get("exchange_netflow_source") == "kote", "Expected exchange_netflow_source='kote'"
        assert "exchange_netflow" not in gaps, "When onchain.exchange_netflow is populated, it should not remain in gaps"

    sopr = metrics["onchain"].get("sopr")
    if sopr is None:
        assert "sopr" in gaps, "When onchain.sopr is null, 'sopr' must be declared in gaps"
    else:
        assert isinstance(sopr, (int, float)) and 0.1 <= sopr <= 10.0, f"Invalid onchain.sopr: {sopr}"
        assert metrics["onchain"].get("sopr_source") == "algoros", "Expected sopr_source='algoros'"
        assert "sopr" not in gaps, "When onchain.sopr is populated, 'sopr' should not remain in gaps"

    for macro_kote_key in ("power_law_gap_pct", "btc_gold_z52", "cycle_source", "cycle_ts"):
        assert macro_kote_key in metrics["macro"], f"Missing {macro_kote_key} key in macro"
    z52 = metrics["macro"].get("btc_gold_z52")
    if z52 is not None:
        assert isinstance(z52, (int, float)) and -15.0 <= z52 <= 15.0, f"Out-of-bounds btc_gold_z52 in metrics.json: {z52}"

    etf = metrics["flows"].get("us_spot_etf_netflow_usd") or {}
    assert etf.get("source") == "cmc", f"Expected ETF source='cmc', got {etf.get('source')}"
    assert etf.get("excludes") == ["MSBT"], f"Expected ETF excludes=['MSBT'], got {etf.get('excludes')}"
    if etf.get("20d") is not None:
        assert etf.get("trading_days_20d") == 20, "Expected trading_days_20d == 20"
        assert etf.get("window_20d_start") and etf.get("window_20d_end"), "Expected explicit 20D start/end dates"

    assert "fear_greed" in metrics["macro"], "Missing fear_greed key in macro"
    assert "coinglass_btc_global" in metrics["derivs"], "Missing coinglass_btc_global key in derivs"
    fg = metrics["macro"]["fear_greed"]
    if fg is not None:
        assert isinstance(fg.get("value"), int) and 0 <= fg["value"] <= 100, f"Invalid fear_greed value: {fg}"

    vp30 = metrics["structure"].get("volume_profile")
    if vp30:
        assert vp30.get("method"), "Missing volume_profile.method disclosure"
    assert metrics["spot_flow"].get("spot_cvd_venue") == "binance", "Missing spot_cvd_venue disclosure"
    for cvd_tf in ("1h", "4h", "24h", "7d", "30d"):
        assert cvd_tf in (metrics["spot_flow"].get("spot_cvd_btc") or {}), f"Missing spot_cvd_btc.{cvd_tf}"
        assert cvd_tf in (metrics["derivs"].get("perp_cvd_btc") or {}), f"Missing perp_cvd_btc.{cvd_tf}"
    opt = metrics["derivs"].get("options") or {}
    if opt.get("dvol") is not None and (metrics["structure"].get("d1") or {}).get("rv30_pct") is not None:
        assert "iv_rv_spread_vol_pts" in opt and opt.get("iv_rv_spread_units") == "vol_pts", f"Missing iv_rv_spread disclosure: {opt}"

    sl7 = (metrics["structure"].get("d1") or {}).get("swing_levels_7bar")
    assert isinstance(sl7, dict), "Missing structure.d1.swing_levels_7bar"
    for k in ("upper_level", "lower_level", "structural_floor", "swing_highs", "swing_lows"):
        assert k in sl7, f"Missing {k} in swing_levels_7bar"

    cs = metrics["macro"].get("catalyst_schedule")
    assert isinstance(cs, dict) and cs.get("source") == "curated_local", f"Missing/invalid catalyst_schedule: {cs}"
    assert "shock_flag" in cs and "upcoming" in cs, "catalyst_schedule missing shock_flag or upcoming"


def test_algoros_sopr_parser():
    """Algoros SSR parser must validate ranges (SOPR, currency STH price, Unicode-minus Z) + non-future UTC timestamp."""
    import sources as _sources

    now_s = 1796260000  # 2026-12-03T01:06:40Z
    good_html = (
        '<div data-astro-cid-1><span class="label">Today</span>'
        '<span class="mono value">0.986</span></div>'
        '<span>As of 12/03/2026, 00:45 UTC</span>'
    )
    val, ts = _sources._parse_algoros_page(good_html, now_s=now_s)
    assert val == 0.986 and ts is not None and ts <= now_s, f"Failed valid Algoros parse: {(val, ts)}"

    sth_html = good_html.replace("0.986", "$71,147")
    val_sth, _ = _sources._parse_algoros_page(sth_html, now_s=now_s, min_val=1000.0, max_val=1000000.0)
    assert val_sth == 71147.0, f"Failed Algoros currency parse: {val_sth}"

    mvrvz_html = good_html.replace("0.986", "\u22120.42")
    val_z, _ = _sources._parse_algoros_page(mvrvz_html, now_s=now_s, min_val=-5.0, max_val=20.0)
    assert val_z == -0.42, f"Failed Algoros Unicode-minus parse: {val_z}"

    bad_range = good_html.replace("0.986", "42.0")
    assert _sources._parse_algoros_page(bad_range, now_s=now_s) == (None, None), "Out-of-range SOPR accepted"

    future_ts = good_html.replace("12/03/2026", "12/09/2026")
    assert _sources._parse_algoros_page(future_ts, now_s=now_s) == (None, None), "Future Algoros timestamp accepted"

    assert _sources._parse_algoros_page("<html>broken</html>", now_s=now_s) == (None, None), "Broken HTML accepted"

    # New Algoros SSR markup (Dec 2026+): <span class="label">As of <time datetime="YYYY-MM-DD">...</time> UTC</span>
    now_dec21 = 1797831000  # 2026-12-21T05:30:00Z
    new_html = (
        '<div class="col" data-astro-cid-onbd5hg6>'
        '<span class="label" data-astro-cid-onbd5hg6>As of <time datetime="2026-12-20" data-astro-cid-onbd5hg6>12/20/2026</time> UTC</span>'
        '<span class="mono value" data-astro-cid-onbd5hg6>1.024</span></div>'
        '<span>As of 12/21/2026, 01:37 UTC</span>'
    )
    nv, nts = _sources._parse_algoros_page(new_html, now_s=now_dec21)
    assert nv == 1.024 and nts is not None and nts <= now_dec21, f"Failed new Algoros markup parse: {(nv, nts)}"

    new_html_fallback_ts = new_html.replace("<span>As of 12/21/2026, 01:37 UTC</span>", "")
    nv_fb, nts_fb = _sources._parse_algoros_page(new_html_fallback_ts, now_s=now_dec21)
    assert nv_fb == 1.024 and nts_fb is not None and nts_fb <= now_dec21, f"Failed new Algoros fallback date parse: {(nv_fb, nts_fb)}"

    new_html_bad_range = new_html.replace("1.024", "42.0")
    assert _sources._parse_algoros_page(new_html_bad_range, now_s=now_dec21) == (None, None), "Out-of-range new Algoros value accepted"

    new_html_future = new_html.replace("12/21/2026", "12/29/2026")
    assert _sources._parse_algoros_page(new_html_future, now_s=now_dec21) == (None, None), "Future new Algoros timestamp accepted"


def test_volume_profile_bins_and_7d():
    """volume_profile() returns ascending bins and pack.build() emits both 30D and 7D profiles."""
    import compute as _compute
    import pack as _pack
    import store as _store

    db = ROOT / "navigator.db"
    if not db.exists():
        return
    con = _store.connect(str(db))
    _, meta = _pack.build(con, {}, now_ts=1796272234, pack_no=1)
    con.close()
    st = meta["metrics"]["structure"]
    vp30 = st.get("volume_profile")
    vp7 = st.get("volume_profile_7d")
    assert vp30 and vp7, "Expected both volume_profile (30D) and volume_profile_7d (7D)"
    assert vp30["bars"] >= vp7["bars"] == 168, f"Expected 7D VP 168 bars, got {vp7['bars']}"
    for label, vp in (("30D", vp30), ("7D", vp7)):
        bins = vp.get("bins") or []
        assert len(bins) >= 10, f"{label} VP bins unexpectedly empty"
        assert all(bins[i]["p"] < bins[i + 1]["p"] for i in range(len(bins) - 1)), f"{label} bins not strictly ascending"
        assert vp["val"] <= vp["poc"] <= vp["vah"], f"{label} VAL/POC/VAH out of order"
    # Verify raw compute return also includes bins
    sample = [(i * 3600, 60000.0, 60300.0, 59900.0, 60100.0, 50.0) for i in range(30)]
    raw_vp = _compute.volume_profile(sample, bin_size=100.0)
    assert raw_vp and "bins" in raw_vp and len(raw_vp["bins"]) > 0


def test_usd_calendar_parser_and_fail_closed():
    """USD calendar parser filters to High/Medium USD events and pack.build() fails closed when stale/absent."""
    import pack as _pack
    import sources as _sources
    import store as _store

    raw = [
        {"country": "EUR", "impact": "High", "title": "ECB Rate", "date": "2026-12-04T08:30:00-05:00"},
        {"country": "USD", "impact": "Low", "title": "Noise", "date": "2026-12-04T08:30:00-05:00"},
        {"country": "USD", "impact": "High", "title": "Non-Farm Employment Change", "date": "2026-12-04T08:30:00-05:00", "forecast": "92K", "previous": "165K"},
        {"country": "USD", "impact": "Medium", "title": "ISM Services PMI", "date": "bad-date"},
    ]
    ev = _sources._parse_ff_calendar_events(raw)
    assert len(ev) == 1, f"Expected 1 valid USD High/Med event, got {ev}"
    assert ev[0]["utc"] == "2026-12-04 13:30 UTC" and ev[0]["title"] == "Non-Farm Employment Change"

    with tempfile.TemporaryDirectory() as td:
        con = _store.connect(str(pathlib.Path(td) / "cal.db"))
        now_s = 1796272234
        # 1. Absent -> UNAVAILABLE
        _, m0 = _pack.build(con, {}, now_ts=now_s, pack_no=1)
        uc0 = m0["metrics"]["macro"]["usd_calendar"]
        assert uc0["status"] == "UNAVAILABLE" and uc0["events"] == []
        # 2. Live OK -> OK with next_high_minutes > 0
        _, m1 = _pack.build(con, {"usd-calendar": {"fetched_ts": now_s, "events": ev}}, now_ts=now_s, pack_no=1)
        uc1 = m1["metrics"]["macro"]["usd_calendar"]
        assert uc1["status"] == "OK" and uc1["next_high_title"] == "Non-Farm Employment Change" and uc1["next_high_minutes"] > 0
        # 3. Stored >48h ago -> fail-closed UNAVAILABLE
        con.execute("INSERT OR REPLACE INTO meta_kv VALUES ('usd_calendar', ?)", (json.dumps({"fetched_ts": now_s - 49 * 3600, "events": ev}),))
        con.commit()
        _, m2 = _pack.build(con, {}, now_ts=now_s, pack_no=1)
        assert m2["metrics"]["macro"]["usd_calendar"]["status"] == "UNAVAILABLE"
        con.close()


def test_swing_levels_7bar_selection():
    """swing_levels_7bar selects 7-bar closed 1D pivots and sets lower_level=None when below all lows."""
    import compute as _compute

    bars = []
    for i in range(60):
        ts = 1790000000 + i * 86400
        close = 60000.0
        hi, lo = close + 500.0, close - 500.0
        if i == 25:  # major structural floor
            lo, close = 55000.0, 56000.0
        elif i == 35:  # upper swing high
            hi, close = 63000.0, 62000.0
        elif i == 45:  # higher swing low
            lo, close = 57500.0, 58500.0
        bars.append((ts, close, hi, lo, close, 1000.0, 60000000.0, 500.0))

    mid = _compute.swing_levels_7bar(bars, ref_price=60000.0)
    assert mid is not None
    assert mid["upper_level"][1] == 63000.0
    assert mid["lower_level"][1] == 57500.0
    assert mid["structural_floor"][1] == 55000.0

    broken = _compute.swing_levels_7bar(bars, ref_price=52000.0)
    assert broken["lower_level"] is None, f"Expected lower_level=None below all lows, got {broken['lower_level']}"


def test_okx_perp_taker_closed_bars_only():
    """OKX 1D perp taker (UTC+8 boundaries) must exclude unclosed bars in both collector and pack.build()."""
    import pack as _pack
    import sources as _sources
    import store as _store

    now_s = 1796522400  # 2026-12-06 02:00:00 UTC
    # 2026-12-05 16:00:00 UTC (1796486400) closes at 2026-12-06 16:00:00 UTC -> STILL FORMING
    # 2026-12-04 16:00:00 UTC (1796400000) closed at 2026-12-05 16:00:00 UTC -> CLOSED
    raw_newest_first = [
        [str(1796486400 * 1000), "50000", "51000"],
        [str(1796400000 * 1000), "200000", "190000"],
    ]
    closed = _sources._filter_closed_okx_perp_taker(raw_newest_first, now_s)
    assert len(closed) == 1 and closed[0][0] == 1796400000, f"Forming OKX 1D bar leaked: {closed}"

    with tempfile.TemporaryDirectory() as td:
        con = _store.connect(str(pathlib.Path(td) / "pt.db"))
        # 7 closed bars (-100 each => -700) + 1 forming bar (+99999)
        rows = [(1796400000 - i * 86400, 1000.0, 900.0) for i in range(7)]
        rows.append((1796486400, 1.0, 100000.0))
        _store.put_perp_taker(con, "okx", "BTC-USDT-SWAP", "1D", rows)
        _, meta = _pack.build(con, {}, now_ts=now_s, pack_no=1)
        con.close()
        assert meta["metrics"]["derivs"]["perp_cvd_btc"]["7d"] == -700.0, (
            f"Unclosed OKX perp_taker bar polluted 7D CVD: {meta['metrics']['derivs']['perp_cvd_btc']}"
        )


def test_cmc_funding_avg_parser():
    """CMC funding parser must read avgFundingRate (decimal -> pct) and reject out-of-range values."""
    import sources as _sources

    val = _sources._parse_cmc_funding_avg_pct({"data": {"avgFundingRate": 0.00001404}})
    assert val is not None and abs(val - 0.001404) < 1e-9, f"Unexpected CMC avg funding pct: {val}"
    legacy = _sources._parse_cmc_funding_avg_pct({"data": {"current": {"value": 0.012}}})
    assert legacy == 0.012, f"Legacy CMC avg funding failed: {legacy}"
    assert _sources._parse_cmc_funding_avg_pct({"data": {"avgFundingRate": 5.0}}) is None, "Out-of-range funding accepted"


def test_coinmetrics_split_date_realised_price():
    """When CoinMetrics PriceUSD settles 1 day ahead of CapMVRVCur, align on latest common date instead of nulling."""
    import pack as _pack
    import store as _store

    with tempfile.TemporaryDirectory() as td:
        con = _store.connect(str(pathlib.Path(td) / "cm.db"))
        d1, d2 = 1796342400, 1796428800  # Dec 4, Dec 5
        _store.put_onchain(con, "PriceUSD", [(d1, 50000.0), (d2, 42000.0)])
        _store.put_onchain(con, "CapMVRVCur", [(d1, 0.80)])
        _, meta = _pack.build(con, {}, now_ts=d2 + 3600, pack_no=1)
        con.close()
        oc = meta["metrics"]["onchain"]
        assert oc["realised_price_derived_usd"] == 62500.0, f"Split-date realised price wrong: {oc}"
        assert oc["price_ts"] == d2 and oc["mvrv_ts"] == d1 and oc["realised_price_ts"] == d1, (
            f"Per-metric CoinMetrics timestamps misaligned: {oc}"
        )


def test_usd_calendar_weekend_rollover():
    """Ending-week past events with nextweek_ok=False must emit WEEKEND_ROLLOVER, never OK."""
    import pack as _pack
    import store as _store

    with tempfile.TemporaryDirectory() as td:
        con = _store.connect(str(pathlib.Path(td) / "cal2.db"))
        now_s = 1796521280  # Sun 2026-12-06 01:41 UTC
        past_ev = [{"ts": 1796391000, "utc": "2026-12-04 13:30 UTC", "impact": "High", "title": "NFP", "forecast": "", "previous": ""}]
        _, meta = _pack.build(
            con,
            {"usd-calendar": {"fetched_ts": now_s, "events": past_ev, "nextweek_ok": False}},
            now_ts=now_s,
            pack_no=1,
        )
        con.close()
        uc = meta["metrics"]["macro"]["usd_calendar"]
        assert uc["status"] == "WEEKEND_ROLLOVER" and uc["reason"], f"Expected WEEKEND_ROLLOVER with reason, got {uc}"


def test_coinbase_premium_hourly_bucketing():
    """Clustered snapshots in the same UTC hour must not double-weight the rolling 24H Coinbase premium mean."""
    import pack as _pack
    import store as _store

    with tempfile.TemporaryDirectory() as td:
        con = _store.connect(str(pathlib.Path(td) / "cb.db"))
        now_s = 1796521200  # top of hour
        # 3 clustered snaps in hour -1 (-30, -30, -20 -> latest -20), 1 snap in hour -2 (-10), 1 snap in hour -3 (-10)
        _store.put_snapshot(con, now_s - 3500, {"cb_prem_bps": -30.0})
        _store.put_snapshot(con, now_s - 3400, {"cb_prem_bps": -30.0})
        _store.put_snapshot(con, now_s - 3300, {"cb_prem_bps": -20.0})
        _store.put_snapshot(con, now_s - 7200, {"cb_prem_bps": -10.0})
        _store.put_snapshot(con, now_s - 10800, {"cb_prem_bps": -10.0})
        # Current build: coinbase 99.90 vs binance 100.00 => -10.00 bps (hour 0)
        # Hourly buckets: [-10, -10, -20, -10] -> avg = -12.50 bps across 4 distinct hours
        extras = {"live-spot": {"ts": now_s, "prices": {"binance": 100.0, "coinbase": 99.90}}}
        _, meta = _pack.build(con, extras=extras, now_ts=now_s, pack_no=1)
        con.close()
        sf = meta["metrics"]["spot_flow"]
        assert sf["coinbase_premium_24h_samples"] == 4, f"Expected 4 hourly buckets, got {sf}"
        assert sf["coinbase_premium_24h_avg_bps"] == -12.5, f"Clustered snaps biased mean: {sf}"


def test_okx_l2_uses_books_full():
    """OKX L2 order-book collector must strictly use books-full?sz=5000 (no truncated books?sz=400 fallback)."""
    src = (ROOT / "sources.py").read_text(encoding="utf-8")
    assert "market/books-full?instId=BTC-USDT&sz=5000" in src, "OKX L2 collector must use books-full?sz=5000"
    assert "market/books?instId=BTC-USDT&sz=400" not in src, "Truncated OKX books?sz=400 fallback must be removed"


def test_kote_payload_extractor():
    """Kote payload extractor must enforce closed UTC days, range bounds, snapshots, and errors."""
    import sources as _sources

    now_s = 1796515200 + 1800  # 2026-12-06T00:30:00Z (2026-12-06 UTC day is still forming)
    series_payload = {
        "success": True,
        "data": {
            "chart": "exchange-netflow",
            "series": [
                {"t": "2026-12-04", "exNetBtc": -1450.25},
                {"t": "2026-12-05", "exNetBtc": None},
                # Even without partial=True, forming today YYYY-MM-DD must be skipped
                {"t": "2026-12-06", "exNetBtc": 999.0},
            ],
        },
    }
    res_s = _sources._extract_kote_latest(series_payload, ["exNetBtc"], now_s=now_s)
    assert res_s["exNetBtc"][0] == -1450.25, f"Expected last closed non-null -1450.25, got {res_s}"

    # Corrupt upstream 100x z-score (-180.43) must be rejected while valid deviationPct is kept
    cycle_payload = {
        "success": True,
        "data": {
            "chart": "power-law-cycle",
            "series": [{"t": "2026-12-05", "deviationPct": -67.25, "btcGoldZ52": -180.43}],
        },
    }
    res_c = _sources._extract_kote_latest(cycle_payload, ["deviationPct", "btcGoldZ52"], now_s=now_s)
    assert res_c.get("deviationPct", (None,))[0] == -67.25, f"Valid deviationPct dropped: {res_c}"
    assert "btcGoldZ52" not in res_c, f"Out-of-bounds btcGoldZ52 (-180.43) leaked through: {res_c}"

    snap_payload = {
        "success": True,
        "data": {
            "chart": "supply-in-profit",
            "asOf": "2026-12-05T23:55:00Z",
            "profitPct": 58.42,
        },
    }
    res_snap = _sources._extract_kote_latest(snap_payload, ["profitPct"], now_s=now_s)
    assert res_snap["profitPct"][0] == 58.42, f"Expected snapshot profitPct 58.42, got {res_snap}"

    assert _sources._extract_kote_latest({"success": False}, ["exNetBtc"], now_s=now_s) == {}
    assert _sources._extract_kote_latest(None, ["exNetBtc"], now_s=now_s) == {}


def test_macro_freshness_and_derived_gold_z52():
    """Fear & Greed must not mask stale Yahoo/FRED macro, and derived 252d BTC/Gold Z52 replaces corrupt Kote z-scores."""
    import pack as _pack
    import store as _store

    with tempfile.TemporaryDirectory() as td:
        con = _store.connect(str(pathlib.Path(td) / "mac.db"))
        base_day = 1796515200  # 2026-12-06 00:00Z
        now_s = base_day + 3600
        # 1. Stale core macro (7 days old > 96h) + fresh Fear & Greed -> macro section MUST be STALE
        _store.put_macro(con, "YF_TNX", [(base_day - 7 * 86400, 4.50)])
        _, meta_stale = _pack.build(
            con,
            {"fear-greed": {"ts": now_s - 60, "value": 10, "classification": "Extreme Fear"}},
            now_ts=now_s,
            pack_no=1,
        )
        sec_mac = next(s for s in meta_stale["sections"] if s["id"] == "macro")
        assert sec_mac["status"] == "STALE", f"Fresh Fear & Greed masked stale core macro: {sec_mac}"

        # 2. Corrupt KoteBtcGoldZ52 (-180.43) rejected; 200 closed BTC + Gold days derive valid Z52
        _store.put_macro(con, "KoteBtcGoldZ52", [(base_day - 86400, -180.43)])
        btc_bars = []
        gold_rows = []
        for i in range(210):
            dts = base_day - (210 - i) * 86400
            px = 60000.0 - i * 40.0
            btc_bars.append((dts, px, px + 200.0, px - 200.0, px, 1000.0, px * 1000.0, 500.0))
            gold_rows.append((dts, 3500.0))
        _store.put_klines(con, "binance", "BTCUSDT", "1Dutc", btc_bars)
        _store.put_macro(con, "YF_GOLD", gold_rows)
        md_txt, meta_ok = _pack.build(con, {}, now_ts=now_s, pack_no=2)
        con.close()
        mac = meta_ok["metrics"]["macro"]
        assert mac["btc_gold_z52"] is not None and -5.0 <= mac["btc_gold_z52"] < 0.0, f"Unexpected derived Z52: {mac}"
        assert mac["btc_gold_z52_source"] == "derived_252d_btc_yahoo_gold"
        assert "DERIVED 252d closed BTC/Gold" in md_txt


def test_catalysts_tier1_alignment():
    """FOMC, US CPI, and Non-Farm Payrolls in catalysts.json must be Tier 1 to match Navigator v1.3 Gate L."""
    raw = json.loads((ROOT / "catalysts.json").read_text(encoding="utf-8"))
    events = raw.get("events") or []
    assert events, "catalysts.json must contain events"
    for ev in events:
        nm = str(ev.get("name") or "")
        if any(k in nm for k in ("FOMC", "CPI", "Non-Farm Payrolls")):
            assert int(ev.get("tier") or 0) == 1, f"Tier-1 macro catalyst misclassified in catalysts.json: {ev}"


def test_okx_4h_oi_closed_bars_only():
    """OKX 4H OI collector helper must drop forming 4H bars where ts + 14400 > now_s."""
    import sources as _sources

    now_s = 1796897587  # 2026-12-10 10:13:07 UTC
    # 08:00 UTC bar (closes at 12:00 UTC) -> FORMING; 04:00 UTC bar (closed at 08:00 UTC) -> CLOSED
    forming_ts = (now_s // 14400) * 14400
    closed_ts = forming_ts - 14400
    raw = [
        [str(forming_ts * 1000), "310000", "31000.0", "1500000000"],
        [str(closed_ts * 1000), "309000", "30900.0", "1490000000"],
    ]
    rows = _sources._filter_closed_okx_4h_oi(raw, now_s)
    assert len(rows) == 1 and rows[0][0] == closed_ts, f"Forming OKX 4H OI bar leaked: {rows}"


def test_fail_closed_complete_on_gaps_or_cal():
    """pack.build() must set complete=False (PARTIAL) whenever gaps are non-empty or usd_calendar is missing/rollover."""
    import pack as _pack
    import store as _store

    with tempfile.TemporaryDirectory() as td:
        con = _store.connect(str(pathlib.Path(td) / "fc.db"))
        now_s = 1796521200
        # Missing calendar & missing onchain feeds -> gaps non-empty -> complete must be False even if sections populated
        md_txt, meta = _pack.build(con, {}, now_ts=now_s, pack_no=1)
        con.close()
        assert meta["complete"] is False and meta["full_complete"] is False, f"Expected fail-closed complete=False: {meta}"
        assert "Gaps:" in md_txt, "Expected explicit Gaps line under ## FLAGS"


def test_snapshot_delta_dynamic_heading():
    """PACK delta heading must switch to PACK SNAPSHOT DELTA (X.Xh window) when abs(hrs - 24) > 2."""
    import pack as _pack
    import store as _store

    with tempfile.TemporaryDirectory() as td:
        con = _store.connect(str(pathlib.Path(td) / "dl.db"))
        now_s = 1796895000
        _store.put_snapshot(con, now_s - int(27.8 * 3600), {"spot": 48000.0})
        md_wide, _ = _pack.build(con, {"live-spot": {"ts": now_s, "prices": {"binance": 47600.0}}}, now_ts=now_s, pack_no=1)

        con2 = _store.connect(str(pathlib.Path(td) / "dl2.db"))
        _store.put_snapshot(con2, now_s - 24 * 3600, {"spot": 48000.0})
        md_exact, _ = _pack.build(con2, {"live-spot": {"ts": now_s, "prices": {"binance": 47600.0}}}, now_ts=now_s, pack_no=2)
        con.close()
        con2.close()
        assert "## PACK SNAPSHOT DELTA (27.8h window)" in md_wide, "Expected dynamic window heading for 27.8h delta"
        assert "## 24H DELTA · trajectory vs. prior stored pack" in md_exact, "Expected standard 24H DELTA heading for 24.0h"


def test_live_spot_parity_bs25d_and_continuous_cb_prem():
    """Verify live-spot SMA200/EMA21/realised parity, NONE_ABOVE_FLOOR label, BS 25d strikes, and continuous 1H CB premium."""
    import compute as _compute
    import pack as _pack
    import store as _store

    put_k, call_k = _compute.bs_25d_strikes(50000.0, 70.0, 14.0)
    assert put_k is not None and call_k is not None and 42000.0 < put_k < 50000.0 < call_k < 58000.0, (put_k, call_k)

    with tempfile.TemporaryDirectory() as td:
        con = _store.connect(str(pathlib.Path(td) / "cb1h.db"))
        base_d = 1796860800 - 220 * 86400
        d1_bars = []
        for i in range(220):
            ts = base_d + i * 86400
            px = 62000.0 if i < 200 else 50000.0
            if i == 190:
                px_l = 40800.0
            else:
                px_l = px - 300.0
            d1_bars.append((ts, px, px + 300.0, px_l, px, 1000.0, px * 1000.0, 500.0))
        _store.put_klines(con, "binance", "BTCUSDT", "1Dutc", d1_bars)

        now_s = d1_bars[-1][0] + 86400 + 3600
        h1_b, h1_cb = [], []
        for i in range(48):
            ts = (now_s - (48 - i) * 3600) // 3600 * 3600
            h1_b.append((ts, 48000.0, 48100.0, 47900.0, 48000.0, 100.0, 4800000.0, 50.0))
            h1_cb.append((ts, 47952.0, 48052.0, 47852.0, 47952.0, 80.0, 3836160.0, 0.0))  # -10 bps
        _store.put_klines(con, "binance", "BTCUSDT", "1H", h1_b)
        _store.put_klines(con, "coinbase", "BTC-USD", "1H", h1_cb)
        _store.put_onchain(con, "PriceUSD", [(d1_bars[-1][0], 50000.0)])
        _store.put_onchain(con, "CapMVRVCur", [(d1_bars[-1][0], 1.0)])

        extras = {"live-spot": {"ts": now_s, "prices": {"binance": 47500.0, "coinbase": 47452.5}}}
        md_txt, meta = _pack.build(con, extras=extras, now_ts=now_s, pack_no=1)
        con.close()

        d1m = meta["metrics"]["structure"]["d1"]
        assert d1m["live_dist_sma200_pct"] is not None and d1m["live_dist_ema21_pct"] is not None
        assert d1m["swing_levels_7bar"]["lower_level_status"] == "NONE_ABOVE_FLOOR"
        assert "NONE_ABOVE_FLOOR" in md_txt
        oc = meta["metrics"]["onchain"]
        assert oc["live_spot_to_realised_ratio"] == 0.95 and oc["live_spot_vs_realised_pct"] == -5.0
        sf = meta["metrics"]["spot_flow"]
        assert sf["coinbase_premium_rolling_method"] == "closed_1h_klines"
        assert abs(sf["coinbase_premium_24h_avg_bps"] - (-10.0)) < 0.05


def test_kline_continuity_in_store():
    """Primary Binance klines must have zero gaps; secondary Coinbase 1H allows brief exchange-maintenance halts."""
    db = ROOT / "navigator.db"
    if not db.exists():
        return
    import store as _store

    con = _store.connect(str(db))
    checks = [
        ("binance", "BTCUSDT", "1Dutc", 86400, 30, 0, 0),
        ("binance", "BTCUSDT", "4H", 14400, 60, 0, 0),
        ("binance", "BTCUSDT", "1H", 3600, 720, 0, 0),
    ]
    cb_1h = _store.get_klines(con, "coinbase", "BTC-USD", "1H")
    if len(cb_1h) >= 168:
        checks.append(("coinbase", "BTC-USD", "1H", 3600, 168, 4, 2))
    for venue, sym, iv, step, win, max_total_missing, max_single_gap in checks:
        rows = _store.get_klines(con, venue, sym, iv, limit=win)
        gaps = [
            (rows[i][0], rows[i + 1][0], (rows[i + 1][0] - rows[i][0]) // step - 1)
            for i in range(len(rows) - 1)
            if rows[i + 1][0] - rows[i][0] != step
        ]
        total_missing = sum(g[2] for g in gaps)
        worst_gap = max((g[2] for g in gaps), default=0)
        assert total_missing <= max_total_missing and worst_gap <= max_single_gap, (
            f"Kline continuity gaps in {venue} {iv} (last {win}): total={total_missing} (max {max_total_missing}), "
            f"worst={worst_gap} (max {max_single_gap}), gaps={gaps[:3]}"
        )
    con.close()


def test_catalyst_horizon_minimum():
    """catalysts.json must retain upcoming events at least 30 days beyond the current pack build timestamp."""
    pj = ROOT / "pack.json"
    if not pj.exists():
        return
    from datetime import datetime

    built_ts = int(json.loads(pj.read_text(encoding="utf-8")).get("built_ts") or time.time())
    raw = json.loads((ROOT / "catalysts.json").read_text(encoding="utf-8"))
    ev_ts = []
    for ev in raw.get("events") or []:
        ts_s = ev.get("timestamp_utc")
        if ts_s:
            ev_ts.append(int(datetime.fromisoformat(str(ts_s).replace("Z", "+00:00")).timestamp()))
    assert ev_ts and max(ev_ts) >= built_ts + 30 * 86400, (
        f"catalysts.json horizon too short: max={max(ev_ts) if ev_ts else None}, need >= {built_ts + 30 * 86400}"
    )


def test_vault_2027_and_audit_assets():
    """2027 Vault prompt, daily self-audit prompt, and pack-2027.md must exist and preserve data-first integrity."""
    audit_p = ROOT / "prompts" / "daily-self-audit-v1.0.md"
    vault_p = ROOT / "prompts" / "btc-2027-vault-v2.0.md"
    assert audit_p.exists(), f"Missing {audit_p}"
    assert vault_p.exists(), f"Missing {vault_p}"

    pv = ROOT / "pack-2027.md"
    if not pv.exists():
        return
    vtext = pv.read_text(encoding="utf-8").replace("\r\n", "\n")
    assert re.match(r"^# PACK \d+ ·", vtext), "pack-2027.md must start with '# PACK <N> ·'"
    marker = "\n\n---\n\n# BTC 2027 Spot Swing Vault Protocol (v2.0)\n"
    assert marker in vtext, "2027 Vault prompt must appear after data section"
    assert vtext.strip().endswith(
        "Vault discipline first: never sell into a hole, never chase above a sell fill, and never raid the locked USDT vault."
    ), "pack-2027.md must end with the verbatim 2027 Vault terminator"

    v_data = vtext.split(marker, 1)[0].strip() + "\n"
    dm = ROOT / "data.md"
    if dm.exists():
        assert v_data == dm.read_text(encoding="utf-8").replace("\r\n", "\n"), (
            "pack-2027.md data section must match data.md byte-for-byte"
        )
    pm_data = _data_section()
    if pm_data is not None:
        assert v_data == pm_data.strip() + "\n", "pack-2027.md and pack.md must share byte-identical data sections"


def test_coinglass_btc_overview_parser():
    """CoinGlass BTC overview __NEXT_DATA__ parser must validate ranges, reject missing blobs and future timestamps."""
    import sources as _sources

    now_s = 1797834000  # 2026-12-21T06:20:00Z
    payload = {
        "props": {
            "pageProps": {
                "snap": {
                    "updateTime": (now_s - 300) * 1000,
                    "openInterest": 35120000000.0,
                    "oiChangePercent24h": -1.31,
                    "oiMcapPct": 92.0,
                    "fundingRate": 0.001949,
                    "fundingRateAnnualized": 2.13,
                    "spotVolUsd": 3680000000.0,
                    "futuresVolUsd": 50540000000.0,
                    "liquidation24h": {"long": 97010000.0, "short": 43770000.0},
                    "flow24h": {"spotNet": -83390000.0, "futNet": -415430000.0, "takerBuyPct": 49.52},
                }
            }
        }
    }
    html = f'<html><body><script id="__NEXT_DATA__" type="application/json">{json.dumps(payload)}</script></body></html>'
    got = _sources._parse_coinglass_btc_overview(html, now_s=now_s)
    assert got is not None, "Failed valid CoinGlass overview parse"
    assert got["global_oi_usd"] == 35120000000.0
    assert got["btc_liq_total_24h_usd"] == 140780000.0
    assert abs(got["fut_spot_vol_ratio"] - 13.73) <= 0.05
    assert got["btc_funding_8h_pct"] == 0.001949

    assert _sources._parse_coinglass_btc_overview("<html>no next data</html>", now_s=now_s) is None

    bad_payload = json.loads(json.dumps(payload))
    bad_payload["props"]["pageProps"]["snap"]["openInterest"] = 500.0  # out of range
    bad_payload["props"]["pageProps"]["snap"]["liquidation24h"] = {}
    bad_html = f'<script id="__NEXT_DATA__">{json.dumps(bad_payload)}</script>'
    assert _sources._parse_coinglass_btc_overview(bad_html, now_s=now_s) is None

    fut_payload = json.loads(json.dumps(payload))
    fut_payload["props"]["pageProps"]["snap"]["updateTime"] = (now_s + 3600) * 1000
    fut_html = f'<script id="__NEXT_DATA__">{json.dumps(fut_payload)}</script>'
    assert _sources._parse_coinglass_btc_overview(fut_html, now_s=now_s) is None


def test_tip_canary_split_logic():
    """Tip canary must flag splits only when both explorers answer with >=2 block diff or same-height hash mismatch."""
    import sources as _sources

    h_a = "0" * 63 + "a"
    h_b = "0" * 63 + "b"

    ok = _sources._eval_tip_canary(980000, h_a, 980000, h_a)
    assert ok["hashes_match"] is True and ok["split_alert"] is False and ok["height_diff"] == 0

    prop = _sources._eval_tip_canary(980001, h_a, 980000, h_b)
    assert prop["height_diff"] == 1 and prop["split_alert"] is False

    fork_same = _sources._eval_tip_canary(980000, h_a, 980000, h_b)
    assert fork_same["hashes_match"] is False and fork_same["split_alert"] is True

    fork_gap = _sources._eval_tip_canary(980002, h_a, 980000, h_b)
    assert fork_gap["height_diff"] == 2 and fork_gap["split_alert"] is True

    partial = _sources._eval_tip_canary(980000, h_a, None, None)
    assert partial["split_alert"] is None and partial["hashes_match"] is None


def test_options_pc_and_max_pain():
    """Deribit Put/Call OI ratio and near-expiry Max Pain must compute deterministically with zero extra API calls."""
    import sources as _sources

    sample = [
        {"instrument_name": "BTC-25DEC26-40000-P", "open_interest": 100.0},
        {"instrument_name": "BTC-25DEC26-45000-P", "open_interest": 50.0},
        {"instrument_name": "BTC-25DEC26-45000-C", "open_interest": 50.0},
        {"instrument_name": "BTC-25DEC26-50000-C", "open_interest": 100.0},
        {"instrument_name": "BTC-1JAN27-60000-C", "open_interest": 50.0},
    ]
    res = _sources._compute_options_pc_and_max_pain(sample, "25DEC26")
    assert res["total_put_oi_contracts"] == 150.0
    assert res["total_call_oi_contracts"] == 200.0
    assert abs(res["put_call_oi_ratio"] - 0.75) < 1e-9
    # Symmetric book centered at 45000 minimizes total payout (0 at 45000 vs >0 at 40000/50000)
    assert res["max_pain_usd"] == 45000.0
    assert res["max_pain_expiry"] == "25DEC26"


def test_fred_liquidity_and_credit_unit_math():
    """WALCL/WTREGEN (millions) and RRPONTSYD (billions) must compute Net Liquidity in USD billions accurately."""
    import tempfile
    import pack as _pack
    import sources as _sources
    import store as _store

    for sid in ("WALCL", "WTREGEN", "RRPONTSYD", "BAMLH0A0HYM2", "ECBDFR"):
        assert sid in _sources.FRED_SERIES, f"Missing FRED series {sid}"

    with tempfile.TemporaryDirectory() as td:
        con = _store.connect(str(pathlib.Path(td) / "t.db"))
        ts = 1797724800
        _store.put_macro(con, "WALCL", [(ts, 6_800_000.0)])    # $6,800B
        _store.put_macro(con, "WTREGEN", [(ts, 700_000.0)])    # $700B
        _store.put_macro(con, "RRPONTSYD", [(ts, 100.0)])      # $100B
        _store.put_macro(con, "BAMLH0A0HYM2", [(ts, 3.12)])
        _store.put_macro(con, "ECBDFR", [(ts, 2.50)])
        _, meta = _pack.build(con, {}, now_ts=ts + 3600, pack_no=1)
        con.close()
        lc = meta["metrics"]["macro"]["liquidity_and_credit"]
        assert lc["net_liquidity_usd_b"] == 6000.0, f"Unexpected net liquidity: {lc}"
        assert lc["hy_oas_pct"] == 3.12
        assert lc["ecb_dfr_pct"] == 2.50


def test_multitimeframe_spot_and_perp_cvd_closed_1h():
    """Multi-TF Spot CVD and OKX Perp CVD must drop forming 1H bars and export null (never 0) when missing."""
    import pack as _pack
    import sources as _sources
    import store as _store

    now_s = 1797947200  # 2026-12-22 13:46:40 UTC -> 13:00 bar (1797944400) is forming; 12:00 bar (1797940800) is closed
    forming_ts = 1797944400
    last_closed_ts = 1797940800
    raw_1h = [
        [str(forming_ts * 1000), "100", "999999"],
        [str(last_closed_ts * 1000), "2000", "2150"],
        [str((last_closed_ts - 3600) * 1000), "1000", "900"],
    ]
    closed_1h = _sources._filter_closed_okx_perp_taker_1h(raw_1h, now_s)
    assert [r[0] for r in closed_1h] == [last_closed_ts - 3600, last_closed_ts], f"Bad 1H closed filter: {closed_1h}"

    with tempfile.TemporaryDirectory() as td:
        # 1. Empty DB: all 5 keys must exist and be strictly None (never 0)
        empty_con = _store.connect(str(pathlib.Path(td) / "empty.db"))
        _, empty_meta = _pack.build(empty_con, {}, now_ts=now_s, pack_no=1)
        empty_con.close()
        for tf in ("1h", "4h", "24h", "7d", "30d"):
            assert empty_meta["metrics"]["spot_flow"]["spot_cvd_btc"][tf] is None
            assert empty_meta["metrics"]["derivs"]["perp_cvd_btc"][tf] is None

        # 2. 24 closed 1H bars + 1 huge forming 1H bar for both Binance spot and OKX perp taker
        con = _store.connect(str(pathlib.Path(td) / "mtf.db"))
        spot_rows = []
        perp_rows = []
        for i in range(24):
            ts = last_closed_ts - (23 - i) * 3600
            # Closed bar delta: spot = 2*55 - 100 = +10 (last closed = +50 -> 2*75 - 100)
            tbv = 75.0 if i == 23 else 55.0
            spot_rows.append((ts, 45000.0, 45100.0, 44900.0, 45000.0, 100.0, 4500000.0, tbv))
            # Closed bar delta: perp = buy - sell = -20 (last closed = +150)
            buy = 1150.0 if i == 23 else 980.0
            perp_rows.append((ts, 1000.0, buy))
        # Append huge forming bars that MUST be ignored
        spot_rows.append((forming_ts, 45000.0, 45500.0, 44900.0, 45400.0, 10000.0, 450000000.0, 9900.0))
        perp_rows.append((forming_ts, 10.0, 500000.0))

        _store.put_klines(con, "binance", "BTCUSDT", "1H", spot_rows)
        _store.put_perp_taker(con, "okx", "BTC-USDT-SWAP", "1H", perp_rows)
        md_txt, meta = _pack.build(con, {}, now_ts=now_s, pack_no=1)
        con.close()

        sc = meta["metrics"]["spot_flow"]["spot_cvd_btc"]
        pc = meta["metrics"]["derivs"]["perp_cvd_btc"]
        assert sc == {"1h": 50.0, "4h": 80.0, "24h": 280.0, "7d": None, "30d": None}, f"Bad spot_cvd_btc: {sc}"
        assert pc == {"1h": 150.0, "4h": 90.0, "24h": -310.0, "7d": None, "30d": None}, f"Bad perp_cvd_btc: {pc}"
        assert "1H +50 BTC · 4H +80 BTC · 24H +280 BTC" in md_txt
        assert "1H +150 BTC · 4H +90 BTC · 24H -310 BTC" in md_txt


def test_l2_full_side_depth_coverage_guard():
    """_book_metrics() must reject crossed/conflicting books and mark uncovered bands None (never truncated sums)."""
    import sources as _sources

    # Crossed book rejected
    assert _sources._book_metrics([[50000.0, 1.0]], [[49999.0, 1.0]]) is None
    # Conflicting duplicate price rejected
    assert _sources._book_metrics([[49900.0, 1.0], [49900.0, 2.0]], [[50100.0, 1.0]]) is None

    # Book covers +-0.5% and +-1.0%, but stops short of +-2.0% on the ask side
    bids = [(49900.0, 2.0), (49700.0, 3.0), (49400.0, 4.0), (49000.0, 5.0)]
    asks = [(50100.0, 1.0), (50300.0, 2.0), (50600.0, 3.0)]  # max_ask = 50600 < 51000 (+2%)
    m = _sources._book_metrics(bids, asks)
    assert m is not None
    assert m["bands"][0.5]["bid_btc"] == 2.0 and m["bands"][0.5]["ask_btc"] == 1.0
    assert m["bands"][1.0]["bid_btc"] == 5.0 and m["bands"][1.0]["ask_btc"] == 3.0
    assert m["bands"][2.0]["bid_btc"] == 14.0 and m["bands"][2.0]["ask_btc"] is None
    assert m["bands"][2.0]["coverage"]["bid_complete"] is True
    assert m["bands"][2.0]["coverage"]["ask_complete"] is False


def test_runtime_contiguous_slot_guards():
    """contiguous_window() must reject missing slots and conflicting duplicate timestamps at runtime."""
    import compute as _compute

    base = 1796000400  # aligned 1H
    bars = [(base + i * 3600, 100.0, 101.0, 99.0, 100.0, 10.0, 1000.0, 5.0) for i in range(6)]
    win, cov = _compute.contiguous_window(bars, 4, 3600, end_ts=base + 6 * 3600)
    assert cov["status"] == "complete" and len(win) == 4

    # Remove bar 4 -> gap inside last 4 slots must fail closed
    gappy = [b for i, b in enumerate(bars) if i != 4]
    win_g, cov_g = _compute.contiguous_window(gappy, 4, 3600, end_ts=base + 6 * 3600)
    assert win_g == [] and cov_g["status"] == "gap"

    # Conflicting duplicate at bar 3 -> conflict quarantined
    conf = list(bars) + [(base + 3 * 3600, 100.0, 105.0, 99.0, 102.0, 20.0, 2000.0, 10.0)]
    win_c, cov_c = _compute.contiguous_window(conf, 4, 3600, end_ts=base + 6 * 3600)
    assert win_c == [] and cov_c["status"] == "conflict"

    # Identical duplicate collapses cleanly
    dup = list(bars) + [bars[4]]
    win_d, cov_d = _compute.contiguous_window(dup, 4, 3600, end_ts=base + 6 * 3600)
    assert cov_d["status"] == "complete" and cov_d["duplicates"] == 1 and len(win_d) == 4


def test_okx_settled_vs_forecast_funding_separation():
    """OKX funding parser must separate verified 8h forecast from settled realizedRate and quarantine conflicts."""
    import sources as _sources

    now_s = 1797955200  # exact 8h boundary
    t0 = now_s - 28800
    t1 = t0 - 28800
    t2 = t1 - 28800
    f_cur = {
        "fundingRate": "0.0001",
        "fundingTime": str(now_s * 1000),
        "nextFundingTime": str((now_s + 28800) * 1000),
        "ts": str((now_s - 60) * 1000),
    }
    hist = [
        {"fundingTime": str(t0 * 1000), "realizedRate": "0.00005", "fundingRate": "0.00009"},
        {"fundingTime": str(t1 * 1000), "realizedRate": "0.00004"},
        {"fundingTime": str(t1 * 1000), "realizedRate": "0.00008"},  # conflict!
        {"fundingTime": str(t2 * 1000), "realizedRate": "0.00003"},
    ]
    st = _sources._parse_okx_funding_state(f_cur, hist, now_s)
    assert st["funding_interval_verified"] is True
    assert abs(st["funding_forecast_8h_pct"] - 0.01) < 1e-9
    assert abs(st["funding_last_settled_8h_pct"] - 0.005) < 1e-9  # realizedRate, NOT fundingRate 0.009
    assert st["funding_settled_conflicts"] == 1
    assert st["funding_settled_consecutive_n"] == 1  # broken by quarantined conflict at t1

    # Unverified interval -> legacy funding_pct suppressed
    f_bad = dict(f_cur, nextFundingTime=str((now_s + 14400) * 1000))
    st_bad = _sources._parse_okx_funding_state(f_bad, hist, now_s)
    assert st_bad["funding_interval_verified"] is False and st_bad["funding_pct"] is None


def test_read_time_freshness_and_spoke_rollup():
    """Read-time freshness projector flags expired sections and preserves collection vs completeness status."""
    import freshness as _freshness
    import pack as _pack
    import store as _store

    with tempfile.TemporaryDirectory() as td:
        con = _store.connect(str(pathlib.Path(td) / "rt.db"))
        now_s = 1796521200
        _, meta = _pack.build(con, {}, now_ts=now_s, pack_no=1)
        con.close()
        metrics = meta["metrics"]
        assert metrics["hub_status"] in ("OK", "DEGRADED", "OFFLINE")
        for s in metrics["sections"]:
            assert "collection_status" in s and "completeness_status" in s and "max_age_h" in s

        # Freshness evaluation 200h later must flip all sections with stamps to STALE without mutating metrics
        snap_before = json.dumps(metrics["sections"], sort_keys=True)
        rt = _freshness.evaluate_freshness(metrics, now_ts=now_s + 200 * 3600)
        assert rt["hub_status"] in ("DEGRADED", "OFFLINE")
        assert rt["complete"] is False
        assert "UTC" in rt["checked_utc"] and "SGT" in rt["checked_sgt"]
        assert json.dumps(metrics["sections"], sort_keys=True) == snap_before


def test_sr_zones_spot_relative_and_interactions():
    """S/R zones must prevent resistance-below-spot, deduplicate sources, and separate wick vs breach vs retest."""
    import compute as _compute
    import sr_zones as _srz

    # Resistance-below-spot fix in legacy swing_levels_7bar
    bars_low = [(1790000000 + i * 86400, 50000.0, 50500.0, 49500.0, 50000.0, 100.0, 5e6, 50.0) for i in range(40)]
    bars_low[20] = (1790000000 + 20 * 86400, 50000.0, 52000.0, 49500.0, 51000.0, 100.0, 5e6, 50.0)
    sl_above = _compute.swing_levels_7bar(bars_low, ref_price=60000.0)
    assert sl_above["upper_level"] is None, f"Resistance-below-spot bug returned {sl_above['upper_level']}"

    # Interaction classifier: wick rejection, confirmed breach, retest
    t0 = 1796000400
    lo, hi = 50000.0, 50200.0
    seq = [
        (t0, 49500, 49800, 49400, 49700, 10, 0, 0),            # below
        (t0 + 3600, 49700, 50150, 49650, 49850, 10, 0, 0),     # wick rejection
        (t0 + 7200, 49850, 50400, 50050, 50350, 10, 0, 0),     # confirmed breach above (not full-span)
        (t0 + 10800, 50350, 50600, 50300, 50550, 10, 0, 0),    # cleanly above
        (t0 + 14400, 50550, 50600, 50100, 50450, 10, 0, 0),    # retest holding above
    ]
    inter = _srz.classify_zone_interactions(lo, hi, t0, seq)
    assert inter["wick_rejections"] >= 1
    assert inter["confirmed_breaches"] >= 1
    assert inter["retests"] >= 1
    assert inter["latest_state"] == "retest", f"Expected retest, got {inter}"

    # Spot-relative strict ranking
    derived = [
        {"frame": "1h", "method": "lvl_low", "price": 48000.0, "origin_ts": t0, "ready_ts": t0},
        {"frame": "1h", "method": "lvl_low", "price": 48000.0, "origin_ts": t0, "ready_ts": t0},  # duplicate
        {"frame": "1h", "method": "lvl_high", "price": 52000.0, "origin_ts": t0, "ready_ts": t0},
    ]
    zr = _srz.build_sr_zones([], [], [], ref_spot=50000.0, derived_levels=derived, atr14_1h=200.0, now_ts=t0 + 3600)
    assert all(z["lo"] > 50000.0 for z in zr["above"])
    assert all(z["hi"] < 50000.0 for z in zr["below"])
    assert zr["total_points"] == 2  # duplicate collapsed


def test_volume_profile_24h_migration_and_confluence():
    """pack.build() emits 24H/7D/30D VPs with volume conservation, hourly-bin note, POC migration, and S/R confluence."""
    import pack as _pack
    import store as _store

    db = ROOT / "navigator.db"
    if not db.exists():
        return
    con = _store.connect(str(db))
    _, meta = _pack.build(con, {}, now_ts=1796272234, pack_no=1)
    con.close()
    st = meta["metrics"]["structure"]
    for key in ("volume_profile_24h", "volume_profile_7d", "volume_profile"):
        vp = st.get(key)
        assert vp is not None, f"Missing {key}"
        assert vp["volume_conservation_ok"] is True
        assert "hourly-bin" in vp["approximation_note"]
        assert "poc_migration" in vp and "24h_delta_usd" in vp["poc_migration"]
    assert isinstance(st.get("sr_zones"), dict)
    assert isinstance(st.get("volume_profile_confluence"), list)


def test_d1_to_d5_trust_metadata_and_realised_inputs():
    """D1-D5: status_reasons, separated timestamps, source_registry USD/USDT, exact realised_price inputs."""
    import pack as _pack
    import store as _store

    with tempfile.TemporaryDirectory() as td:
        con = _store.connect(str(pathlib.Path(td) / "d15.db"))
        t_dec23 = 1797984000
        t_dec24 = 1798070400
        _store.put_onchain(con, "PriceUSD", [(t_dec23, 46996.35), (t_dec24, 49214.60)])
        _store.put_onchain(con, "CapMVRVCur", [(t_dec23, 0.9505)])
        _, meta = _pack.build(con, {}, now_ts=t_dec24 + 3600, pack_no=1)
        con.close()
        m = meta["metrics"]

        # D1: non-empty status_reasons explains DEGRADED / calendar state
        assert m["hub_status"] == "DEGRADED"
        assert isinstance(m.get("status_reasons"), list) and len(m["status_reasons"]) >= 1
        # D2: explicit separated timestamps
        for k in ("built_ts", "analysis_cutoff_ts", "oldest_obs_ts", "newest_obs_ts", "bar_timing_note"):
            assert k in m, f"Missing {k}"
        # D3: source_registry distinguishes USD vs USDT
        reg = m.get("source_registry") or []
        assert any(r["quote_currency"] == "USDT" for r in reg)
        assert any(r["quote_currency"] == "USD" for r in reg)
        # D5: exact aligned inputs exported for realised_price
        oc = m["onchain"]
        assert oc["realised_price_input_price_usd"] == 46996.35
        assert oc["realised_price_input_mvrv"] == 0.9505
        assert oc["realised_price_ts"] == t_dec23
        assert abs((oc["realised_price_input_price_usd"] / oc["realised_price_derived_usd"]) - oc["price_to_realised_ratio"]) < 1e-3
        assert m["derived_provenance"]["realised_price"]["basis_ts"] == t_dec23


def test_intraday_1m_agg_and_forming_exclusion():
    """F2/F3: 1m->3m/5m/15m rejects partial buckets, forming 1m bars, and conflicting duplicate minutes."""
    import intraday as _iday

    base = 1798178400  # exact 15m boundary
    # 15 complete 1m bars + 1 extra bar starting next partial 3m bucket + 1 forming bar
    bars = [(base + i * 60, 50000.0, 50010.0, 49990.0, 50005.0, 10.0, 500000.0, 6.0, 100) for i in range(15)]
    bars.append((base + 15 * 60, 50005.0, 50020.0, 50000.0, 50015.0, 20.0, 1000000.0, 12.0, 200))  # partial 3m bucket
    forming = (base + 16 * 60, 50015.0, 50500.0, 50000.0, 50400.0, 999.0, 5e7, 990.0, 9999)
    bars.append(forming)

    now_s = base + 16 * 60 + 30  # forming bucket [15m, 18m) skipped strictly before partial count
    b3, c3 = _iday.aggregate_1m_bars(bars, 3, end_ts=now_s)
    assert len(b3) == 5 and c3["dropped_partial"] == 0
    b5, c5 = _iday.aggregate_1m_bars(bars, 5, end_ts=now_s)
    assert len(b5) == 3 and c5["dropped_partial"] == 0
    b15, c15 = _iday.aggregate_1m_bars(bars, 15, end_ts=now_s)
    assert len(b15) == 1 and b15[0][5] == 150.0 and b15[0][7] == 90.0 and b15[0][8] == 1500

    # Missing 1 minute inside closed 15m bucket must drop the whole 15m bucket (never fabricate)
    gappy = [b for i, b in enumerate(bars[:15]) if i != 7]
    b15_g, c15_g = _iday.aggregate_1m_bars(gappy, 15, end_ts=now_s)
    assert b15_g == [] and c15_g["dropped_partial"] == 1 and c15_g["missing_minutes"] == 1


def test_ccam_and_eac_boundaries_and_60m_rule():
    """F9/F10: CCAM 6/24/144m flags UNASSESSED on missing minute; EAC tracks exact 60m post-close without shift."""
    import intraday as _iday

    close_1h = 1798178400  # exact 1H boundary
    # 12 baseline/tail minutes before close_1h: sharp -1.0% drop & 4x volume spike in final 6m
    bars = []
    for i in range(6):  # baseline [close-12m, close-6m)
        bars.append((close_1h - (12 - i) * 60, 50000.0, 50010.0, 49990.0, 50000.0, 10.0, 500000.0, 5.0, 50))
    for i in range(6):  # tail [close-6m, close)
        px = 50000.0 - i * 100.0
        bars.append((close_1h - (6 - i) * 60, px, px + 5.0, px - 105.0, px - 100.0, 40.0, 2e6, 8.0, 200))

    # At close_1h + 30m: EAC must be PENDING (OBSERVATORY_ONLY)
    ccam, flagged = _iday.evaluate_ccam(bars, [("1h", 3600, 6)], now_ts=close_1h)
    assert ccam["1h"]["status"] == "ANOMALY_FLAGGED" and ccam["1h"]["covered_minutes"] == 6
    post_30 = bars + [(close_1h + i * 60, 49400.0, 49410.0, 49390.0, 49400.0, 10.0, 494000.0, 5.0, 50) for i in range(30)]
    eac_pending = _iday.evaluate_eac(post_30, flagged, now_ts=close_1h + 30 * 60, horizon_min=60)
    assert eac_pending["status"] == "OBSERVATORY_ONLY" and eac_pending["events"][0]["state"] == "PENDING"
    assert eac_pending["events"][0]["elapsed_minutes"] == 30

    # At close_1h + 60m with all 60 bars holding lower -> RESOLVED / held
    post_60 = bars + [(close_1h + i * 60, 49350.0, 49360.0, 49340.0, 49350.0, 10.0, 493500.0, 5.0, 50) for i in range(60)]
    eac_res = _iday.evaluate_eac(post_60, flagged, now_ts=close_1h + 60 * 60, horizon_min=60)
    assert eac_res["status"] == "RESOLVED" and eac_res["events"][0]["outcome"] == "held"

    # Missing minute inside post-close 60m -> UNRESOLVED_GAP (never shifts start!)
    post_gap = [b for b in post_60 if b[0] != close_1h]
    eac_gap = _iday.evaluate_eac(post_gap, flagged, now_ts=close_1h + 60 * 60, horizon_min=60)
    assert eac_gap["observatory_only"] is True and eac_gap["events"][0]["state"] == "UNRESOLVED_GAP"
    assert eac_gap["events"][0]["anchor_close_ts"] == close_1h

    # Missing minute inside final 6m tail -> CCAM must report UNASSESSED
    ccam_gap, fl_gap = _iday.evaluate_ccam(bars[:-1], [("1h", 3600, 6)], now_ts=close_1h)
    assert ccam_gap["1h"]["status"] == "UNASSESSED" and fl_gap == []


def test_usdt_peg_and_news_rss_parser():
    """F11: RSS parser rejects future pubDates, sets event_ts=None, and preserves zero vs None."""
    import sources as _sources

    now_s = 1798180000
    xml = (
        b"<rss><channel>"
        b"<item><title>Valid Headline</title><link>https://example.com/a</link>"
        b"<pubDate>Fri, 25 Dec 2026 06:00:00 +0000</pubDate></item>"
        b"<item><title>Future Headline</title><link>https://example.com/b</link>"
        b"<pubDate>Fri, 25 Dec 2026 12:00:00 +0000</pubDate></item>"
        b"</channel></rss>"
    )
    items = _sources._parse_rss_headlines(xml, "CoinDesk", now_s, max_items=5)
    assert len(items) == 2
    assert items[0]["title"] == "Valid Headline" and items[0]["event_ts"] is None and items[0]["published_ts"] is not None
    assert items[1]["title"] == "Future Headline" and items[1]["published_ts"] is None


def test_okx_1h_oi_and_f4_1h_row():
    """F4 polish: OKX 1H OI filters forming bars and populates exact 1H OI delta without interpolation."""
    import intraday as _iday
    import sources as _sources

    base = 1798171200  # aligned 1H UTC
    now_s = base + 2 * 3600 + 600
    raw = [
        [str((base + 2 * 3600) * 1000), "3000000", "30000", "1500000000"],  # forming -> must drop
        [str((base + 3600) * 1000), "2950000", "29500", "1475000000"],
        [str(base * 1000), "2900000", "29000", "1450000000"],
    ]
    cleaned = _sources._filter_closed_okx_oi(raw, now_s, bar_sec=3600)
    assert len(cleaned) == 2 and cleaned[-1][0] == base + 3600

    h1 = [(base, 49000, 49500, 48900, 49400, 100, 4940000, 55), (base + 3600, 49400, 50000, 49300, 49900, 120, 5988000, 70)]
    bundle = _iday.build_intraday_bundle([], [], [], [], [], {}, None, h1, [], {"1h": 10.0}, {"1h": 5.0}, None, now_s, okx_oi_1h=cleaned)
    row_1h = bundle["matched_positioning_table"]["windows"]["1h"]
    assert row_1h["oi_delta_btc"] == 500.0
    assert row_1h["oi_delta_usd"] == 25000000.0
    assert row_1h["oi_source"] == "okx:open-interest-history(1H)"


def test_kote_series_extractor_and_b2_7d_sum():
    """B2: _extract_kote_series drops partial/future/null daily bars and preserves valid closed UTC points."""
    import sources as _sources

    now_s = 1798180000
    payload = {
        "success": True,
        "data": {
            "series": [
                {"t": "2026-12-20", "exNetBtc": -100.5},
                {"t": "2026-12-21", "exNetBtc": 0.0},
                {"t": "2026-12-22", "exNetBtc": None},
                {"t": "2026-12-23", "exNetBtc": 50.25, "partial": True},
                {"t": "2026-12-25", "exNetBtc": 999.0},  # unclosed UTC day
            ]
        },
    }
    pts = _sources._extract_kote_series(payload, "exNetBtc", now_s=now_s)
    assert len(pts) == 2 and pts[0][1] == -100.5 and pts[1][1] == 0.0


def test_t1_macd_weekly_rsi_and_divergences():
    """T1: MACD(12,26,9), RSI series, and confirmed pivot divergence detection without look-ahead."""
    import compute as _C

    closes = [100.0 + i * 0.5 + (5.0 if i % 7 == 0 else -2.0) for i in range(60)]
    m = _C.macd(closes, 12, 26, 9)
    assert m is not None and m["params"] == {"fast": 12, "slow": 26, "signal": 9}
    assert len(m["hist_series"]) == len(closes)

    rs = _C.rsi_series(closes, 14)
    assert rs[13] is None and rs[14] is not None and 0.0 <= rs[-1] <= 100.0

    # Construct a clear regular positive divergence: lower price low with higher oscillator reading
    bars = [(i * 86400, 100.0, 102.0, 99.0, 100.0, 10.0) for i in range(15)]
    osc = [50.0] * 15
    bars[4] = (4 * 86400, 95.0, 96.0, 80.0, 85.0, 10.0)
    osc[4] = 25.0
    bars[10] = (10 * 86400, 90.0, 92.0, 75.0, 82.0, 10.0)
    osc[10] = 35.0
    divs = _C.detect_divergences(bars, osc, 86400, osc_name="rsi14", left=2, right=2)
    assert any(d["type"] == "pos_regular" and d["confirm_ts"] == 13 * 86400 for d in divs)


def test_t2_anchored_vp_and_t3_zone_tests():
    """T2/T3: Anchored VP computes coverage and priority zone tests return closed 1H evidence."""
    import sr_zones as _SRZ

    base = 1798000000 - (1798000000 % 3600)
    h1 = [(base + i * 3600, 50000.0 + (i % 5) * 50.0, 50200.0 + (i % 5) * 50.0, 49900.0, 50100.0, 100.0, 5010000.0, 60.0) for i in range(40)]
    avp = _SRZ.build_anchored_vp(h1, base + 10 * 3600, "swing_low_1d", "test anchor")
    assert avp is not None and avp["bars"] == 30 and avp["coverage_pct"] == 100.0
    assert avp["val"] <= avp["poc"] <= avp["vah"]

    fake_zones = {
        "above": [{
            "zone_id": "abc", "side": "above", "lo": 50250.0, "hi": 50350.0, "ready_ts": base,
            "interaction": {"latest_state": "wick_rejection", "last_event_ts": base + 20 * 3600, "visits": 1, "wick_rejections": 1, "confirmed_breaches": 0, "failed_breaches": 0, "retests": 0},
        }],
        "inside": [], "below": [],
    }
    zt = _SRZ.build_priority_zone_tests(fake_zones, h1, pre_bars=2, post_bars=2)
    assert len(zt) == 1 and len(zt[0]["candles"]) == 5
    assert zt[0]["confirm_observable_ts"] == base + 21 * 3600


def test_t4_per_expiry_options_separation():
    """T4: Material expiries (target 7DTE vs largest OI) keep call/put OI, P/C, and max pain separate."""
    import sources as _sources

    now_s = 1798180000  # 2026-12-25 ~06:26 UTC
    all_opt = [
        {"instrument_name": "BTC-25DEC26-48000-C", "open_interest": 1000.0, "mark_iv": 60.0},
        {"instrument_name": "BTC-25DEC26-48000-P", "open_interest": 2000.0, "mark_iv": 65.0},
        {"instrument_name": "BTC-1JAN27-46000-C", "open_interest": 300.0, "mark_iv": 55.0},
        {"instrument_name": "BTC-1JAN27-46000-P", "open_interest": 600.0, "mark_iv": 58.0},
    ]
    rows = [dict(r, strike=float(r["instrument_name"].split("-")[2])) for r in all_opt]
    pe = _sources._compute_per_expiry_options(all_opt, rows, 49000.0, "1JAN27", "25DEC26", now_s)
    by_ex = {x["expiry"]: x for x in pe}
    assert "25DEC26" in by_ex and "1JAN27" in by_ex
    assert "largest_oi" in by_ex["25DEC26"]["selection_reasons"]
    assert "target_7dte" in by_ex["1JAN27"]["selection_reasons"]
    assert by_ex["25DEC26"]["max_pain_usd"] == 48000.0
    assert by_ex["1JAN27"]["max_pain_usd"] == 46000.0
    assert by_ex["25DEC26"]["put_call_oi_ratio"] == 2.0


def test_b5_ath_drawdown_window_scope():
    """B5: Stored-window drawdown declares scope, peak/trough timestamps, and recovery flag."""
    import compute as _C

    bars = [
        (0, 100.0, 120.0, 95.0, 110.0, 10.0),
        (86400, 110.0, 115.0, 80.0, 90.0, 10.0),
        (172800, 90.0, 105.0, 85.0, 96.0, 10.0),
    ]
    dd = _C.ath_drawdown(bars)
    assert dd["scope"] == "stored_1d_window_only"
    assert dd["peak_high_usd"] == 120.0 and dd["trough_since_peak_usd"] == 80.0
    assert dd["drawdown_from_peak_high_pct"] == -20.0 and dd["recovered"] is False


def test_d1_d2_d4_audit_fixes():
    """D1/D2/D4: exact_24h_match strictly 86400s, true oldest/newest obs spans WALCL/TGA & peg, D1 separates alerts from failures."""
    import pack as _pack
    import store as _store

    with tempfile.TemporaryDirectory() as td:
        con = _store.connect(str(pathlib.Path(td) / "t.db"))
        now_s = 1798186039  # 2026-12-25 08:07:19 UTC
        t_d1 = (now_s // 86400) * 86400 - 86400
        t_walcl = now_s - 9 * 86400
        _store.put_klines(con, "binance", "BTCUSDT", "1Dutc", [(t_d1 - i * 86400, 49000.0, 50000.0, 48000.0, 49500.0, 100.0, 4950000.0, 55.0) for i in range(40)][::-1])
        _store.put_klines(con, "binance", "BTCUSDT", "1H", [(t_d1 + 86400 + i * 3600, 49500.0, 49800.0, 49400.0, 49600.0, 10.0, 496000.0, 6.0) for i in range(8)])
        _store.put_macro(con, "WALCL", [(t_walcl, 6_800_000.0)])
        _store.put_macro(con, "YF_DXY", [(t_d1, 104.5)])
        # Prior snapshot 85,891s ago (NOT exact 86,400s!)
        _store.put_snapshot(con, now_s - 85891, {"spot": 48000.0})
        extras = {
            "live-spot": {"ts": now_s - 8, "prices": {"binance": 49600.0, "coinbase": 49580.0}},
            "market-conditions": {
                "usdt_peg": {"status": "OK", "threshold_bps": 25.0, "venues": {"coinbase": {"price": 0.9994, "deviation_bps": -6.0, "ts": now_s - 2}}},
                "news_headlines": [],
                "news_sources_ok": [],
            },
        }
        md, meta = _pack.build(con, extras=extras, now_ts=now_s, pack_no=1)
        m = meta["metrics"]
        con.close()

        # D4: 85,891s is within 1h tolerance, NOT an exact 24h match
        assert m["delta_24h"]["elapsed_sec"] == 85891
        assert m["delta_24h"]["exact_24h_match"] is False
        assert m["delta_24h"]["within_1h_tolerance"] is True

        # D2: oldest_obs_ts captures WALCL (9d ago), newest_obs_ts captures USDT peg (now-2)
        assert m["oldest_obs_ts"] == t_walcl and m["oldest_obs_source"] == "macro.walcl"
        assert m["newest_obs_ts"] == now_s - 2 and "usdt_peg" in m["newest_obs_source"]

        # D1: CCAM_UNASSESSED surfaced in status_reasons + operating_state/feature_coverage exported
        assert m["operating_state"] in ("NORMAL", "OBSERVATORY_ONLY")
        assert any(r["code"] == "CCAM_UNASSESSED" for r in m["status_reasons"])
        assert "Operating state:" in md and "CCAM coverage:" in md


def test_f2_okx_null_trades_and_edge_vs_internal_gap():
    """F2: OKX minute bars export trades=None (never 0); edge-partial vs internal-gap classified cleanly."""
    import intraday as _iday

    base = 1798185600  # 2026-12-25 08:00 UTC
    # Start 1 minute late (base + 60) -> leading bucket [08:00, 08:03) misses 08:00 (< first_retained = edge trim)
    rows = [(base + i * 60, 50000.0, 50010.0, 49990.0, 50005.0, 10.0, 500000.0, 0.0, 0) for i in range(1, 6)]
    b3, c3 = _iday.aggregate_1m_bars(rows, 3, end_ts=base + 6 * 60)
    assert len(b3) == 1 and c3["dropped_edge_partial"] == 1 and c3["dropped_internal_gap"] == 0 and c3["status"] == "complete"

    s_okx = _iday._bar_flow_summary(rows, 60, has_taker=False, has_trades=False)
    assert s_okx["trades"] is None and "UNAVAILABLE" in s_okx["trades_reason"]

    # Internal gap (missing base + 120 inside [base, base + 180)) -> dropped_internal_gap == 1
    rows_gap = [(base + i * 60, 50000.0, 50010.0, 49990.0, 50005.0, 10.0, 500000.0, 5.0, 10) for i in (0, 1, 3, 4, 5)]
    _, c3_g = _iday.aggregate_1m_bars(rows_gap, 3, end_ts=base + 6 * 60)
    assert c3_g["dropped_internal_gap"] == 1 and c3_g["status"] == "partial"


def test_f4_oi_endpoints_and_pct_reconciliation():
    """F4: Matched positioning table exposes start/end OI BTC & timestamps matching pct formula exactly."""
    import intraday as _iday

    base = 1798182000  # aligned 1H UTC
    now_s = base + 2 * 3600 + 60
    oi5 = [(base + 2 * 3600 - (4 - i) * 300, 34000.0 + i * 50.0, (34000.0 + i * 50.0) * 50000.0) for i in range(4)]
    oi1h = [(base, 33900.0, 33900.0 * 49800.0), (base + 3600, 34150.0, 34150.0 * 50000.0)]
    bundle = _iday.build_intraday_bundle([], [], [], [], oi5, {}, None, [], [], {}, {}, {"ts": now_s - 30, "btc_liq_longs_24h_usd": 1e7, "btc_liq_shorts_24h_usd": 2e7}, now_s, okx_oi_1h=oi1h)
    w = bundle["matched_positioning_table"]["windows"]
    for wk in ("15m", "1h"):
        r = w[wk]
        exp_pct = round((r["oi_end_btc"] - r["oi_start_btc"]) / r["oi_start_btc"] * 100.0, 3)
        assert r["oi_delta_pct"] == exp_pct
        assert r["oi_start_ts"] is not None and r["oi_end_ts"] is not None and r["oi_pct_formula"]
    assert w["24h"]["liq_as_of_ts"] == now_s - 30 and w["24h"]["liq_window_type"] == "rolling_24h_live_snapshot"


def test_f10_eac_0800_utc_60m_replay_and_overlap_persistence():
    """F10: Full 60m EAC replay 08:00..08:59 UTC excludes 09:00 bar, survives restart, and keeps overlapping closes."""
    import intraday as _iday

    anchor = 1798185600  # 2026-12-25 08:00:00 UTC
    end_excl = anchor + 3600  # 2026-12-25 09:00:00 UTC
    bars_60 = [(anchor + i * 60, 49836.98, 49900.0, 49800.0, 49890.0, 10.0, 498900.0, 6.0, 50) for i in range(60)]
    # Add an extra 09:00 UTC bar with extreme move to prove it MUST be excluded from the 08:00 event!
    bar_0900 = (end_excl, 49890.0, 60000.0, 49890.0, 59999.0, 9999.0, 5e8, 9999.0, 99999)
    prior_ev = [{"timeframe": "4h", "anchor_close_ts": anchor, "anchor_close_price": 49836.98, "tail_return_pct": 0.4297, "anomalies": ["close_window_volume_spike"]}]
    overlap_ev = {"timeframe": "1h", "anchor_close_ts": anchor, "anchor_close_price": 49836.98, "tail_return_pct": 0.55, "anomalies": ["close_window_price_move"]}

    bundle = _iday.build_intraday_bundle(bars_60 + [bar_0900], [], [], [], [], {}, None, [], [], {}, {}, None, end_excl + 120, prior_eac_events=prior_ev + [overlap_ev])
    eac = bundle["eac"]
    assert eac["status"] == "RESOLVED" and eac["observatory_only"] is False
    assert len(eac["events"]) == 2  # both 4h and overlapping 1h retained across restart
    ev4 = next(e for e in eac["events"] if e["timeframe"] == "4h")
    assert ev4["covered_minutes"] == 60 and ev4["window_end_exclusive_ts"] == end_excl
    # Return must reflect 08:59 close (49890.0), NOT 09:00 spike (59999.0)!
    assert abs(ev4["post_return_pct"] - round((49890.0 / 49836.98 - 1.0) * 100.0, 4)) < 1e-4


def test_sr_zones_body_cross_vs_wick_only():
    """T3 bonus fix: Candle opening below zone and closing above zone is labeled body_cross, not wick_only."""
    import sr_zones as _SRZ

    base = 1798174800  # 2026-12-25 05:00 UTC
    # Zone at 49,588; candle opens 49,351.38 and closes 49,697.45 -> body_cross
    h1 = [(base, 49351.38, 49720.0, 49320.0, 49697.45, 500.0, 2.48e7, 270.0)]
    fake_sr = {
        "above": [], "inside": [],
        "below": [{"zone_id": "z1", "side": "below", "lo": 49588.0, "hi": 49588.0, "ready_ts": base - 3600,
                   "interaction": {"latest_state": "crossing", "last_event_ts": base, "visits": 1, "wick_rejections": 0, "confirmed_breaches": 0, "failed_breaches": 0, "retests": 0}}],
    }
    zt = _SRZ.build_priority_zone_tests(fake_sr, h1, pre_bars=0, post_bars=0)
    assert zt[0]["candles"][0]["wick_vs_close"] == "body_cross"


def test_copilot_audit_oi_alignment_and_right_edge_gap():
    """Copilot PACK #131 audit fixes: right-edge 1m partial bucket classification, strict close_ts OI alignment, fail-closed missing marks."""
    import intraday as _iday

    # 1. Right-edge partial bucket must be dropped_edge_partial (NOT dropped_internal_gap)
    base = 1798359300  # 2026-12-27 08:15:00 UTC
    # Full 15m [08:15, 08:30) plus 14 trailing bars [08:30, 08:44), missing 08:44 (> last_retained = 08:43)
    rows_right_edge = [
        (base + i * 60, 49700.0, 49750.0, 49680.0, 49720.0, 10.0, 497200.0, 5.5, 100)
        for i in range(29)
    ]
    b15, c15 = _iday.aggregate_1m_bars(rows_right_edge, 15, end_ts=base + 30 * 60)
    assert len(b15) == 1
    assert c15["dropped_edge_partial"] == 1 and c15["dropped_internal_gap"] == 0 and c15["status"] == "complete"

    # Real interior gap (missing 08:22 inside first bucket) still flags dropped_internal_gap == 1
    rows_int_gap = [r for i, r in enumerate(rows_right_edge) if i != 7]
    b15_g, c15_g = _iday.aggregate_1m_bars(rows_int_gap, 15, end_ts=base + 30 * 60)
    assert len(b15_g) == 0 and c15_g["dropped_internal_gap"] == 1 and c15_g["dropped_edge_partial"] == 1 and c15_g["status"] == "empty"

    # 2. Strict close_ts OI alignment on 15m reproducing PACK #131 (08:15->08:30 price vs trailing 08:35 OI mark)
    now_s = base + 30 * 60 + 23  # 08:45:23 UTC
    oi5 = [
        (base - 300, 35108.6658, 35108.6658 * 49700.0),       # open 08:10 -> close 08:15 (MATCH START)
        (base, 35183.2094, 35183.2094 * 49720.0),             # open 08:15 -> close 08:20
        (base + 300, 35193.8396, 35193.8396 * 49730.0),       # open 08:20 -> close 08:25
        (base + 600, 35007.7096, 35007.7096 * 49770.0),       # open 08:25 -> close 08:30 (MATCH END)
        (base + 900, 35048.9165, 35048.9165 * 49750.0),       # open 08:30 -> close 08:35 (trailing -> ignore!)
        (base + 1200, 35071.0532, 35071.0532 * 49760.0),      # open 08:35 -> close 08:40 (trailing -> ignore!)
    ]
    bundle = _iday.build_intraday_bundle(rows_right_edge, [], [], [], oi5, {}, None, [], [], {}, {}, None, now_s)
    r15 = bundle["matched_positioning_table"]["windows"]["15m"]
    assert r15["alignment_status"] == "ALIGNED"
    assert r15["oi_start_close_ts"] == r15["price_start_ts"] == base
    assert r15["oi_end_close_ts"] == r15["price_end_ts"] == base + 900
    assert r15["oi_ts_convention"] == "open_ts_represents_close_ts"
    assert r15["oi_delta_btc"] == round(35007.7096 - 35108.6658, 3)

    # 3. Missing exact close mark fails closed as MISALIGNED (never substitutes trailing mark)
    oi5_missing_end = [r for r in oi5 if r[0] != base + 600]
    b_miss = _iday.build_intraday_bundle(rows_right_edge, [], [], [], oi5_missing_end, {}, None, [], [], {}, {}, None, now_s)
    r15_m = b_miss["matched_positioning_table"]["windows"]["15m"]
    assert r15_m["alignment_status"] == "MISALIGNED"
    assert r15_m["oi_delta_btc"] is None and r15_m["oi_source"] is None and "MISALIGNED" in r15_m["oi_reason"]


if __name__ == "__main__":
    failures = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
                print(f"  PASS {name}")
            except AssertionError as e:
                failures += 1
                print(f"  FAIL {name}: {e}")
    print(f"\n  {failures} failure(s)")
    sys.exit(1 if failures else 0)
