# PACK 155 · built 2027-01-02 18:17:43 UTC / 2027-01-03 02:17:43 SGT · navigator v1.3 · PARTIAL

## SOURCES
- structure 2027-01-02 17:00:00 UTC / 2027-01-03 01:00:00 SGT OK · spot_flow 2027-01-02 18:17:31 UTC / 2027-01-03 02:17:31 SGT OK · derivs 2027-01-02 18:17:32 UTC / 2027-01-03 02:17:32 SGT OK · onchain 2027-01-01 00:00:00 UTC / 2027-01-01 08:00:00 SGT OK · flows 2026-12-30 00:00:00 UTC / 2026-12-30 08:00:00 SGT OK · macro 2026-12-30 00:00:00 UTC / 2026-12-30 08:00:00 SGT OK · kote 2027-01-01 00:00:00 UTC / 2027-01-01 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)
- Gaps: none
- Operating state: NORMAL (EAC=RESOLVED) · CCAM coverage: 1H=NORMAL · 4H=ANOMALY_FLAGGED · 1D=ANOMALY_FLAGGED
- Status reasons: CALENDAR_WEEKEND_ROLLOVER(macro)

## PACK SNAPSHOT DELTA (19.6h window) · trajectory vs. prior stored pack
- vs. stored pack 19.6h ago (2027-01-01 22:41:41 UTC / 2027-01-02 06:41:41 SGT): spot -0.42% · CB prem -11.7 → -8.6 bps · 24H Spot CVD +51 → -2,244 BTC · OKX funding -0.0025% → -0.0010% · OKX OI +333 BTC · wing skew +3.0 pts · L2 ±1% imb +11.1% → +7.9%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 480 1D / 487 4H / 1500 1H bars)
- Last closed 1D close: $47,381.01 · bar 2027-01-01 00:00:00 UTC / 2027-01-01 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $53,098.78 / $67,980.38 / $48,863.33
- Distance to SMA200 / EMA21 (1D close): -30.30% / -3.03% · live spot: -30.07% / -2.70%
- ATR14 (1D): $2,539.31 (5.36% of close) · ADX14 (1D): 22.9 · RSI14 (1D): 42.9
- Realised vol 30d (1D closes): 92.0% (100.0/100 of 1y)
- Momentum (DERIVED closed 1D/1W): 1D MACD(12,26,9) -1,079.9 / sig -1,784.0 / hist +704.1 · 1W (67w): RSI14 31.1 · MACD hist -3,259.2
- Stored-window drawdown (480d 1D bars): -62.46% vs peak $126,200 (2025-10-06) · trough since peak $40,833 (2026-12-05)
- Last closed 1D spot volume: 17,102 BTC (79% of prior 9D SMA 21,598 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$48,745 (2026-12-13), $47,478 (2026-12-19), $50,705 (2026-12-25)] · lows [$42,507 (2026-12-16), $44,468 (2026-12-21), $47,676 (2026-12-28)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $50,704.68 (2026-12-25) · lower $42,507.00 (2026-12-16) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $46,929.09 (bar 2027-01-02 12:00:00 UTC / 2027-01-02 20:00:00 SGT) · ATR14 $853.99 · ADX14 23.6 · RSI14 35.0
- Observed 4H range (20 closed bars): $46,100.01 – $51,691.63 · close pos 15% · live spot pos 26%
- Observed 4H range (60 closed bars / 10d): $46,100.01 – $51,691.63 · close pos 15% · live spot pos 26%
- Observed 4H swing pivots (last 60 closed bars): highs [$49,300, $51,692, $49,657] · lows [$48,198, $48,874, $46,411]
- Last closed 1H close: $47,213.75 (bar 2027-01-02 17:00:00 UTC / 2027-01-03 01:00:00 SGT) · ATR14 $449.67
- Rolling VWAP (DERIVED from closed 1H bars): 7D $48,944.38 (-3.54%) · 30D $47,164.06 (+0.11%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $50,705 (2026-12-25 10:00Z) $49,038.28 (-3.72%) · from 1D swing low $47,676 (2026-12-28 07:00Z) $48,843.78 (-3.34%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $46,850 · VAH $50,000 · VAL $44,300
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$45,050, $49,350] · LVN [$48,950]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $49,150 · VAH $50,200 · VAL $47,900
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$47,050, $51,050] · LVN [none]
- Volume Profile 24H (DERIVED hourly-bin approx, 24/24h closed 1H, $100 bins, 70% VA): POC $47,050 · VAH $47,600 · VAL $46,600
- POC Migration (24h rolling shift, DERIVED hourly-bin approx): 24H -$2,200 (-22 bins) · 7D $0 (+0 bins) · 30D $0 (+0 bins)
- Anchored Volume Profiles (DERIVED hourly-bin approx): swing_high_1d (200h, 100% cov): POC $49,350 / VA $47,900-$50,100 · swing_low_1d (131h, 100% cov): POC $48,650 / VA $47,300-$50,200
- Spot-Relative S/R Zones (DERIVED closed 1h/4h/1d/1w, width $112): above [$47,600-$47,703 (0.1%, 4src, untested), $47,900 (0.8%, 1src, untested)] · inside [none] · below [$47,307-$47,406 (0.3%, 2src, crossing), $47,164 (0.8%, 1src, untested)]
- VP <-> S/R Confluence (<= $100, hourly-bin approx): VP24H VAH $47,600 (above, overlap) · VP7D VAL $47,900 (above, overlap) · VP24H POC $47,050 (below, overlap) · VP7D HVN $47,050 (below, overlap)
- Priority Zone Test Evidence (closed 1H windows in JSON): above:$47,600-$47,703(untested,0b) · below:$47,307-$47,406(crossing,4b)

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.09% @ 2027-01-02 18:17:31 UTC / 2027-01-03 02:17:31 SGT): binance $47,541.77 · coinbase $47,500.84 · kraken $47,506.00 · okx $47,541.20
- Coinbase premium (Coinbase USD vs binance USDT, live): -40.93 USD (-8.61 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -11.55 bps (24/24h closed 1H) · 7D avg -11.01 bps (168/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 1H +110 BTC · 4H -230 BTC · 24H -2,244 BTC · 7D -764 BTC · 30D -8,526 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 49.83% (net -60 BTC on 2027-01-01)
- Visible L2 Order-Book Depth (coinbase+okx+kraken+binance [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 855 vs ask 599 BTC (imbalance +17.6%) | ±1.0%: bid 1,138 vs ask 972 BTC (imbalance +7.9%) | ±2.0%: bid 1,294 vs ask 1,120 BTC (imbalance +7.2%)
- Largest visible resting levels within ±3%: bid $47,500 (168.6 BTC on kraken) · ask $47,884 (64.0 BTC on coinbase)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC + CoinGlass
- Funding rate (8h): OKX -0.0010% forecast (ann -1.1%, last settled +0.0022%) · Deribit 0.0000% (ann 0.0%) · CoinGlass BTC-only avg -0.0008% (ann -0.9%) · CMC all-crypto avg (mcap >= $50M) +0.0002%
- OKX funding percentile: 13.0/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 33,910 BTC ($1.61B) · Deribit 11,975 BTC ($568.80M)
- Global BTC Futures OI (CoinGlass all-venues): $33.78B (24H -2.97% · OI/MCap 1Y pctl 50.0 · Fut/Spot vol 14.53x)
- Global 24H Venue Netflow (CoinGlass BTC): Spot -$237.1M · Futures -$1.8B · Taker Buy 48.4%
- OKX OI change (settled 4H marks): 4H -1,108 BTC (-3.20%) · 24H -1,984 BTC (-5.59%)
- Perp basis: OKX perp vs OKX spot -0.059% (perp $47,513.00) · Deribit perp vs index +0.006%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1H/1D bars): 1H +1,554 BTC · 4H +908 BTC · 24H -5,308 BTC · 7D -4,278 BTC · 30D -10,209 BTC
- OKX top-trader L/S account ratio (4H): 1.68 (62.7% long accounts)
- Deribit options (15JAN27 · 12.6 DTE, >=7 DTE target): ATM IV 57.8% · 25d approx skew (P $44,000 [OI 135] − C $51,000 [OI 144]): +8.9 vol pts · total option OI 329,449 contracts
- Deribit options positioning (DERIVED from live book summary): Put/Call OI ratio 0.777 · max pain $50,000 (15JAN27)
- Upcoming Deribit option expiries (next 14D OI contracts): 3JAN27 (0.6d): 2,552 · 8JAN27 (5.6d): 13,162 · 15JAN27 (12.6d): 6,988 | largest overall: 26MAR27 (82.6d, 97,274 contracts)
- Per-expiry Deribit summary (target vs largest kept separate): 8JAN27(5.6d): OI 13,162, P/C 0.91, MP $49,000 · 15JAN27(12.6d): OI 6,988, P/C 0.84, MP $50,000 · 29JAN27(26.6d): OI 87,588, P/C 0.81, MP $52,000 · 26MAR27(82.6d): OI 97,274, P/C 0.56, MP $55,000
- BTC-Only Liquidations 24H (CoinGlass all-venues): $296.5M (longs $255.8M / 86% · shorts $40.7M)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $645.1M (longs $548.2M / 85% · shorts $97.0M · 24H +526.1%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$48,548 · 24H longs cluster ~$45,356 · 7D magnet ~$57,342 · 40.8% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2027-01-01): $47,262.62 · 30d -19.8%
- MVRV (CoinMetrics, as of 2027-01-01): 0.960 · 30d -14.0%
- Realised price: $49,248.39 (DERIVED: 2027-01-01 CoinMetrics close $47,262.62 / MVRV 0.9597 — realised cap itself is not in free tier)
- Live spot / derived realised: 0.97x (-3.47%) (vs 2027-01-01 derived realised $49,248.39)
- Active addresses: 522,360 · 30d -25.1%
- Issuance to miners (USD): $21.4M · 30d -20.3%
- SOPR suite (Algoros own-node current-day snapshot, single ledger, as of 2027-01-02 17:30 UTC): SOPR 0.993 · aSOPR 0.979 · STH-SOPR 0.996 · LTH-SOPR 0.693
- STH Cost Basis / Realized Price (Algoros current-day snapshot, as of 2027-01-02 17:30 UTC): $56,717 (live spot -16.2% vs basis)
- MVRV Z-Score (Algoros current-day snapshot, as of 2027-01-02 17:30 UTC): -0.06
- Exchange netflow (Kote Charts closed UTC, as of 2027-01-01): +4,033.77 BTC · 7D sum -50,416.47 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 12,687.22 BTC (2027-01-01) · Whale Ratio 0.297 (2027-01-01)
- Holder valuation (Kote Charts): NUPL -0.042 (2027-01-01) · Supply in Profit 50.1% (2027-01-02) · 2Y Realized Price $73,058 (2027-01-01)
- History in store: 431 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D +$51.0M (as of 2026-12-30) · 5D +$508.3M · 20D -$1.1B (20 trading days: 2026-12-02 to 2026-12-30, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $278.83B (as of 2027-01-02) · 7D -0.16% (-$444.02M) · 30D -0.67% (-$1.89B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-31): 5.20% · 5d +3.42%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-30): 2.90% · 5d +1.40%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-31): 107.44 · 5d +1.01%
- VIX (Yahoo, as of 2026-12-31): 17.69 · 5d +12.82%
- S&P 500 (Yahoo, as of 2026-12-31): 7,265.61 · 5d -1.53%
- Liquidity & Credit (FRED): US Net Liq $5,828.9B (DERIVED: WALCL−TGA−RRP) · WALCL $6,750.6B (2026-12-30) · TGA $899.4B (2026-12-30) · RRP $22.3B (2026-12-31) · ECB DFR 2.75% (2026-12-30) · HY OAS 3.56% (2026-12-30)
- Fed Policy & Inflation (FRED published actuals, no consensus): Fed target 4.00-4.25% (2027-01-02) · CPI YoY 3.73% (prior 4.08%, 2026-11-01) · Core PCE YoY 3.41% (2026-11-01)
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.47
- USD Macro Calendar (ForexFactory, WEEKEND_ROLLOVER): ending week complete; ForexFactory nextweek feed unavailable (404)
- Catalyst schedule (curated local Tier 1/2, shock=OFF): US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +139.2h) · US CPI (Dec 2026) (T1, 2027-01-13, +259.2h) · FOMC Rate Decision (T1, 2027-01-27, +600.7h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2027-01-02): 12/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52: Power-Law Gap -65.39% (Kote Charts, 2027-01-01) · BTC/Gold Z52 -1.33 (Kote Charts, 2027-01-01)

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
- Mempool backlog (mempool.space): 169,202 txs · 45.69 vMB · total fees 0.0630 BTC
- Mining & difficulty (mempool.space): hashrate 985.0 EH/s (30d -12.77%) · epoch 50.7% · est retarget +8.60% · 993 blocks left · avg block 553s
- Tip canary (L13, mempool.space vs blockstream.info): 982815 vs 982815 · MATCH

## 9 INTRADAY RISK, CCAM/EAC & MARKET CONDITIONS · F1–F11
- Rolling 24H Binance BTCUSDT (rolling_24h_live_ticker): $46,100.01 – $49,169.66 (chg -3.07% · vol 23,267.6 BTC)
- Matched Window Summary (Binance spot / OKX perp): 15m: px +0.54% / sCVD +42 / pCVD +323 | 1h: px +1.01% / sCVD +110 / pCVD +1,554 | 4h: px +0.67% / sCVD -230 / pCVD +908 | 24h: px -4.04% / sCVD -2,244 / pCVD -5,308
- Candle-Close Anomaly Monitor (CCAM 6m/24m/144m): 1H=NORMAL · 4H=ANOMALY_FLAGGED · 1D=ANOMALY_FLAGGED · EAC=RESOLVED
- USDT/USD Peg Canary (OK): coinbase $0.99907 (-9.3 bps) · kraken $0.99906 (-9.4 bps)
- Latest RSS Headlines (event time unknown; pub time in JSON): [Cointelegraph] AI meets crypto in 2027: Beyond the hype, where is the demand? | [Decrypt] Post-Quantum Crypto 101: What Every Holder Should Know Heading Into 2027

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
