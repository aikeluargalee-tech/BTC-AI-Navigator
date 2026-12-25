# PACK 118 · built 2026-12-25 12:02:17 UTC / 2026-12-25 20:02:17 SGT · navigator v1.3 · PARTIAL

## SOURCES
- structure 2026-12-25 11:00:00 UTC / 2026-12-25 19:00:00 SGT OK · spot_flow 2026-12-25 12:01:44 UTC / 2026-12-25 20:01:44 SGT OK · derivs 2026-12-25 12:01:46 UTC / 2026-12-25 20:01:46 SGT OK · onchain 2026-12-24 00:00:00 UTC / 2026-12-24 08:00:00 SGT OK · flows 2026-12-24 00:00:00 UTC / 2026-12-24 08:00:00 SGT OK · macro 2026-12-22 00:00:00 UTC / 2026-12-22 08:00:00 SGT OK · kote 2026-12-24 00:00:00 UTC / 2026-12-24 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)
- Gaps: none
- Operating state: OBSERVATORY_ONLY (EAC=OBSERVATORY_ONLY) · CCAM coverage: 1H=ANOMALY_FLAGGED · 4H=NORMAL · 1D=ANOMALY_FLAGGED
- Status reasons: CALENDAR_WEEKEND_ROLLOVER(macro)

