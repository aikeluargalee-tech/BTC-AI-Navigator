# PACK 143 · built 2026-12-30 07:51:46 UTC / 2026-12-30 15:51:46 SGT · navigator v1.3 · COMPLETE

## SOURCES
- structure 2026-12-30 06:00:00 UTC / 2026-12-30 14:00:00 SGT OK · spot_flow 2026-12-30 07:51:38 UTC / 2026-12-30 15:51:38 SGT OK · derivs 2026-12-30 07:51:39 UTC / 2026-12-30 15:51:39 SGT OK · onchain 2026-12-29 00:00:00 UTC / 2026-12-29 08:00:00 SGT OK · flows 2026-12-29 00:00:00 UTC / 2026-12-29 08:00:00 SGT OK · macro 2026-12-28 00:00:00 UTC / 2026-12-28 08:00:00 SGT OK · kote 2026-12-29 00:00:00 UTC / 2026-12-29 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)
- Gaps: none
- Operating state: NORMAL (EAC=RESOLVED) · CCAM coverage: 1H=NORMAL · 4H=NORMAL · 1D=NORMAL

## PACK SNAPSHOT DELTA (21.0h window) · trajectory vs. prior stored pack
- vs. stored pack 21.0h ago (2026-12-29 10:49:49 UTC / 2026-12-29 18:49:49 SGT): spot +0.79% · CB prem -9.8 → -11.4 bps · 24H Spot CVD +513 → -649 BTC · OKX funding +0.0007% → +0.0034% · OKX OI -374 BTC · DVOL -2.26 pts · wing skew -1.1 pts · L2 ±1% imb +12.8% → -3.3%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 477 1D / 466 4H / 1417 1H bars)
- Last closed 1D close: $48,074.98 · bar 2026-12-29 00:00:00 UTC / 2026-12-29 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $54,548.93 / $68,229.22 / $48,871.87
- Distance to SMA200 / EMA21 (1D close): -29.54% / -1.63% · live spot: -28.72% / -0.49%
- ATR14 (1D): $2,514.79 (5.23% of close) · ADX14 (1D): 27.4 · RSI14 (1D): 44.1
- Realised vol 30d (1D closes): 89.7% (98.6/100 of 1y)
- Momentum (DERIVED closed 1D/1W): 1D MACD(12,26,9) -1,468.7 / sig -2,427.3 / hist +958.6 · 1W (67w): RSI14 31.1 · MACD hist -3,259.2
- Stored-window drawdown (477d 1D bars): -61.91% vs peak $126,200 (2025-10-06) · trough since peak $40,833 (2026-12-05)
- Last closed 1D spot volume: 18,624 BTC (86% of prior 9D SMA 21,728 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$48,745 (2026-12-13), $47,478 (2026-12-19), $50,705 (2026-12-25)] · lows [$45,649 (2026-12-11), $42,507 (2026-12-16), $44,468 (2026-12-21)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $50,704.68 (2026-12-25) · lower $42,507.00 (2026-12-16) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $47,896.45 (bar 2026-12-30 00:00:00 UTC / 2026-12-30 08:00:00 SGT) · ATR14 $730.55 · ADX14 19.1 · RSI14 42.3
- Observed 4H range (20 closed bars): $47,676.34 – $50,419.29 · close pos 8% · live spot pos 35%
- Observed 4H range (60 closed bars / 10d): $44,468.00 – $50,704.68 · close pos 55% · live spot pos 67%
- Observed 4H swing pivots (last 60 closed bars): highs [$49,734, $50,419, $49,300] · lows [$48,967, $47,676, $47,736]
- Last closed 1H close: $48,658.67 (bar 2026-12-30 06:00:00 UTC / 2026-12-30 14:00:00 SGT) · ATR14 $378.74
- Rolling VWAP (DERIVED from closed 1H bars): 7D $48,787.83 (-0.26%) · 30D $48,376.34 (+0.58%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $50,705 (2026-12-25 10:00Z) $49,031.78 (-0.76%) · from 1D swing low $44,468 (2026-12-21 20:00Z) $48,222.38 (+0.90%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $46,850 · VAH $50,000 · VAL $42,800
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$45,050, $49,450] · LVN [$49,050]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $49,450 · VAH $50,000 · VAL $48,100
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$47,150, $48,450] · LVN [none]
- Volume Profile 24H (DERIVED hourly-bin approx, 24/24h closed 1H, $100 bins, 70% VA): POC $48,150 · VAH $48,500 · VAL $47,900
- POC Migration (24h rolling shift, DERIVED hourly-bin approx): 24H -$400 (-4 bins) · 7D $0 (+0 bins) · 30D $0 (+0 bins)
- Anchored Volume Profiles (DERIVED hourly-bin approx): swing_high_1d (117h, 100% cov): POC $49,450 / VA $48,100-$49,700 · swing_low_1d (203h, 100% cov): POC $49,450 / VA $47,600-$50,400
- Spot-Relative S/R Zones (DERIVED closed 1h/4h/1d/1w, width $95): above [$48,788 (0.3%, 1src, untested), $48,957-$49,032 (0.7%, 2src, untested)] · inside [$48,631-$48,688 (0.0%, 2src, crossing)] · below [$48,500 (0.3%, 1src, untested), $48,376 (0.5%, 1src, untested)]
- VP <-> S/R Confluence (<= $100, hourly-bin approx): VP24H VAH $48,500 (below, overlap) · VP7D HVN $48,450 (below, near) · VP7D HVN $48,450 (below, near) · VP30D LVN $49,050 (above, near)
- Priority Zone Test Evidence (closed 1H windows in JSON): above:$48,788-$48,788(untested,0b) · inside:$48,631-$48,688(crossing,4b) · below:$48,500-$48,500(untested,0b)

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.11% @ 2026-12-30 07:51:38 UTC / 2026-12-30 15:51:38 SGT): binance $48,631.89 · coinbase $48,576.40 · kraken $48,583.00 · okx $48,627.70
- Coinbase premium (Coinbase USD vs binance USDT, live): -55.49 USD (-11.41 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -10.99 bps (24/24h closed 1H) · 7D avg -9.35 bps (168/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 1H +89 BTC · 4H +160 BTC · 24H -649 BTC · 7D -816 BTC · 30D -6,149 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 48.36% (net -612 BTC on 2026-12-29)
- Visible L2 Order-Book Depth (coinbase+okx+kraken+binance [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 665 vs ask 707 BTC (imbalance -3.1%) | ±1.0%: bid 992 vs ask 1,061 BTC (imbalance -3.3%) | ±2.0%: bid 1,410 vs ask 1,344 BTC (imbalance +2.4%)
- Largest visible resting levels within ±3%: bid $48,088 (100.0 BTC on binance) · ask $48,967 (63.9 BTC on coinbase)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC + CoinGlass
- Funding rate (8h): OKX +0.0034% forecast (ann +3.7%, last settled +0.0061%) · Deribit +0.0020% (ann +2.2%) · CoinGlass BTC-only avg +0.0047% (ann +5.1%) · CMC all-crypto avg (mcap >= $50M) -0.0007%
- OKX funding percentile: 42.6/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 33,329 BTC ($1.62B) · Deribit 12,691 BTC ($616.51M)
- Global BTC Futures OI (CoinGlass all-venues): $34.91B (24H -0.24% · OI/MCap 1Y pctl 53.0 · Fut/Spot vol 13.69x)
- Global 24H Venue Netflow (CoinGlass BTC): Spot -$131.7M · Futures -$249.3M · Taker Buy 49.7%
- OKX OI change (settled 4H marks): 4H -407 BTC (-1.20%) · 24H +168 BTC (+0.50%)
- Perp basis: OKX perp vs OKX spot -0.050% (perp $48,603.60) · Deribit perp vs index +0.027%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1H/1D bars): 1H -48 BTC · 4H -1,172 BTC · 24H -1,217 BTC · 7D +9,799 BTC · 30D -20,824 BTC
- OKX top-trader L/S account ratio (4H): 1.57 (61.1% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2026-12-30 07:51 UTC]): 58.60% (89.2/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -31.11 vol pts
- Deribit options (8JAN27 · 9.0 DTE, >=7 DTE target): ATM IV 52.9% · 25d approx skew (P $46,000 [OI 1,224] − C $52,000 [OI 969]): +4.6 vol pts · total option OI 326,133 contracts
- Deribit options positioning (DERIVED from live book summary): Put/Call OI ratio 0.792 · max pain $48,000 (8JAN27)
- Upcoming Deribit option expiries (next 14D OI contracts): 30DEC26 (0.0d): 3,412 · 1JAN27 (2.0d): 18,074 · 8JAN27 (9.0d): 9,149 | largest overall: 26MAR27 (86.0d, 93,725 contracts)
- Per-expiry Deribit summary (target vs largest kept separate): 1JAN27(2.0d): OI 18,074, P/C 1.29, MP $48,000 · 8JAN27(9.0d): OI 9,149, P/C 0.72, MP $48,000 · 29JAN27(30.0d): OI 85,074, P/C 0.82, MP $52,000 · 26MAR27(86.0d): OI 93,725, P/C 0.56, MP $55,000
- BTC-Only Liquidations 24H (CoinGlass all-venues): $78.7M (longs $49.8M / 63% · shorts $29.0M)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $266.1M (longs $142.1M / 53% · shorts $124.0M · 24H +48.0%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$50,369 · 24H longs cluster ~$46,516 · 7D magnet ~$56,453 · 39.5% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-29): $48,051.74 · 30d -19.5%
- MVRV (CoinMetrics, as of 2026-12-29): 0.975 · 30d -13.5%
- Realised price: $49,303.42 (DERIVED: 2026-12-29 CoinMetrics close $48,051.74 / MVRV 0.9746 — realised cap itself is not in free tier)
- Live spot / derived realised: 0.99x (-1.36%) (vs 2026-12-29 derived realised $49,303.42)
- Active addresses: 598,878 · 30d +2.5%
- Issuance to miners (USD): $21.6M · 30d -10.1%
- SOPR suite (Algoros own-node current-day snapshot, single ledger, as of 2026-12-30 01:24 UTC): SOPR 0.990 · aSOPR 0.973 · STH-SOPR 0.992 · LTH-SOPR 0.810
- STH Cost Basis / Realized Price (Algoros current-day snapshot, as of 2026-12-30 01:24 UTC): $56,827 (live spot -14.4% vs basis)
- MVRV Z-Score (Algoros current-day snapshot, as of 2026-12-30 01:24 UTC): -0.04
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-29): -1,263.51 BTC · 7D sum -117,211.15 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 20,967.72 BTC (2026-12-29) · Whale Ratio 0.288 (2026-12-29)
- Holder valuation (Kote Charts): NUPL -0.028 (2026-12-29) · Supply in Profit 53.3% (2026-12-30) · 2Y Realized Price $73,248 (2026-12-29)
- History in store: 428 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D -$600,000.0 (as of 2026-12-29) · 5D +$403.3M · 20D -$1.5B (20 trading days: 2026-12-01 to 2026-12-29, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $279.12B (as of 2026-12-30) · 7D +0.05% (+$147.16M) · 30D -0.62% (-$1.76B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-29): 5.06% · 5d +1.08%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-28): 2.87% · 5d +1.06%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-30, provisional intraday): 106.80 · 5d +0.65%
- VIX (Yahoo, as of 2026-12-29): 15.55 · 5d -8.53%
- S&P 500 (Yahoo, as of 2026-12-29): 7,393.40 · 5d +0.60%
- Liquidity & Credit (FRED): US Net Liq $5,857.0B (DERIVED: WALCL−TGA−RRP) · WALCL $6,758.1B (2026-12-23) · TGA $900.4B (2026-12-23) · RRP $0.7B (2026-12-29) · ECB DFR 2.75% (2026-12-29) · HY OAS 3.52% (2026-12-28)
- Fed Policy & Inflation (FRED published actuals, no consensus): Fed target 4.00-4.25% (2026-12-29) · CPI YoY 3.73% (prior 4.08%, 2026-11-01) · Core PCE YoY 3.41% (2026-11-01)
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.50
- USD Macro Calendar (ForexFactory, OK): next High: FOMC Meeting Minutes (2026-12-30 19:00 UTC, in 11.1h) · upcoming High/Med: 1
- Catalyst schedule (curated local Tier 1/2, shock=OFF): US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +221.6h) · US CPI (Dec 2026) (T1, 2027-01-13, +341.6h) · FOMC Rate Decision (T1, 2027-01-27, +683.1h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-30): 10/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52: Power-Law Gap -64.84% (Kote Charts, 2026-12-29) · BTC/Gold Z52 -1.20 (Kote Charts, 2026-12-29)

