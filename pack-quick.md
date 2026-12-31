# PACK 148 · built 2026-12-31 10:41:55 UTC / 2026-12-31 18:41:55 SGT · navigator v1.3 · PARTIAL

## SOURCES
- structure 2026-12-31 09:00:00 UTC / 2026-12-31 17:00:00 SGT OK · spot_flow 2026-12-31 10:41:44 UTC / 2026-12-31 18:41:44 SGT OK · derivs 2026-12-31 10:41:45 UTC / 2026-12-31 18:41:45 SGT OK · onchain 2026-12-30 00:00:00 UTC / 2026-12-30 08:00:00 SGT OK · flows 2026-12-30 00:00:00 UTC / 2026-12-30 08:00:00 SGT OK · macro 2026-12-29 00:00:00 UTC / 2026-12-29 08:00:00 SGT OK · kote 2026-12-30 00:00:00 UTC / 2026-12-30 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)
- Gaps: none
- Operating state: NORMAL (EAC=RESOLVED) · CCAM coverage: 1H=NORMAL · 4H=NORMAL · 1D=ANOMALY_FLAGGED
- Status reasons: CALENDAR_WEEKEND_ROLLOVER(macro)

## PACK SNAPSHOT DELTA (21.9h window) · trajectory vs. prior stored pack
- vs. stored pack 21.9h ago (2026-12-30 12:48:35 UTC / 2026-12-30 20:48:35 SGT): spot +4.80% · CB prem -10.3 → -14.6 bps · 24H Spot CVD -190 → +1,656 BTC · OKX funding +0.0021% → +0.0038% · OKX OI +2,142 BTC · DVOL -0.50 pts · wing skew -4.1 pts · L2 ±1% imb -9.6% → -2.9%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 478 1D / 473 4H / 1444 1H bars)
- Last closed 1D close: $49,999.98 · bar 2026-12-30 00:00:00 UTC / 2026-12-30 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $54,073.01 / $68,156.93 / $48,974.43
- Distance to SMA200 / EMA21 (1D close): -26.64% / +2.09% · live spot: -25.11% / +4.22%
- ATR14 (1D): $2,509.93 (5.02% of close) · ADX14 (1D): 25.6 · RSI14 (1D): 50.3
- Realised vol 30d (1D closes): 91.2% (100.0/100 of 1y)
- Momentum (DERIVED closed 1D/1W): 1D MACD(12,26,9) -1,218.6 / sig -2,185.6 / hist +966.9 · 1W (67w): RSI14 31.1 · MACD hist -3,259.2
- Stored-window drawdown (478d 1D bars): -60.38% vs peak $126,200 (2025-10-06) · trough since peak $40,833 (2026-12-05)
- Last closed 1D spot volume: 21,463 BTC (97% of prior 9D SMA 22,121 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$48,745 (2026-12-13), $47,478 (2026-12-19), $50,705 (2026-12-25)] · lows [$42,507 (2026-12-16), $44,468 (2026-12-21), $47,676 (2026-12-28)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $50,704.68 (2026-12-25) · lower $42,507.00 (2026-12-16) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $51,264.68 (bar 2026-12-31 04:00:00 UTC / 2026-12-31 12:00:00 SGT) · ATR14 $870.02 · ADX14 21.4 · RSI14 68.9
- Observed 4H range (20 closed bars): $47,676.34 – $51,691.63 · close pos 89% · live spot pos 84%
- Observed 4H range (60 closed bars / 10d): $44,468.00 – $51,691.63 · close pos 94% · live spot pos 91%
- Observed 4H swing pivots (last 60 closed bars): highs [$49,734, $50,419, $49,300] · lows [$47,736, $47,703, $48,198]
- Last closed 1H close: $50,898.14 (bar 2026-12-31 09:00:00 UTC / 2026-12-31 17:00:00 SGT) · ATR14 $481.74
- Rolling VWAP (DERIVED from closed 1H bars): 7D $49,255.52 (+3.33%) · 30D $48,117.95 (+5.78%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $50,705 (2026-12-25 10:00Z) $49,259.50 (+3.33%) · from 1D swing low $47,676 (2026-12-28 07:00Z) $49,085.37 (+3.69%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $46,850 · VAH $50,000 · VAL $43,100
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$45,050, $49,450] · LVN [$49,150]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $48,650 · VAH $49,900 · VAL $48,200
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$51,050] · LVN [none]
- Volume Profile 24H (DERIVED hourly-bin approx, 24/24h closed 1H, $100 bins, 70% VA): POC $51,150 · VAH $51,700 · VAL $48,900
- POC Migration (24h rolling shift, DERIVED hourly-bin approx): 24H +$3,000 (+30 bins) · 7D -$800 (-8 bins) · 30D $0 (+0 bins)
- Anchored Volume Profiles (DERIVED hourly-bin approx): swing_high_1d (144h, 100% cov): POC $48,650 / VA $48,100-$49,900 · swing_low_1d (75h, 100% cov): POC $48,650 / VA $47,900-$49,200
- Spot-Relative S/R Zones (DERIVED closed 1h/4h/1d/1w, width $120): above [$51,100-$51,150 (0.1%, 2src, untested), $51,475 (0.8%, 1src, untested)] · inside [none] · below [$50,705 (0.7%, 3src, crossing), $50,419 (1.2%, 1src, crossing)]
- VP <-> S/R Confluence (<= $100, hourly-bin approx): VP7D HVN $51,050 (above, near) · VP24H POC $51,150 (above, overlap) · VP24H VAH $51,700 (above, overlap) · VP30D VAH $50,000 (below, overlap)
- Priority Zone Test Evidence (closed 1H windows in JSON): above:$51,100-$51,150(untested,0b) · below:$50,705-$50,705(crossing,4b)

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.15% @ 2026-12-31 10:41:44 UTC / 2026-12-31 18:41:44 SGT): binance $51,039.83 · coinbase $50,965.34 · kraken $50,975.10 · okx $51,040.30
- Coinbase premium (Coinbase USD vs binance USDT, live): -74.49 USD (-14.59 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -11.69 bps (24/24h closed 1H) · 7D avg -9.19 bps (168/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 1H +139 BTC · 4H +135 BTC · 24H +1,656 BTC · 7D +1,918 BTC · 30D -5,462 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 51.95% (net +838 BTC on 2026-12-30)
- Visible L2 Order-Book Depth (coinbase+okx+kraken+binance [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 497 vs ask 507 BTC (imbalance -1.1%) | ±1.0%: bid 707 vs ask 749 BTC (imbalance -2.9%) | ±2.0%: bid 912 vs ask 1,357 BTC (imbalance -19.6%)
- Largest visible resting levels within ±3%: bid $50,846 (39.3 BTC on kraken) · ask $52,000 (62.3 BTC on binance)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC + CoinGlass
- Funding rate (8h): OKX +0.0038% forecast (ann +4.2%, last settled +0.0017%) · Deribit +0.0146% (ann +16.0%) · CoinGlass BTC-only avg +0.0074% (ann +8.1%) · CMC all-crypto avg (mcap >= $50M) -0.0085%
- OKX funding percentile: 47.4/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 35,597 BTC ($1.82B) · Deribit 11,300 BTC ($576.02M)
- Global BTC Futures OI (CoinGlass all-venues): $36.31B (24H +3.98% · OI/MCap 1Y pctl 52.0 · Fut/Spot vol 12.30x)
- Global 24H Venue Netflow (CoinGlass BTC): Spot +$248.3M · Futures +$736.6M · Taker Buy 50.5%
- OKX OI change (settled 4H marks): 4H +1,429 BTC (+4.18%) · 24H +2,224 BTC (+6.67%)
- Perp basis: OKX perp vs OKX spot -0.043% (perp $51,015.70) · Deribit perp vs index +0.030%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1H/1D bars): 1H +366 BTC · 4H -521 BTC · 24H +3,569 BTC · 7D +3,627 BTC · 30D -18,267 BTC
- OKX top-trader L/S account ratio (4H): 1.16 (53.7% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2026-12-31 10:41 UTC]): 58.94% (88.8/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -32.23 vol pts
- Deribit options (8JAN27 · 7.9 DTE, >=7 DTE target): ATM IV 56.8% · 25d approx skew (P $48,000 [OI 332] − C $54,000 [OI 225]): 0.0 vol pts · total option OI 329,275 contracts
- Deribit options positioning (DERIVED from live book summary): Put/Call OI ratio 0.799 · max pain $48,000 (8JAN27)
- Upcoming Deribit option expiries (next 14D OI contracts): 1JAN27 (0.9d): 17,853 · 2JAN27 (1.9d): 968 · 8JAN27 (7.9d): 10,052 | largest overall: 26MAR27 (84.9d, 94,940 contracts)
- Per-expiry Deribit summary (target vs largest kept separate): 1JAN27(0.9d): OI 17,853, P/C 1.33, MP $48,000 · 8JAN27(7.9d): OI 10,052, P/C 0.70, MP $48,000 · 29JAN27(28.9d): OI 86,915, P/C 0.84, MP $52,000 · 26MAR27(84.9d): OI 94,940, P/C 0.56, MP $55,000
- BTC-Only Liquidations 24H (CoinGlass all-venues): $413.5M (longs $75.5M / 18% · shorts $338.0M)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $849.3M (longs $278.0M / 33% · shorts $571.3M · 24H +232.0%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$52,200 · 24H longs cluster ~$49,808 · 7D magnet ~$59,351 · 48.4% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-30): $49,853.65 · 30d -16.3%
- MVRV (CoinMetrics, as of 2026-12-30): 1.011 · 30d -10.2%
- Realised price: $49,294.58 (DERIVED: 2026-12-30 CoinMetrics close $49,853.65 / MVRV 1.0113 — realised cap itself is not in free tier)
- Live spot / derived realised: 1.04x (+3.54%) (vs 2026-12-30 derived realised $49,294.58)
- Active addresses: 671,128 · 30d -6.0%
- Issuance to miners (USD): $24.5M · 30d +3.4%
- SOPR suite (Algoros own-node current-day snapshot, single ledger, as of 2026-12-31 02:08 UTC): SOPR 0.992 · aSOPR 0.977 · STH-SOPR 0.997 · LTH-SOPR 0.769
- STH Cost Basis / Realized Price (Algoros current-day snapshot, as of 2026-12-31 02:08 UTC): $56,779 (live spot -10.1% vs basis)
- MVRV Z-Score (Algoros current-day snapshot, as of 2026-12-31 02:08 UTC): 0.02
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-30): -3,267.46 BTC · 7D sum -65,929.95 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 13,673.39 BTC (2026-12-30) · Whale Ratio 0.317 (2026-12-30)
- Holder valuation (Kote Charts): NUPL 0.012 (2026-12-30) · Supply in Profit 55.6% (2026-12-31) · 2Y Realized Price $73,194 (2026-12-30)
- History in store: 429 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D +$51.0M (as of 2026-12-30) · 5D +$508.3M · 20D -$1.1B (20 trading days: 2026-12-02 to 2026-12-30, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $279.09B (as of 2026-12-31) · 7D +0.18% (+$493.00M) · 30D -0.26% (-$736.56M)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-30): 5.06% · 5d +0.90%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-29): 2.89% · 5d +0.70%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-31, provisional intraday): 107.01 · 5d +0.61%
- VIX (Yahoo, as of 2026-12-31, provisional intraday): 17.70 · 5d +12.88%
- S&P 500 (Yahoo, as of 2026-12-30): 7,331.44 · 5d +0.18%
- Liquidity & Credit (FRED): US Net Liq $5,857.1B (DERIVED: WALCL−TGA−RRP) · WALCL $6,758.1B (2026-12-23) · TGA $900.4B (2026-12-23) · RRP $0.6B (2026-12-30) · ECB DFR 2.75% (2026-12-30) · HY OAS 3.51% (2026-12-29)
- Fed Policy & Inflation (FRED published actuals, no consensus): Fed target 4.00-4.25% (2026-12-30) · CPI YoY 3.73% (prior 4.08%, 2026-11-01) · Core PCE YoY 3.41% (2026-11-01)
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.47
- USD Macro Calendar (ForexFactory, WEEKEND_ROLLOVER): ending week complete; ForexFactory nextweek feed unavailable (404)
- Catalyst schedule (curated local Tier 1/2, shock=OFF): US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +194.8h) · US CPI (Dec 2026) (T1, 2027-01-13, +314.8h) · FOMC Rate Decision (T1, 2027-01-27, +656.3h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-31): 19/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52: Power-Law Gap -63.45% (Kote Charts, 2026-12-30) · BTC/Gold Z52 -0.93 (Kote Charts, 2026-12-30)

