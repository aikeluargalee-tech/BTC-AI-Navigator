# PACK 79 · built 2026-12-18 22:44:29 UTC / 2026-12-19 06:44:29 SGT · navigator v1.3 · PARTIAL

## SOURCES
- structure 2026-12-18 21:00:00 UTC / 2026-12-19 05:00:00 SGT OK · spot_flow 2026-12-18 22:44:17 UTC / 2026-12-19 06:44:17 SGT OK · derivs 2026-12-18 22:44:18 UTC / 2026-12-19 06:44:18 SGT OK · onchain 2026-12-17 00:00:00 UTC / 2026-12-17 08:00:00 SGT OK · flows 2026-12-17 00:00:00 UTC / 2026-12-17 08:00:00 SGT OK · macro 2026-12-17 00:00:00 UTC / 2026-12-17 08:00:00 SGT OK · kote 2026-12-17 00:00:00 UTC / 2026-12-17 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- Two paid-only on-chain pillars (real-time SOPR and exchange netflow) remain declared as gaps — not zeros
- Gaps: sopr, sth_sopr

## 24H DELTA · trajectory vs. prior stored pack
- vs. stored pack 25.6h ago (2026-12-17 21:10:49 UTC / 2026-12-18 05:10:49 SGT): spot -0.33% · CB prem -8.6 → -8.9 bps · 24H Spot CVD +4,232 → -245 BTC · OKX funding +0.0081% → +0.0069% · OKX OI -701 BTC · DVOL -1.89 pts · wing skew -1.1 pts · L2 ±1% imb +3.1% → -6.3%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 465 1D / 398 4H / 1144 1H bars)
- Last closed 1D close: $44,843.37 · bar 2026-12-17 00:00:00 UTC / 2026-12-17 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $61,545.58 / $69,182.96 / $50,325.87
- Distance to SMA200 / EMA21 (1D close): -35.18% / -10.89% · live spot: -33.63% / -8.76%
- ATR14 (1D): $3,146.06 (7.02% of close) · ADX14 (1D): 47.8 · RSI14 (1D): 30.0
- Realised vol 30d (1D closes): 84.6% (98.9/100 of 1y)
- Last closed 1D spot volume: 28,590 BTC (99% of prior 9D SMA 28,997 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$61,500 (2026-12-01), $51,100 (2026-12-09), $48,745 (2026-12-13)] · lows [$57,873 (2026-11-30), $40,833 (2026-12-05), $45,649 (2026-12-11)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $51,100.24 (2026-12-09) · lower NONE_ABOVE_FLOOR (floor $40,832.87 is nearest 7-bar low) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $45,782.28 (bar 2026-12-18 16:00:00 UTC / 2026-12-19 00:00:00 SGT) · ATR14 $1,107.24 · ADX14 19.0 · RSI14 52.9
- Observed 4H range (20 closed bars): $42,507.00 – $46,493.32 · close pos 82% · live spot pos 85%
- Observed 4H range (60 closed bars / 10d): $42,507.00 – $51,100.24 · close pos 38% · live spot pos 40%
- Observed 4H swing pivots (last 60 closed bars): highs [$48,745, $46,185, $46,493] · lows [$47,405, $43,675, $42,507]
- Last closed 1H close: $46,027.35 (bar 2026-12-18 21:00:00 UTC / 2026-12-19 05:00:00 SGT) · ATR14 $545.37
- Rolling VWAP (DERIVED from closed 1H bars): 7D $45,552.69 (+1.04%) · 30D $51,346.35 (-10.36%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $48,745 (2026-12-13 05:00Z) $45,303.51 (+1.60%) · from 1D swing low $45,649 (2026-12-11 15:00Z) $45,597.49 (+0.94%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA): POC $47,550 · VAH $56,800 · VAL $41,100
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$44,950, $59,450] · LVN [$49,250, $55,150]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA): POC $45,150 · VAH $46,800 · VAL $43,300
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$42,750, $47,750] · LVN [$46,350]

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.09% @ 2026-12-18 22:44:17 UTC / 2026-12-19 06:44:17 SGT): binance $45,914.87 · coinbase $45,873.82 · kraken $45,877.10 · okx $45,915.60
- Coinbase premium (Coinbase USD vs binance USDT, live): -41.05 USD (-8.94 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -12.78 bps (24/24h closed 1H) · 7D avg -9.62 bps (168/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 24H -245 BTC · 7D +3,622 BTC · 30D -11,573 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 55.77% (net +3,297 BTC on 2026-12-17)
- Visible L2 Order-Book Depth (coinbase+okx+kraken [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 381 vs ask 409 BTC (imbalance -3.6%) | ±1.0%: bid 573 vs ask 650 BTC (imbalance -6.3%) | ±2.0%: bid 644 vs ask 783 BTC (imbalance -9.7%)
- Largest visible resting levels within ±3%: bid $45,482 (54.6 BTC on coinbase) · ask $46,224 (47.7 BTC on coinbase)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC
- Funding rate (8h): OKX +0.0069% (ann +7.6%) · Deribit +0.0008% (ann +0.9%) · CMC all-crypto avg (mcap >= $50M) +0.0066%
- OKX funding percentile: 75.2/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 30,709 BTC ($1.41B) · Deribit 15,745 BTC ($722.32M)
- OKX OI change (settled 4H marks): 4H -1,103 BTC (-3.44%) · 24H -503 BTC (-1.60%)
- Perp basis: OKX perp vs OKX spot -0.038% (perp $45,898.00) · Deribit perp vs index +0.025%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1D bars): 7D -1,990 BTC · 30D -33,409 BTC
- OKX top-trader L/S account ratio (4H): 1.68 (62.7% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2026-12-18 22:44 UTC]): 65.33% (94.0/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -19.26 vol pts
- Deribit options (1JAN27 · 13.4 DTE, >=7 DTE target): ATM IV 61.7% · 25d approx skew (P $43,000 [OI 48] − C $50,000 [OI 896]): +12.0 vol pts · total option OI 480,499 contracts
- Upcoming Deribit option expiries (next 14D OI contracts): 19DEC26 (0.4d): 7,676 · 25DEC26 (6.4d): 209,564 · 1JAN27 (13.4d): 7,881 | largest overall: 25DEC26 (6.4d, 209,564 contracts)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $478.4M (longs $214.7M / 45% · shorts $263.6M · 24H +7.2%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$46,524 · 24H longs cluster ~$42,166 · 7D magnet ~$55,249 · 39.6% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-17): $44,877.31 · 30d -30.9%
- MVRV (CoinMetrics, as of 2026-12-17): 0.901 · 30d -25.6%
- Realised price: $49,794.06 (DERIVED: 2026-12-17 CoinMetrics close / MVRV — realised cap itself is not in free tier)
- Live spot / derived realised: 0.92x (-7.79%) (vs 2026-12-17 derived realised $49,794.06)
- Active addresses: 774,725 · 30d +15.7%
- Issuance to miners (USD): $17.8M · 30d -41.1%
- SOPR / STH-SOPR: UNAVAILABLE — Algoros daily SOPR page unreachable or stale (>72h)
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-17): -81,678.95 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 50,394.45 BTC (2026-12-17) · Whale Ratio 0.375 (2026-12-17)
- Holder valuation (Kote Charts): NUPL -0.115 (2026-12-17) · Supply in Profit 43.8% (2026-12-18) · 2Y Realized Price $74,831 (2026-12-17)
- History in store: 416 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D -$91.8M (as of 2026-12-17) · 5D -$1.1B · 20D -$4.5B (20 trading days: 2026-11-19 to 2026-12-17, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $280.54B (as of 2026-12-18) · 7D -0.16% (-$436.15M) · 30D -1.88% (-$5.37B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-18): 4.98% · 5d +1.97%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-17): 2.86% · 5d +2.14%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-18, provisional intraday): 106.44 · 5d +0.88%
- VIX (Yahoo, as of 2026-12-18): 17.39 · 5d -25.20%
- S&P 500 (Yahoo, as of 2026-12-18): 7,301.33 · 5d +3.33%
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.53
- USD Macro Calendar (ForexFactory, WEEKEND_ROLLOVER): ending week complete; ForexFactory nextweek feed unavailable (404)
- Catalyst schedule (curated local Tier 1/2, shock=OFF): Deribit Q4 Quarterly Options Expiry (T1, 2026-12-25, +153.3h) · US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +494.8h) · US CPI (Dec 2026) (T1, 2027-01-13, +614.8h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-18): 10/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52: Power-Law Gap -67.08% (Kote Charts, 2026-12-17) · BTC/Gold Z52 -1.94 (DERIVED 252d closed BTC/Gold, 2026-12-17)

