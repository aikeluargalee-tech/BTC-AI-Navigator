# PACK 69 · built 2026-12-16 12:20:28 UTC / 2026-12-16 20:20:28 SGT · navigator v1.3 · PARTIAL

## SOURCES
- structure 2026-12-16 11:00:00 UTC / 2026-12-16 19:00:00 SGT OK · spot_flow 2026-12-16 12:20:20 UTC / 2026-12-16 20:20:20 SGT OK · derivs 2026-12-16 12:20:21 UTC / 2026-12-16 20:20:21 SGT OK · onchain 2026-12-15 00:00:00 UTC / 2026-12-15 08:00:00 SGT OK · flows 2026-12-15 00:00:00 UTC / 2026-12-15 08:00:00 SGT OK · macro 2026-12-14 00:00:00 UTC / 2026-12-14 08:00:00 SGT OK · kote 2026-12-15 00:00:00 UTC / 2026-12-15 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- Two paid-only on-chain pillars (real-time SOPR and exchange netflow) remain declared as gaps — not zeros
- Gaps: sopr, sth_sopr

## 24H DELTA · trajectory vs. prior stored pack
- vs. stored pack 22.6h ago (2026-12-15 13:46:11 UTC / 2026-12-15 21:46:11 SGT): spot -4.05% · CB prem -8.3 → -13.5 bps · 24H Spot CVD +1,577 → +971 BTC · OKX funding -0.0036% → +0.0045% · OKX OI +594 BTC · DVOL +4.33 pts · wing skew +7.4 pts · L2 ±1% imb +14.0% → +2.6%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 463 1D / 384 4H / 1086 1H bars)
- Last closed 1D close: $44,306.35 · bar 2026-12-15 00:00:00 UTC / 2026-12-15 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $63,013.01 / $69,476.34 / $51,557.73
- Distance to SMA200 / EMA21 (1D close): -36.23% / -14.06% · live spot: -36.72% / -14.73%
- ATR14 (1D): $3,221.07 (7.27% of close) · ADX14 (1D): 48.5 · RSI14 (1D): 27.5
- Realised vol 30d (1D closes): 84.0% (98.6/100 of 1y)
- Last closed 1D spot volume: 43,176 BTC (141% of prior 9D SMA 30,562 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$61,500 (2026-12-01), $51,100 (2026-12-09), $48,745 (2026-12-13)] · lows [$57,873 (2026-11-30), $40,833 (2026-12-05), $45,649 (2026-12-11)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $51,100.24 (2026-12-09) · lower NONE_ABOVE_FLOOR (floor $40,832.87 is nearest 7-bar low) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $43,969.50 (bar 2026-12-16 08:00:00 UTC / 2026-12-16 16:00:00 SGT) · ATR14 $1,084.51 · ADX14 28.1 · RSI14 34.6
- Observed 4H range (20 closed bars): $43,411.00 – $48,745.12 · close pos 10% · live spot pos 10%
- Observed 4H range (60 closed bars / 10d): $43,411.00 – $51,100.24 · close pos 7% · live spot pos 7%
- Observed 4H swing pivots (last 60 closed bars): highs [$48,288, $48,745, $46,185] · lows [$45,649, $47,405, $43,675]
- Last closed 1H close: $43,969.50 (bar 2026-12-16 11:00:00 UTC / 2026-12-16 19:00:00 SGT) · ATR14 $528.11
- Rolling VWAP (DERIVED from closed 1H bars): 7D $47,094.18 (-6.63%) · 30D $52,474.93 (-16.21%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $48,745 (2026-12-13 05:00Z) $45,806.93 (-4.01%) · from 1D swing low $45,649 (2026-12-11 15:00Z) $46,160.98 (-4.75%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA): POC $47,550 · VAH $59,000 · VAL $41,100
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$59,450, $60,550] · LVN [$55,150, $57,250]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA): POC $46,850 · VAH $51,000 · VAL $45,900
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$45,150, $50,450] · LVN [$49,250]

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.14% @ 2026-12-16 12:20:20 UTC / 2026-12-16 20:20:20 SGT): binance $43,964.61 · coinbase $43,905.40 · kraken $43,920.90 · okx $43,967.90
- Coinbase premium (Coinbase USD vs binance USDT, live): -59.21 USD (-13.47 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -13.00 bps (24/24h closed 1H) · 7D avg -7.12 bps (168/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 24H +971 BTC · 7D -4,893 BTC · 30D -12,836 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 50.30% (net +263 BTC on 2026-12-15)
- Visible L2 Order-Book Depth (coinbase+okx+kraken [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 437 vs ask 442 BTC (imbalance -0.6%) | ±1.0%: bid 597 vs ask 567 BTC (imbalance +2.6%) | ±2.0%: bid 948 vs ask 618 BTC (imbalance +21.1%)
- Largest visible resting levels within ±3%: bid $43,000 (87.1 BTC on coinbase) · ask $45,201 (71.3 BTC on okx)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC
- Funding rate (8h): OKX +0.0045% (ann +5.0%) · Deribit -0.0144% (ann -15.8%) · CMC all-crypto avg (mcap >= $50M) +0.0033%
- OKX funding percentile: 52.2/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 31,713 BTC ($1.39B) · Deribit 17,667 BTC ($775.78M)
- OKX OI change (settled 4H marks): 4H +238 BTC (+0.76%) · 24H -22 BTC (-0.07%)
- Perp basis: OKX perp vs OKX spot -0.062% (perp $43,940.50) · Deribit perp vs index -0.040%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1D bars): 7D +883 BTC · 30D -33,653 BTC
- OKX top-trader L/S account ratio (4H): 2.03 (67.0% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2026-12-16 12:20 UTC]): 74.44% (98.0/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -9.57 vol pts
- Deribit options (25DEC26 · 8.8 DTE, >=7 DTE target): ATM IV 76.2% · 25d approx skew (P $40,000 [OI 9,238] − C $48,000 [OI 447]): +20.3 vol pts · total option OI 487,039 contracts
- Upcoming Deribit option expiries (next 14D OI contracts): 17DEC26 (0.8d): 2,344 · 18DEC26 (1.8d): 32,977 · 25DEC26 (8.8d): 209,932 | largest overall: 25DEC26 (8.8d, 209,932 contracts)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $348.3M (longs $209.1M / 60% · shorts $139.1M · 24H -50.4%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$44,277 · 24H longs cluster ~$42,841 · 7D magnet ~$44,356 · 40.8% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-15): $44,323.17 · 30d -32.0%
- MVRV (CoinMetrics, as of 2026-12-15): 0.875 · 30d -28.0%
- Realised price: $50,675.43 (DERIVED: 2026-12-15 CoinMetrics close / MVRV — realised cap itself is not in free tier)
- Live spot / derived realised: 0.87x (-13.24%) (vs 2026-12-15 derived realised $50,675.43)
- Active addresses: 689,359 · 30d +22.3%
- Issuance to miners (USD): $19.0M · 30d -45.8%
- SOPR / STH-SOPR: UNAVAILABLE — Algoros daily SOPR page unreachable or stale (>72h)
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-15): -32,568.58 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 46,666.76 BTC (2026-12-15) · Whale Ratio 0.287 (2026-12-15)
- Holder valuation (Kote Charts): NUPL -0.148 (2026-12-15) · Supply in Profit 40.1% (2026-12-16) · 2Y Realized Price $76,538 (2026-12-15)
- History in store: 414 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D -$250.8M (as of 2026-12-15) · 5D -$587.2M · 20D -$4.7B (20 trading days: 2026-11-17 to 2026-12-15, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $281.03B (as of 2026-12-16) · 7D +0.18% (+$499.59M) · 30D -1.94% (-$5.55B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-15): 4.84% · 5d -3.30%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-14): 2.78% · 5d -3.81%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-16, provisional intraday): 106.33 · 5d +1.60%
- VIX (Yahoo, as of 2026-12-16, provisional intraday): 24.61 · 5d +18.72%
- S&P 500 (Yahoo, as of 2026-12-15): 6,893.46 · 5d -5.01%
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.52
- USD Macro Calendar (ForexFactory, OK): next High: Core Retail Sales m/m (2026-12-16 13:30 UTC, in 1.2h) · upcoming High/Med: 5
- Catalyst schedule (curated local Tier 1/2, shock=OFF): Deribit Q4 Quarterly Options Expiry (T1, 2026-12-25, +211.7h) · US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +553.2h) · US CPI (Dec 2026) (T1, 2027-01-13, +673.2h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-16): 6/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52: Power-Law Gap -67.45% (Kote Charts, 2026-12-15) · BTC/Gold Z52 -2.05 (DERIVED 252d closed BTC/Gold, 2026-12-15)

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