## 7 COMPARABILITY & METHODOLOGY
- Closed-bar convention: all kline-derived technicals, VWAP, Volume Profile, Spot CVD, and pivot highs/lows use CLOSED UTC bars only; live tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots.
- Volume Profile approximation: DERIVED by spreading each closed 1H bar's volume uniformly across its high–low $100 bins with a single-bin greedy 70% Value Area (may differ slightly from exchange/1m profiles).
- RV30 & Valuation methods (B5): RV30 uses annualised sample stdev of 30 daily log returns (sqrt(365), %); percentile spans up to 365 rolling 1D windows; MVRV-Z uses Algoros own-node; Power-Law deviation uses Kote Charts closed UTC; drawdown scope equals stored 1D history only.
- Order book vs liquidations: Section 2 L2 depth reflects visible resting exchange orders; Section 3 liquidation clusters are CoinMarketCap model ESTIMATES — never conflate them.
- On-chain price vs venue spot: CoinMetrics daily series settles ~T-1 day; never treat CoinMetrics vs live spot as a venue premium.
- On-chain ledger separation: CoinMetrics, Algoros, and Kote Charts (kotecharts.com, non-commercial attribution) are independent indexers with distinct cohort rules — never blend thresholds across vendors.
- Macro dates: Yahoo Finance reflects latest/current US market session (provisional while market is open); FRED DFII10 (real yield) carries FRED's natural 1-2 business-day publication lag.

