# PACK 11 · built 2026-12-03 05:38:12 UTC / 2026-12-03 13:38:12 SGT · navigator v1.1 · COMPLETE

## SOURCES
- structure 2026-12-03 04:00:00 UTC / 2026-12-03 12:00:00 SGT OK · spot_flow 2026-12-03 05:38:05 UTC / 2026-12-03 13:38:05 SGT OK · derivs 2026-12-03 05:38:06 UTC / 2026-12-03 13:38:06 SGT OK · onchain 2026-12-02 00:00:00 UTC / 2026-12-02 08:00:00 SGT OK · flows 2026-12-03 00:00:00 UTC / 2026-12-03 08:00:00 SGT OK · macro 2026-12-03 05:28:04 UTC / 2026-12-03 13:28:04 SGT OK

## FLAGS
- Every indicator uses CLOSED UTC bars only; forming candles are excluded
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite (SOPR/aSOPR/STH/LTH) uses Algoros single-ledger daily node; exchange netflow remains UNAVAILABLE — paid on-chain tier only

## 24H DELTA · trajectory vs. prior stored pack
- INSUFFICIENT HISTORY — 11 prior snapshots stored (span 13.6h), need >=18h for 24H pack delta (accumulates automatically on hourly runs)

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 450 1D / 304 4H / 767 1H bars)
- Last closed 1D close: $58,934.83 · bar 2026-12-02 00:00:00 UTC / 2026-12-02 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $72,009.07 / $71,368.30 / $63,065.92
- Distance to SMA200 / EMA21 (1D): -17.42% / -6.55%
- ATR14 (1D): $2,760.35 (4.68% of close) · ADX14 (1D): 48.4 · RSI14 (1D): 26.8
- Realised vol 30d (1D closes): 45.4% (73.5/100 of 1y)
- Last closed 1D spot volume: 18,424 BTC (89% of prior 9D SMA 20,626 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$81,196 (2026-11-04), $64,603 (2026-11-23), $62,249 (2026-11-27)] · lows [$55,130 (2026-11-21), $57,300 (2026-11-25), $57,873 (2026-11-30)]
- Last closed 4H close: $59,379.71 (bar 2026-12-03 00:00:00 UTC / 2026-12-03 08:00:00 SGT) · ATR14 $983.69 · ADX14 14.4 · RSI14 45.6
- Observed 4H range (20 closed bars): $57,873.00 – $61,500.00 · close pos 42% · live spot pos 0%
- Observed 4H range (60 closed bars / 10d): $57,300.38 – $64,603.12 · close pos 28% · live spot pos 6%
- Observed 4H swing pivots (last 60 closed bars): highs [$61,000, $61,500, $60,751] · lows [$58,237, $57,873, $59,501]
- Last closed 1H close: $58,704.01 (bar 2026-12-03 04:00:00 UTC / 2026-12-03 12:00:00 SGT) · ATR14 $442.18
- Rolling VWAP (DERIVED from closed 1H bars): 7D $59,964.19 (-2.10%) · 30D $65,111.55 (-9.84%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $62,249 (2026-11-27 08:00Z) $59,805.12 (-1.84%) · from 1D swing low $57,873 (2026-11-30 20:00Z) $59,971.84 (-2.11%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA): POC $59,350 · VAH $66,800 · VAL $55,500
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$60,550, $64,750] · LVN [$57,150, $66,350]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA): POC $59,550 · VAH $60,800 · VAL $59,000
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$60,550, $61,550] · LVN [none]

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (DIVERGE, spread 0.16% @ 2026-12-03 05:38:05 UTC / 2026-12-03 13:38:05 SGT): binance $57,768.01 · coinbase $57,675.56 · kraken $57,676.10 · okx $57,766.90
- Coinbase premium (Coinbase USD vs binance USDT, live): -92.45 USD (-16.00 bps)
- Coinbase premium rolling (DERIVED from stored hourly snapshots): 24H avg -12.62 bps (11 snaps)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 24H +1,602 BTC · 7D +4,716 BTC · 30D -2,193 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 54.76% (net +1,752 BTC on 2026-12-02)
- Visible L2 Order-Book Depth (coinbase+okx+kraken REST snapshot — visible resting book only): ±0.5%: bid 459 vs ask 271 BTC (imbalance +25.8%) | ±1.0%: bid 670 vs ask 348 BTC (imbalance +31.6%) | ±2.0%: bid 876 vs ask 375 BTC (imbalance +40.1%)
- Largest visible resting levels within ±3%: bid $56,000 (68.2 BTC on coinbase) · ask $57,740 (15.0 BTC on kraken)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC
- Funding rate (8h): OKX +0.0050% (ann +5.5%) · Deribit -0.0006% (ann -0.6%)
- OKX funding percentile: 52.2/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 34,907 BTC ($2.02B) · Deribit 14,115 BTC ($814.28M)
- OKX OI change (settled 4H marks): 4H +932 BTC (+2.75%) · 24H +1,524 BTC (+4.57%)
- Perp basis: OKX perp vs OKX spot -0.058% (perp $57,733.80) · Deribit perp vs index -0.021%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed UTC days): 7D -4,559 BTC · 30D -42,239 BTC
- OKX top-trader L/S account ratio (4H): 2.43 (70.9% long accounts)
- Deribit DVOL (30d implied vol): 55.23% (98.8/100 of 251d) · variance premium (DVOL − RV30d) +9.87 vol pts
- Deribit options (11DEC26 · 8.1 DTE, >=7 DTE target): ATM IV 55.5% · wing IV spread (0.75x put − 1.25x call, not delta-based): +38.7 vol pts · total option OI 380,639 contracts
- Upcoming Deribit option expiries (next 14D OI contracts): 3DEC26 (0.1d): 4,544 · 4DEC26 (1.1d): 29,143 · 11DEC26 (8.1d): 16,069 | largest overall: 25DEC26 (22.1d, 175,605 contracts)
- Liquidations 24H (ESTIMATED CMC aggregate): $450.1M (longs $345.6M / 77% · shorts $104.5M · 24H +67.0%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$59,955 · 24H longs cluster ~$57,333 · 7D magnet ~$55,146 · 30.5% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics · daily
- Price (CoinMetrics 1D, as of 2026-12-02): $58,913.25 · 30d -23.2%
- MVRV (CoinMetrics, as of 2026-12-02): 1.116 · 30d -21.4%
- Realised price: $52,799.39 (DERIVED: 2026-12-02 CoinMetrics close / MVRV — realised cap itself is not in free tier)
- Price / derived realised: 1.12x (same-day basis)
- Active addresses: 697,100 · 30d +0.9%
- Issuance to miners (USD): $26.9M · 30d -11.7%
- SOPR suite (Algoros own-node daily, single ledger, as of 2026-12-03): SOPR 0.986 · aSOPR 0.968 · STH-SOPR 0.989 · LTH-SOPR 0.898
- STH Cost Basis / Realized Price (Algoros own-node daily, as of 2026-12-03): $71,147 (live spot -18.8% vs basis)
- MVRV Z-Score (Algoros own-node daily, as of 2026-12-03): 0.19
- Exchange netflow: UNAVAILABLE — paid on-chain tier only (not estimated from price)
- History in store: 401 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D -$319.6M (as of 2026-12-01) · 5D -$1.8B · 20D -$5.5B (20 trading days: 2026-11-03 to 2026-12-01, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $280.77B (as of 2026-12-03) · 7D -0.37% (-$1.05B) · 30D -4.47% (-$13.13B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-02): 5.08% · 5d +3.51%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-01): 2.88% · 5d +3.23%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-03): 105.05 · 5d +1.33%
- VIX (Yahoo, as of 2026-12-02): 18.38 · 5d -35.03%
- S&P 500 (Yahoo, as of 2026-12-02): 7,401.26 · 5d +2.78%
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.63
- USD Macro Calendar (ForexFactory, OK): next High: Average Hourly Earnings m/m (2026-12-04 13:30 UTC, in 31.9h) · upcoming High/Med: 6
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-03): 13/100 (Extreme Fear)

