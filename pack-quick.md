# PACK 116 · built 2026-12-25 10:35:23 UTC / 2026-12-25 18:35:23 SGT · navigator v1.3 · PARTIAL

## SOURCES
- structure 2026-12-25 09:00:00 UTC / 2026-12-25 17:00:00 SGT OK · spot_flow 2026-12-25 10:35:14 UTC / 2026-12-25 18:35:14 SGT OK · derivs 2026-12-25 10:35:14 UTC / 2026-12-25 18:35:14 SGT OK · onchain 2026-12-24 00:00:00 UTC / 2026-12-24 08:00:00 SGT OK · flows 2026-12-24 00:00:00 UTC / 2026-12-24 08:00:00 SGT OK · macro 2026-12-22 00:00:00 UTC / 2026-12-22 08:00:00 SGT OK · kote 2026-12-24 00:00:00 UTC / 2026-12-24 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)
- Gaps: none
- Operating state: OBSERVATORY_ONLY (EAC=OBSERVATORY_ONLY) · CCAM coverage: 1H=ANOMALY_FLAGGED · 4H=ANOMALY_FLAGGED · 1D=ANOMALY_FLAGGED
- Status reasons: CALENDAR_WEEKEND_ROLLOVER(macro)

## 24H DELTA · trajectory vs. prior stored pack
- vs. stored pack 23.2h ago (2026-12-24 11:25:13 UTC / 2026-12-24 19:25:13 SGT): spot +4.91% · CB prem -9.9 → -5.8 bps · 24H Spot CVD -951 → +2,209 BTC · OKX funding +0.0035% → +0.0028% · OKX OI +1,765 BTC · wing skew +2.6 pts · L2 ±1% imb -0.3% → -13.2%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 472 1D / 437 4H / 1300 1H bars)
- Last closed 1D close: $49,212.94 · bar 2026-12-24 00:00:00 UTC / 2026-12-24 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $57,196.63 / $68,568.71 / $48,762.95
- Distance to SMA200 / EMA21 (1D close): -28.23% / +0.92% · live spot: -26.24% / +3.72%
- ATR14 (1D): $2,933.01 (5.96% of close) · ADX14 (1D): 37.8 · RSI14 (1D): 47.3
- Realised vol 30d (1D closes): 89.8% (100.0/100 of 1y)
- Momentum (DERIVED closed 1D/1W): 1D MACD(12,26,9) -2,762.3 / sig -3,829.2 / hist +1,066.9 · 1W (66w): RSI14 27.1 · MACD hist -3,536.3
- Stored-window drawdown (472d 1D bars): -61.00% vs peak $126,200 (2025-10-06) · trough since peak $40,833 (2026-12-05)
- Last closed 1D spot volume: 30,220 BTC (112% of prior 9D SMA 26,967 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$51,100 (2026-12-09), $48,745 (2026-12-13), $47,478 (2026-12-19)] · lows [$45,649 (2026-12-11), $42,507 (2026-12-16), $44,468 (2026-12-21)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $51,100.24 (2026-12-09) · lower $42,507.00 (2026-12-16) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $49,836.98 (bar 2026-12-25 04:00:00 UTC / 2026-12-25 12:00:00 SGT) · ATR14 $1,021.17 · ADX14 35.4 · RSI14 66.8
- Observed 4H range (20 closed bars): $44,640.09 – $50,261.71 · close pos 92% · live spot pos 100%
- Observed 4H range (60 closed bars / 10d): $42,507.00 – $50,261.71 · close pos 95% · live spot pos 100%
- Observed 4H swing pivots (last 60 closed bars): highs [$45,917, $49,588, $49,965] · lows [$46,148, $44,468, $46,133]
- Last closed 1H close: $50,374.99 (bar 2026-12-25 09:00:00 UTC / 2026-12-25 17:00:00 SGT) · ATR14 $469.94
- Rolling VWAP (DERIVED from closed 1H bars): 7D $46,897.62 (+7.41%) · 30D $49,241.57 (+2.30%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $47,478 (2026-12-19 08:00Z) $47,127.70 (+6.89%) · from 1D swing low $44,468 (2026-12-21 20:00Z) $47,523.45 (+6.00%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $46,850 · VAH $51,200 · VAL $42,000
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$45,050, $59,550] · LVN [$49,050, $50,050]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $47,150 · VAH $47,700 · VAL $44,400
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$45,250, $49,450] · LVN [$46,150]
- Volume Profile 24H (DERIVED hourly-bin approx, 24/24h closed 1H, $100 bins, 70% VA): POC $49,450 · VAH $50,300 · VAL $48,700
- POC Migration (24h rolling shift, DERIVED hourly-bin approx): 24H +$2,300 (+23 bins) · 7D $0 (+0 bins) · 30D $0 (+0 bins)
- Anchored Volume Profiles (DERIVED hourly-bin approx): swing_high_1d (146h, 100% cov): POC $47,150 / VA $44,700-$48,100 · swing_low_1d (86h, 100% cov): POC $47,150 / VA $46,600-$50,100
- Spot-Relative S/R Zones (DERIVED closed 1h/4h/1d/1w, width $117): above [$51,100-$51,200 (1.0%, 2src, untested), $55,130 (9.0%, 1src, untested)] · inside [none] · below [$50,262-$50,300 (0.6%, 2src, untested), $49,965 (1.2%, 2src, crossing)]
- VP <-> S/R Confluence (<= $100, hourly-bin approx): VP24H VAH $50,300 (below, overlap) · VP30D LVN $50,050 (below, near) · VP30D VAH $51,200 (above, overlap) · VP24H POC $49,450 (below, overlap)
- Priority Zone Test Evidence (closed 1H windows in JSON): above:$51,100-$51,200(untested,0b) · below:$50,262-$50,300(untested,0b)

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.06% @ 2026-12-25 10:35:14 UTC / 2026-12-25 18:35:14 SGT): binance $50,576.41 · coinbase $50,547.30 · kraken $50,548.30 · okx $50,574.90
- Coinbase premium (Coinbase USD vs binance USDT, live): -29.11 USD (-5.76 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -6.78 bps (24/24h closed 1H) · 7D avg -9.76 bps (167/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 1H -18 BTC · 4H +593 BTC · 24H +2,209 BTC · 7D +1,901 BTC · 30D -4,046 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 52.37% (net +1,431 BTC on 2026-12-24)
- Visible L2 Order-Book Depth (coinbase+okx+kraken+binance [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 658 vs ask 792 BTC (imbalance -9.2%) | ±1.0%: bid 1,072 vs ask 1,398 BTC (imbalance -13.2%) | ±2.0%: bid 1,239 vs ask 1,930 BTC (imbalance -21.8%)
- Largest visible resting levels within ±3%: bid $50,133 (60.3 BTC on coinbase) · ask $50,777 (151.6 BTC on binance)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC + CoinGlass
- Funding rate (8h): OKX +0.0028% forecast (ann +3.1%, last settled -0.0022%) · Deribit +0.0049% (ann +5.4%) · CoinGlass BTC-only avg +0.0061% (ann +6.7%) · CMC all-crypto avg (mcap >= $50M) +0.0047%
- OKX funding percentile: 39.3/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 35,012 BTC ($1.77B) · Deribit 14,028 BTC ($709.04M)
- Global BTC Futures OI (CoinGlass all-venues): $39.31B (24H +3.32% · OI/MCap 1Y pctl 95.0 · Fut/Spot vol 11.12x)
- Global 24H Venue Netflow (CoinGlass BTC): Spot +$586.8M · Futures +$776.1M · Taker Buy 50.5%
- OKX OI change (settled 4H marks): 4H +439 BTC (+1.30%) · 24H +1,536 BTC (+4.72%)
- Perp basis: OKX perp vs OKX spot -0.049% (perp $50,538.50) · Deribit perp vs index +0.033%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1H/1D bars): 1H +1,019 BTC · 4H +2,790 BTC · 24H +4,007 BTC · 7D +6,388 BTC · 30D -21,784 BTC
- OKX top-trader L/S account ratio (4H): 1.29 (56.4% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2026-12-25 10:35 UTC]): 61.25% (91.2/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -28.50 vol pts
- Deribit options (8JAN27 · 13.9 DTE, >=7 DTE target): ATM IV 55.8% · 25d approx skew (P $47,000 [OI 40] − C $55,000 [OI 334]): +7.2 vol pts · total option OI 301,914 contracts
- Deribit options positioning (DERIVED from live book summary): Put/Call OI ratio 0.772 · max pain $47,000 (8JAN27)
- Upcoming Deribit option expiries (next 14D OI contracts): 26DEC26 (0.9d): 1,792 · 1JAN27 (6.9d): 14,056 · 8JAN27 (13.9d): 4,307 | largest overall: 26MAR27 (90.9d, 90,798 contracts)
- Per-expiry Deribit summary (target vs largest kept separate): 26DEC26(0.9d): OI 1,792, P/C 0.61, MP $48,000 · 1JAN27(6.9d): OI 14,056, P/C 1.24, MP $46,000 · 8JAN27(13.9d): OI 4,307, P/C 0.45, MP $47,000 · 26MAR27(90.9d): OI 90,798, P/C 0.58, MP $55,000
- BTC-Only Liquidations 24H (CoinGlass all-venues): $242.4M (longs $46.3M / 19% · shorts $196.1M)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $423.7M (longs $108.9M / 26% · shorts $314.8M · 24H +121.5%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$52,335 · 24H longs cluster ~$49,485 · 7D magnet ~$40,791 · 41.8% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-24): $49,214.60 · 30d -17.7%
- MVRV (CoinMetrics, as of 2026-12-24): 0.995 · 30d -11.6%
- Realised price: $49,447.73 (DERIVED: 2026-12-24 CoinMetrics close $49,214.60 / MVRV 0.9953 — realised cap itself is not in free tier)
- Live spot / derived realised: 1.02x (+2.28%) (vs 2026-12-24 derived realised $49,447.73)
- Active addresses: 629,916 · 30d -7.4%
- Issuance to miners (USD): $19.2M · 30d -27.5%
- SOPR suite (Algoros own-node current-day snapshot, single ledger, as of 2026-12-25 10:24 UTC): SOPR 0.990 · aSOPR 0.976 · STH-SOPR 1.002 · LTH-SOPR 0.618
- STH Cost Basis / Realized Price (Algoros current-day snapshot, as of 2026-12-25 10:24 UTC): $57,110 (live spot -11.4% vs basis)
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
- Catalyst schedule (curated local Tier 1/2, shock=OFF): US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +338.9h) · US CPI (Dec 2026) (T1, 2027-01-13, +458.9h) · FOMC Rate Decision (T1, 2027-01-27, +800.4h)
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
- Priority fees (mempool.space, sat/vB): fast 4 · 30m 1 · 1h 1 · economy 1 · min 1
- Mempool backlog (mempool.space): 85,953 txs · 37.38 vMB · total fees 0.0914 BTC
- Mining & difficulty (mempool.space): hashrate 839.8 EH/s (30d -22.28%) · epoch 87.5% · est retarget -6.65% · 251 blocks left · avg block 643s
- Tip canary (L13, mempool.space vs blockstream.info): 981541 vs 981541 · MATCH

## 9 INTRADAY RISK, CCAM/EAC & MARKET CONDITIONS · F1–F11
- Rolling 24H Binance BTCUSDT (rolling_24h_live_ticker): $48,080.84 – $50,617.77 (chg +4.71% · vol 34,290.8 BTC)
- Matched Window Summary (Binance spot / OKX perp): 15m: px +0.20% / sCVD +45 / pCVD +185 | 1h: px +0.62% / sCVD -18 / pCVD +1,019 | 4h: px +1.36% / sCVD +593 / pCVD +2,790 | 24h: px +4.41% / sCVD +2,210 / pCVD +4,007
- Candle-Close Anomaly Monitor (CCAM 6m/24m/144m): 1H=ANOMALY_FLAGGED · 4H=ANOMALY_FLAGGED · 1D=ANOMALY_FLAGGED · EAC=OBSERVATORY_ONLY
- USDT/USD Peg Canary (OK): coinbase $0.99937 (-6.3 bps) · kraken $0.99941 (-5.9 bps)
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
