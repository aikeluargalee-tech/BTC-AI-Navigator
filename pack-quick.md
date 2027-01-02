# PACK 154 · built 2027-01-02 11:27:01 UTC / 2027-01-02 19:27:01 SGT · navigator v1.3 · COMPLETE

## SOURCES
- structure 2027-01-02 10:00:00 UTC / 2027-01-02 18:00:00 SGT OK · spot_flow 2027-01-02 11:23:48 UTC / 2027-01-02 19:23:48 SGT OK · derivs 2027-01-02 11:23:49 UTC / 2027-01-02 19:23:49 SGT OK · onchain 2027-01-01 00:00:00 UTC / 2027-01-01 08:00:00 SGT OK · flows 2026-12-30 00:00:00 UTC / 2026-12-30 08:00:00 SGT OK · macro 2026-12-30 00:00:00 UTC / 2026-12-30 08:00:00 SGT OK · kote 2027-01-01 00:00:00 UTC / 2027-01-01 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)
- Gaps: none
- Operating state: NORMAL (EAC=RESOLVED) · CCAM coverage: 1H=NORMAL · 4H=NORMAL · 1D=ANOMALY_FLAGGED

## PACK SNAPSHOT DELTA (27.3h window) · trajectory vs. prior stored pack
- vs. stored pack 27.3h ago (2027-01-01 08:10:20 UTC / 2027-01-01 16:10:20 SGT): spot -4.41% · CB prem -13.4 → -10.4 bps · 24H Spot CVD +771 → -1,701 BTC · OKX funding +0.0030% → +0.0014% · OKX OI -231 BTC · DVOL +3.53 pts · wing skew +2.1 pts · L2 ±1% imb +20.2% → +13.5%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 480 1D / 485 4H / 1493 1H bars)
- Last closed 1D close: $47,381.01 · bar 2027-01-01 00:00:00 UTC / 2027-01-01 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $53,098.78 / $67,980.38 / $48,863.33
- Distance to SMA200 / EMA21 (1D close): -30.30% / -3.03% · live spot: -30.54% / -3.37%
- ATR14 (1D): $2,539.31 (5.36% of close) · ADX14 (1D): 22.9 · RSI14 (1D): 42.9
- Realised vol 30d (1D closes): 92.0% (100.0/100 of 1y)
- Momentum (DERIVED closed 1D/1W): 1D MACD(12,26,9) -1,079.9 / sig -1,784.0 / hist +704.1 · 1W (67w): RSI14 31.1 · MACD hist -3,259.2
- Stored-window drawdown (480d 1D bars): -62.46% vs peak $126,200 (2025-10-06) · trough since peak $40,833 (2026-12-05)
- Last closed 1D spot volume: 17,102 BTC (79% of prior 9D SMA 21,598 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$48,745 (2026-12-13), $47,478 (2026-12-19), $50,705 (2026-12-25)] · lows [$42,507 (2026-12-16), $44,468 (2026-12-21), $47,676 (2026-12-28)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $50,704.68 (2026-12-25) · lower $42,507.00 (2026-12-16) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $46,784.56 (bar 2027-01-02 04:00:00 UTC / 2027-01-02 12:00:00 SGT) · ATR14 $852.76 · ADX14 20.3 · RSI14 32.2
- Observed 4H range (20 closed bars): $46,411.19 – $51,691.63 · close pos 7% · live spot pos 15%
- Observed 4H range (60 closed bars / 10d): $46,132.61 – $51,691.63 · close pos 12% · live spot pos 20%
- Observed 4H swing pivots (last 60 closed bars): highs [$49,300, $51,692, $49,657] · lows [$47,703, $48,198, $48,874]
- Last closed 1H close: $47,174.86 (bar 2027-01-02 10:00:00 UTC / 2027-01-02 18:00:00 SGT) · ATR14 $385.62
- Rolling VWAP (DERIVED from closed 1H bars): 7D $49,045.03 (-3.81%) · 30D $47,427.47 (-0.53%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $50,705 (2026-12-25 10:00Z) $49,121.99 (-3.96%) · from 1D swing low $47,676 (2026-12-28 07:00Z) $48,953.13 (-3.63%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $46,850 · VAH $50,000 · VAL $44,000
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$45,050, $49,350] · LVN [$48,950]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $49,250 · VAH $50,000 · VAL $47,900
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$47,050, $51,050] · LVN [none]
- Volume Profile 24H (DERIVED hourly-bin approx, 24/24h closed 1H, $100 bins, 70% VA): POC $47,050 · VAH $48,400 · VAL $46,400
- POC Migration (24h rolling shift, DERIVED hourly-bin approx): 24H -$2,300 (-23 bins) · 7D -$100 (-1 bins) · 30D $0 (+0 bins)
- Anchored Volume Profiles (DERIVED hourly-bin approx): swing_high_1d (193h, 100% cov): POC $49,350 / VA $47,900-$50,000 · swing_low_1d (124h, 100% cov): POC $48,650 / VA $47,600-$50,000
- Spot-Relative S/R Zones (DERIVED closed 1h/4h/1d/1w, width $96): above [$47,406-$47,427 (0.4%, 2src, untested), $47,676-$47,703 (1.0%, 3src, crossing)] · inside [none] · below [$47,022-$47,050 (0.3%, 2src, untested), $46,850 (0.8%, 1src, untested)]
- VP <-> S/R Confluence (<= $100, hourly-bin approx): VP24H POC $47,050 (below, overlap) · VP7D HVN $47,050 (below, overlap) · VP30D POC $46,850 (below, overlap) · VP7D VAL $47,900 (above, overlap)
- Priority Zone Test Evidence (closed 1H windows in JSON): above:$47,406-$47,427(untested,0b) · below:$47,022-$47,050(untested,0b)

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.11% @ 2027-01-02 11:23:48 UTC / 2027-01-02 19:23:48 SGT): binance $47,216.92 · coinbase $47,167.70 · kraken $47,168.10 · okx $47,219.40
- Coinbase premium (Coinbase USD vs binance USDT, live): -49.22 USD (-10.42 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -12.34 bps (24/24h closed 1H) · 7D avg -10.98 bps (168/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 1H -17 BTC · 4H +69 BTC · 24H -1,701 BTC · 7D -243 BTC · 30D -8,526 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 49.83% (net -60 BTC on 2027-01-01)
- Visible L2 Order-Book Depth (coinbase+okx+kraken+binance [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 738 vs ask 677 BTC (imbalance +4.3%) | ±1.0%: bid 1,108 vs ask 845 BTC (imbalance +13.5%) | ±2.0%: bid 1,435 vs ask 1,017 BTC (imbalance +17.1%)
- Largest visible resting levels within ±3%: bid $46,000 (66.1 BTC on binance) · ask $48,257 (52.0 BTC on kraken)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC + CoinGlass
- Funding rate (8h): OKX +0.0014% forecast (ann +1.5%, last settled +0.0054%) · Deribit +0.0001% (ann +0.1%) · CoinGlass BTC-only avg -0.0006% (ann -0.7%) · CMC all-crypto avg (mcap >= $50M) +0.0023%
- OKX funding percentile: 27.8/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 34,552 BTC ($1.63B) · Deribit 11,896 BTC ($561.11M)
- Global BTC Futures OI (CoinGlass all-venues): $33.81B (24H -3.90% · OI/MCap 1Y pctl 52.0 · Fut/Spot vol 14.30x)
- Global 24H Venue Netflow (CoinGlass BTC): Spot -$267.1M · Futures -$2.3B · Taker Buy 47.8%
- OKX OI change (settled 4H marks): 4H +105 BTC (+0.31%) · 24H -243 BTC (-0.71%)
- Perp basis: OKX perp vs OKX spot -0.048% (perp $47,196.60) · Deribit perp vs index -0.002%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1H/1D bars): 1H +46 BTC · 4H +294 BTC · 24H -6,034 BTC · 7D +1,282 BTC · 30D -19,972 BTC
- OKX top-trader L/S account ratio (4H): 1.59 (61.5% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2027-01-02 11:23 UTC]): 62.02% (90.8/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -29.94 vol pts
- Deribit options (15JAN27 · 12.9 DTE, >=7 DTE target): ATM IV 57.6% · 25d approx skew (P $44,000 [OI 133] − C $51,000 [OI 145]): +8.0 vol pts · total option OI 328,205 contracts
- Deribit options positioning (DERIVED from live book summary): Put/Call OI ratio 0.779 · max pain $50,000 (15JAN27)
- Upcoming Deribit option expiries (next 14D OI contracts): 3JAN27 (0.9d): 2,248 · 8JAN27 (5.9d): 12,616 · 15JAN27 (12.9d): 6,934 | largest overall: 26MAR27 (82.9d, 97,308 contracts)
- Per-expiry Deribit summary (target vs largest kept separate): 8JAN27(5.9d): OI 12,616, P/C 0.95, MP $49,000 · 15JAN27(12.9d): OI 6,934, P/C 0.85, MP $50,000 · 29JAN27(26.9d): OI 87,759, P/C 0.81, MP $52,000 · 26MAR27(82.9d): OI 97,308, P/C 0.56, MP $55,000
- BTC-Only Liquidations 24H (CoinGlass all-venues): $259.3M (longs $236.5M / 91% · shorts $22.8M)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $510.8M (longs $443.0M / 87% · shorts $67.8M · 24H +124.1%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$47,735 · 24H longs cluster ~$46,285 · 7D magnet ~$44,657 · 27.7% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2027-01-01): $47,262.62 · 30d -19.8%
- MVRV (CoinMetrics, as of 2027-01-01): 0.960 · 30d -14.0%
- Realised price: $49,248.39 (DERIVED: 2027-01-01 CoinMetrics close $47,262.62 / MVRV 0.9597 — realised cap itself is not in free tier)
- Live spot / derived realised: 0.96x (-4.12%) (vs 2027-01-01 derived realised $49,248.39)
- Active addresses: 522,360 · 30d -25.1%
- Issuance to miners (USD): $21.4M · 30d -20.3%
- SOPR suite (Algoros own-node current-day snapshot, single ledger, as of 2027-01-02 01:19 UTC): SOPR 0.993 · aSOPR 0.979 · STH-SOPR 0.996 · LTH-SOPR 0.693
- STH Cost Basis / Realized Price (Algoros current-day snapshot, as of 2027-01-02 01:19 UTC): $56,717 (live spot -16.7% vs basis)
- MVRV Z-Score (Algoros current-day snapshot, as of 2027-01-02 01:19 UTC): -0.06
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
- Fed Policy & Inflation (FRED published actuals, no consensus): Fed target 4.00-4.25% (2027-01-01) · CPI YoY 3.73% (prior 4.08%, 2026-11-01) · Core PCE YoY 3.41% (2026-11-01)
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.47
- USD Macro Calendar (ForexFactory, OK): no upcoming High event · upcoming High/Med: 1
- Catalyst schedule (curated local Tier 1/2, shock=OFF): US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +146.0h) · US CPI (Dec 2026) (T1, 2027-01-13, +266.0h) · FOMC Rate Decision (T1, 2027-01-27, +607.5h)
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
- Priority fees (mempool.space, sat/vB): fast 2 · 30m 1 · 1h 1 · economy 1 · min 1
- Mempool backlog (mempool.space): 188,732 txs · 48.93 vMB · total fees 0.0812 BTC
- Mining & difficulty (mempool.space): hashrate 976.1 EH/s (30d -12.77%) · epoch 47.9% · est retarget +7.12% · 1051 blocks left · avg block 561s
- Tip canary (L13, mempool.space vs blockstream.info): 982757 vs 982757 · MATCH

## 9 INTRADAY RISK, CCAM/EAC & MARKET CONDITIONS · F1–F11
- Rolling 24H Binance BTCUSDT (rolling_24h_live_ticker): $46,411.19 – $49,600.00 (chg -4.78% · vol 20,919.5 BTC)
- Matched Window Summary (Binance spot / OKX perp): 15m: px -0.08% / sCVD -30 / pCVD +53 | 1h: px +0.50% / sCVD -17 / pCVD +46 | 4h: px +0.55% / sCVD +69 / pCVD +294 | 24h: px -4.85% / sCVD -1,701 / pCVD -6,034
- Candle-Close Anomaly Monitor (CCAM 6m/24m/144m): 1H=NORMAL · 4H=NORMAL · 1D=ANOMALY_FLAGGED · EAC=RESOLVED
- USDT/USD Peg Canary (OK): coinbase $0.99878 (-12.2 bps) · kraken $0.99878 (-12.2 bps)
- Latest RSS Headlines (event time unknown; pub time in JSON): [CryptoSlate] Bitcoin fell nearly 4% as Israel announced a joint operation with the US in | [CryptoSlate] Buying Bitcoin every month in 2026 still left a $3,782 loss on $12,000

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