## 7 COMPARABILITY & METHODOLOGY
- Closed-bar convention: all technicals, VWAP, Volume Profile, Spot CVD, and pivot highs/lows use CLOSED UTC bars only; live tickers and L2 books are same-session snapshots.
- Order book vs liquidations: Section 2 L2 depth reflects visible resting exchange orders; Section 3 liquidation clusters are CoinMarketCap model ESTIMATES — never conflate them.
- On-chain price vs venue spot: CoinMetrics daily series settles ~T-1 day; never treat CoinMetrics vs live spot as a venue premium.
- Macro dates: Yahoo Finance reflects latest/current US market session (provisional while market is open); FRED DFII10 (real yield) carries FRED's natural 1-2 business-day publication lag.

---

# BTC AI Trading Navigator — Quick Cockpit

**Lean 2-Minute Daily Check · Evidence-Based · BTC/USDT Spot Swing Trading**

Quick Version 1.0

---

# MISSION

Act as my independent BTC/USDT spot swing-trading risk desk. Give me a **fast, blunt, high-discipline daily check** from the supplied data pack above.

**My profile:** BTC/USDT **spot only**, no leverage/futures/margin, swing horizon (days to weeks), limit orders preferred, capital >US$20,000, **primary strategy = trend-following**, secondary = mean reversion. Bearish action means rotating tactical BTC into USDT to buy back more BTC lower. Goal: grow BTC holdings after fees and slippage while avoiding mid-range churn.

