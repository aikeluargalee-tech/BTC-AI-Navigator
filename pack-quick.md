# PACK 153 · built 2027-01-02 03:34:40 UTC / 2027-01-02 11:34:40 SGT · navigator v1.3 · PARTIAL

## SOURCES
- structure 2027-01-02 02:00:00 UTC / 2027-01-02 10:00:00 SGT OK · spot_flow 2027-01-02 03:25:01 UTC / 2027-01-02 11:25:01 SGT OK · derivs 2027-01-02 03:25:02 UTC / 2027-01-02 11:25:02 SGT OK · onchain 2027-01-01 00:00:00 UTC / 2027-01-01 08:00:00 SGT OK · flows 2026-12-30 00:00:00 UTC / 2026-12-30 08:00:00 SGT OK · macro 2026-12-30 00:00:00 UTC / 2026-12-30 08:00:00 SGT OK · kote 2026-12-31 00:00:00 UTC / 2026-12-31 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)
- Gaps: none
- Operating state: OBSERVATORY_ONLY (EAC=OBSERVATORY_ONLY) · CCAM coverage: 1H=ANOMALY_FLAGGED · 4H=NORMAL · 1D=ANOMALY_FLAGGED
- Status reasons: CALENDAR_WEEKEND_ROLLOVER(macro)

