# PACK 136 · built 2026-12-28 08:00:59 UTC / 2026-12-28 16:00:59 SGT · navigator v1.3 · PARTIAL

## SOURCES
- structure 2026-12-28 07:00:00 UTC / 2026-12-28 15:00:00 SGT OK · spot_flow 2026-12-28 08:00:35 UTC / 2026-12-28 16:00:35 SGT OK · derivs 2026-12-28 08:00:36 UTC / 2026-12-28 16:00:36 SGT OK · onchain 2026-12-27 00:00:00 UTC / 2026-12-27 08:00:00 SGT OK · flows 2026-12-24 00:00:00 UTC / 2026-12-24 08:00:00 SGT OK · macro 2026-12-22 00:00:00 UTC / 2026-12-22 08:00:00 SGT STALE · kote 2026-12-27 00:00:00 UTC / 2026-12-27 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)
- Gaps: none
- Operating state: NORMAL (EAC=RESOLVED) · CCAM coverage: 1H=NORMAL · 4H=NORMAL · 1D=ANOMALY_FLAGGED
- Status reasons: SECTION_STALE(macro)

## 24H DELTA · trajectory vs. prior stored pack
- vs. stored pack 23.3h ago (2026-12-27 08:45:23 UTC / 2026-12-27 16:45:23 SGT): spot -3.70% · CB prem -8.1 → -8.6 bps · 24H Spot CVD +69 → -1,624 BTC · OKX funding +0.0035% → +0.0034% · OKX OI -433 BTC · DVOL +3.48 pts · wing skew +1.8 pts · L2 ±1% imb -11.4% → +8.5%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 475 1D / 455 4H / 1370 1H bars)
- Last closed 1D close: $49,282.20 · bar 2026-12-27 00:00:00 UTC / 2026-12-27 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $55,611.34 / $68,379.75 / $48,944.28
- Distance to SMA200 / EMA21 (1D close): -27.93% / +0.69% · live spot: -29.84% / -1.98%
- ATR14 (1D): $2,651.12 (5.38% of close) · ADX14 (1D): 30.5 · RSI14 (1D): 47.5
- Realised vol 30d (1D closes): 89.8% (99.7/100 of 1y)
- Momentum (DERIVED closed 1D/1W): 1D MACD(12,26,9) -1,774.3 / sig -2,941.0 / hist +1,166.7 · 1W (67w): RSI14 31.1 · MACD hist -3,259.2
- Stored-window drawdown (475d 1D bars): -60.95% vs peak $126,200 (2025-10-06) · trough since peak $40,833 (2026-12-05)
- Last closed 1D spot volume: 15,197 BTC (67% of prior 9D SMA 22,780 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$48,745 (2026-12-13), $47,478 (2026-12-19), $50,705 (2026-12-25)] · lows [$45,649 (2026-12-11), $42,507 (2026-12-16), $44,468 (2026-12-21)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $51,100.24 (2026-12-09) · lower $42,507.00 (2026-12-16) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $48,008.42 (bar 2026-12-28 04:00:00 UTC / 2026-12-28 12:00:00 SGT) · ATR14 $850.21 · ADX14 35.1 · RSI14 42.5
- Observed 4H range (20 closed bars): $47,676.34 – $50,704.68 · close pos 11% · live spot pos 10%
- Observed 4H range (60 closed bars / 10d): $43,817.80 – $50,704.68 · close pos 61% · live spot pos 60%
- Observed 4H swing pivots (last 60 closed bars): highs [$50,705, $49,734, $50,419] · lows [$49,126, $48,688, $48,967]
- Last closed 1H close: $48,008.42 (bar 2026-12-28 07:00:00 UTC / 2026-12-28 15:00:00 SGT) · ATR14 $408.50
- Rolling VWAP (DERIVED from closed 1H bars): 7D $47,935.54 (+0.15%) · 30D $48,666.33 (-1.35%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $50,705 (2026-12-25 10:00Z) $49,447.69 (-2.91%) · from 1D swing low $44,468 (2026-12-21 20:00Z) $48,155.38 (-0.31%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $46,850 · VAH $50,500 · VAL $42,700
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$45,050, $49,450] · LVN [$48,950]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $49,450 · VAH $50,400 · VAL $46,900
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$45,250, $47,150] · LVN [$47,750]
- Volume Profile 24H (DERIVED hourly-bin approx, 24/24h closed 1H, $100 bins, 70% VA): POC $49,850 · VAH $50,400 · VAL $48,900
- POC Migration (24h rolling shift, DERIVED hourly-bin approx): 24H +$500 (+5 bins) · 7D +$100 (+1 bins) · 30D $0 (+0 bins)
- Anchored Volume Profiles (DERIVED hourly-bin approx): swing_high_1d (70h, 100% cov): POC $49,450 / VA $49,000-$50,100 · swing_low_1d (156h, 100% cov): POC $49,450 / VA $47,100-$50,400
- Spot-Relative S/R Zones (DERIVED closed 1h/4h/1d/1w, width $102): above [$48,155 (0.4%, 1src, untested), $48,666-$48,741 (1.4%, 4src, untested)] · inside [none] · below [$47,936 (0.1%, 1src, untested), $47,676 (0.6%, 1src, untested)]
- VP <-> S/R Confluence (<= $100, hourly-bin approx): VP7D LVN $47,750 (below, near) · VP24H VAL $48,900 (above, overlap) · VP30D LVN $48,950 (above, overlap) · VP7D VAL $46,900 (below, overlap)
- Priority Zone Test Evidence (closed 1H windows in JSON): above:$48,155-$48,155(untested,0b) · below:$47,936-$47,936(untested,0b)

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.09% @ 2026-12-28 08:00:35 UTC / 2026-12-28 16:00:35 SGT): binance $47,974.48 · coinbase $47,933.31 · kraken $47,933.50 · okx $47,974.20
- Coinbase premium (Coinbase USD vs binance USDT, live): -41.17 USD (-8.58 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -7.64 bps (24/24h closed 1H) · 7D avg -9.56 bps (168/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 1H -313 BTC · 4H -384 BTC · 24H -1,624 BTC · 7D -2,087 BTC · 30D -5,127 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 49.18% (net -250 BTC on 2026-12-27)
- Visible L2 Order-Book Depth (coinbase+okx+kraken+binance [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 634 vs ask 594 BTC (imbalance +3.3%) | ±1.0%: bid 1,081 vs ask 911 BTC (imbalance +8.5%) | ±2.0%: bid 1,488 vs ask 1,038 BTC (imbalance +17.8%)
- Largest visible resting levels within ±3%: bid $46,775 (126.0 BTC on kraken) · ask $48,356 (64.0 BTC on coinbase)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC + CoinGlass
- Funding rate (8h): OKX +0.0034% forecast (ann +3.8%, last settled +0.0036%) · Deribit +0.0151% (ann +16.5%) · CoinGlass BTC-only avg +0.0041% (ann +4.4%) · CMC all-crypto avg (mcap >= $50M) +0.0031%
- OKX funding percentile: 44.1/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 34,649 BTC ($1.66B) · Deribit 13,693 BTC ($656.31M)
- Global BTC Futures OI (CoinGlass all-venues): $34.91B (24H -2.19% · OI/MCap 1Y pctl 59.0 · Fut/Spot vol 13.57x)
- Global 24H Venue Netflow (CoinGlass BTC): Spot -$121.9M · Futures -$658.8M · Taker Buy 49.4%
- OKX OI change (settled 4H marks): 4H +136 BTC (+0.39%) · 24H -349 BTC (-1.00%)
- Perp basis: OKX perp vs OKX spot -0.061% (perp $47,945.00) · Deribit perp vs index -0.023%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1H/1D bars): 1H +264 BTC · 4H -453 BTC · 24H -1,020 BTC · 7D +5,225 BTC · 30D -21,588 BTC
- OKX top-trader L/S account ratio (4H): 1.50 (60.1% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2026-12-28 08:00 UTC]): 64.56% (92.0/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -25.26 vol pts
- Deribit options (8JAN27 · 11.0 DTE, >=7 DTE target): ATM IV 60.2% · 25d approx skew (P $45,000 [OI 182] − C $52,000 [OI 757]): +6.2 vol pts · total option OI 315,334 contracts
- Deribit options positioning (DERIVED from live book summary): Put/Call OI ratio 0.787 · max pain $48,000 (8JAN27)
- Upcoming Deribit option expiries (next 14D OI contracts): 29DEC26 (1.0d): 1,510 · 1JAN27 (4.0d): 17,980 · 8JAN27 (11.0d): 6,782 | largest overall: 26MAR27 (88.0d, 91,136 contracts)
- Per-expiry Deribit summary (target vs largest kept separate): 29DEC26(1.0d): OI 1,510, P/C 1.23, MP $50,000 · 1JAN27(4.0d): OI 17,980, P/C 1.35, MP $47,000 · 8JAN27(11.0d): OI 6,782, P/C 0.65, MP $48,000 · 26MAR27(88.0d): OI 91,136, P/C 0.56, MP $55,000
- BTC-Only Liquidations 24H (CoinGlass all-venues): $146.8M (longs $109.9M / 75% · shorts $36.9M)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $298.3M (longs $224.3M / 75% · shorts $73.9M · 24H +356.9%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$51,362 · 24H longs cluster ~$45,062 · 7D magnet ~$44,346 · 49.4% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-27): $49,161.37 · 30d -17.8%
- MVRV (CoinMetrics, as of 2026-12-27): 0.995 · 30d -11.9%
- Realised price: $49,429.12 (DERIVED: 2026-12-27 CoinMetrics close $49,161.37 / MVRV 0.9946 — realised cap itself is not in free tier)
- Live spot / derived realised: 0.97x (-2.94%) (vs 2026-12-27 derived realised $49,429.12)
- Active addresses: 529,949 · 30d -23.9%
- Issuance to miners (USD): $23.2M · 30d -9.4%
- SOPR suite (Algoros own-node current-day snapshot, single ledger, as of 2026-12-28 01:36 UTC): SOPR 0.998 · aSOPR 0.994 · STH-SOPR 1.000 · LTH-SOPR 0.752
- STH Cost Basis / Realized Price (Algoros current-day snapshot, as of 2026-12-28 01:36 UTC): $57,062 (live spot -15.9% vs basis)
- MVRV Z-Score (Algoros current-day snapshot, as of 2026-12-28 01:36 UTC): -0.01
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-27): -1,314.24 BTC · 7D sum -83,972.70 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 7,791.54 BTC (2026-12-27) · Whale Ratio 0.478 (2026-12-27)
- Holder valuation (Kote Charts): NUPL -0.005 (2026-12-27) · Supply in Profit 54.1% (2026-12-28) · 2Y Realized Price $73,487 (2026-12-27)
- History in store: 426 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D +$281.7M (as of 2026-12-24) · 5D +$75.6M · 20D -$2.4B (20 trading days: 2026-11-27 to 2026-12-24, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $279.55B (as of 2026-12-28) · 7D +0.02% (+$44.22M) · 30D -0.77% (-$2.17B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-24): 5.03% · 5d +1.15%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-22): 2.86% · 5d +3.25%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-28, provisional intraday): 106.42 · 5d +0.12%
- VIX (Yahoo, as of 2026-12-24): 14.82 · 5d -27.28%
- S&P 500 (Yahoo, as of 2026-12-24): 7,430.93 · 5d +3.26%
- Liquidity & Credit (FRED): US Net Liq $5,899.2B (DERIVED: WALCL−TGA−RRP) · WALCL $6,749.7B (2026-12-16) · TGA $849.7B (2026-12-16) · RRP $0.8B (2026-12-24) · ECB DFR 2.75% (2026-12-23) · HY OAS 3.55% (2026-12-23)
- Fed Policy & Inflation (FRED published actuals, no consensus): Fed target 4.00-4.25% (2026-12-27) · CPI YoY 3.73% (prior 4.08%, 2026-11-01) · Core PCE YoY 3.41% (2026-11-01)
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.50
- USD Macro Calendar (ForexFactory, OK): next High: FOMC Meeting Minutes (2026-12-30 19:00 UTC, in 59.0h) · upcoming High/Med: 1
- Catalyst schedule (curated local Tier 1/2, shock=OFF): US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +269.5h) · US CPI (Dec 2026) (T1, 2027-01-13, +389.5h) · FOMC Rate Decision (T1, 2027-01-27, +731.0h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-28): 13/100 (Extreme Fear)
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
- Priority fees (mempool.space, sat/vB): fast 1 · 30m 1 · 1h 1 · economy 1 · min 1
- Mempool backlog (mempool.space): 181,597 txs · 46.17 vMB · total fees 0.0691 BTC
- Mining & difficulty (mempool.space): hashrate 880.0 EH/s (30d +1.11%) · epoch 8.6% · est retarget +3.40% · 1843 blocks left · avg block 559s
- Tip canary (L13, mempool.space vs blockstream.info): 981965 vs 981965 · MATCH

## 9 INTRADAY RISK, CCAM/EAC & MARKET CONDITIONS · F1–F11
- Rolling 24H Binance BTCUSDT (rolling_24h_live_ticker): $47,676.34 – $50,419.29 (chg -3.28% · vol 20,204.0 BTC)
- Matched Window Summary (Binance spot / OKX perp): 15m: px +0.52% / sCVD +74 / pCVD +366 | 1h: px -0.81% / sCVD -313 / pCVD +264 | 4h: px -1.21% / sCVD -384 / pCVD -453 | 24h: px -3.23% / sCVD -1,624 / pCVD -1,020
- Candle-Close Anomaly Monitor (CCAM 6m/24m/144m): 1H=NORMAL · 4H=NORMAL · 1D=ANOMALY_FLAGGED · EAC=RESOLVED
- USDT/USD Peg Canary (OK): coinbase $0.99904 (-9.6 bps) · kraken $0.99910 (-9.0 bps)
- Latest RSS Headlines (event time unknown; pub time in JSON): [Cointelegraph] Here’s what happened in crypto today | [Cointelegraph] No ‘Merry Christmas’ for crypto as holiday hacks hit record high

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