---

# STRICT RULES

1. **Work strictly from the supplied `# PACK` above.** Do not fetch external prices or news. Never invent missing numbers or treat `UNAVAILABLE` as zero.
2. **Macro, multi-week flows, and daily trend come FIRST.** US real yields, DXY, 20D ETF netflows, 30D stablecoins, and closed 1D structure vs. SMA200/EMA21 set the tide and burden of proof. Do not let intraday noise override a confirmed multi-week tide.
3. **Observed levels ONLY as triggers.** `ESTIMATED` liquidation clusters and single-snapshot L2 order-book walls are background context ONLY — **never** list them as primary entry or invalidation triggers. Use only `OBSERVED` swing/range levels or `DERIVED` structural anchors (VWAP, POC/VAH/VAL, realised price).
4. **Honest gaps, no paralysis.** Declared free-tier gaps (`SOPR`, `Exchange Netflow`) cap confidence at **Moderate-High**, but must never single-handedly veto an actionable setup when structure, spot flow, derivatives, and fee-adjusted rotation math align.
5. **No ceremony, no filler.** Skip multi-stage questionnaires and long tables. **Keep the entire response concise (~250–350 words max).** `WAIT / NO TRADE` is a high-value answer when price sits mid-range.

---

# REQUIRED OUTPUT FORMAT (EXACTLY 4 SHORT SECTIONS)

## 1. Tide & Regime (3–4 bullets)
- **Daily Trend:** Closed 1D structure vs. EMA21/SMA200 and 4H range state.
- **Macro & Capital Tide:** Real yields, DXY, 20D ETF netflows, and 30D stablecoins — tailwind, headwind, or mixed?
- **Flow & Positioning Check:** Do Spot CVD, Coinbase premium, multi-venue funding/OI, and 24H delta confirm or contradict the trend?
- **Key Tension / Gap:** Single biggest conflict or data limitation affecting confidence.

## 2. Three Observed Boundaries (Max 3 levels)
List strictly `OBSERVED` (or `DERIVED`) levels — **never `ESTIMATED` liquidation clusters**:
- **Upside trigger / resistance:** `[price + source tag]` — what changes if reached or reclaimed.
- **Downside trigger / support:** `[price + source tag]` — what changes if reached or swept.
- **Invalidation / regime-shift line:** `[price + source tag]` — what invalidates the current bias.

## 3. Stance & Rotation Check
- **Decision:** `WAIT` | `PREPARE BUY` | `PREPARE SELL (BTC→USDT)` | `EXECUTABLE BUY` | `EXECUTABLE SELL`
- **Why (2 sentences max):** Respect trend-following priority; do not promote countertrend knife-catching unless at a deep structural extreme.
- **Fee & Slippage Note:** Only if `PREPARE` or `EXECUTABLE`, state the minimum move required to beat holding BTC after fees (user-supplied if present, else assumed 0.10%/side + slippage) and whether entry is **Confirmation-Gated** (closed 4H) or **Passive Limit-Ladder**.

## 4. Deep-Review Escalation
- **Run full Deep Pack now?** `YES` or `NO` — one short sentence explaining why (e.g., *"NO — price sits mid-range with no boundary test"* or *"YES — price is testing $57,873 support with positive Spot CVD"*).

---

**CURRENT REGIME:**
**TIDE (MACRO + FLOWS):**
**ACTION NOW:**
**CONFIDENCE:**
**RUN DEEP PACK?:**
