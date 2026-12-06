# PACK 36 · built 2026-12-06 01:41:20 UTC / 2026-12-06 09:41:20 SGT · navigator v1.1 · COMPLETE

## SOURCES
- structure 2026-12-06 00:00:00 UTC / 2026-12-06 08:00:00 SGT OK · spot_flow 2026-12-06 01:41:14 UTC / 2026-12-06 09:41:14 SGT OK · derivs 2026-12-06 01:41:15 UTC / 2026-12-06 09:41:15 SGT OK · onchain 2026-12-05 00:00:00 UTC / 2026-12-05 08:00:00 SGT OK · flows 2026-12-06 00:00:00 UTC / 2026-12-06 08:00:00 SGT OK · macro 2026-12-06 00:00:00 UTC / 2026-12-06 08:00:00 SGT OK

## FLAGS
- Every indicator uses CLOSED UTC bars only; forming candles are excluded
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite (SOPR/aSOPR/STH/LTH) uses Algoros single-ledger daily node; exchange netflow remains UNAVAILABLE — paid on-chain tier only

## 24H DELTA · trajectory vs. prior stored pack
- vs. stored pack 24.8h ago (2026-12-05 00:54:44 UTC / 2026-12-05 08:54:44 SGT): spot -2.25% · CB prem -16.7 → -10.5 bps · 24H Spot CVD -1,085 → -1,331 BTC · OKX funding -0.0034% → +0.0025% · OKX OI -2,016 BTC · DVOL -4.62 pts · wing skew -6.1 pts · L2 ±1% imb +5.8% → +3.5%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 453 1D / 321 4H / 835 1H bars)
- Last closed 1D close: $43,078.71 · bar 2026-12-05 00:00:00 UTC / 2026-12-05 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $69,926.84 / $70,918.99 / $59,029.87
- Distance to SMA200 / EMA21 (1D): -39.26% / -27.02%
- ATR14 (1D): $3,887.63 (9.02% of close) · ADX14 (1D): 52.7 · RSI14 (1D): 11.4
- Realised vol 30d (1D closes): 71.4% (91.8/100 of 1y)
- Last closed 1D spot volume: 130,652 BTC (307% of prior 9D SMA 42,563 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$64,603 (2026-11-23), $62,249 (2026-11-27), $61,500 (2026-12-01)] · lows [$55,130 (2026-11-21), $57,300 (2026-11-25), $57,873 (2026-11-30)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $61,500.00 (2026-12-01) · lower NONE_BELOW_CLOSE · 45d structural floor $55,130.00 (2026-11-21)
- Last closed 4H close: $43,078.71 (bar 2026-12-05 20:00:00 UTC / 2026-12-06 04:00:00 SGT) · ATR14 $2,395.67 · ADX14 55.4 · RSI14 24.1
- Observed 4H range (20 closed bars): $40,832.87 – $60,199.28 · close pos 12% · live spot pos 14%
- Observed 4H range (60 closed bars / 10d): $40,832.87 – $62,248.91 · close pos 10% · live spot pos 12%
- Observed 4H swing pivots (last 60 closed bars): highs [$61,500, $60,751, $52,762] · lows [$50,855, $42,000, $40,833]
- Last closed 1H close: $43,122.42 (bar 2026-12-06 00:00:00 UTC / 2026-12-06 08:00:00 SGT) · ATR14 $1,252.82
- Rolling VWAP (DERIVED from closed 1H bars): 7D $50,786.90 (-15.09%) · 30D $57,918.01 (-25.55%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $61,500 (2026-12-01 11:00Z) $49,676.01 (-13.19%) · from 1D swing low $57,873 (2026-11-30 20:00Z) $50,061.12 (-13.86%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA): POC $59,350 · VAH $66,200 · VAL $45,600
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$60,550, $64,750] · LVN [$46,850, $55,150]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA): POC $52,550 · VAH $57,700 · VAL $43,100
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$43,250, $51,550] · LVN [$46,850, $55,450]

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.12% @ 2026-12-06 01:41:14 UTC / 2026-12-06 09:41:14 SGT): binance $43,450.01 · coinbase $43,404.59 · kraken $43,402.50 · okx $43,454.80
- Coinbase premium (Coinbase USD vs binance USDT, live): -45.42 USD (-10.45 bps)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 24H -1,331 BTC · 7D +2,231 BTC · 30D -3,532 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 49.26% (net -1,929 BTC on 2026-12-05)
- Visible L2 Order-Book Depth (coinbase+okx+kraken REST snapshot — visible resting book only): ±0.5%: bid 378 vs ask 330 BTC (imbalance +6.8%) | ±1.0%: bid 499 vs ask 465 BTC (imbalance +3.5%) | ±2.0%: bid 593 vs ask 544 BTC (imbalance +4.3%)
- Largest visible resting levels within ±3%: bid $42,250 (57.0 BTC on coinbase) · ask $44,399 (52.3 BTC on kraken)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC
- Funding rate (8h): OKX +0.0025% (ann +2.7%) · Deribit -0.0502% (ann -54.9%)
- OKX funding percentile: 25.6/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 31,049 BTC ($1.35B) · Deribit 22,609 BTC ($981.36M)
- OKX OI change (settled 4H marks): 4H +34 BTC (+0.11%) · 24H -2,182 BTC (-6.57%)
- Perp basis: OKX perp vs OKX spot -0.049% (perp $43,433.50) · Deribit perp vs index -0.061%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed UTC days): 7D -33,800 BTC · 30D -64,345 BTC
- OKX top-trader L/S account ratio (4H): 2.15 (68.2% long accounts)
- Deribit DVOL (30d implied vol): 99.45% (99.2/100 of 251d) · variance premium (DVOL − RV30d) +28.09 vol pts
- Deribit options (18DEC26 · 12.3 DTE, >=7 DTE target): ATM IV 112.1% · wing IV spread (0.75x put − 1.25x call, not delta-based): +45.3 vol pts · total option OI 449,509 contracts
- Upcoming Deribit option expiries (next 14D OI contracts): 7DEC26 (1.3d): 6,576 · 11DEC26 (5.3d): 30,006 · 18DEC26 (12.3d): 18,636 | largest overall: 25DEC26 (19.3d, 197,144 contracts)
- Liquidations 24H (ESTIMATED CMC aggregate): $1.9B (longs $1.5B / 78% · shorts $425.3M · 24H -51.4%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$45,708 · 24H longs cluster ~$40,513 · 7D magnet ~$52,627 · 35.7% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics · daily
- Price (CoinMetrics 1D, as of 2026-12-05): $42,835.44 · 30d -43.5%
- MVRV (CoinMetrics, as of 2026-12-04): 0.868 · 30d -41.8%
- Active addresses: 867,809 · 30d +18.8%
- Issuance to miners (USD): $18.3M · 30d -49.0%
- SOPR suite (Algoros own-node daily, single ledger, as of 2026-12-06): SOPR 0.931 · aSOPR 0.863 · STH-SOPR 0.941 · LTH-SOPR 0.737
- STH Cost Basis / Realized Price (Algoros own-node daily, as of 2026-12-06): $66,827 (live spot -35.0% vs basis)
- MVRV Z-Score (Algoros own-node daily, as of 2026-12-06): -0.29
- Exchange netflow: UNAVAILABLE — paid on-chain tier only (not estimated from price)
- History in store: 403 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D -$538.7M (as of 2026-12-04) · 5D -$1.8B · 20D -$6.0B (20 trading days: 2026-11-06 to 2026-12-04, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $278.56B (as of 2026-12-06) · 7D -0.92% (-$2.60B) · 30D -4.46% (-$13.02B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-04): 5.02% · 5d +1.74%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-03): 2.95% · 5d +8.06%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-04): 104.90 · 5d +0.86%
- VIX (Yahoo, as of 2026-12-04): 21.67 · 5d -8.99%
- S&P 500 (Yahoo, as of 2026-12-04): 7,297.07 · 5d -0.01%
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.54
- USD Macro Calendar (ForexFactory, OK): no upcoming High event · upcoming High/Med: 0
- Catalyst schedule (curated local Tier 1/2, shock=OFF): FOMC Rate Decision & SEP (T1, 2026-12-09, +89.3h) · US CPI (Nov 2026) (T1, 2026-12-10, +107.8h) · Deribit Q4 Quarterly Options Expiry (T1, 2026-12-25, +462.3h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-06): 8/100 (Extreme Fear)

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
