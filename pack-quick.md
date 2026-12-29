# PACK 138 · built 2026-12-29 02:24:15 UTC / 2026-12-29 10:24:15 SGT · navigator v1.3 · COMPLETE

## SOURCES
- structure 2026-12-29 01:00:00 UTC / 2026-12-29 09:00:00 SGT OK · spot_flow 2026-12-29 02:22:00 UTC / 2026-12-29 10:22:00 SGT OK · derivs 2026-12-29 02:22:01 UTC / 2026-12-29 10:22:01 SGT OK · onchain 2026-12-27 00:00:00 UTC / 2026-12-27 08:00:00 SGT OK · flows 2026-12-28 00:00:00 UTC / 2026-12-28 08:00:00 SGT OK · macro 2026-12-24 00:00:00 UTC / 2026-12-24 08:00:00 SGT OK · kote 2026-12-27 00:00:00 UTC / 2026-12-27 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)
- Gaps: none
- Operating state: NORMAL (EAC=NO_QUALIFYING_EVENT) · CCAM coverage: 1H=NORMAL · 4H=NORMAL · 1D=NORMAL

## 24H DELTA · trajectory vs. prior stored pack
- vs. stored pack 25.4h ago (2026-12-28 00:59:47 UTC / 2026-12-28 08:59:47 SGT): spot -0.83% · CB prem -6.1 → -11.8 bps · 24H Spot CVD -250 → -36 BTC · OKX funding +0.0024% → +0.0030% · OKX OI -689 BTC · DVOL -2.03 pts · wing skew +1.0 pts · L2 ±1% imb -0.9% → -2.9%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 476 1D / 459 4H / 1388 1H bars)
- Last closed 1D close: $49,024.35 · bar 2026-12-28 00:00:00 UTC / 2026-12-28 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $55,094.80 / $68,306.75 / $48,951.56
- Distance to SMA200 / EMA21 (1D close): -28.23% / +0.15% · live spot: -28.56% / -0.31%
- ATR14 (1D): $2,587.90 (5.28% of close) · ADX14 (1D): 28.9 · RSI14 (1D): 46.8
- Realised vol 30d (1D closes): 89.8% (99.5/100 of 1y)
- Momentum (DERIVED closed 1D/1W): 1D MACD(12,26,9) -1,570.5 / sig -2,666.9 / hist +1,096.4 · 1W (67w): RSI14 31.1 · MACD hist -3,259.2
- Stored-window drawdown (476d 1D bars): -61.15% vs peak $126,200 (2025-10-06) · trough since peak $40,833 (2026-12-05)
- Last closed 1D spot volume: 19,942 BTC (93% of prior 9D SMA 21,425 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$48,745 (2026-12-13), $47,478 (2026-12-19), $50,705 (2026-12-25)] · lows [$45,649 (2026-12-11), $42,507 (2026-12-16), $44,468 (2026-12-21)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $50,704.68 (2026-12-25) · lower $42,507.00 (2026-12-16) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $49,024.35 (bar 2026-12-28 20:00:00 UTC / 2026-12-29 04:00:00 SGT) · ATR14 $797.25 · ADX14 27.6 · RSI14 52.4
- Observed 4H range (20 closed bars): $47,676.34 – $50,419.29 · close pos 49% · live spot pos 41%
- Observed 4H range (60 closed bars / 10d): $44,468.00 – $50,704.68 · close pos 73% · live spot pos 69%
- Observed 4H swing pivots (last 60 closed bars): highs [$50,705, $49,734, $50,419] · lows [$48,688, $48,967, $47,676]
- Last closed 1H close: $48,968.74 (bar 2026-12-29 01:00:00 UTC / 2026-12-29 09:00:00 SGT) · ATR14 $367.35
- Rolling VWAP (DERIVED from closed 1H bars): 7D $48,301.25 (+1.38%) · 30D $48,604.83 (+0.75%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $50,705 (2026-12-25 10:00Z) $49,260.12 (-0.59%) · from 1D swing low $44,468 (2026-12-21 20:00Z) $48,200.38 (+1.59%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $46,850 · VAH $50,400 · VAL $42,800
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$45,050, $49,450] · LVN [$49,050]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $49,450 · VAH $50,400 · VAL $47,400
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$45,350, $47,150] · LVN [$47,750]
- Volume Profile 24H (DERIVED hourly-bin approx, 24/24h closed 1H, $100 bins, 70% VA): POC $48,550 · VAH $48,900 · VAL $48,200
- POC Migration (24h rolling shift, DERIVED hourly-bin approx): 24H -$1,300 (-13 bins) · 7D $0 (+0 bins) · 30D $0 (+0 bins)
- Anchored Volume Profiles (DERIVED hourly-bin approx): swing_high_1d (88h, 100% cov): POC $49,450 / VA $48,600-$50,000 · swing_low_1d (174h, 100% cov): POC $49,450 / VA $47,300-$50,400
- Spot-Relative S/R Zones (DERIVED closed 1h/4h/1d/1w, width $92): above [$48,900-$48,967 (0.2%, 3src, untested), $49,142 (0.7%, 1src, crossing)] · inside [none] · below [$48,688-$48,741 (0.1%, 3src, crossing), $48,550-$48,605 (0.4%, 2src, untested)]
- VP <-> S/R Confluence (<= $100, hourly-bin approx): VP24H VAH $48,900 (above, overlap) · VP24H POC $48,550 (below, overlap) · VP30D LVN $49,050 (above, near) · VP30D LVN $49,050 (above, near)
- Priority Zone Test Evidence (closed 1H windows in JSON): above:$48,900-$48,967(untested,0b) · below:$48,688-$48,741(crossing,6b)

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.14% @ 2026-12-29 02:22:00 UTC / 2026-12-29 10:22:00 SGT): binance $48,797.91 · coinbase $48,740.29 · kraken $48,749.30 · okx $48,807.30
- Coinbase premium (Coinbase USD vs binance USDT, live): -57.62 USD (-11.81 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -10.56 bps (24/24h closed 1H) · 7D avg -9.50 bps (168/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 1H -55 BTC · 4H +251 BTC · 24H -36 BTC · 7D +276 BTC · 30D -5,469 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 48.80% (net -479 BTC on 2026-12-28)
- Visible L2 Order-Book Depth (coinbase+okx+kraken+binance [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 608 vs ask 621 BTC (imbalance -1.1%) | ±1.0%: bid 886 vs ask 940 BTC (imbalance -2.9%) | ±2.0%: bid 1,256 vs ask 1,506 BTC (imbalance -9.0%)
- Largest visible resting levels within ±3%: bid $48,392 (59.6 BTC on coinbase) · ask $49,333 (100.0 BTC on binance)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC + CoinGlass
- Funding rate (8h): OKX +0.0030% forecast (ann +3.3%, last settled +0.0044%) · Deribit +0.0024% (ann +2.7%) · CoinGlass BTC-only avg +0.0025% (ann +2.7%) · CMC all-crypto avg (mcap >= $50M) +0.0021%
- OKX funding percentile: 40.7/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 33,373 BTC ($1.63B) · Deribit 13,086 BTC ($637.89M)
- Global BTC Futures OI (CoinGlass all-venues): $34.80B (24H -1.58% · OI/MCap 1Y pctl 52.0 · Fut/Spot vol 13.05x)
- Global 24H Venue Netflow (CoinGlass BTC): Spot -$35.8M · Futures +$269.5M · Taker Buy 50.3%
- OKX OI change (settled 4H marks): 4H -665 BTC (-1.95%) · 24H -483 BTC (-1.42%)
- Perp basis: OKX perp vs OKX spot -0.066% (perp $48,775.20) · Deribit perp vs index +0.019%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1H/1D bars): 1H +526 BTC · 4H +849 BTC · 24H +1,304 BTC · 7D +9,316 BTC · 30D -21,121 BTC
- OKX top-trader L/S account ratio (4H): 1.45 (59.2% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2026-12-29 02:22 UTC]): 60.33% (90.0/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -29.48 vol pts
- Deribit options (8JAN27 · 10.2 DTE, >=7 DTE target): ATM IV 56.5% · 25d approx skew (P $46,000 [OI 720] − C $52,000 [OI 866]): +5.0 vol pts · total option OI 321,732 contracts
- Deribit options positioning (DERIVED from live book summary): Put/Call OI ratio 0.786 · max pain $48,000 (8JAN27)
- Upcoming Deribit option expiries (next 14D OI contracts): 29DEC26 (0.2d): 2,492 · 1JAN27 (3.2d): 17,804 · 8JAN27 (10.2d): 7,181 | largest overall: 26MAR27 (87.2d, 93,204 contracts)
- Per-expiry Deribit summary (target vs largest kept separate): 1JAN27(3.2d): OI 17,804, P/C 1.31, MP $48,000 · 8JAN27(10.2d): OI 7,182, P/C 0.67, MP $48,000 · 15JAN27(17.2d): OI 2,741, P/C 1.36, MP $49,000 · 26MAR27(87.2d): OI 93,204, P/C 0.55, MP $55,000
- BTC-Only Liquidations 24H (CoinGlass all-venues): $115.3M (longs $76.0M / 66% · shorts $39.3M)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $288.3M (longs $168.2M / 58% · shorts $120.1M · 24H +62.4%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$52,320 · 24H longs cluster ~$46,472 · 7D magnet ~$56,730 · 42.8% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-28): $48,938.60 · 30d -17.5%
- MVRV (CoinMetrics, as of 2026-12-27): 0.995 · 30d -11.9%
- Realised price: $49,429.12 (DERIVED: 2026-12-27 CoinMetrics close $49,161.37 / MVRV 0.9946 — realised cap itself is not in free tier)
- Live spot / derived realised: 0.99x (-1.28%) (vs 2026-12-27 derived realised $49,429.12)
- Active addresses: 609,826 · 30d -1.6%
- Issuance to miners (USD): $26.2M · 30d +6.9%
- SOPR suite (Algoros own-node current-day snapshot, single ledger, as of 2026-12-29 01:25 UTC): SOPR 0.959 · aSOPR 0.898 · STH-SOPR 0.992 · LTH-SOPR 0.551
- STH Cost Basis / Realized Price (Algoros current-day snapshot, as of 2026-12-29 01:25 UTC): $56,911 (live spot -14.3% vs basis)
- MVRV Z-Score (Algoros current-day snapshot, as of 2026-12-29 01:25 UTC): -0.01
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-28): -43,260.60 BTC · 7D sum -122,209.15 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 22,771.10 BTC (2026-12-28) · Whale Ratio 0.416 (2026-12-28)
- Holder valuation (Kote Charts): NUPL -0.009 (2026-12-28) · Supply in Profit 54.0% (2026-12-29) · 2Y Realized Price $73,339 (2026-12-28)
- History in store: 426 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D +$2.1M (as of 2026-12-28) · 5D +$65.1M · 20D -$2.0B (20 trading days: 2026-11-30 to 2026-12-28, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $279.19B (as of 2026-12-29) · 7D -0.05% (-$129.94M) · 30D -0.70% (-$1.96B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-28): 5.04% · 5d +1.14%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-24): 2.87% · 5d +0.35%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-29, provisional intraday): 106.38 · 5d +0.20%
- VIX (Yahoo, as of 2026-12-28): 15.43 · 5d -11.27%
- S&P 500 (Yahoo, as of 2026-12-28): 7,418.97 · 5d +1.61%
- Liquidity & Credit (FRED): US Net Liq $5,856.8B (DERIVED: WALCL−TGA−RRP) · WALCL $6,758.1B (2026-12-23) · TGA $900.4B (2026-12-23) · RRP $0.8B (2026-12-28) · ECB DFR 2.75% (2026-12-28) · HY OAS 3.53% (2026-12-24)
- Fed Policy & Inflation (FRED published actuals, no consensus): Fed target 4.00-4.25% (2026-12-28) · CPI YoY 3.73% (prior 4.08%, 2026-11-01) · Core PCE YoY 3.41% (2026-11-01)
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.50
- USD Macro Calendar (ForexFactory, OK): next High: FOMC Meeting Minutes (2026-12-30 19:00 UTC, in 40.6h) · upcoming High/Med: 1
- Catalyst schedule (curated local Tier 1/2, shock=OFF): US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +251.1h) · US CPI (Dec 2026) (T1, 2027-01-13, +371.1h) · FOMC Rate Decision (T1, 2027-01-27, +712.6h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-29): 12/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52: Power-Law Gap -63.92% (Kote Charts, 2026-12-27) · BTC/Gold Z52 -1.22 (Kote Charts, 2026-12-27)