## 7 COMPARABILITY & METHODOLOGY
- Closed-bar convention: all kline-derived technicals, VWAP, Volume Profile, Spot CVD, and pivot highs/lows use CLOSED UTC bars only; live tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots.
- Volume Profile approximation: DERIVED by spreading each closed 1H bar's volume uniformly across its high–low $100 bins with a single-bin greedy 70% Value Area (may differ slightly from exchange/1m profiles).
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
4. **Ledger discipline & honest gaps.** Respect on-chain ledger separation across CoinMetrics (`MVRV`, derived realised price), Algoros (`SOPR` suite, `STH` cost basis, `MVRV-Z`), and Kote Charts (`Exchange Netflow`, whale flow, `NUPL`, `Supply in Profit`, `Power-Law Gap` — treat T-1 daily Kote flows as supporting context rather than a hard veto on live 4H triggers). Any `UNAVAILABLE` feed caps confidence at **Moderate-High** without causing permanent paralysis.
5. **24h Tier-1 Macro & Shock Gate.** Check Section 6 (`USD Macro Calendar` and `Catalyst schedule`): if `FOMC`, `US CPI`, `NFP`, or `shock=ACTIVE` is within **24h**, **cap spot tranche size at `0.5x` or default to `WAIT`** (no pre-print breakout chasing; only deep-value Passive Limit-Ladders qualify).
6. **No ceremony, no filler.** Skip multi-stage questionnaires and long tables. **Keep the entire response concise (~250–350 words max).** `WAIT / NO TRADE` is a high-value answer when price sits mid-range.