## 7 COMPARABILITY & METHODOLOGY
- Closed-bar convention: all kline-derived technicals, VWAP, Volume Profile, Spot CVD, and pivot highs/lows use CLOSED UTC bars only; live tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots.
- Volume Profile approximation: DERIVED by spreading each closed 1H bar's volume uniformly across its high–low $100 bins with a single-bin greedy 70% Value Area (may differ slightly from exchange/1m profiles).
- RV30 & Valuation methods (B5): RV30 uses annualised sample stdev of 30 daily log returns (sqrt(365), %); percentile spans up to 365 rolling 1D windows; MVRV-Z uses Algoros own-node; Power-Law deviation uses Kote Charts closed UTC; drawdown scope equals stored 1D history only.
- Order book vs liquidations: Section 2 L2 depth reflects visible resting exchange orders; Section 3 liquidation clusters are CoinMarketCap model ESTIMATES — never conflate them.
- On-chain price vs venue spot: CoinMetrics daily series settles ~T-1 day; never treat CoinMetrics vs live spot as a venue premium.
- On-chain ledger separation: CoinMetrics, Algoros, and Kote Charts (kotecharts.com, non-commercial attribution) are independent indexers with distinct cohort rules — never blend thresholds across vendors.
- Macro dates: Yahoo Finance reflects latest/current US market session (provisional while market is open); FRED DFII10 (real yield) carries FRED's natural 1-2 business-day publication lag.

