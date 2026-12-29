# PACK 139 · built 2026-12-29 10:49:49 UTC / 2026-12-29 18:49:49 SGT · navigator v1.3 · COMPLETE

## SOURCES
- structure 2026-12-29 09:00:00 UTC / 2026-12-29 17:00:00 SGT OK · spot_flow 2026-12-29 10:49:39 UTC / 2026-12-29 18:49:39 SGT OK · derivs 2026-12-29 10:49:40 UTC / 2026-12-29 18:49:40 SGT OK · onchain 2026-12-28 00:00:00 UTC / 2026-12-28 08:00:00 SGT OK · flows 2026-12-28 00:00:00 UTC / 2026-12-28 08:00:00 SGT OK · macro 2026-12-24 00:00:00 UTC / 2026-12-24 08:00:00 SGT OK · kote 2026-12-28 00:00:00 UTC / 2026-12-28 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)
- Gaps: none
- Operating state: NORMAL (EAC=RESOLVED) · CCAM coverage: 1H=NORMAL · 4H=ANOMALY_FLAGGED · 1D=NORMAL

## PACK SNAPSHOT DELTA (26.8h window) · trajectory vs. prior stored pack
- vs. stored pack 26.8h ago (2026-12-28 08:00:59 UTC / 2026-12-28 16:00:59 SGT): spot +0.57% · CB prem -8.6 → -9.8 bps · 24H Spot CVD -1,624 → +513 BTC · OKX funding +0.0034% → +0.0007% · OKX OI -946 BTC · DVOL -3.70 pts · wing skew -0.4 pts · L2 ±1% imb +8.5% → +12.8%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 476 1D / 461 4H / 1396 1H bars)
- Last closed 1D close: $49,024.35 · bar 2026-12-28 00:00:00 UTC / 2026-12-28 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $55,094.80 / $68,306.75 / $48,951.56
- Distance to SMA200 / EMA21 (1D close): -28.23% / +0.15% · live spot: -29.36% / -1.43%
- ATR14 (1D): $2,587.90 (5.28% of close) · ADX14 (1D): 28.9 · RSI14 (1D): 46.8
- Realised vol 30d (1D closes): 89.8% (99.5/100 of 1y)
- Momentum (DERIVED closed 1D/1W): 1D MACD(12,26,9) -1,570.5 / sig -2,666.9 / hist +1,096.4 · 1W (67w): RSI14 31.1 · MACD hist -3,259.2
- Stored-window drawdown (476d 1D bars): -61.15% vs peak $126,200 (2025-10-06) · trough since peak $40,833 (2026-12-05)
- Last closed 1D spot volume: 19,942 BTC (93% of prior 9D SMA 21,425 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$48,745 (2026-12-13), $47,478 (2026-12-19), $50,705 (2026-12-25)] · lows [$45,649 (2026-12-11), $42,507 (2026-12-16), $44,468 (2026-12-21)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $50,704.68 (2026-12-25) · lower $42,507.00 (2026-12-16) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $48,513.47 (bar 2026-12-29 04:00:00 UTC / 2026-12-29 12:00:00 SGT) · ATR14 $785.39 · ADX14 25.2 · RSI14 47.2
- Observed 4H range (20 closed bars): $47,676.34 – $50,419.29 · close pos 31% · live spot pos 21%
- Observed 4H range (60 closed bars / 10d): $44,468.00 – $50,704.68 · close pos 65% · live spot pos 61%
- Observed 4H swing pivots (last 60 closed bars): highs [$50,705, $49,734, $50,419] · lows [$48,688, $48,967, $47,676]
- Last closed 1H close: $48,662.99 (bar 2026-12-29 09:00:00 UTC / 2026-12-29 17:00:00 SGT) · ATR14 $354.92
- Rolling VWAP (DERIVED from closed 1H bars): 7D $48,489.68 (+0.36%) · 30D $48,560.00 (+0.21%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $50,705 (2026-12-25 10:00Z) $49,234.00 (-1.16%) · from 1D swing low $44,468 (2026-12-21 20:00Z) $48,222.33 (+0.91%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $46,850 · VAH $50,300 · VAL $42,800
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$45,050, $49,450] · LVN [$49,050]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $49,450 · VAH $50,300 · VAL $47,800
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$45,350, $47,150] · LVN [none]
- Volume Profile 24H (DERIVED hourly-bin approx, 24/24h closed 1H, $100 bins, 70% VA): POC $48,650 · VAH $49,200 · VAL $48,500
- POC Migration (24h rolling shift, DERIVED hourly-bin approx): 24H -$1,200 (-12 bins) · 7D $0 (+0 bins) · 30D $0 (+0 bins)
- Anchored Volume Profiles (DERIVED hourly-bin approx): swing_high_1d (96h, 100% cov): POC $49,450 / VA $48,500-$49,900 · swing_low_1d (182h, 100% cov): POC $49,450 / VA $47,300-$50,400
- Spot-Relative S/R Zones (DERIVED closed 1h/4h/1d/1w, width $89): above [$48,490-$48,560 (0.5%, 3src, untested), $48,650-$48,688 (0.8%, 3src, untested)] · inside [none] · below [$48,210-$48,222 (0.1%, 2src, untested), $47,800 (0.9%, 1src, untested)]
- VP <-> S/R Confluence (<= $100, hourly-bin approx): VP24H VAL $48,500 (above, overlap) · VP24H POC $48,650 (above, overlap) · VP24H POC $48,650 (above, near) · VP7D VAL $47,800 (below, overlap)
- Priority Zone Test Evidence (closed 1H windows in JSON): above:$48,490-$48,560(untested,0b) · below:$48,210-$48,222(untested,0b)

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.12% @ 2026-12-29 10:49:39 UTC / 2026-12-29 18:49:39 SGT): binance $48,250.31 · coinbase $48,203.26 · kraken $48,221.00 · okx $48,262.70
- Coinbase premium (Coinbase USD vs binance USDT, live): -47.05 USD (-9.75 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -11.41 bps (24/24h closed 1H) · 7D avg -9.53 bps (168/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 1H -13 BTC · 4H -431 BTC · 24H +513 BTC · 7D +993 BTC · 30D -5,469 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 48.80% (net -479 BTC on 2026-12-28)
- Visible L2 Order-Book Depth (coinbase+okx+kraken+binance [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 744 vs ask 574 BTC (imbalance +12.9%) | ±1.0%: bid 1,160 vs ask 897 BTC (imbalance +12.8%) | ±2.0%: bid 1,534 vs ask 1,063 BTC (imbalance +18.1%)
- Largest visible resting levels within ±3%: bid $47,874 (63.8 BTC on coinbase) · ask $48,588 (59.9 BTC on coinbase)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC + CoinGlass
- Funding rate (8h): OKX +0.0007% forecast (ann +0.7%, last settled +0.0013%) · Deribit +0.0018% (ann +2.0%) · CoinGlass BTC-only avg -0.0001% (ann -0.1%) · CMC all-crypto avg (mcap >= $50M) +0.0035%
- OKX funding percentile: 23.0/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 33,703 BTC ($1.63B) · Deribit 12,927 BTC ($623.14M)
- Global BTC Futures OI (CoinGlass all-venues): $35.13B (24H -0.40% · OI/MCap 1Y pctl 57.0 · Fut/Spot vol 12.88x)
- Global 24H Venue Netflow (CoinGlass BTC): Spot -$26.9M · Futures +$56.5M · Taker Buy 50.1%
- OKX OI change (settled 4H marks): 4H -140 BTC (-0.42%) · 24H -1,400 BTC (-4.04%)
- Perp basis: OKX perp vs OKX spot -0.071% (perp $48,228.40) · Deribit perp vs index +0.009%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1H/1D bars): 1H -175 BTC · 4H -1,205 BTC · 24H +54 BTC · 7D +9,316 BTC · 30D -21,121 BTC
- OKX top-trader L/S account ratio (4H): 1.36 (57.6% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2026-12-29 10:49 UTC]): 60.86% (90.4/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -28.95 vol pts
- Deribit options (8JAN27 · 9.9 DTE, >=7 DTE target): ATM IV 58.2% · 25d approx skew (P $45,000 [OI 237] − C $52,000 [OI 820]): +5.7 vol pts · total option OI 320,284 contracts
- Deribit options positioning (DERIVED from live book summary): Put/Call OI ratio 0.787 · max pain $48,000 (8JAN27)
- Upcoming Deribit option expiries (next 14D OI contracts): 30DEC26 (0.9d): 1,318 · 1JAN27 (2.9d): 17,841 · 8JAN27 (9.9d): 7,150 | largest overall: 26MAR27 (86.9d, 93,657 contracts)
- Per-expiry Deribit summary (target vs largest kept separate): 1JAN27(2.9d): OI 17,841, P/C 1.33, MP $48,000 · 8JAN27(9.9d): OI 7,150, P/C 0.67, MP $48,000 · 15JAN27(16.9d): OI 2,837, P/C 1.36, MP $49,000 · 26MAR27(86.9d): OI 93,657, P/C 0.55, MP $55,000
- BTC-Only Liquidations 24H (CoinGlass all-venues): $65.3M (longs $30.4M / 47% · shorts $34.9M)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $195.1M (longs $82.1M / 42% · shorts $113.0M · 24H -34.2%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$50,376 · 24H longs cluster ~$48,146 · 7D magnet ~$56,756 · 44.4% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-28): $48,938.60 · 30d -17.5%
- MVRV (CoinMetrics, as of 2026-12-28): 0.992 · 30d -11.4%
- Realised price: $49,329.88 (DERIVED: 2026-12-28 CoinMetrics close $48,938.60 / MVRV 0.9921 — realised cap itself is not in free tier)
- Live spot / derived realised: 0.98x (-2.19%) (vs 2026-12-28 derived realised $49,329.88)
- Active addresses: 609,826 · 30d -1.6%
- Issuance to miners (USD): $26.2M · 30d +6.9%
- SOPR suite (Algoros own-node current-day snapshot, single ledger, as of 2026-12-29 10:21 UTC): SOPR 0.959 · aSOPR 0.898 · STH-SOPR 0.992 · LTH-SOPR 0.551
- STH Cost Basis / Realized Price (Algoros current-day snapshot, as of 2026-12-29 10:21 UTC): $56,911 (live spot -15.2% vs basis)
- MVRV Z-Score (Algoros current-day snapshot, as of 2026-12-29 10:21 UTC): -0.01
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-28): -43,260.60 BTC · 7D sum -122,209.15 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 22,771.10 BTC (2026-12-28) · Whale Ratio 0.416 (2026-12-28)
- Holder valuation (Kote Charts): NUPL -0.009 (2026-12-28) · Supply in Profit 54.0% (2026-12-29) · 2Y Realized Price $73,339 (2026-12-28)
- History in store: 427 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D +$147.8M (as of 2026-12-28) · 5D +$210.8M · 20D -$1.9B (20 trading days: 2026-11-30 to 2026-12-28, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $279.19B (as of 2026-12-29) · 7D -0.05% (-$129.94M) · 30D -0.70% (-$1.96B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-28): 5.04% · 5d +1.14%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-24): 2.87% · 5d +0.35%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-29, provisional intraday): 106.42 · 5d +0.24%
- VIX (Yahoo, as of 2026-12-29, provisional intraday): 15.94 · 5d -6.24%
- S&P 500 (Yahoo, as of 2026-12-28): 7,418.97 · 5d +1.61%
- Liquidity & Credit (FRED): US Net Liq $5,856.8B (DERIVED: WALCL−TGA−RRP) · WALCL $6,758.1B (2026-12-23) · TGA $900.4B (2026-12-23) · RRP $0.8B (2026-12-28) · ECB DFR 2.75% (2026-12-28) · HY OAS 3.53% (2026-12-24)
- Fed Policy & Inflation (FRED published actuals, no consensus): Fed target 4.00-4.25% (2026-12-28) · CPI YoY 3.73% (prior 4.08%, 2026-11-01) · Core PCE YoY 3.41% (2026-11-01)
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.50
- USD Macro Calendar (ForexFactory, OK): next High: FOMC Meeting Minutes (2026-12-30 19:00 UTC, in 32.2h) · upcoming High/Med: 1
- Catalyst schedule (curated local Tier 1/2, shock=OFF): US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +242.7h) · US CPI (Dec 2026) (T1, 2027-01-13, +362.7h) · FOMC Rate Decision (T1, 2027-01-27, +704.2h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-29): 12/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52: Power-Law Gap -64.14% (Kote Charts, 2026-12-28) · BTC/Gold Z52 -1.17 (Kote Charts, 2026-12-28)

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
- Mempool backlog (mempool.space): 175,910 txs · 48.29 vMB · total fees 0.0907 BTC
- Mining & difficulty (mempool.space): hashrate 923.3 EH/s (30d +14.40%) · epoch 17.8% · est retarget +10.57% · 1657 blocks left · avg block 538s
- Tip canary (L13, mempool.space vs blockstream.info): 982151 vs 982151 · MATCH

## 9 INTRADAY RISK, CCAM/EAC & MARKET CONDITIONS · F1–F11
- Rolling 24H Binance BTCUSDT (rolling_24h_live_ticker): $48,095.82 – $49,299.99 (chg +0.09% · vol 19,313.8 BTC)
- Matched Window Summary (Binance spot / OKX perp): 15m: px -0.44% / sCVD -60 / pCVD -333 | 1h: px -0.06% / sCVD -13 / pCVD -175 | 4h: px -0.78% / sCVD -431 / pCVD -1,205 | 24h: px +0.68% / sCVD +513 / pCVD +54
- Candle-Close Anomaly Monitor (CCAM 6m/24m/144m): 1H=NORMAL · 4H=ANOMALY_FLAGGED · 1D=NORMAL · EAC=RESOLVED
- USDT/USD Peg Canary (OK): coinbase $0.99892 (-10.8 bps) · kraken $0.99892 (-10.8 bps)
- Latest RSS Headlines (event time unknown; pub time in JSON): [Cointelegraph] Putin signs law requiring crypto exchanges to withhold investor taxes | [CryptoSlate] Bitcoin’s latest AI security fears rest on findings independent researchers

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
