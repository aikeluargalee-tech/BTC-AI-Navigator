# PACK 68 · built 2026-12-16 01:05:35 UTC / 2026-12-16 09:05:35 SGT · navigator v1.3 · PARTIAL

## SOURCES
- structure 2026-12-16 00:00:00 UTC / 2026-12-16 08:00:00 SGT OK · spot_flow 2026-12-16 01:05:25 UTC / 2026-12-16 09:05:25 SGT OK · derivs 2026-12-16 01:05:26 UTC / 2026-12-16 09:05:26 SGT OK · onchain 2026-12-14 00:00:00 UTC / 2026-12-14 08:00:00 SGT OK · flows 2026-12-14 00:00:00 UTC / 2026-12-14 08:00:00 SGT OK · macro 2026-12-14 00:00:00 UTC / 2026-12-14 08:00:00 SGT OK · kote 2026-12-14 00:00:00 UTC / 2026-12-14 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- Two paid-only on-chain pillars (real-time SOPR and exchange netflow) remain declared as gaps — not zeros
- Gaps: sopr, sth_sopr

## PACK SNAPSHOT DELTA (20.1h window) · trajectory vs. prior stored pack
- vs. stored pack 20.1h ago (2026-12-15 04:59:52 UTC / 2026-12-15 12:59:52 SGT): spot -0.51% · CB prem -8.9 → -16.4 bps · 24H Spot CVD +1,825 → +322 BTC · OKX funding +0.0056% → +0.0044% · OKX OI -342 BTC · DVOL +2.25 pts · wing skew -2.4 pts · L2 ±1% imb +18.4% → +19.1%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 463 1D / 381 4H / 1075 1H bars)
- Last closed 1D close: $44,306.35 · bar 2026-12-15 00:00:00 UTC / 2026-12-15 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $63,013.01 / $69,476.34 / $51,557.73
- Distance to SMA200 / EMA21 (1D close): -36.23% / -14.06% · live spot: -35.95% / -13.69%
- ATR14 (1D): $3,221.07 (7.27% of close) · ADX14 (1D): 48.5 · RSI14 (1D): 27.5
- Realised vol 30d (1D closes): 84.0% (98.6/100 of 1y)
- Last closed 1D spot volume: 43,176 BTC (141% of prior 9D SMA 30,562 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$61,500 (2026-12-01), $51,100 (2026-12-09), $48,745 (2026-12-13)] · lows [$57,873 (2026-11-30), $40,833 (2026-12-05), $45,649 (2026-12-11)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $51,100.24 (2026-12-09) · lower NONE_ABOVE_FLOOR (floor $40,832.87 is nearest 7-bar low) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $44,306.35 (bar 2026-12-15 20:00:00 UTC / 2026-12-16 04:00:00 SGT) · ATR14 $1,075.16 · ADX14 25.4 · RSI14 34.5
- Observed 4H range (20 closed bars): $43,675.00 – $48,745.12 · close pos 12% · live spot pos 16%
- Observed 4H range (60 closed bars / 10d): $42,938.99 – $51,100.24 · close pos 17% · live spot pos 19%
- Observed 4H swing pivots (last 60 closed bars): highs [$48,288, $48,745, $46,185] · lows [$45,649, $47,405, $43,675]
- Last closed 1H close: $44,472.42 (bar 2026-12-16 00:00:00 UTC / 2026-12-16 08:00:00 SGT) · ATR14 $557.01
- Rolling VWAP (DERIVED from closed 1H bars): 7D $47,303.56 (-5.99%) · 30D $52,655.22 (-15.54%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $48,745 (2026-12-13 05:00Z) $46,008.07 (-3.34%) · from 1D swing low $45,649 (2026-12-11 15:00Z) $46,346.31 (-4.04%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA): POC $47,550 · VAH $59,100 · VAL $41,100
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$59,450, $60,550] · LVN [$55,150, $57,250]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA): POC $46,850 · VAH $50,500 · VAL $46,200
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$45,350, $50,450] · LVN [$49,250]

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (DIVERGE, spread 0.16% @ 2026-12-16 01:05:25 UTC / 2026-12-16 09:05:25 SGT): binance $44,501.48 · coinbase $44,428.48 · kraken $44,431.10 · okx $44,486.80
- Coinbase premium (Coinbase USD vs binance USDT, live): -73.00 USD (-16.40 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -11.09 bps (24/24h closed 1H) · 7D avg -6.69 bps (168/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 24H +322 BTC · 7D -4,949 BTC · 30D -12,836 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 50.30% (net +263 BTC on 2026-12-15)
- Visible L2 Order-Book Depth (coinbase+okx+kraken [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 423 vs ask 309 BTC (imbalance +15.7%) | ±1.0%: bid 598 vs ask 406 BTC (imbalance +19.1%) | ±2.0%: bid 886 vs ask 503 BTC (imbalance +27.6%)
- Largest visible resting levels within ±3%: bid $44,059 (44.1 BTC on coinbase) · ask $45,333 (45.2 BTC on okx)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC
- Funding rate (8h): OKX +0.0044% (ann +4.8%) · Deribit -0.0133% (ann -14.6%) · CMC all-crypto avg (mcap >= $50M) +0.0045%
- OKX funding percentile: 51.1/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 30,484 BTC ($1.36B) · Deribit 17,233 BTC ($765.66M)
- OKX OI change (settled 4H marks): 4H +195 BTC (+0.65%) · 24H -874 BTC (-2.81%)
- Perp basis: OKX perp vs OKX spot -0.056% (perp $44,479.00) · Deribit perp vs index -0.029%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1D bars): 7D +883 BTC · 30D -33,653 BTC
- OKX top-trader L/S account ratio (4H): 1.84 (64.7% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2026-12-16 01:05 UTC]): 72.51% (96.8/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -11.50 vol pts
- Deribit options (25DEC26 · 9.3 DTE, >=7 DTE target): ATM IV 73.1% · 25d approx skew (P $42,000 [OI 851] − C $48,000 [OI 446]): +14.3 vol pts · total option OI 488,262 contracts
- Upcoming Deribit option expiries (next 14D OI contracts): 16DEC26 (0.3d): 3,605 · 18DEC26 (2.3d): 32,678 · 25DEC26 (9.3d): 209,948 | largest overall: 25DEC26 (9.3d, 209,948 contracts)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $477.7M (longs $306.6M / 64% · shorts $171.1M · 24H -13.5%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$46,550 · 24H longs cluster ~$42,866 · 7D magnet ~$53,804 · 39.0% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-15): $44,323.17 · 30d -32.0%
- MVRV (CoinMetrics, as of 2026-12-14): 0.899 · 30d -24.3%
- Realised price: $50,775.94 (DERIVED: 2026-12-14 CoinMetrics close / MVRV — realised cap itself is not in free tier)
- Live spot / derived realised: 0.88x (-12.36%) (vs 2026-12-14 derived realised $50,775.94)
- Active addresses: 698,245 · 30d +11.0%
- Issuance to miners (USD): $20.7M · 30d -23.7%
- SOPR / STH-SOPR: UNAVAILABLE — Algoros daily SOPR page unreachable or stale (>72h)
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-15): -32,568.58 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 46,666.76 BTC (2026-12-15) · Whale Ratio 0.287 (2026-12-15)
- Holder valuation (Kote Charts): NUPL -0.148 (2026-12-15) · Supply in Profit 40.1% (2026-12-16) · 2Y Realized Price $76,880 (2026-12-14)
- History in store: 413 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D -$283.4M (as of 2026-12-14) · 5D +$81.8M · 20D -$4.4B (20 trading days: 2026-11-16 to 2026-12-14, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $281.23B (as of 2026-12-15) · 7D +0.52% (+$1.45B) · 30D -1.87% (-$5.37B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-15): 4.84% · 5d -3.30%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-14): 2.78% · 5d -3.81%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-16, provisional intraday): 105.83 · 5d +1.13%
- VIX (Yahoo, as of 2026-12-15): 25.40 · 5d +16.35%
- S&P 500 (Yahoo, as of 2026-12-15): 6,893.46 · 5d -5.01%
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.52
- USD Macro Calendar (ForexFactory, OK): next High: Core Retail Sales m/m (2026-12-16 13:30 UTC, in 12.4h) · upcoming High/Med: 5
- Catalyst schedule (curated local Tier 1/2, shock=OFF): Deribit Q4 Quarterly Options Expiry (T1, 2026-12-25, +222.9h) · US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +564.4h) · US CPI (Dec 2026) (T1, 2027-01-13, +684.4h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-16): 6/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52: Power-Law Gap -66.36% (Kote Charts, 2026-12-14) · BTC/Gold Z52 -2.02 (DERIVED 252d closed BTC/Gold, 2026-12-15)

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
