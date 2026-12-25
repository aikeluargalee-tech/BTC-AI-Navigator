# PACK 124 · built 2026-12-25 23:56:01 UTC / 2026-12-26 07:56:01 SGT · navigator v1.3 · PARTIAL

## SOURCES
- structure 2026-12-25 22:00:00 UTC / 2026-12-26 06:00:00 SGT OK · spot_flow 2026-12-25 23:55:51 UTC / 2026-12-26 07:55:51 SGT OK · derivs 2026-12-25 23:55:52 UTC / 2026-12-26 07:55:52 SGT OK · onchain 2026-12-24 00:00:00 UTC / 2026-12-24 08:00:00 SGT OK · flows 2026-12-24 00:00:00 UTC / 2026-12-24 08:00:00 SGT OK · macro 2026-12-22 00:00:00 UTC / 2026-12-22 08:00:00 SGT OK · kote 2026-12-24 00:00:00 UTC / 2026-12-24 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)
- Gaps: none
- Operating state: NORMAL (EAC=RESOLVED) · CCAM coverage: 1H=NORMAL · 4H=ANOMALY_FLAGGED · 1D=ANOMALY_FLAGGED
- Status reasons: CALENDAR_WEEKEND_ROLLOVER(macro)

## 24H DELTA · trajectory vs. prior stored pack
- vs. stored pack 24.5h ago (2026-12-24 23:27:01 UTC / 2026-12-25 07:27:01 SGT): spot +1.59% · CB prem -6.1 → -6.8 bps · 24H Spot CVD +1,513 → +1,080 BTC · OKX funding +0.0014% → +0.0041% · OKX OI +1,131 BTC · DVOL -4.07 pts · wing skew -0.2 pts · L2 ±1% imb +7.7% → +1.1%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 472 1D / 440 4H / 1313 1H bars)
- Last closed 1D close: $49,212.94 · bar 2026-12-24 00:00:00 UTC / 2026-12-24 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $57,196.63 / $68,568.71 / $48,762.95
- Distance to SMA200 / EMA21 (1D close): -28.23% / +0.92% · live spot: -27.23% / +2.33%
- ATR14 (1D): $2,933.01 (5.96% of close) · ADX14 (1D): 37.8 · RSI14 (1D): 47.3
- Realised vol 30d (1D closes): 89.8% (100.0/100 of 1y)
- Momentum (DERIVED closed 1D/1W): 1D MACD(12,26,9) -2,762.3 / sig -3,829.2 / hist +1,066.9 · 1W (66w): RSI14 27.1 · MACD hist -3,536.3
- Stored-window drawdown (472d 1D bars): -61.00% vs peak $126,200 (2025-10-06) · trough since peak $40,833 (2026-12-05)
- Last closed 1D spot volume: 30,220 BTC (112% of prior 9D SMA 26,967 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$51,100 (2026-12-09), $48,745 (2026-12-13), $47,478 (2026-12-19)] · lows [$45,649 (2026-12-11), $42,507 (2026-12-16), $44,468 (2026-12-21)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $51,100.24 (2026-12-09) · lower $42,507.00 (2026-12-16) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $49,462.01 (bar 2026-12-25 16:00:00 UTC / 2026-12-26 00:00:00 SGT) · ATR14 $996.09 · ADX14 39.1 · RSI14 61.4
- Observed 4H range (20 closed bars): $44,952.53 – $50,704.68 · close pos 78% · live spot pos 86%
- Observed 4H range (60 closed bars / 10d): $42,507.00 – $50,704.68 · close pos 85% · live spot pos 90%
- Observed 4H swing pivots (last 60 closed bars): highs [$49,588, $49,965, $50,705] · lows [$46,148, $44,468, $46,133]
- Last closed 1H close: $49,939.94 (bar 2026-12-25 22:00:00 UTC / 2026-12-26 06:00:00 SGT) · ATR14 $430.43
- Rolling VWAP (DERIVED from closed 1H bars): 7D $47,281.74 (+5.62%) · 30D $49,102.99 (+1.70%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $47,478 (2026-12-19 08:00Z) $47,328.19 (+5.52%) · from 1D swing low $44,468 (2026-12-21 20:00Z) $47,757.20 (+4.57%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $46,850 · VAH $51,200 · VAL $42,500
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$45,050, $59,550] · LVN [$49,050, $50,050]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $47,150 · VAH $48,400 · VAL $44,700
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$45,250, $49,450] · LVN [$46,050]
- Volume Profile 24H (DERIVED hourly-bin approx, 24/24h closed 1H, $100 bins, 70% VA): POC $49,450 · VAH $50,200 · VAL $49,200
- POC Migration (24h rolling shift, DERIVED hourly-bin approx): 24H +$1,000 (+10 bins) · 7D $0 (+0 bins) · 30D $0 (+0 bins)
- Anchored Volume Profiles (DERIVED hourly-bin approx): swing_high_1d (159h, 100% cov): POC $47,150 / VA $44,700-$48,500 · swing_low_1d (99h, 100% cov): POC $49,450 / VA $46,900-$50,500
- Spot-Relative S/R Zones (DERIVED closed 1h/4h/1d/1w, width $108): above [$49,965 (0.1%, 2src, crossing), $50,200 (0.6%, 1src, untested)] · inside [none] · below [$49,588 (0.6%, 1src, crossing), $49,450 (0.9%, 1src, untested)]
- VP <-> S/R Confluence (<= $100, hourly-bin approx): VP30D LVN $50,050 (above, near) · VP24H VAH $50,200 (above, overlap) · VP24H POC $49,450 (below, overlap) · VP7D HVN $49,450 (below, overlap)
- Priority Zone Test Evidence (closed 1H windows in JSON): above:$49,965-$49,965(crossing,4b) · below:$49,588-$49,588(crossing,5b)

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.08% @ 2026-12-25 23:55:51 UTC / 2026-12-26 07:55:51 SGT): binance $49,899.79 · coinbase $49,865.68 · kraken $49,861.00 · okx $49,896.70
- Coinbase premium (Coinbase USD vs binance USDT, live): -34.11 USD (-6.84 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -6.33 bps (24/24h closed 1H) · 7D avg -9.40 bps (167/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 1H +79 BTC · 4H +125 BTC · 24H +1,080 BTC · 7D +1,238 BTC · 30D -4,046 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 52.37% (net +1,431 BTC on 2026-12-24)
- Visible L2 Order-Book Depth (coinbase+okx+kraken+binance [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 669 vs ask 569 BTC (imbalance +8.1%) | ±1.0%: bid 879 vs ask 861 BTC (imbalance +1.1%) | ±2.0%: bid 1,103 vs ask 1,388 BTC (imbalance -11.5%)
- Largest visible resting levels within ±3%: bid $49,466 (55.5 BTC on coinbase) · ask $51,000 (186.6 BTC on binance)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC + CoinGlass
- Funding rate (8h): OKX +0.0041% forecast (ann +4.5%, last settled +0.0026%) · Deribit +0.0076% (ann +8.4%) · CoinGlass BTC-only avg +0.0032% (ann +3.5%) · CMC all-crypto avg (mcap >= $50M) +0.0037%
- OKX funding percentile: 49.6/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 34,514 BTC ($1.72B) · Deribit 13,241 BTC ($660.25M)
- Global BTC Futures OI (CoinGlass all-venues): $36.19B (24H -4.63% · OI/MCap 1Y pctl 58.0 · Fut/Spot vol 11.51x)
- Global 24H Venue Netflow (CoinGlass BTC): Spot +$243.2M · Futures +$474.3M · Taker Buy 50.4%
- OKX OI change (settled 4H marks): 4H -185 BTC (-0.53%) · 24H +922 BTC (+2.71%)
- Perp basis: OKX perp vs OKX spot -0.043% (perp $49,875.00) · Deribit perp vs index +0.029%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1H/1D bars): 1H -100 BTC · 4H +1,034 BTC · 24H +2,619 BTC · 7D +4,274 BTC · 30D -20,155 BTC
- OKX top-trader L/S account ratio (4H): 1.27 (56.0% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2026-12-25 23:55 UTC]): 59.17% (91.2/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -30.58 vol pts
- Deribit options (8JAN27 · 13.3 DTE, >=7 DTE target): ATM IV 55.2% · 25d approx skew (P $47,000 [OI 41] − C $54,000 [OI 67]): +5.5 vol pts · total option OI 315,738 contracts
- Deribit options positioning (DERIVED from live book summary): Put/Call OI ratio 0.781 · max pain $47,000 (8JAN27)
- Upcoming Deribit option expiries (next 14D OI contracts): 26DEC26 (0.3d): 2,461 · 1JAN27 (6.3d): 16,884 · 8JAN27 (13.3d): 6,487 | largest overall: 26MAR27 (90.3d, 90,666 contracts)
- Per-expiry Deribit summary (target vs largest kept separate): 26DEC26(0.3d): OI 2,461, P/C 0.61, MP $48,000 · 1JAN27(6.3d): OI 16,884, P/C 1.26, MP $47,000 · 8JAN27(13.3d): OI 6,486, P/C 0.63, MP $47,000 · 26MAR27(90.3d): OI 90,666, P/C 0.57, MP $55,000
- BTC-Only Liquidations 24H (CoinGlass all-venues): $171.5M (longs $48.5M / 28% · shorts $123.0M)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $259.9M (longs $84.7M / 33% · shorts $175.1M · 24H -27.4%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$50,529 · 24H longs cluster ~$48,805 · 7D magnet ~$40,810 · 52.2% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-24): $49,214.60 · 30d -17.7%
- MVRV (CoinMetrics, as of 2026-12-24): 0.995 · 30d -11.6%
- Realised price: $49,447.73 (DERIVED: 2026-12-24 CoinMetrics close $49,214.60 / MVRV 0.9953 — realised cap itself is not in free tier)
- Live spot / derived realised: 1.01x (+0.91%) (vs 2026-12-24 derived realised $49,447.73)
- Active addresses: 629,916 · 30d -7.4%
- Issuance to miners (USD): $19.2M · 30d -27.5%
- SOPR suite (Algoros own-node current-day snapshot, single ledger, as of 2026-12-25 21:58 UTC): SOPR 0.990 · aSOPR 0.976 · STH-SOPR 1.002 · LTH-SOPR 0.618
- STH Cost Basis / Realized Price (Algoros current-day snapshot, as of 2026-12-25 21:58 UTC): $57,110 (live spot -12.6% vs basis)
- MVRV Z-Score (Algoros current-day snapshot, as of 2026-12-25 21:58 UTC): -0.01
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
- Fed Policy & Inflation (FRED published actuals, no consensus): Fed target 4.00-4.25% (2026-12-25) · CPI YoY 3.73% (prior 4.08%, 2026-11-01) · Core PCE YoY 3.41% (2026-11-01)
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.50
- USD Macro Calendar (ForexFactory, WEEKEND_ROLLOVER): ending week complete; ForexFactory nextweek feed unavailable (404)
- Catalyst schedule (curated local Tier 1/2, shock=OFF): US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +325.6h) · US CPI (Dec 2026) (T1, 2027-01-13, +445.6h) · FOMC Rate Decision (T1, 2027-01-27, +787.1h)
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
- Mempool backlog (mempool.space): 71,916 txs · 33.38 vMB · total fees 0.0567 BTC
- Mining & difficulty (mempool.space): hashrate 844.9 EH/s (30d -22.28%) · epoch 91.1% · est retarget -6.84% · 180 blocks left · avg block 644s
- Tip canary (L13, mempool.space vs blockstream.info): 981612 vs 981612 · MATCH

## 9 INTRADAY RISK, CCAM/EAC & MARKET CONDITIONS · F1–F11
- Rolling 24H Binance BTCUSDT (rolling_24h_live_ticker): $49,100.00 – $50,704.68 (chg +1.19% · vol 23,904.6 BTC)
- Matched Window Summary (Binance spot / OKX perp): 15m: px +0.18% / sCVD +20 / pCVD +42 | 1h: px +0.23% / sCVD +79 / pCVD -100 | 4h: px +0.91% / sCVD +125 / pCVD +1,034 | 24h: px +1.80% / sCVD +1,080 / pCVD +2,619
- Candle-Close Anomaly Monitor (CCAM 6m/24m/144m): 1H=NORMAL · 4H=ANOMALY_FLAGGED · 1D=ANOMALY_FLAGGED · EAC=RESOLVED
- USDT/USD Peg Canary (OK): coinbase $0.99926 (-7.4 bps) · kraken $0.99922 (-7.8 bps)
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
