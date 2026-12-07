# PACK 44 · built 2026-12-07 21:49:42 UTC / 2026-12-08 05:49:42 SGT · navigator v1.1 · COMPLETE

## SOURCES
- structure 2026-12-07 20:00:00 UTC / 2026-12-08 04:00:00 SGT OK · spot_flow 2026-12-07 21:49:31 UTC / 2026-12-08 05:49:31 SGT OK · derivs 2026-12-07 21:49:32 UTC / 2026-12-08 05:49:32 SGT OK · onchain 2026-12-06 00:00:00 UTC / 2026-12-06 08:00:00 SGT OK · flows 2026-12-07 00:00:00 UTC / 2026-12-07 08:00:00 SGT OK · macro 2026-12-07 21:39:32 UTC / 2026-12-08 05:39:32 SGT OK · kote 2026-12-07 00:00:00 UTC / 2026-12-07 08:00:00 SGT OK

## FLAGS
- Every indicator uses CLOSED UTC bars only; forming candles are excluded
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)

## 24H DELTA · trajectory vs. prior stored pack
- vs. stored pack 22.5h ago (2026-12-06 23:18:42 UTC / 2026-12-07 07:18:42 SGT): spot +2.82% · CB prem -8.1 → -6.1 bps · 24H Spot CVD -1,854 → -4,336 BTC · OKX funding +0.0024% → +0.0009% · OKX OI +3,531 BTC · DVOL -16.16 pts · wing skew +8.1 pts · L2 ±1% imb +8.5% → -0.2%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 454 1D / 332 4H / 879 1H bars)
- Last closed 1D close: $46,428.74 · bar 2026-12-06 00:00:00 UTC / 2026-12-06 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $69,225.59 / $70,763.37 / $57,884.31
- Distance to SMA200 / EMA21 (1D): -34.39% / -19.79%
- ATR14 (1D): $3,922.47 (8.45% of close) · ADX14 (1D): 53.6 · RSI14 (1D): 22.5
- Realised vol 30d (1D closes): 78.4% (92.1/100 of 1y)
- Last closed 1D spot volume: 44,661 BTC (81% of prior 9D SMA 55,248 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$64,603 (2026-11-23), $62,249 (2026-11-27), $61,500 (2026-12-01)] · lows [$55,130 (2026-11-21), $57,300 (2026-11-25), $57,873 (2026-11-30)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $61,500.00 (2026-12-01) · lower NONE_BELOW_CLOSE · 45d structural floor $55,130.00 (2026-11-21)
- Last closed 4H close: $47,653.34 (bar 2026-12-07 16:00:00 UTC / 2026-12-08 00:00:00 SGT) · ATR14 $1,919.09 · ADX14 41.9 · RSI14 45.7
- Observed 4H range (20 closed bars): $40,832.87 – $52,762.34 · close pos 57% · live spot pos 57%
- Observed 4H range (60 closed bars / 10d): $40,832.87 – $61,500.00 · close pos 33% · live spot pos 33%
- Observed 4H swing pivots (last 60 closed bars): highs [$52,762, $47,314, $48,767] · lows [$50,855, $42,000, $40,833]
- Last closed 1H close: $47,672.08 (bar 2026-12-07 20:00:00 UTC / 2026-12-08 04:00:00 SGT) · ATR14 $733.59
- Rolling VWAP (DERIVED from closed 1H bars): 7D $49,443.42 (-3.58%) · 30D $56,602.73 (-15.78%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $61,500 (2026-12-01 11:00Z) $49,126.97 (-2.96%) · from 1D swing low $57,873 (2026-11-30 20:00Z) $49,464.53 (-3.62%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA): POC $59,350 · VAH $66,100 · VAL $46,400
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$60,550, $64,750] · LVN [$49,850, $55,150]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA): POC $43,950 · VAH $52,400 · VAL $41,100
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$47,850, $52,450] · LVN [$45,650, $49,850]

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.07% @ 2026-12-07 21:49:31 UTC / 2026-12-08 05:49:31 SGT): binance $47,637.48 · coinbase $47,608.58 · kraken $47,614.00 · okx $47,640.40
- Coinbase premium (Coinbase USD vs binance USDT, live): -28.90 USD (-6.07 bps)
- Coinbase premium rolling (DERIVED hourly-bucketed snapshots): 7D avg -14.87 bps (28h snaps)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 24H -4,336 BTC · 7D -3,507 BTC · 30D -6,230 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 48.12% (net -1,677 BTC on 2026-12-06)
- Visible L2 Order-Book Depth (coinbase+okx+kraken REST snapshot — visible resting book only): ±0.5%: bid 458 vs ask 425 BTC (imbalance +3.8%) | ±1.0%: bid 643 vs ask 645 BTC (imbalance -0.2%) | ±2.0%: bid 862 vs ask 847 BTC (imbalance +0.9%)
- Largest visible resting levels within ±3%: bid $47,308 (62.4 BTC on kraken) · ask $48,700 (50.1 BTC on kraken)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC
- Funding rate (8h): OKX +0.0009% (ann +1.0%) · Deribit -0.0062% (ann -6.8%) · CMC market avg +0.0013%
- OKX funding percentile: 18.1/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 34,293 BTC ($1.63B) · Deribit 16,802 BTC ($799.99M)
- OKX OI change (settled 4H marks): 4H -219 BTC (-0.64%) · 24H +3,532 BTC (+11.47%)
- Perp basis: OKX perp vs OKX spot -0.038% (perp $47,618.20) · Deribit perp vs index -0.003%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1D bars): 7D -25,344 BTC · 30D -57,677 BTC
- OKX top-trader L/S account ratio (4H): 1.48 (59.6% long accounts)
- Deribit DVOL (30d implied vol): 77.25% (98.8/100 of 251d) · variance premium (DVOL − RV30d) -1.13 vol pts
- Deribit options (18DEC26 · 10.4 DTE, >=7 DTE target): ATM IV 81.5% · wing IV spread (0.75x put − 1.25x call, not delta-based): +43.5 vol pts · total option OI 466,958 contracts
- Upcoming Deribit option expiries (next 14D OI contracts): 8DEC26 (0.4d): 4,226 · 11DEC26 (3.4d): 32,314 · 18DEC26 (10.4d): 20,638 | largest overall: 25DEC26 (17.4d, 203,110 contracts)
- Liquidations 24H (ESTIMATED CMC aggregate): $519.7M (longs $284.8M / 55% · shorts $234.9M · 24H +11.9%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$48,392 · 24H longs cluster ~$46,484 · 7D magnet ~$57,206 · 30.5% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics · daily
- Price (CoinMetrics 1D, as of 2026-12-06): $46,334.58 · 30d -38.9%
- MVRV (CoinMetrics, as of 2026-12-06): 0.895 · 30d -36.3%
- Realised price: $51,760.23 (DERIVED: 2026-12-06 CoinMetrics close / MVRV — realised cap itself is not in free tier)
- Price / derived realised: 0.90x (same-day 2026-12-06 basis)
- Active addresses: 711,944 · 30d +0.7%
- Issuance to miners (USD): $20.6M · 30d -36.2%
- SOPR suite (Algoros own-node daily, single ledger, as of 2026-12-07): SOPR 0.978 · aSOPR 0.961 · STH-SOPR 0.987 · LTH-SOPR 0.955
- STH Cost Basis / Realized Price (Algoros own-node daily, as of 2026-12-07): $65,081 (live spot -26.8% vs basis)
- MVRV Z-Score (Algoros own-node daily, as of 2026-12-07): -0.18
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-06): -341,801.61 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 13,654.67 BTC (2026-12-06) · Whale Ratio 0.181 (2026-12-06)
- Holder valuation (Kote Charts closed UTC): NUPL -0.119 (2026-12-06) · Supply in Profit 32.4% (2026-12-07) · 2Y Realized Price $80,580 (2026-12-06)
- History in store: 405 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D -$538.7M (as of 2026-12-04) · 5D -$1.8B · 20D -$6.0B (20 trading days: 2026-11-06 to 2026-12-04, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $278.94B (as of 2026-12-07) · 7D -0.69% (-$1.93B) · 30D -4.01% (-$11.66B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-07): 5.00% · 5d +1.65%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-04): 2.90% · 5d +3.94%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-07): 104.66 · 5d -0.05%
- VIX (Yahoo, as of 2026-12-07): 23.26 · 5d +5.92%
- S&P 500 (Yahoo, as of 2026-12-07): 7,222.54 · 5d -1.66%
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.54
- USD Macro Calendar (ForexFactory, OK): next High: FOMC Economic Projections (2026-12-09 19:00 UTC, in 45.2h) · upcoming High/Med: 9
- Catalyst schedule (curated local Tier 1/2, shock=OFF): FOMC Rate Decision & SEP (T1, 2026-12-09, +45.2h) · US CPI (Nov 2026) (T1, 2026-12-10, +63.7h) · Deribit Q4 Quarterly Options Expiry (T1, 2026-12-25, +418.2h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-07): 6/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52 (Kote Charts daily, as of 2026-12-06): Power-Law Gap -67.86% · BTC/Gold Z52 -235.79

## 7 COMPARABILITY & METHODOLOGY
- Closed-bar convention: all technicals, VWAP, Volume Profile, Spot CVD, and pivot highs/lows use CLOSED UTC bars only; live tickers and L2 books are same-session snapshots.
- Order book vs liquidations: Section 2 L2 depth reflects visible resting exchange orders; Section 3 liquidation clusters are CoinMarketCap model ESTIMATES — never conflate them.
- On-chain price vs venue spot: CoinMetrics daily series settles ~T-1 day; never treat CoinMetrics vs live spot as a venue premium.
- On-chain ledger separation: CoinMetrics, Algoros, and Kote Charts (kotecharts.com, non-commercial attribution) are independent indexers with distinct cohort rules — never blend thresholds across vendors.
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