---

# REQUIRED OUTPUT FORMAT (EXACTLY 4 SHORT SECTIONS)

## 1. Tide & Regime (3–4 bullets)
- **Daily Trend:** Closed 1D structure vs. EMA21/SMA200 and 4H range state.
- **Macro & Capital Tide:** Real yields, DXY, 20D ETF netflows, and 30D stablecoins — tailwind, headwind, or mixed?
- **Flow & Positioning Check:** Do Spot CVD, Coinbase premium, multi-venue funding/OI, Algoros `STH-SOPR`, Kote T-1 `Exchange Netflow`, and 24H delta confirm or contradict the trend?
- **Key Tension / Event Gate:** Single biggest conflict, active 24h Tier-1 macro/shock gate, or `UNAVAILABLE` data limitation affecting confidence.

## 2. Three Observed Boundaries (Max 3 levels)
List strictly `OBSERVED` (or `DERIVED`) levels — **never `ESTIMATED` liquidation clusters**:
- **Upside trigger / resistance:** `[price + source tag]` — what changes if reached or reclaimed.
- **Downside trigger / support:** `[price + source tag]` — what changes if reached or swept.
- **Invalidation / regime-shift line:** `[price + source tag]` — what invalidates the current bias.

## 3. Stance & Rotation Check
- **Decision:** `WAIT` | `PREPARE BUY` | `PREPARE SELL (BTC→USDT)` | `EXECUTABLE BUY` | `EXECUTABLE SELL`
- **Why (2 sentences max):** Respect trend-following priority and the 24h Tier-1 Macro Gate (`0.5x` cap or `WAIT` inside 24h); do not promote countertrend knife-catching unless at a deep structural extreme.
- **Fee & Slippage Note:** Only if `PREPARE` or `EXECUTABLE`, state the minimum move required to beat holding BTC after fees (user-supplied if present, else assumed 0.10%/side + slippage) and whether entry is **Confirmation-Gated** (closed 4H) or **Passive Limit-Ladder**.

## 4. Deep-Review Escalation
- **Run full Deep Pack now?** `YES` or `NO` — one short sentence explaining why (e.g., *"NO — price sits mid-range with no boundary test"* or *"YES — price is testing $57,873 support with positive Spot CVD"*).

---

**CURRENT REGIME:**
**TIDE (MACRO + FLOWS):**
**ACTION NOW:**
**CONFIDENCE:**
**RUN DEEP PACK?:**