## 24H DELTA · trajectory vs. prior stored pack
- vs. stored pack 24.6h ago (2026-12-24 11:25:13 UTC / 2026-12-24 19:25:13 SGT): spot +4.44% · CB prem -9.9 → -4.3 bps · 24H Spot CVD -951 → +2,357 BTC · OKX funding +0.0035% → +0.0021% · OKX OI +1,969 BTC · wing skew +2.3 pts · L2 ±1% imb -0.3% → -8.1%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 472 1D / 438 4H / 1302 1H bars)
- Last closed 1D close: $49,212.94 · bar 2026-12-24 00:00:00 UTC / 2026-12-24 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $57,196.63 / $68,568.71 / $48,762.95
- Distance to SMA200 / EMA21 (1D close): -28.23% / +0.92% · live spot: -26.57% / +3.25%
- ATR14 (1D): $2,933.01 (5.96% of close) · ADX14 (1D): 37.8 · RSI14 (1D): 47.3
- Realised vol 30d (1D closes): 89.8% (100.0/100 of 1y)
- Momentum (DERIVED closed 1D/1W): 1D MACD(12,26,9) -2,762.3 / sig -3,829.2 / hist +1,066.9 · 1W (66w): RSI14 27.1 · MACD hist -3,536.3
- Stored-window drawdown (472d 1D bars): -61.00% vs peak $126,200 (2025-10-06) · trough since peak $40,833 (2026-12-05)
- Last closed 1D spot volume: 30,220 BTC (112% of prior 9D SMA 26,967 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$51,100 (2026-12-09), $48,745 (2026-12-13), $47,478 (2026-12-19)] · lows [$45,649 (2026-12-11), $42,507 (2026-12-16), $44,468 (2026-12-21)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $51,100.24 (2026-12-09) · lower $42,507.00 (2026-12-16) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $50,343.18 (bar 2026-12-25 08:00:00 UTC / 2026-12-25 16:00:00 SGT) · ATR14 $1,027.79 · ADX14 37.3 · RSI14 69.0
- Observed 4H range (20 closed bars): $44,640.09 – $50,704.68 · close pos 94% · live spot pos 94%
- Observed 4H range (60 closed bars / 10d): $42,507.00 – $50,704.68 · close pos 96% · live spot pos 96%
- Observed 4H swing pivots (last 60 closed bars): highs [$45,917, $49,588, $49,965] · lows [$46,148, $44,468, $46,133]
- Last closed 1H close: $50,343.18 (bar 2026-12-25 11:00:00 UTC / 2026-12-25 19:00:00 SGT) · ATR14 $458.85
- Rolling VWAP (DERIVED from closed 1H bars): 7D $46,979.84 (+7.16%) · 30D $49,226.76 (+2.27%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $47,478 (2026-12-19 08:00Z) $47,186.54 (+6.69%) · from 1D swing low $44,468 (2026-12-21 20:00Z) $47,595.61 (+5.77%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $46,850 · VAH $51,100 · VAL $42,000
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$45,050, $59,550] · LVN [$49,050, $50,050]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $47,150 · VAH $48,000 · VAL $44,600
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$45,250, $49,450] · LVN [$46,150]
- Volume Profile 24H (DERIVED hourly-bin approx, 24/24h closed 1H, $100 bins, 70% VA): POC $49,450 · VAH $50,500 · VAL $49,000
- POC Migration (24h rolling shift, DERIVED hourly-bin approx): 24H +$2,300 (+23 bins) · 7D $0 (+0 bins) · 30D $0 (+0 bins)
- Anchored Volume Profiles (DERIVED hourly-bin approx): swing_high_1d (148h, 100% cov): POC $47,150 / VA $44,700-$48,200 · swing_low_1d (88h, 100% cov): POC $47,150 / VA $46,600-$50,300
- Spot-Relative S/R Zones (DERIVED closed 1h/4h/1d/1w, width $115): above [$50,500 (0.3%, 1src, untested), $50,705 (0.7%, 1src, untested)] · inside [none] · below [$49,965 (0.8%, 2src, crossing), $49,588 (1.5%, 2src, crossing)]
- VP <-> S/R Confluence (<= $100, hourly-bin approx): VP24H VAH $50,500 (above, overlap) · VP30D LVN $50,050 (below, near) · VP30D VAH $51,100 (above, overlap) · VP24H POC $49,450 (below, overlap)
- Priority Zone Test Evidence (closed 1H windows in JSON): above:$50,500-$50,500(untested,0b) · below:$49,965-$49,965(crossing,6b)

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.06% @ 2026-12-25 12:01:44 UTC / 2026-12-25 20:01:44 SGT): binance $50,348.03 · coinbase $50,326.20 · kraken $50,330.70 · okx $50,354.50
- Coinbase premium (Coinbase USD vs binance USDT, live): -21.83 USD (-4.34 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -6.37 bps (24/24h closed 1H) · 7D avg -9.65 bps (167/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 1H +40 BTC · 4H +291 BTC · 24H +2,357 BTC · 7D +2,389 BTC · 30D -4,046 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 52.37% (net +1,431 BTC on 2026-12-24)
- Visible L2 Order-Book Depth (coinbase+okx+kraken+binance [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 698 vs ask 674 BTC (imbalance +1.7%) | ±1.0%: bid 943 vs ask 1,108 BTC (imbalance -8.1%) | ±2.0%: bid 1,125 vs ask 1,765 BTC (imbalance -22.2%)
- Largest visible resting levels within ±3%: bid $50,208 (39.8 BTC on kraken) · ask $50,777 (150.6 BTC on binance)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC + CoinGlass
- Funding rate (8h): OKX +0.0021% forecast (ann +2.3%, last settled -0.0022%) · Deribit +0.0056% (ann +6.1%) · CoinGlass BTC-only avg +0.0059% (ann +6.5%) · CMC all-crypto avg (mcap >= $50M) +0.0051%
- OKX funding percentile: 32.2/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 35,216 BTC ($1.77B) · Deribit 14,128 BTC ($710.98M)
- Global BTC Futures OI (CoinGlass all-venues): $39.33B (24H +3.20% · OI/MCap 1Y pctl 95.0 · Fut/Spot vol 11.17x)
- Global 24H Venue Netflow (CoinGlass BTC): Spot +$569.4M · Futures +$793.3M · Taker Buy 50.5%
- OKX OI change (settled 4H marks): 4H +1,041 BTC (+3.05%) · 24H +1,845 BTC (+5.54%)
- Perp basis: OKX perp vs OKX spot -0.063% (perp $50,323.40) · Deribit perp vs index -0.001%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1H/1D bars): 1H -342 BTC · 4H +758 BTC · 24H +4,069 BTC · 7D +6,388 BTC · 30D -21,784 BTC
- OKX top-trader L/S account ratio (4H): 1.26 (55.7% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2026-12-25 12:01 UTC]): 60.89% (91.2/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -28.86 vol pts
- Deribit options (8JAN27 · 13.8 DTE, >=7 DTE target): ATM IV 56.8% · 25d approx skew (P $47,000 [OI 40] − C $55,000 [OI 334]): +6.9 vol pts · total option OI 301,969 contracts
- Deribit options positioning (DERIVED from live book summary): Put/Call OI ratio 0.772 · max pain $47,000 (8JAN27)
- Upcoming Deribit option expiries (next 14D OI contracts): 26DEC26 (0.8d): 1,815 · 1JAN27 (6.8d): 14,066 · 8JAN27 (13.8d): 4,313 | largest overall: 26MAR27 (90.8d, 90,798 contracts)
- Per-expiry Deribit summary (target vs largest kept separate): 26DEC26(0.8d): OI 1,815, P/C 0.62, MP $48,000 · 1JAN27(6.8d): OI 14,066, P/C 1.24, MP $46,000 · 8JAN27(13.8d): OI 4,313, P/C 0.46, MP $47,000 · 26MAR27(90.8d): OI 90,798, P/C 0.58, MP $55,000
- BTC-Only Liquidations 24H (CoinGlass all-venues): $248.3M (longs $48.2M / 19% · shorts $200.1M)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $435.1M (longs $112.0M / 26% · shorts $323.1M · 24H +121.4%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$52,316 · 24H longs cluster ~$47,840 · 7D magnet ~$41,008 · 45.9% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-24): $49,214.60 · 30d -17.7%
- MVRV (CoinMetrics, as of 2026-12-24): 0.995 · 30d -11.6%
- Realised price: $49,447.73 (DERIVED: 2026-12-24 CoinMetrics close $49,214.60 / MVRV 0.9953 — realised cap itself is not in free tier)
- Live spot / derived realised: 1.02x (+1.82%) (vs 2026-12-24 derived realised $49,447.73)
- Active addresses: 629,916 · 30d -7.4%
- Issuance to miners (USD): $19.2M · 30d -27.5%
- SOPR suite (Algoros own-node current-day snapshot, single ledger, as of 2026-12-25 10:24 UTC): SOPR 0.990 · aSOPR 0.976 · STH-SOPR 1.002 · LTH-SOPR 0.618
- STH Cost Basis / Realized Price (Algoros current-day snapshot, as of 2026-12-25 10:24 UTC): $57,110 (live spot -11.8% vs basis)
- MVRV Z-Score (Algoros current-day snapshot, as of 2026-12-25 10:24 UTC): -0.01
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-24): -13,409.67 BTC · 7D sum -138,112.68 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 18,290.51 BTC (2026-12-24) · Whale Ratio 0.265 (2026-12-24)
- Holder valuation (Kote Charts): NUPL -0.007 (2026-12-24) · Supply in Profit 54.6% (2026-12-25) · 2Y Realized Price $73,567 (2026-12-24)
- History in store: 423 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D +$281.7M (as of 2026-12-24) · 5D +$75.6M · 20D -$2.4B (20 trading days: 2026-11-27 to 2026-12-24, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $279.18B (as of 2026-12-25) · 7D -0.49% (-$1.36B) · 30D -1.02% (-$2.89B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-24): 5.03% · 5d +1.15%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-22): 2.86% · 5d +3.25%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-24): 106.06 · 5d +0.01%
- VIX (Yahoo, as of 2026-12-24): 14.82 · 5d -27.28%
- S&P 500 (Yahoo, as of 2026-12-24): 7,430.93 · 5d +3.26%
- Liquidity & Credit (FRED): US Net Liq $5,899.2B (DERIVED: WALCL−TGA−RRP) · WALCL $6,749.7B (2026-12-16) · TGA $849.7B (2026-12-16) · RRP $0.8B (2026-12-24) · ECB DFR 2.75% (2026-12-23) · HY OAS 3.55% (2026-12-23)
- Fed Policy & Inflation (FRED published actuals, no consensus): Fed target 4.00-4.25% (2026-12-24) · CPI YoY 3.73% (prior 4.08%, 2026-11-01) · Core PCE YoY 3.41% (2026-11-01)
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.50
- USD Macro Calendar (ForexFactory, WEEKEND_ROLLOVER): ending week complete; ForexFactory nextweek feed unavailable (404)
- Catalyst schedule (curated local Tier 1/2, shock=OFF): US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +337.5h) · US CPI (Dec 2026) (T1, 2027-01-13, +457.5h) · FOMC Rate Decision (T1, 2027-01-27, +799.0h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-25): 15/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52: Power-Law Gap -63.92% (Kote Charts, 2026-12-24) · BTC/Gold Z52 -1.25 (Kote Charts, 2026-12-24)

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
- Mempool backlog (mempool.space): 79,173 txs · 35.97 vMB · total fees 0.0595 BTC
- Mining & difficulty (mempool.space): hashrate 845.3 EH/s (30d -22.28%) · epoch 88.0% · est retarget -6.66% · 243 blocks left · avg block 643s
- Tip canary (L13, mempool.space vs blockstream.info): 981549 vs 981549 · MATCH

## 9 INTRADAY RISK, CCAM/EAC & MARKET CONDITIONS · F1–F11
- Rolling 24H Binance BTCUSDT (rolling_24h_live_ticker): $48,155.23 – $50,704.68 (chg +4.33% · vol 34,873.8 BTC)
- Matched Window Summary (Binance spot / OKX perp): 15m: px +0.07% / sCVD -34 / pCVD +217 | 1h: px -0.15% / sCVD +40 / pCVD -342 | 4h: px +1.02% / sCVD +291 / pCVD +758 | 24h: px +4.19% / sCVD +2,357 / pCVD +4,069
- Candle-Close Anomaly Monitor (CCAM 6m/24m/144m): 1H=ANOMALY_FLAGGED · 4H=NORMAL · 1D=ANOMALY_FLAGGED · EAC=OBSERVATORY_ONLY
- USDT/USD Peg Canary (OK): coinbase $0.99945 (-5.5 bps) · kraken $0.99941 (-5.9 bps)
- Latest RSS Headlines (event time unknown; pub time in JSON): [Cointelegraph] Bitcoin taps $50K for first time in 2 weeks as Santa rally holds | [Cointelegraph] Bitcoin ETFs draw $282M on Christmas Eve, reversing weekly outflows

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