## PACK SNAPSHOT DELTA (27.1h window) · trajectory vs. prior stored pack
- vs. stored pack 27.1h ago (2027-01-01 00:26:10 UTC / 2027-01-01 08:26:10 SGT): spot -4.45% · CB prem -14.2 → -12.9 bps · 24H Spot CVD +1,526 → -354 BTC · OKX funding +0.0033% → -0.0077% · OKX OI -156 BTC · DVOL +3.55 pts · wing skew +5.9 pts · L2 ±1% imb +37.2% → +22.9%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 480 1D / 483 4H / 1485 1H bars)
- Last closed 1D close: $47,381.01 · bar 2027-01-01 00:00:00 UTC / 2027-01-01 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $53,098.78 / $67,980.38 / $48,863.33
- Distance to SMA200 / EMA21 (1D close): -30.30% / -3.03% · live spot: -30.51% / -3.33%
- ATR14 (1D): $2,539.31 (5.36% of close) · ADX14 (1D): 22.9 · RSI14 (1D): 42.9
- Realised vol 30d (1D closes): 92.0% (100.0/100 of 1y)
- Momentum (DERIVED closed 1D/1W): 1D MACD(12,26,9) -1,079.9 / sig -1,784.0 / hist +704.1 · 1W (67w): RSI14 31.1 · MACD hist -3,259.2
- Stored-window drawdown (480d 1D bars): -62.46% vs peak $126,200 (2025-10-06) · trough since peak $40,833 (2026-12-05)
- Last closed 1D spot volume: 17,102 BTC (79% of prior 9D SMA 21,598 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$48,745 (2026-12-13), $47,478 (2026-12-19), $50,705 (2026-12-25)] · lows [$42,507 (2026-12-16), $44,468 (2026-12-21), $47,676 (2026-12-28)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $50,704.68 (2026-12-25) · lower $42,507.00 (2026-12-16) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $47,381.01 (bar 2027-01-01 20:00:00 UTC / 2027-01-02 04:00:00 SGT) · ATR14 $862.80 · ADX14 16.9 · RSI14 35.6
- Observed 4H range (20 closed bars): $47,021.51 – $51,691.63 · close pos 8% · live spot pos 5%
- Observed 4H range (60 closed bars / 10d): $46,132.61 – $51,691.63 · close pos 22% · live spot pos 20%
- Observed 4H swing pivots (last 60 closed bars): highs [$49,300, $51,692, $49,657] · lows [$47,703, $48,198, $48,874]
- Last closed 1H close: $47,228.61 (bar 2027-01-02 02:00:00 UTC / 2027-01-02 10:00:00 SGT) · ATR14 $451.29
- Rolling VWAP (DERIVED from closed 1H bars): 7D $49,135.97 (-3.88%) · 30D $47,779.63 (-1.15%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $50,705 (2026-12-25 10:00Z) $49,205.89 (-4.02%) · from 1D swing low $47,676 (2026-12-28 07:00Z) $49,065.65 (-3.74%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $46,850 · VAH $50,000 · VAL $43,500
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$45,050, $49,350] · LVN [$48,950]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $49,150 · VAH $49,700 · VAL $47,900
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$47,250, $51,050] · LVN [none]
- Volume Profile 24H (DERIVED hourly-bin approx, 24/24h closed 1H, $100 bins, 70% VA): POC $49,450 · VAH $49,700 · VAL $47,400
- POC Migration (24h rolling shift, DERIVED hourly-bin approx): 24H +$200 (+2 bins) · 7D -$200 (-2 bins) · 30D $0 (+0 bins)
- Anchored Volume Profiles (DERIVED hourly-bin approx): swing_high_1d (185h, 100% cov): POC $49,350 / VA $48,100-$50,000 · swing_low_1d (116h, 100% cov): POC $48,650 / VA $47,800-$49,700
- Spot-Relative S/R Zones (DERIVED closed 1h/4h/1d/1w, width $113): above [$47,400 (0.3%, 1src, untested), $47,676-$47,780 (0.9%, 5src, untested)] · inside [none] · below [$47,022 (0.5%, 2src, crossing), $46,850 (0.8%, 1src, untested)]
- VP <-> S/R Confluence (<= $100, hourly-bin approx): VP24H VAL $47,400 (above, overlap) · VP30D POC $46,850 (below, overlap) · VP7D VAL $47,900 (above, overlap) · VP24H LVN $48,250 (above, near)
- Priority Zone Test Evidence (closed 1H windows in JSON): above:$47,400-$47,400(untested,0b) · below:$47,022-$47,022(crossing,5b)

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (DIVERGE, spread 0.16% @ 2027-01-02 03:25:01 UTC / 2027-01-02 11:25:01 SGT): binance $47,238.56 · coinbase $47,177.85 · kraken $47,162.30 · okx $47,238.50
- Coinbase premium (Coinbase USD vs binance USDT, live): -60.71 USD (-12.85 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -13.19 bps (24/24h closed 1H) · 7D avg -10.87 bps (168/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 1H -85 BTC · 4H -374 BTC · 24H -354 BTC · 7D +225 BTC · 30D -8,526 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 49.83% (net -60 BTC on 2027-01-01)
- Visible L2 Order-Book Depth (coinbase+okx+kraken+binance [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 764 vs ask 565 BTC (imbalance +15.0%) | ±1.0%: bid 1,239 vs ask 778 BTC (imbalance +22.9%) | ±2.0%: bid 1,527 vs ask 986 BTC (imbalance +21.5%)
- Largest visible resting levels within ±3%: bid $47,000 (134.1 BTC on binance) · ask $47,888 (66.1 BTC on okx)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC + CoinGlass
- Funding rate (8h): OKX -0.0077% forecast (ann -8.4%, last settled -0.0039%) · Deribit +0.0006% (ann +0.6%) · CoinGlass BTC-only avg -0.0086% (ann -9.4%) · CMC all-crypto avg (mcap >= $50M) -0.0086%
- OKX funding percentile: 0.4/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 33,742 BTC ($1.59B) · Deribit 12,044 BTC ($568.20M)
- Global BTC Futures OI (CoinGlass all-venues): $33.26B (24H -4.60% · OI/MCap 1Y pctl 43.0 · Fut/Spot vol 14.28x)
- Global 24H Venue Netflow (CoinGlass BTC): Spot -$215.8M · Futures -$2.4B · Taker Buy 47.4%
- OKX OI change (settled 4H marks): 4H -1,570 BTC (-4.46%) · 24H -253 BTC (-0.75%)
- Perp basis: OKX perp vs OKX spot -0.055% (perp $47,212.60) · Deribit perp vs index -0.015%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1H/1D bars): 1H +171 BTC · 4H -482 BTC · 24H -7,733 BTC · 7D +1,282 BTC · 30D -19,972 BTC
- OKX top-trader L/S account ratio (4H): 1.63 (62.0% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2027-01-02 03:25 UTC]): 63.94% (92.0/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -28.02 vol pts
- Deribit options (15JAN27 · 13.2 DTE, >=7 DTE target): ATM IV 60.9% · 25d approx skew (P $44,000 [OI 132] − C $51,000 [OI 145]): +8.3 vol pts · total option OI 325,940 contracts
- Deribit options positioning (DERIVED from live book summary): Put/Call OI ratio 0.774 · max pain $50,000 (15JAN27)
- Upcoming Deribit option expiries (next 14D OI contracts): 2JAN27 (0.2d): 2,110 · 8JAN27 (6.2d): 12,603 · 15JAN27 (13.2d): 6,272 | largest overall: 26MAR27 (83.2d, 97,159 contracts)
- Per-expiry Deribit summary (target vs largest kept separate): 8JAN27(6.2d): OI 12,603, P/C 0.94, MP $49,000 · 15JAN27(13.2d): OI 6,272, P/C 0.99, MP $50,000 · 29JAN27(27.2d): OI 87,656, P/C 0.81, MP $52,000 · 26MAR27(83.2d): OI 97,158, P/C 0.56, MP $55,000
- BTC-Only Liquidations 24H (CoinGlass all-venues): $249.1M (longs $227.9M / 91% · shorts $21.3M)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $451.1M (longs $387.1M / 86% · shorts $64.0M · 24H +60.1%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$47,735 · 24H longs cluster ~$45,951 · 7D magnet ~$45,046 · 29.9% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2027-01-01): $47,262.62 · 30d -19.8%
- MVRV (CoinMetrics, as of 2027-01-01): 0.960 · 30d -14.0%
- Realised price: $49,248.39 (DERIVED: 2027-01-01 CoinMetrics close $47,262.62 / MVRV 0.9597 — realised cap itself is not in free tier)
- Live spot / derived realised: 0.96x (-4.08%) (vs 2027-01-01 derived realised $49,248.39)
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
- Stablecoin supply (pegged USD, DefiLlama daily): $278.83B (as of 2027-01-02) · 7D -0.16% (-$443.90M) · 30D -0.67% (-$1.89B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-31): 5.20% · 5d +3.42%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-30): 2.90% · 5d +1.40%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-31): 107.44 · 5d +1.01%
- VIX (Yahoo, as of 2026-12-31): 17.69 · 5d +12.82%
- S&P 500 (Yahoo, as of 2026-12-31): 7,265.61 · 5d -1.53%
- Liquidity & Credit (FRED): US Net Liq $5,828.9B (DERIVED: WALCL−TGA−RRP) · WALCL $6,750.6B (2026-12-30) · TGA $899.4B (2026-12-30) · RRP $22.3B (2026-12-31) · ECB DFR 2.75% (2026-12-30) · HY OAS 3.56% (2026-12-30)
- Fed Policy & Inflation (FRED published actuals, no consensus): Fed target 4.00-4.25% (2027-01-01) · CPI YoY 3.73% (prior 4.08%, 2026-11-01) · Core PCE YoY 3.41% (2026-11-01)
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.47
- USD Macro Calendar (ForexFactory, WEEKEND_ROLLOVER): ending week complete; ForexFactory nextweek feed unavailable (404)
- Catalyst schedule (curated local Tier 1/2, shock=OFF): US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +153.9h) · US CPI (Dec 2026) (T1, 2027-01-13, +273.9h) · FOMC Rate Decision (T1, 2027-01-27, +615.4h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2027-01-02): 12/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52: Power-Law Gap -63.92% (Kote Charts, 2026-12-31) · BTC/Gold Z52 -1.09 (Kote Charts, 2026-12-31)

## 7 COMPARABILITY & METHODOLOGY
- Closed-bar convention: all kline-derived technicals, VWAP, Volume Profile, Spot CVD, and pivot highs/lows use CLOSED UTC bars only; live tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots.
- Volume Profile approximation: DERIVED by spreading each closed 1H bar's volume uniformly across its high–low $100 bins with a single-bin greedy 70% Value Area (may differ slightly from exchange/1m profiles).
- RV30 & Valuation methods (B5): RV30 uses annualised sample stdev of 30 daily log returns (sqrt(365), %); percentile spans up to 365 rolling 1D windows; MVRV-Z uses Algoros own-node; Power-Law deviation uses Kote Charts closed UTC; drawdown scope equals stored 1D history only.
- Order book vs liquidations: Section 2 L2 depth reflects visible resting exchange orders; Section 3 liquidation clusters are CoinMarketCap model ESTIMATES — never conflate them.
- On-chain price vs venue spot: CoinMetrics daily series settles ~T-1 day; never treat CoinMetrics vs live spot as a venue premium.
- On-chain ledger separation: CoinMetrics, Algoros, and Kote Charts (kotecharts.com, non-commercial attribution) are independent indexers with distinct cohort rules — never blend thresholds across vendors.
- Macro dates: Yahoo Finance reflects latest/current US market session (provisional while market is open); FRED DFII10 (real yield) carries FRED's natural 1-2 business-day publication lag.

## 8 NETWORK & PLUMBING · mempool.space + blockstream.info
- Tip canary (L13, mempool.space vs blockstream.info): None vs 982706 · PARTIAL — single explorer responded

## 9 INTRADAY RISK, CCAM/EAC & MARKET CONDITIONS · F1–F11
- Rolling 24H Binance BTCUSDT (rolling_24h_live_ticker): $46,411.19 – $49,657.06 (chg -4.21% · vol 18,382.9 BTC)
- Matched Window Summary (Binance spot / OKX perp): 15m: px +0.02% / sCVD -40 / pCVD +146 | 1h: px +0.07% / sCVD -85 / pCVD +171 | 4h: px -0.74% / sCVD -374 / pCVD -482 | 24h: px -4.27% / sCVD -354 / pCVD -7,733
- Candle-Close Anomaly Monitor (CCAM 6m/24m/144m): 1H=ANOMALY_FLAGGED · 4H=NORMAL · 1D=ANOMALY_FLAGGED · EAC=OBSERVATORY_ONLY
- USDT/USD Peg Canary (OK): coinbase $0.99869 (-13.1 bps) · kraken $0.99868 (-13.2 bps)
- Latest RSS Headlines (event time unknown; pub time in JSON): [CryptoSlate] Why an old Ethereum deposit file could cost a new validator its entire stak | [CryptoSlate] Why IRS relief may leave overseas Ethereum ETF investors with the same stak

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