## 7 COMPARABILITY & METHODOLOGY
- Closed-bar convention: all kline-derived technicals, VWAP, Volume Profile, Spot CVD, and pivot highs/lows use CLOSED UTC bars only; live tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots.
- Volume Profile approximation: DERIVED by spreading each closed 1H bar's volume uniformly across its high–low $100 bins with a single-bin greedy 70% Value Area (may differ slightly from exchange/1m profiles).
- RV30 & Valuation methods (B5): RV30 uses annualised sample stdev of 30 daily log returns (sqrt(365), %); percentile spans up to 365 rolling 1D windows; MVRV-Z uses Algoros own-node; Power-Law deviation uses Kote Charts closed UTC; drawdown scope equals stored 1D history only.
- Order book vs liquidations: Section 2 L2 depth reflects visible resting exchange orders; Section 3 liquidation clusters are CoinMarketCap model ESTIMATES — never conflate them.
- On-chain price vs venue spot: CoinMetrics daily series settles ~T-1 day; never treat CoinMetrics vs live spot as a venue premium.
- On-chain ledger separation: CoinMetrics, Algoros, and Kote Charts (kotecharts.com, non-commercial attribution) are independent indexers with distinct cohort rules — never blend thresholds across vendors.
- Macro dates: Yahoo Finance reflects latest/current US market session (provisional while market is open); FRED DFII10 (real yield) carries FRED's natural 1-2 business-day publication lag.

