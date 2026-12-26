# PACK 125 · built 2026-12-26 05:45:13 UTC / 2026-12-26 13:45:13 SGT · navigator v1.3 · PARTIAL

## SOURCES
- structure 2026-12-26 04:00:00 UTC / 2026-12-26 12:00:00 SGT OK · spot_flow 2026-12-26 05:45:05 UTC / 2026-12-26 13:45:05 SGT OK · derivs 2026-12-26 05:45:05 UTC / 2026-12-26 13:45:05 SGT OK · onchain 2026-12-25 00:00:00 UTC / 2026-12-25 08:00:00 SGT OK · flows 2026-12-24 00:00:00 UTC / 2026-12-24 08:00:00 SGT OK · macro 2026-12-22 00:00:00 UTC / 2026-12-22 08:00:00 SGT OK · kote 2026-12-25 00:00:00 UTC / 2026-12-25 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)
- Gaps: none
- Operating state: NORMAL (EAC=RESOLVED) · CCAM coverage: 1H=NORMAL · 4H=ANOMALY_FLAGGED · 1D=NORMAL
- Status reasons: CALENDAR_WEEKEND_ROLLOVER(macro)

## 24H DELTA · trajectory vs. prior stored pack
- vs. stored pack 23.9h ago (2026-12-25 05:52:14 UTC / 2026-12-25 13:52:14 SGT): spot -1.43% · CB prem -9.0 → -8.6 bps · 24H Spot CVD +1,883 → -299 BTC · OKX funding +0.0003% → -0.0005% · OKX OI +402 BTC · DVOL -1.29 pts · wing skew -2.3 pts · L2 ±1% imb -37.1% → +12.3%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 473 1D / 442 4H / 1319 1H bars)
- Last closed 1D close: $49,907.12 · bar 2026-12-25 00:00:00 UTC / 2026-12-25 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $56,673.01 / $68,502.82 / $48,866.96
- Distance to SMA200 / EMA21 (1D close): -27.15% / +2.13% · live spot: -28.45% / +0.30%
- ATR14 (1D): $2,838.13 (5.69% of close) · ADX14 (1D): 35.1 · RSI14 (1D): 49.1
- Realised vol 30d (1D closes): 89.8% (100.0/100 of 1y)
- Momentum (DERIVED closed 1D/1W): 1D MACD(12,26,9) -2,344.3 / sig -3,532.2 / hist +1,187.9 · 1W (66w): RSI14 27.1 · MACD hist -3,536.3
- Stored-window drawdown (473d 1D bars): -60.45% vs peak $126,200 (2025-10-06) · trough since peak $40,833 (2026-12-05)
- Last closed 1D spot volume: 23,880 BTC (94% of prior 9D SMA 25,528 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$51,100 (2026-12-09), $48,745 (2026-12-13), $47,478 (2026-12-19)] · lows [$45,649 (2026-12-11), $42,507 (2026-12-16), $44,468 (2026-12-21)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $51,100.24 (2026-12-09) · lower $42,507.00 (2026-12-16) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $49,024.12 (bar 2026-12-26 00:00:00 UTC / 2026-12-26 08:00:00 SGT) · ATR14 $1,017.77 · ADX14 40.7 · RSI14 56.4
- Observed 4H range (20 closed bars): $45,424.73 – $50,704.68 · close pos 68% · live spot pos 68%
- Observed 4H range (60 closed bars / 10d): $42,507.00 – $50,704.68 · close pos 79% · live spot pos 79%
- Observed 4H swing pivots (last 60 closed bars): highs [$49,588, $49,965, $50,705] · lows [$44,468, $46,133, $49,126]
- Last closed 1H close: $49,087.78 (bar 2026-12-26 04:00:00 UTC / 2026-12-26 12:00:00 SGT) · ATR14 $443.77
- Rolling VWAP (DERIVED from closed 1H bars): 7D $47,408.23 (+3.54%) · 30D $49,043.19 (+0.09%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $47,478 (2026-12-19 08:00Z) $47,411.76 (+3.54%) · from 1D swing low $44,468 (2026-12-21 20:00Z) $47,848.08 (+2.59%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $46,850 · VAH $51,000 · VAL $42,500
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$45,050, $59,550] · LVN [$49,050, $50,650]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $47,150 · VAH $48,600 · VAL $44,700
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$45,250, $49,550] · LVN [$46,050]
- Volume Profile 24H (DERIVED hourly-bin approx, 24/24h closed 1H, $100 bins, 70% VA): POC $49,650 · VAH $50,300 · VAL $49,400
- POC Migration (24h rolling shift, DERIVED hourly-bin approx): 24H +$200 (+2 bins) · 7D $0 (+0 bins) · 30D $0 (+0 bins)
- Anchored Volume Profiles (DERIVED hourly-bin approx): swing_high_1d (165h, 100% cov): POC $47,150 / VA $44,700-$48,700 · swing_low_1d (105h, 100% cov): POC $49,450 / VA $46,900-$50,500
- Spot-Relative S/R Zones (DERIVED closed 1h/4h/1d/1w, width $111): above [$49,043-$49,126 (0.1%, 3src, untested), $49,277 (0.5%, 1src, crossing)] · inside [none] · below [$48,600 (0.8%, 1src, untested), $48,201 (1.7%, 1src, untested)]
- VP <-> S/R Confluence (<= $100, hourly-bin approx): VP30D LVN $49,050 (above, overlap) · VP24H VAL $49,400 (above, overlap) · VP7D VAH $48,600 (below, overlap) · VP7D HVN $49,550 (above, near)
- Priority Zone Test Evidence (closed 1H windows in JSON): above:$49,043-$49,126(untested,0b) · below:$48,600-$48,600(untested,0b)

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.09% @ 2026-12-26 05:45:05 UTC / 2026-12-26 13:45:05 SGT): binance $49,012.69 · coinbase $48,970.49 · kraken $48,970.90 · okx $49,012.20
- Coinbase premium (Coinbase USD vs binance USDT, live): -42.20 USD (-8.61 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -6.66 bps (24/24h closed 1H) · 7D avg -9.34 bps (167/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 1H -127 BTC · 4H -811 BTC · 24H -299 BTC · 7D -706 BTC · 30D -3,166 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 51.96% (net +938 BTC on 2026-12-25)
- Visible L2 Order-Book Depth (coinbase+okx+kraken+binance [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 683 vs ask 781 BTC (imbalance -6.7%) | ±1.0%: bid 1,330 vs ask 1,038 BTC (imbalance +12.3%) | ±2.0%: bid 1,717 vs ask 1,167 BTC (imbalance +19.1%)
- Largest visible resting levels within ±3%: bid $48,688 (150.2 BTC on binance) · ask $49,200 (105.6 BTC on binance)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC + CoinGlass
- Funding rate (8h): OKX -0.0005% forecast (ann -0.5%, last settled +0.0042%) · Deribit +0.0027% (ann +2.9%) · CoinGlass BTC-only avg +0.0014% (ann +1.6%) · CMC all-crypto avg (mcap >= $50M) +0.0033%
- OKX funding percentile: 15.9/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 34,458 BTC ($1.69B) · Deribit 13,477 BTC ($660.00M)
- Global BTC Futures OI (CoinGlass all-venues): $35.68B (24H -7.98% · OI/MCap 1Y pctl 60.0 · Fut/Spot vol 11.57x)
- Global 24H Venue Netflow (CoinGlass BTC): Spot +$132.4M · Futures -$402.4M · Taker Buy 49.7%
- OKX OI change (settled 4H marks): 4H -179 BTC (-0.52%) · 24H +684 BTC (+2.03%)
- Perp basis: OKX perp vs OKX spot -0.051% (perp $48,987.00) · Deribit perp vs index +0.013%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1H/1D bars): 1H +546 BTC · 4H -1,821 BTC · 24H +527 BTC · 7D +4,274 BTC · 30D -20,155 BTC
- OKX top-trader L/S account ratio (4H): 1.29 (56.2% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2026-12-26 05:45 UTC]): 62.22% (91.2/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -27.63 vol pts
- Deribit options (8JAN27 · 13.1 DTE, >=7 DTE target): ATM IV 58.4% · 25d approx skew (P $46,000 [OI 709] − C $53,000 [OI 264]): +4.6 vol pts · total option OI 317,128 contracts
- Deribit options positioning (DERIVED from live book summary): Put/Call OI ratio 0.783 · max pain $47,000 (8JAN27)
- Upcoming Deribit option expiries (next 14D OI contracts): 26DEC26 (0.1d): 2,613 · 1JAN27 (6.1d): 17,052 · 8JAN27 (13.1d): 6,546 | largest overall: 26MAR27 (90.1d, 90,673 contracts)
- Per-expiry Deribit summary (target vs largest kept separate): 26DEC26(0.1d): OI 2,613, P/C 0.56, MP $48,000 · 1JAN27(6.1d): OI 17,052, P/C 1.30, MP $47,000 · 8JAN27(13.1d): OI 6,546, P/C 0.63, MP $47,000 · 26MAR27(90.1d): OI 90,673, P/C 0.57, MP $55,000
- BTC-Only Liquidations 24H (CoinGlass all-venues): $190.1M (longs $74.4M / 39% · shorts $115.7M)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $288.9M (longs $122.7M / 42% · shorts $166.2M · 24H -19.4%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$50,460 · 24H longs cluster ~$47,856 · 7D magnet ~$40,810 · 48.1% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-25): $49,891.29 · 30d -17.2%
- MVRV (CoinMetrics, as of 2026-12-25): 1.009 · 30d -11.2%
- Realised price: $49,441.71 (DERIVED: 2026-12-25 CoinMetrics close $49,891.29 / MVRV 1.0091 — realised cap itself is not in free tier)
- Live spot / derived realised: 0.99x (-0.87%) (vs 2026-12-25 derived realised $49,441.71)
- Active addresses: 507,616 · 30d -28.4%
- Issuance to miners (USD): $19.5M · 30d -35.3%
- SOPR suite (Algoros own-node current-day snapshot, single ledger, as of 2026-12-26 05:20 UTC): SOPR 0.998 · aSOPR 0.996 · STH-SOPR 1.004 · LTH-SOPR 0.742
- STH Cost Basis / Realized Price (Algoros current-day snapshot, as of 2026-12-26 05:20 UTC): $57,114 (live spot -14.2% vs basis)
- MVRV Z-Score (Algoros current-day snapshot, as of 2026-12-26 05:20 UTC): 0.01
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-25): -3,851.22 BTC · 7D sum -110,229.11 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 6,088.55 BTC (2026-12-25) · Whale Ratio 0.302 (2026-12-25)
- Holder valuation (Kote Charts): NUPL 0.007 (2026-12-25) · Supply in Profit 54.8% (2026-12-26) · 2Y Realized Price $73,539 (2026-12-25)
- History in store: 424 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D +$281.7M (as of 2026-12-24) · 5D +$75.6M · 20D -$2.4B (20 trading days: 2026-11-27 to 2026-12-24, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $279.32B (as of 2026-12-26) · 7D +0.05% (+$145.96M) · 30D -0.89% (-$2.50B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-24): 5.03% · 5d +1.15%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-22): 2.86% · 5d +3.25%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-24): 106.06 · 5d +0.01%
- VIX (Yahoo, as of 2026-12-24): 14.82 · 5d -27.28%
- S&P 500 (Yahoo, as of 2026-12-24): 7,430.93 · 5d +3.26%
- Liquidity & Credit (FRED): US Net Liq $5,899.2B (DERIVED: WALCL−TGA−RRP) · WALCL $6,749.7B (2026-12-16) · TGA $849.7B (2026-12-16) · RRP $0.8B (2026-12-24) · ECB DFR 2.75% (2026-12-23) · HY OAS 3.55% (2026-12-23)
- Fed Policy & Inflation (FRED published actuals, no consensus): Fed target 4.00-4.25% (2026-12-25) · CPI YoY 3.73% (prior 4.08%, 2026-11-01) · Core PCE YoY 3.41% (2026-11-01)
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.50
- USD Macro Calendar (ForexFactory, WEEKEND_ROLLOVER): ending week complete; ForexFactory nextweek feed unavailable (404)
- Catalyst schedule (curated local Tier 1/2, shock=OFF): US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +319.7h) · US CPI (Dec 2026) (T1, 2027-01-13, +439.7h) · FOMC Rate Decision (T1, 2027-01-27, +781.2h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-26): 15/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52: Power-Law Gap -63.43% (Kote Charts, 2026-12-25) · BTC/Gold Z52 -1.17 (Kote Charts, 2026-12-25)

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
- Mempool backlog (mempool.space): 120,556 txs · 38.59 vMB · total fees 0.0565 BTC
- Mining & difficulty (mempool.space): hashrate 853.4 EH/s (30d -6.14%) · epoch 92.9% · est retarget -6.62% · 143 blocks left · avg block 643s
- Tip canary (L13, mempool.space vs blockstream.info): 981649 vs 981649 · MATCH

## 9 INTRADAY RISK, CCAM/EAC & MARKET CONDITIONS · F1–F11
- Rolling 24H Binance BTCUSDT (rolling_24h_live_ticker): $48,741.45 – $50,704.68 (chg -1.45% · vol 24,784.9 BTC)
- Matched Window Summary (Binance spot / OKX perp): 15m: px +0.08% / sCVD +10 / pCVD +56 | 1h: px +0.13% / sCVD -127 / pCVD +546 | 4h: px -1.66% / sCVD -811 / pCVD -1,821 | 24h: px -0.53% / sCVD -299 / pCVD +527
- Candle-Close Anomaly Monitor (CCAM 6m/24m/144m): 1H=NORMAL · 4H=ANOMALY_FLAGGED · 1D=NORMAL · EAC=RESOLVED
- USDT/USD Peg Canary (OK): coinbase $0.99918 (-8.2 bps) · kraken $0.99919 (-8.1 bps)
- Latest RSS Headlines (event time unknown; pub time in JSON): [CryptoSlate] XRP’s brutal year ends with a proposal to destroy $25 billion of Ripple’s h | [Cointelegraph] Lido operator Launchnodes to exit Ethereum validators following security br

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