## 8 NETWORK & PLUMBING · mempool.space + blockstream.info
- Priority fees (mempool.space, sat/vB): fast 1 · 30m 1 · 1h 1 · economy 1 · min 1
- Mempool backlog (mempool.space): 175,366 txs · 49.91 vMB · total fees 0.0769 BTC
- Mining & difficulty (mempool.space): hashrate 915.8 EH/s (30d +2.01%) · epoch 24.2% · est retarget +8.11% · 1529 blocks left · avg block 552s
- Tip canary (L13, mempool.space vs blockstream.info): 982279 vs 982279 · MATCH

## 9 INTRADAY RISK, CCAM/EAC & MARKET CONDITIONS · F1–F11
- Rolling 24H Binance BTCUSDT (rolling_24h_live_ticker): $47,703.30 – $48,880.41 (chg -0.12% · vol 19,528.4 BTC)
- Matched Window Summary (Binance spot / OKX perp): 15m: px +0.32% / sCVD +6 / pCVD +100 | 1h: px -0.04% / sCVD +89 / pCVD -48 | 4h: px +0.89% / sCVD +160 / pCVD -1,172 | 24h: px -0.59% / sCVD -649 / pCVD -1,217
- Candle-Close Anomaly Monitor (CCAM 6m/24m/144m): 1H=NORMAL · 4H=NORMAL · 1D=NORMAL · EAC=RESOLVED
- USDT/USD Peg Canary (OK): coinbase $0.99892 (-10.8 bps) · kraken $0.99891 (-10.9 bps)
- Latest RSS Headlines (event time unknown; pub time in JSON): [Cointelegraph] South Korea blocks Naver Financial’s bid for Upbit operator Dunamu | [Cointelegraph] Here’s what happened in crypto today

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