## 8 NETWORK & PLUMBING · mempool.space + blockstream.info
- Priority fees (mempool.space, sat/vB): fast 2 · 30m 1 · 1h 1 · economy 1 · min 1
- Mempool backlog (mempool.space): 185,787 txs · 47.53 vMB · total fees 0.0900 BTC
- Mining & difficulty (mempool.space): hashrate 891.0 EH/s (30d +14.40%) · epoch 14.7% · est retarget +7.71% · 1720 blocks left · avg block 550s
- Tip canary (L13, mempool.space vs blockstream.info): 982089 vs 982089 · MATCH

## 9 INTRADAY RISK, CCAM/EAC & MARKET CONDITIONS · F1–F11
- Rolling 24H Binance BTCUSDT (rolling_24h_live_ticker): $47,676.34 – $49,288.00 (chg +0.28% · vol 20,081.5 BTC)
- Matched Window Summary (Binance spot / OKX perp): 15m: px -0.47% / sCVD -42 / pCVD -508 | 1h: px +0.05% / sCVD -55 / pCVD +526 | 4h: px +0.68% / sCVD +251 / pCVD +849 | 24h: px +0.32% / sCVD -36 / pCVD +1,304
- Candle-Close Anomaly Monitor (CCAM 6m/24m/144m): 1H=NORMAL · 4H=NORMAL · 1D=NORMAL · EAC=NO_QUALIFYING_EVENT
- USDT/USD Peg Canary (OK): coinbase $0.99891 (-10.9 bps) · kraken $0.99888 (-11.2 bps)
- Latest RSS Headlines (event time unknown; pub time in JSON): [CryptoSlate] Haiku 5.5 passed 120 courier injury tests and then missed 41 alerts during  | [CryptoSlate] Bitcoin rallies 6% as active addresses hit their lowest level since 2020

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
