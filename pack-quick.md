# PACK 132 · built 2026-12-27 12:52:43 UTC / 2026-12-27 20:52:43 SGT · navigator v1.3 · COMPLETE

## SOURCES
- structure 2026-12-27 11:00:00 UTC / 2026-12-27 19:00:00 SGT OK · spot_flow 2026-12-27 12:52:35 UTC / 2026-12-27 20:52:35 SGT OK · derivs 2026-12-27 12:52:36 UTC / 2026-12-27 20:52:36 SGT OK · onchain 2026-12-26 00:00:00 UTC / 2026-12-26 08:00:00 SGT OK · flows 2026-12-24 00:00:00 UTC / 2026-12-24 08:00:00 SGT OK · macro 2026-12-22 00:00:00 UTC / 2026-12-22 08:00:00 SGT OK · kote 2026-12-26 00:00:00 UTC / 2026-12-26 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)
- Gaps: none
- Operating state: OBSERVATORY_ONLY (EAC=OBSERVATORY_ONLY) · CCAM coverage: 1H=NORMAL · 4H=ANOMALY_FLAGGED · 1D=NORMAL

## 24H DELTA · trajectory vs. prior stored pack
- vs. stored pack 24.0h ago (2026-12-26 12:53:57 UTC / 2026-12-26 20:53:57 SGT): spot +1.21% · CB prem -9.0 → -5.7 bps · 24H Spot CVD -1,268 → +364 BTC · OKX funding +0.0002% → -0.0007% · OKX OI +413 BTC · DVOL +1.70 pts · wing skew -3.4 pts · L2 ±1% imb +0.8% → +22.9%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 474 1D / 450 4H / 1350 1H bars)
- Last closed 1D close: $49,345.75 · bar 2026-12-26 00:00:00 UTC / 2026-12-26 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $56,143.05 / $68,440.90 / $48,910.49
- Distance to SMA200 / EMA21 (1D close): -27.90% / +0.89% · live spot: -27.15% / +1.94%
- ATR14 (1D): $2,739.37 (5.55% of close) · ADX14 (1D): 32.8 · RSI14 (1D): 47.7
- Realised vol 30d (1D closes): 89.8% (99.7/100 of 1y)
- Momentum (DERIVED closed 1D/1W): 1D MACD(12,26,9) -2,034.8 / sig -3,232.7 / hist +1,197.8 · 1W (66w): RSI14 27.1 · MACD hist -3,536.3
- Stored-window drawdown (474d 1D bars): -60.90% vs peak $126,200 (2025-10-06) · trough since peak $40,833 (2026-12-05)
- Last closed 1D spot volume: 14,973 BTC (62% of prior 9D SMA 24,293 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$51,100 (2026-12-09), $48,745 (2026-12-13), $47,478 (2026-12-19)] · lows [$45,649 (2026-12-11), $42,507 (2026-12-16), $44,468 (2026-12-21)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $51,100.24 (2026-12-09) · lower $42,507.00 (2026-12-16) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $50,017.82 (bar 2026-12-27 08:00:00 UTC / 2026-12-27 16:00:00 SGT) · ATR14 $797.04 · ADX14 41.5 · RSI14 62.8
- Observed 4H range (20 closed bars): $47,132.78 – $50,704.68 · close pos 81% · live spot pos 76%
- Observed 4H range (60 closed bars / 10d): $43,817.80 – $50,704.68 · close pos 90% · live spot pos 88%
- Observed 4H swing pivots (last 60 closed bars): highs [$49,965, $50,705, $49,734] · lows [$49,126, $48,688, $48,967]
- Last closed 1H close: $50,017.82 (bar 2026-12-27 11:00:00 UTC / 2026-12-27 19:00:00 SGT) · ATR14 $292.26
- Rolling VWAP (DERIVED from closed 1H bars): 7D $47,633.44 (+5.01%) · 30D $48,810.65 (+2.47%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $47,478 (2026-12-19 08:00Z) $47,571.13 (+5.14%) · from 1D swing low $44,468 (2026-12-21 20:00Z) $48,009.99 (+4.18%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $46,850 · VAH $50,600 · VAL $42,500
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$45,050, $49,450] · LVN [$48,950]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $49,350 · VAH $50,500 · VAL $46,400
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$45,250, $47,150] · LVN [$47,750]
- Volume Profile 24H (DERIVED hourly-bin approx, 24/24h closed 1H, $100 bins, 70% VA): POC $49,350 · VAH $49,700 · VAL $49,200
- POC Migration (24h rolling shift, DERIVED hourly-bin approx): 24H -$100 (-1 bins) · 7D +$2,200 (+22 bins) · 30D $0 (+0 bins)
- Anchored Volume Profiles (DERIVED hourly-bin approx): swing_high_1d (196h, 100% cov): POC $49,350 / VA $46,400-$50,500 · swing_low_1d (136h, 100% cov): POC $49,350 / VA $47,000-$50,500
- Spot-Relative S/R Zones (DERIVED closed 1h/4h/1d/1w, width $73): above [$49,965 (0.2%, 1src, crossing), $50,143 (0.6%, 2src, crossing)] · inside [none] · below [$49,700-$49,734 (0.2%, 3src, untested), $49,555-$49,588 (0.5%, 2src, wick_rejection)]
- VP <-> S/R Confluence (<= $100, hourly-bin approx): VP24H VAH $49,700 (below, overlap) · VP30D HVN $49,450 (below, near) · VP30D HVN $49,450 (below, near) · VP24H POC $49,350 (below, overlap)
- Priority Zone Test Evidence (closed 1H windows in JSON): above:$49,965-$49,965(crossing,4b) · below:$49,700-$49,734(untested,0b)

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.09% @ 2026-12-27 12:52:35 UTC / 2026-12-27 20:52:35 SGT): binance $49,859.26 · coinbase $49,830.76 · kraken $49,821.30 · okx $49,864.60
- Coinbase premium (Coinbase USD vs binance USDT, live): -28.50 USD (-5.72 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -8.46 bps (24/24h closed 1H) · 7D avg -9.60 bps (168/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 1H +84 BTC · 4H +87 BTC · 24H +364 BTC · 7D -820 BTC · 30D -4,956 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 47.42% (net -772 BTC on 2026-12-26)
- Visible L2 Order-Book Depth (coinbase+okx+kraken+binance [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 1,248 vs ask 645 BTC (imbalance +31.9%) | ±1.0%: bid 1,486 vs ask 931 BTC (imbalance +22.9%) | ±2.0%: bid 1,735 vs ask 1,267 BTC (imbalance +15.6%)
- Largest visible resting levels within ±3%: bid $49,600 (542.7 BTC on coinbase) · ask $51,000 (176.7 BTC on binance)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC + CoinGlass
- Funding rate (8h): OKX -0.0007% forecast (ann -0.7%, last settled +0.0035%) · Deribit +0.0023% (ann +2.5%) · CoinGlass BTC-only avg +0.0009% (ann +1.0%) · CMC all-crypto avg (mcap >= $50M) +0.0027%
- OKX funding percentile: 13.7/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 35,295 BTC ($1.76B) · Deribit 13,205 BTC ($658.00M)
- Global BTC Futures OI (CoinGlass all-venues): $36.61B (24H +3.12% · OI/MCap 1Y pctl 64.0 · Fut/Spot vol 14.03x)
- Global 24H Venue Netflow (CoinGlass BTC): Spot +$52.6M · Futures +$221.3M · Taker Buy 50.4%
- OKX OI change (settled 4H marks): 4H +228 BTC (+0.65%) · 24H +382 BTC (+1.10%)
- Perp basis: OKX perp vs OKX spot -0.064% (perp $49,833.00) · Deribit perp vs index +0.035%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1H/1D bars): 1H +1,063 BTC · 4H +653 BTC · 24H +1,691 BTC · 7D +2,503 BTC · 30D -23,899 BTC
- OKX top-trader L/S account ratio (4H): 1.25 (55.5% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2026-12-27 12:52 UTC]): 62.60% (91.2/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -27.21 vol pts
- Deribit options (8JAN27 · 11.8 DTE, >=7 DTE target): ATM IV 59.6% · 25d approx skew (P $47,000 [OI 59] − C $54,000 [OI 70]): +2.3 vol pts · total option OI 314,707 contracts
- Deribit options positioning (DERIVED from live book summary): Put/Call OI ratio 0.788 · max pain $47,000 (8JAN27)
- Upcoming Deribit option expiries (next 14D OI contracts): 28DEC26 (0.8d): 2,414 · 1JAN27 (4.8d): 17,465 · 8JAN27 (11.8d): 6,717 | largest overall: 26MAR27 (88.8d, 90,624 contracts)
- Per-expiry Deribit summary (target vs largest kept separate): 28DEC26(0.8d): OI 2,414, P/C 1.07, MP $49,500 · 1JAN27(4.8d): OI 17,465, P/C 1.33, MP $47,000 · 8JAN27(11.8d): OI 6,717, P/C 0.64, MP $47,000 · 26MAR27(88.8d): OI 90,624, P/C 0.56, MP $55,000
- BTC-Only Liquidations 24H (CoinGlass all-venues): $33.3M (longs $8.7M / 26% · shorts $24.6M)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $73.6M (longs $28.7M / 39% · shorts $44.9M · 24H -56.2%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$50,522 · 24H longs cluster ~$47,996 · 7D magnet ~$40,810 · 52.7% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-26): $49,267.26 · 30d -18.5%
- MVRV (CoinMetrics, as of 2026-12-26): 0.997 · 30d -12.5%
- Realised price: $49,435.01 (DERIVED: 2026-12-26 CoinMetrics close $49,267.26 / MVRV 0.9966 — realised cap itself is not in free tier)
- Live spot / derived realised: 1.01x (+0.86%) (vs 2026-12-26 derived realised $49,435.01)
- Active addresses: 518,072 · 30d -22.1%
- Issuance to miners (USD): $22.2M · 30d -13.0%
- SOPR suite (Algoros own-node current-day snapshot, single ledger, as of 2026-12-27 07:55 UTC): SOPR 0.996 · aSOPR 0.987 · STH-SOPR 0.997 · LTH-SOPR 0.841
- STH Cost Basis / Realized Price (Algoros current-day snapshot, as of 2026-12-27 07:55 UTC): $57,089 (live spot -12.7% vs basis)
- MVRV Z-Score (Algoros current-day snapshot, as of 2026-12-27 07:55 UTC): -0.01
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-26): +436.75 BTC · 7D sum -105,216.64 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 3,605.11 BTC (2026-12-26) · Whale Ratio 0.372 (2026-12-26)
- Holder valuation (Kote Charts): NUPL -0.004 (2026-12-26) · Supply in Profit 54.2% (2026-12-27) · 2Y Realized Price $73,512 (2026-12-26)
- History in store: 425 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D +$281.7M (as of 2026-12-24) · 5D +$75.6M · 20D -$2.4B (20 trading days: 2026-11-27 to 2026-12-24, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $279.45B (as of 2026-12-27) · 7D +0.02% (+$69.25M) · 30D -0.72% (-$2.03B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-24): 5.03% · 5d +1.15%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-22): 2.86% · 5d +3.25%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-24): 106.06 · 5d +0.01%
- VIX (Yahoo, as of 2026-12-24): 14.82 · 5d -27.28%
- S&P 500 (Yahoo, as of 2026-12-24): 7,430.93 · 5d +3.26%
- Liquidity & Credit (FRED): US Net Liq $5,899.2B (DERIVED: WALCL−TGA−RRP) · WALCL $6,749.7B (2026-12-16) · TGA $849.7B (2026-12-16) · RRP $0.8B (2026-12-24) · ECB DFR 2.75% (2026-12-23) · HY OAS 3.55% (2026-12-23)
- Fed Policy & Inflation (FRED published actuals, no consensus): Fed target 4.00-4.25% (2026-12-26) · CPI YoY 3.73% (prior 4.08%, 2026-11-01) · Core PCE YoY 3.41% (2026-11-01)
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.50
- USD Macro Calendar (ForexFactory, OK): next High: FOMC Meeting Minutes (2026-12-30 19:00 UTC, in 78.1h) · upcoming High/Med: 1
- Catalyst schedule (curated local Tier 1/2, shock=OFF): US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +288.6h) · US CPI (Dec 2026) (T1, 2027-01-13, +408.6h) · FOMC Rate Decision (T1, 2027-01-27, +750.1h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-27): 16/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52: Power-Law Gap -63.86% (Kote Charts, 2026-12-26) · BTC/Gold Z52 -1.23 (Kote Charts, 2026-12-26)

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
- Mempool backlog (mempool.space): 179,400 txs · 45.78 vMB · total fees 0.0610 BTC
- Mining & difficulty (mempool.space): hashrate 867.2 EH/s (30d -1.91%) · epoch 2.2% · est retarget -1.96% · 1972 blocks left · avg block 633s
- Tip canary (L13, mempool.space vs blockstream.info): 981836 vs 981836 · MATCH

## 9 INTRADAY RISK, CCAM/EAC & MARKET CONDITIONS · F1–F11
- Rolling 24H Binance BTCUSDT (rolling_24h_live_ticker): $48,966.67 – $50,228.04 (chg +1.24% · vol 10,356.4 BTC)
- Matched Window Summary (Binance spot / OKX perp): 15m: px +0.24% / sCVD -3 / pCVD +82 | 1h: px +0.46% / sCVD +84 / pCVD +1,063 | 4h: px +0.82% / sCVD +87 / pCVD +653 | 24h: px +1.49% / sCVD +364 / pCVD +1,691
- Candle-Close Anomaly Monitor (CCAM 6m/24m/144m): 1H=NORMAL · 4H=ANOMALY_FLAGGED · 1D=NORMAL · EAC=OBSERVATORY_ONLY
- USDT/USD Peg Canary (OK): coinbase $0.99923 (-7.7 bps) · kraken $0.99916 (-8.4 bps)
- Latest RSS Headlines (event time unknown; pub time in JSON): [CryptoSlate] Lido is moving 259,596 ETH after a security incident. Who covers missed rew | [Cointelegraph] Bitcoin’s government adoption came with a hefty price tag in 2026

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
