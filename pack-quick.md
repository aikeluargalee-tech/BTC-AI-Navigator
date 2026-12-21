# PACK 85 · built 2026-12-21 05:44:54 UTC / 2026-12-21 13:44:54 SGT · navigator v1.3 · COMPLETE

## SOURCES
- structure 2026-12-21 04:00:00 UTC / 2026-12-21 12:00:00 SGT OK · spot_flow 2026-12-21 05:44:46 UTC / 2026-12-21 13:44:46 SGT OK · derivs 2026-12-21 05:44:46 UTC / 2026-12-21 13:44:46 SGT OK · onchain 2026-12-20 00:00:00 UTC / 2026-12-20 08:00:00 SGT OK · flows 2026-12-18 00:00:00 UTC / 2026-12-18 08:00:00 SGT OK · macro 2026-12-17 00:00:00 UTC / 2026-12-17 08:00:00 SGT OK · kote 2026-12-19 00:00:00 UTC / 2026-12-19 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)
- Gaps: none

## PACK SNAPSHOT DELTA (35.4h window) · trajectory vs. prior stored pack
- vs. stored pack 35.4h ago (2026-12-19 18:21:29 UTC / 2026-12-20 02:21:29 SGT): spot -2.38% · CB prem -8.8 → -9.1 bps · 24H Spot CVD +1,440 → +216 BTC · OKX funding +0.0067% → +0.0041% · OKX OI -973 BTC · DVOL +2.23 pts · wing skew -0.1 pts · L2 ±1% imb -1.5% → +3.4%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 468 1D / 412 4H / 1199 1H bars)
- Last closed 1D close: $46,442.97 · bar 2026-12-20 00:00:00 UTC / 2026-12-20 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $59,671.95 / $68,867.70 / $49,359.93
- Distance to SMA200 / EMA21 (1D close): -32.56% / -5.91% · live spot: -33.79% / -7.62%
- ATR14 (1D): $2,905.83 (6.26% of close) · ADX14 (1D): 45.0 · RSI14 (1D): 36.5
- Realised vol 30d (1D closes): 84.9% (98.4/100 of 1y)
- Last closed 1D spot volume: 15,087 BTC (58% of prior 9D SMA 26,107 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$61,500 (2026-12-01), $51,100 (2026-12-09), $48,745 (2026-12-13)] · lows [$40,833 (2026-12-05), $45,649 (2026-12-11), $42,507 (2026-12-16)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $51,100.24 (2026-12-09) · lower $42,507.00 (2026-12-16) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $45,580.63 (bar 2026-12-21 00:00:00 UTC / 2026-12-21 08:00:00 SGT) · ATR14 $925.26 · ADX14 14.1 · RSI14 44.4
- Observed 4H range (20 closed bars): $43,817.80 – $47,478.00 · close pos 48% · live spot pos 49%
- Observed 4H range (60 closed bars / 10d): $42,507.00 – $48,745.12 · close pos 49% · live spot pos 50%
- Observed 4H swing pivots (last 60 closed bars): highs [$46,493, $47,478, $47,442] · lows [$42,507, $43,818, $46,148]
- Last closed 1H close: $45,683.58 (bar 2026-12-21 04:00:00 UTC / 2026-12-21 12:00:00 SGT) · ATR14 $421.28
- Rolling VWAP (DERIVED from closed 1H bars): 7D $45,318.07 (+0.81%) · 30D $50,556.71 (-9.64%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $48,745 (2026-12-13 05:00Z) $45,541.59 (+0.31%) · from 1D swing low $42,507 (2026-12-16 18:00Z) $45,609.73 (+0.16%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA): POC $46,850 · VAH $53,500 · VAL $42,000
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$44,950, $59,650] · LVN [$49,250, $52,050]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA): POC $45,150 · VAH $46,500 · VAL $43,800
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$42,750, $46,850] · LVN [$46,350]

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.09% @ 2026-12-21 05:44:46 UTC / 2026-12-21 13:44:46 SGT): binance $45,600.71 · coinbase $45,559.25 · kraken $45,558.70 · okx $45,599.70
- Coinbase premium (Coinbase USD vs binance USDT, live): -41.46 USD (-9.09 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -7.87 bps (24/24h closed 1H) · 7D avg -10.42 bps (167/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 24H +216 BTC · 7D +8,030 BTC · 30D -5,529 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 50.58% (net +176 BTC on 2026-12-20)
- Visible L2 Order-Book Depth (coinbase+okx+kraken [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 503 vs ask 455 BTC (imbalance +5.0%) | ±1.0%: bid 766 vs ask 716 BTC (imbalance +3.4%) | ±2.0%: bid 1,315 vs ask 814 BTC (imbalance +23.5%)
- Largest visible resting levels within ±3%: bid $45,000 (325.0 BTC on okx) · ask $46,800 (104.9 BTC on okx)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC
- Funding rate (8h): OKX +0.0041% (ann +4.5%) · Deribit +0.0005% (ann +0.5%) · CMC all-crypto avg (mcap >= $50M) +0.0023%
- OKX funding percentile: 50.4/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 31,457 BTC ($1.43B) · Deribit 15,608 BTC ($711.10M)
- OKX OI change (settled 4H marks): 4H +958 BTC (+3.16%) · 24H -402 BTC (-1.27%)
- Perp basis: OKX perp vs OKX spot -0.050% (perp $45,579.10) · Deribit perp vs index +0.021%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1D bars): 7D -2,546 BTC · 30D -22,077 BTC
- OKX top-trader L/S account ratio (4H): 1.85 (64.9% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2026-12-21 05:44 UTC]): 69.94% (96.4/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -14.94 vol pts
- Deribit options (1JAN27 · 11.1 DTE, >=7 DTE target): ATM IV 68.8% · 25d approx skew (P $42,000 [OI 1,444] − C $50,000 [OI 1,129]): +8.8 vol pts · total option OI 482,025 contracts
- Upcoming Deribit option expiries (next 14D OI contracts): 21DEC26 (0.1d): 3,314 · 25DEC26 (4.1d): 209,889 · 1JAN27 (11.1d): 11,194 | largest overall: 25DEC26 (4.1d, 209,889 contracts)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $487.4M (longs $395.9M / 81% · shorts $91.5M · 24H +258.7%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$46,531 · 24H longs cluster ~$41,243 · 7D magnet ~$49,253 · 50.4% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-20): $46,324.26 · 30d -21.3%
- MVRV (CoinMetrics, as of 2026-12-20): 0.930 · 30d -15.8%
- Realised price: $49,802.98 (DERIVED: 2026-12-20 CoinMetrics close / MVRV — realised cap itself is not in free tier)
- Live spot / derived realised: 0.92x (-8.44%) (vs 2026-12-20 derived realised $49,802.98)
- Active addresses: 520,055 · 30d -29.7%
- Issuance to miners (USD): $19.7M · 30d -26.7%
- SOPR suite (Algoros own-node current-day snapshot, single ledger, as of 2026-12-21 01:37 UTC): SOPR 1.024 · aSOPR 1.079 · STH-SOPR 0.995 · LTH-SOPR 3.082
- STH Cost Basis / Realized Price (Algoros current-day snapshot, as of 2026-12-21 01:37 UTC): $57,921 (live spot -21.3% vs basis)
- MVRV Z-Score (Algoros current-day snapshot, as of 2026-12-21 01:37 UTC): -0.11
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-19): -4,575.73 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 3,029.34 BTC (2026-12-19) · Whale Ratio 0.227 (2026-12-19)
- Holder valuation (Kote Charts): NUPL -0.060 (2026-12-19) · Supply in Profit 50.1% (2026-12-20) · 2Y Realized Price $74,548 (2026-12-19)
- History in store: 419 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D +$12.6M (as of 2026-12-18) · 5D -$895.0M · 20D -$3.9B (20 trading days: 2026-11-20 to 2026-12-18, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $279.50B (as of 2026-12-21) · 7D -0.69% (-$1.94B) · 30D -0.97% (-$2.75B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-18): 4.98% · 5d +1.97%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-17): 2.86% · 5d +2.14%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-21, provisional intraday): 106.31 · 5d +0.37%
- VIX (Yahoo, as of 2026-12-18): 17.39 · 5d -25.20%
- S&P 500 (Yahoo, as of 2026-12-18): 7,301.33 · 5d +3.33%
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.54
- USD Macro Calendar (ForexFactory, OK): next High: Core PCE Price Index m/m (2026-12-23 13:30 UTC, in 55.8h) · upcoming High/Med: 4
- Catalyst schedule (curated local Tier 1/2, shock=OFF): Deribit Q4 Quarterly Options Expiry (T1, 2026-12-25, +98.3h) · US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +439.8h) · US CPI (Dec 2026) (T1, 2027-01-13, +559.8h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-21): 14/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52: Power-Law Gap -65.92% (Kote Charts, 2026-12-20) · BTC/Gold Z52 -1.74 (DERIVED 252d closed BTC/Gold, 2026-12-18)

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
