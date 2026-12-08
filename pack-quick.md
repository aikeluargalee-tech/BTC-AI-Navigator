# PACK 46 · built 2026-12-08 20:21:44 UTC / 2026-12-09 04:21:44 SGT · navigator v1.1 · COMPLETE

## SOURCES
- structure 2026-12-08 19:00:00 UTC / 2026-12-09 03:00:00 SGT OK · spot_flow 2026-12-08 20:21:34 UTC / 2026-12-09 04:21:34 SGT OK · derivs 2026-12-08 20:21:34 UTC / 2026-12-09 04:21:34 SGT OK · onchain 2026-12-07 00:00:00 UTC / 2026-12-07 08:00:00 SGT OK · flows 2026-12-08 00:00:00 UTC / 2026-12-08 08:00:00 SGT OK · macro 2026-12-08 20:21:38 UTC / 2026-12-09 04:21:38 SGT OK · kote 2026-12-08 00:00:00 UTC / 2026-12-08 08:00:00 SGT OK

## FLAGS
- Every indicator uses CLOSED UTC bars only; forming candles are excluded
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)

## 24H DELTA · trajectory vs. prior stored pack
- vs. stored pack 22.5h ago (2026-12-07 21:49:42 UTC / 2026-12-08 05:49:42 SGT): spot +0.18% · CB prem -6.1 → -4.8 bps · 24H Spot CVD -4,336 → -1,654 BTC · OKX funding +0.0009% → -0.0002% · OKX OI -3,466 BTC · DVOL -1.66 pts · wing skew -0.7 pts · L2 ±1% imb -0.2% → +5.8%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 455 1D / 338 4H / 902 1H bars)
- Last closed 1D close: $47,428.06 · bar 2026-12-07 00:00:00 UTC / 2026-12-07 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $68,531.83 / $70,612.44 / $56,933.74
- Distance to SMA200 / EMA21 (1D): -32.83% / -16.70%
- ATR14 (1D): $3,849.39 (8.12% of close) · ADX14 (1D): 53.8 · RSI14 (1D): 25.5
- Realised vol 30d (1D closes): 79.3% (92.3/100 of 1y)
- Last closed 1D spot volume: 47,593 BTC (82% of prior 9D SMA 57,877 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$64,603 (2026-11-23), $62,249 (2026-11-27), $61,500 (2026-12-01)] · lows [$57,300 (2026-11-25), $57,873 (2026-11-30), $40,833 (2026-12-05)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $61,500.00 (2026-12-01) · lower NONE_BELOW_CLOSE · 45d structural floor $55,130.00 (2026-11-21)
- Last closed 4H close: $47,684.17 (bar 2026-12-08 16:00:00 UTC / 2026-12-09 00:00:00 SGT) · ATR14 $1,657.32 · ADX14 35.9 · RSI14 48.0
- Observed 4H range (20 closed bars): $40,832.87 – $48,766.96 · close pos 86% · live spot pos 87%
- Observed 4H range (60 closed bars / 10d): $40,832.87 – $61,500.00 · close pos 33% · live spot pos 33%
- Observed 4H swing pivots (last 60 closed bars): highs [$52,762, $47,314, $48,767] · lows [$40,833, $46,067, $46,550]
- Last closed 1H close: $47,684.17 (bar 2026-12-08 19:00:00 UTC / 2026-12-09 03:00:00 SGT) · ATR14 $616.25
- Rolling VWAP (DERIVED from closed 1H bars): 7D $48,819.81 (-2.33%) · 30D $56,268.82 (-15.26%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $61,500 (2026-12-01 11:00Z) $49,031.23 (-2.75%) · from 1D swing low $40,833 (2026-12-05 13:00Z) $45,647.87 (+4.46%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA): POC $59,350 · VAH $66,100 · VAL $46,600
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$60,550, $64,750] · LVN [$49,850, $55,150]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA): POC $47,550 · VAH $51,900 · VAL $41,100
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$44,150, $52,450] · LVN [$45,650, $49,850]

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.06% @ 2026-12-08 20:21:34 UTC / 2026-12-09 04:21:34 SGT): binance $47,724.33 · coinbase $47,701.43 · kraken $47,703.00 · okx $47,731.80
- Coinbase premium (Coinbase USD vs binance USDT, live): -22.90 USD (-4.80 bps)
- Coinbase premium rolling (DERIVED hourly-bucketed snapshots): 7D avg -14.26 bps (30h snaps)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 24H -1,654 BTC · 7D -7,544 BTC · 30D -10,949 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 45.15% (net -4,617 BTC on 2026-12-07)
- Visible L2 Order-Book Depth (coinbase+okx+kraken REST snapshot — visible resting book only): ±0.5%: bid 491 vs ask 395 BTC (imbalance +10.8%) | ±1.0%: bid 753 vs ask 670 BTC (imbalance +5.8%) | ±2.0%: bid 806 vs ask 931 BTC (imbalance -7.2%)
- Largest visible resting levels within ±3%: bid $46,466 (52.6 BTC on kraken) · ask $48,708 (50.1 BTC on kraken)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC
- Funding rate (8h): OKX -0.0002% (ann -0.2%) · Deribit -0.0010% (ann -1.1%) · CMC market avg +0.0024%
- OKX funding percentile: 13.0/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 30,826 BTC ($1.47B) · Deribit 16,902 BTC ($806.09M)
- OKX OI change (settled 4H marks): 4H +7 BTC (+0.02%) · 24H -3,121 BTC (-9.19%)
- Perp basis: OKX perp vs OKX spot -0.056% (perp $47,699.90) · Deribit perp vs index -0.024%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1D bars): 7D -30,245 BTC · 30D -60,081 BTC
- OKX top-trader L/S account ratio (4H): 1.61 (61.7% long accounts)
- Deribit DVOL (30d implied vol): 75.59% (98.4/100 of 251d) · variance premium (DVOL − RV30d) -3.69 vol pts
- Deribit options (18DEC26 · 9.5 DTE, >=7 DTE target): ATM IV 77.0% · wing IV spread (0.75x put − 1.25x call, not delta-based): +42.8 vol pts · total option OI 471,454 contracts
- Upcoming Deribit option expiries (next 14D OI contracts): 9DEC26 (0.5d): 1,917 · 11DEC26 (2.5d): 34,210 · 18DEC26 (9.5d): 22,061 | largest overall: 25DEC26 (16.5d, 202,718 contracts)
- Liquidations 24H (ESTIMATED CMC aggregate): $249.3M (longs $145.6M / 58% · shorts $103.7M · 24H -51.8%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$48,289 · 24H longs cluster ~$43,024 · 7D magnet ~$57,260 · 31.4% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics · daily
- Price (CoinMetrics 1D, as of 2026-12-07): $47,682.12 · 30d -37.0%
- MVRV (CoinMetrics, as of 2026-12-07): 0.923 · 30d -34.2%
- Realised price: $51,652.36 (DERIVED: 2026-12-07 CoinMetrics close / MVRV — realised cap itself is not in free tier)
- Price / derived realised: 0.92x (same-day 2026-12-07 basis)
- Active addresses: 734,516 · 30d +19.9%
- Issuance to miners (USD): $19.2M · 30d -39.4%
- SOPR suite (Algoros own-node daily, single ledger, as of 2026-12-08): SOPR 0.966 · aSOPR 0.939 · STH-SOPR 0.985 · LTH-SOPR 0.665
- STH Cost Basis / Realized Price (Algoros own-node daily, as of 2026-12-08): $64,595 (live spot -26.1% vs basis)
- MVRV Z-Score (Algoros own-node daily, as of 2026-12-08): -0.14
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-07): +865.93 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 73,454.36 BTC (2026-12-07) · Whale Ratio 0.234 (2026-12-07)
- Holder valuation (Kote Charts closed UTC): NUPL -0.092 (2026-12-07) · Supply in Profit 37.3% (2026-12-08) · 2Y Realized Price $79,761 (2026-12-07)
- History in store: 406 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D +$254.9M (as of 2026-12-07) · 5D -$1.1B · 20D -$5.4B (20 trading days: 2026-11-09 to 2026-12-07, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $279.78B (as of 2026-12-08) · 7D -0.16% (-$434.92M) · 30D -3.74% (-$10.87B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-08): 5.00% · 5d -0.99%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-04): 2.90% · 5d +3.94%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-08): 104.72 · 5d -0.11%
- VIX (Yahoo, as of 2026-12-08): 21.54 · 5d +11.84%
- S&P 500 (Yahoo, as of 2026-12-08): 7,258.59 · 5d -1.97%
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.50
- USD Macro Calendar (ForexFactory, OK): next High: FOMC Economic Projections (2026-12-09 19:00 UTC, in 22.6h) · upcoming High/Med: 9
- Catalyst schedule (curated local Tier 1/2, shock=OFF): FOMC Rate Decision & SEP (T1, 2026-12-09, +22.6h) · US CPI (Nov 2026) (T1, 2026-12-10, +41.1h) · Deribit Q4 Quarterly Options Expiry (T1, 2026-12-25, +395.6h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-08): 7/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52 (Kote Charts daily, as of 2026-12-07): Power-Law Gap -65.03% · BTC/Gold Z52 -180.68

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