## 8 NETWORK & PLUMBING · mempool.space + blockstream.info
- Priority fees (mempool.space, sat/vB): fast 3 · 30m 1 · 1h 1 · economy 1 · min 1
- Mempool backlog (mempool.space): 186,060 txs · 48.09 vMB · total fees 0.0940 BTC
- Mining & difficulty (mempool.space): hashrate 924.6 EH/s (30d +7.02%) · epoch 31.6% · est retarget +4.54% · 1380 blocks left · avg block 575s
- Tip canary (L13, mempool.space vs blockstream.info): 982428 vs 982428 · MATCH

## 9 INTRADAY RISK, CCAM/EAC & MARKET CONDITIONS · F1–F11
- Rolling 24H Binance BTCUSDT (rolling_24h_live_ticker): $48,198.09 – $51,691.63 (chg +4.96% · vol 27,254.1 BTC)
- Matched Window Summary (Binance spot / OKX perp): 15m: px -0.33% / sCVD +59 / pCVD -84 | 1h: px -0.21% / sCVD +139 / pCVD +366 | 4h: px -1.01% / sCVD +135 / pCVD -521 | 24h: px +4.61% / sCVD +1,656 / pCVD +3,569
- Candle-Close Anomaly Monitor (CCAM 6m/24m/144m): 1H=NORMAL · 4H=NORMAL · 1D=ANOMALY_FLAGGED · EAC=RESOLVED
- USDT/USD Peg Canary (OK): coinbase $0.99869 (-13.1 bps) · kraken $0.99866 (-13.4 bps)
- Latest RSS Headlines (event time unknown; pub time in JSON): [Cointelegraph] Bitcoin active addresses fall 11% in a week to lowest since 2019 | [Cointelegraph] Bitcoin ETFs draw $53M in inflows on penultimate trading day of 2026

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
