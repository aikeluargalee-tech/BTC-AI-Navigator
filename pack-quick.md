# PACK 141 · built 2026-12-29 18:47:11 UTC / 2026-12-30 02:47:11 SGT · navigator v1.3 · COMPLETE

## SOURCES
- structure 2026-12-29 17:00:00 UTC / 2026-12-30 01:00:00 SGT OK · spot_flow 2026-12-29 18:47:02 UTC / 2026-12-30 02:47:02 SGT OK · derivs 2026-12-29 18:47:03 UTC / 2026-12-30 02:47:03 SGT OK · onchain 2026-12-28 00:00:00 UTC / 2026-12-28 08:00:00 SGT OK · flows 2026-12-28 00:00:00 UTC / 2026-12-28 08:00:00 SGT OK · macro 2026-12-24 00:00:00 UTC / 2026-12-24 08:00:00 SGT OK · kote 2026-12-28 00:00:00 UTC / 2026-12-28 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)
- Gaps: none
- Operating state: NORMAL (EAC=RESOLVED) · CCAM coverage: 1H=NORMAL · 4H=NORMAL · 1D=NORMAL

## 24H DELTA · trajectory vs. prior stored pack
- vs. stored pack 23.7h ago (2026-12-28 19:06:51 UTC / 2026-12-29 03:06:51 SGT): spot -1.14% · CB prem -10.5 → -11.7 bps · 24H Spot CVD -1,402 → +15 BTC · OKX funding +0.0066% → +0.0096% · OKX OI -188 BTC · DVOL -1.90 pts · wing skew -0.6 pts · L2 ±1% imb +4.1% → +17.6%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 476 1D / 463 4H / 1404 1H bars)
- Last closed 1D close: $49,024.35 · bar 2026-12-28 00:00:00 UTC / 2026-12-28 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $55,094.80 / $68,306.75 / $48,951.56
- Distance to SMA200 / EMA21 (1D close): -28.23% / +0.15% · live spot: -29.89% / -2.17%
- ATR14 (1D): $2,587.90 (5.28% of close) · ADX14 (1D): 28.9 · RSI14 (1D): 46.8
- Realised vol 30d (1D closes): 89.8% (99.5/100 of 1y)
- Momentum (DERIVED closed 1D/1W): 1D MACD(12,26,9) -1,570.5 / sig -2,666.9 / hist +1,096.4 · 1W (67w): RSI14 31.1 · MACD hist -3,259.2
- Stored-window drawdown (476d 1D bars): -61.15% vs peak $126,200 (2025-10-06) · trough since peak $40,833 (2026-12-05)
- Last closed 1D spot volume: 19,942 BTC (93% of prior 9D SMA 21,425 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$48,745 (2026-12-13), $47,478 (2026-12-19), $50,705 (2026-12-25)] · lows [$45,649 (2026-12-11), $42,507 (2026-12-16), $44,468 (2026-12-21)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $50,704.68 (2026-12-25) · lower $42,507.00 (2026-12-16) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $48,276.84 (bar 2026-12-29 12:00:00 UTC / 2026-12-29 20:00:00 SGT) · ATR14 $774.75 · ADX14 22.1 · RSI14 45.1
- Observed 4H range (20 closed bars): $47,676.34 – $50,419.29 · close pos 22% · live spot pos 8%
- Observed 4H range (60 closed bars / 10d): $44,468.00 – $50,704.68 · close pos 61% · live spot pos 55%
- Observed 4H swing pivots (last 60 closed bars): highs [$49,734, $50,419, $49,300] · lows [$48,688, $48,967, $47,676]
- Last closed 1H close: $48,055.84 (bar 2026-12-29 17:00:00 UTC / 2026-12-30 01:00:00 SGT) · ATR14 $357.48
- Rolling VWAP (DERIVED from closed 1H bars): 7D $48,634.26 (-1.19%) · 30D $48,489.33 (-0.89%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $50,705 (2026-12-25 10:00Z) $49,153.41 (-2.23%) · from 1D swing low $44,468 (2026-12-21 20:00Z) $48,224.20 (-0.35%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $46,850 · VAH $50,200 · VAL $42,800
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$45,050, $49,450] · LVN [$49,050]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $49,450 · VAH $50,200 · VAL $48,000
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$47,150, $48,450] · LVN [none]
- Volume Profile 24H (DERIVED hourly-bin approx, 24/24h closed 1H, $100 bins, 70% VA): POC $48,650 · VAH $49,100 · VAL $48,200
- POC Migration (24h rolling shift, DERIVED hourly-bin approx): 24H +$200 (+2 bins) · 7D $0 (+0 bins) · 30D $0 (+0 bins)
- Anchored Volume Profiles (DERIVED hourly-bin approx): swing_high_1d (104h, 100% cov): POC $49,450 / VA $48,400-$49,900 · swing_low_1d (190h, 100% cov): POC $49,450 / VA $47,400-$50,400
- Spot-Relative S/R Zones (DERIVED closed 1h/4h/1d/1w, width $89): above [$48,000 (0.2%, 1src, untested), $48,200-$48,224 (0.7%, 3src, untested)] · inside [none] · below [$47,676 (0.4%, 4src, untested), $47,442 (0.9%, 1src, untested)]
- VP <-> S/R Confluence (<= $100, hourly-bin approx): VP7D VAL $48,000 (above, overlap) · VP24H VAL $48,200 (above, overlap) · VP7D HVN $48,450 (above, near) · VP24H POC $48,650 (above, overlap)
- Priority Zone Test Evidence (closed 1H windows in JSON): above:$48,000-$48,000(untested,0b) · below:$47,676-$47,676(untested,0b)

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (DIVERGE, spread 0.15% @ 2026-12-29 18:47:02 UTC / 2026-12-30 02:47:02 SGT): binance $47,889.13 · coinbase $47,832.92 · kraken $47,817.00 · okx $47,888.80
- Coinbase premium (Coinbase USD vs binance USDT, live): -56.21 USD (-11.74 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -11.53 bps (24/24h closed 1H) · 7D avg -9.51 bps (168/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 1H +14 BTC · 4H -177 BTC · 24H +15 BTC · 7D +1,297 BTC · 30D -5,469 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 48.80% (net -479 BTC on 2026-12-28)
- Visible L2 Order-Book Depth (coinbase+okx+kraken+binance [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 727 vs ask 692 BTC (imbalance +2.5%) | ±1.0%: bid 1,173 vs ask 822 BTC (imbalance +17.6%) | ±2.0%: bid 1,658 vs ask 970 BTC (imbalance +26.2%)
- Largest visible resting levels within ±3%: bid $47,431 (64.4 BTC on coinbase) · ask $49,000 (76.2 BTC on binance)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC + CoinGlass
- Funding rate (8h): OKX +0.0096% forecast (ann +10.5%, last settled +0.0056%) · Deribit +0.0027% (ann +2.9%) · CoinGlass BTC-only avg +0.0058% (ann +6.4%) · CMC all-crypto avg (mcap >= $50M) +0.0030%
- OKX funding percentile: 86.3/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 34,072 BTC ($1.63B) · Deribit 13,094 BTC ($626.38M)
- Global BTC Futures OI (CoinGlass all-venues): $34.47B (24H -2.04% · OI/MCap 1Y pctl 56.0 · Fut/Spot vol 12.93x)
- Global 24H Venue Netflow (CoinGlass BTC): Spot -$105.0M · Futures -$422.3M · Taker Buy 49.5%
- OKX OI change (settled 4H marks): 4H -139 BTC (-0.41%) · 24H -570 BTC (-1.65%)
- Perp basis: OKX perp vs OKX spot -0.043% (perp $47,868.00) · Deribit perp vs index +0.025%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1H/1D bars): 1H +127 BTC · 4H +747 BTC · 24H +537 BTC · 7D +9,799 BTC · 30D -20,824 BTC
- OKX top-trader L/S account ratio (4H): 1.58 (61.2% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2026-12-29 18:47 UTC]): 60.20% (90.0/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -29.61 vol pts
- Deribit options (8JAN27 · 9.6 DTE, >=7 DTE target): ATM IV 54.3% · 25d approx skew (P $45,000 [OI 234] − C $51,000 [OI 136]): +5.8 vol pts · total option OI 321,385 contracts
- Deribit options positioning (DERIVED from live book summary): Put/Call OI ratio 0.787 · max pain $48,000 (8JAN27)
- Upcoming Deribit option expiries (next 14D OI contracts): 30DEC26 (0.6d): 1,811 · 1JAN27 (2.6d): 17,944 · 8JAN27 (9.6d): 7,381 | largest overall: 26MAR27 (86.6d, 93,393 contracts)
- Per-expiry Deribit summary (target vs largest kept separate): 1JAN27(2.6d): OI 17,944, P/C 1.32, MP $48,000 · 8JAN27(9.6d): OI 7,381, P/C 0.64, MP $48,000 · 15JAN27(16.6d): OI 2,950, P/C 1.40, MP $49,000 · 26MAR27(86.6d): OI 93,393, P/C 0.56, MP $55,000
- BTC-Only Liquidations 24H (CoinGlass all-venues): $71.3M (longs $46.0M / 64% · shorts $25.3M)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $248.5M (longs $131.9M / 53% · shorts $116.6M · 24H -18.3%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$50,356 · 24H longs cluster ~$46,400 · 7D magnet ~$54,802 · 42.8% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-28): $48,938.60 · 30d -17.5%
- MVRV (CoinMetrics, as of 2026-12-28): 0.992 · 30d -11.4%
- Realised price: $49,329.88 (DERIVED: 2026-12-28 CoinMetrics close $48,938.60 / MVRV 0.9921 — realised cap itself is not in free tier)
- Live spot / derived realised: 0.97x (-2.92%) (vs 2026-12-28 derived realised $49,329.88)
- Active addresses: 609,826 · 30d -1.6%
- Issuance to miners (USD): $26.2M · 30d +6.9%
- SOPR suite (Algoros own-node current-day snapshot, single ledger, as of 2026-12-29 15:54 UTC): SOPR 0.959 · aSOPR 0.898 · STH-SOPR 0.992 · LTH-SOPR 0.551
- STH Cost Basis / Realized Price (Algoros current-day snapshot, as of 2026-12-29 15:54 UTC): $56,911 (live spot -15.9% vs basis)
- MVRV Z-Score (Algoros current-day snapshot, as of 2026-12-29 15:54 UTC): -0.01
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-28): -43,260.60 BTC · 7D sum -122,209.15 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 22,771.10 BTC (2026-12-28) · Whale Ratio 0.416 (2026-12-28)
- Holder valuation (Kote Charts): NUPL -0.009 (2026-12-28) · Supply in Profit 54.0% (2026-12-29) · 2Y Realized Price $73,339 (2026-12-28)
- History in store: 427 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D +$147.8M (as of 2026-12-28) · 5D +$210.8M · 20D -$1.9B (20 trading days: 2026-11-30 to 2026-12-28, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $279.19B (as of 2026-12-29) · 7D -0.05% (-$128.49M) · 30D -0.70% (-$1.96B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-29, provisional intraday): 5.06% · 5d +1.08%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-24): 2.87% · 5d +0.35%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-29, provisional intraday): 106.79 · 5d +0.60%
- VIX (Yahoo, as of 2026-12-29, provisional intraday): 15.93 · 5d -6.29%
- S&P 500 (Yahoo, as of 2026-12-29, provisional intraday): 7,381.41 · 5d +0.44%
- Liquidity & Credit (FRED): US Net Liq $5,856.8B (DERIVED: WALCL−TGA−RRP) · WALCL $6,758.1B (2026-12-23) · TGA $900.4B (2026-12-23) · RRP $0.8B (2026-12-28) · ECB DFR 2.75% (2026-12-29) · HY OAS 3.52% (2026-12-28)
- Fed Policy & Inflation (FRED published actuals, no consensus): Fed target 4.00-4.25% (2026-12-29) · CPI YoY 3.73% (prior 4.08%, 2026-11-01) · Core PCE YoY 3.41% (2026-11-01)
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.50
- USD Macro Calendar (ForexFactory, OK): next High: FOMC Meeting Minutes (2026-12-30 19:00 UTC, in 24.2h) · upcoming High/Med: 1
- Catalyst schedule (curated local Tier 1/2, shock=OFF): US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +234.7h) · US CPI (Dec 2026) (T1, 2027-01-13, +354.7h) · FOMC Rate Decision (T1, 2027-01-27, +696.2h)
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
- Priority fees (mempool.space, sat/vB): fast 4 · 30m 3 · 1h 1 · economy 1 · min 1
- Mempool backlog (mempool.space): 181,396 txs · 51.68 vMB · total fees 0.1419 BTC
- Mining & difficulty (mempool.space): hashrate 934.7 EH/s (30d +14.40%) · epoch 20.3% · est retarget +12.85% · 1607 blocks left · avg block 542s
- Tip canary (L13, mempool.space vs blockstream.info): 982201 vs 982201 · MATCH

## 9 INTRADAY RISK, CCAM/EAC & MARKET CONDITIONS · F1–F11
- Rolling 24H Binance BTCUSDT (rolling_24h_live_ticker): $47,792.01 – $49,299.99 (chg -1.33% · vol 20,371.0 BTC)
- Matched Window Summary (Binance spot / OKX perp): 15m: px -0.02% / sCVD +14 / pCVD +109 | 1h: px -0.30% / sCVD +14 / pCVD +127 | 4h: px -0.43% / sCVD -177 / pCVD +747 | 24h: px -1.14% / sCVD +15 / pCVD +537
- Candle-Close Anomaly Monitor (CCAM 6m/24m/144m): 1H=NORMAL · 4H=NORMAL · 1D=NORMAL · EAC=RESOLVED
- USDT/USD Peg Canary (OK): coinbase $0.99890 (-11.0 bps) · kraken $0.99891 (-10.9 bps)
- Latest RSS Headlines (event time unknown; pub time in JSON): [Decrypt] Would You Let an AI Agent Trade Without Asking? One in Eight Brits Say Yes | [Cointelegraph] Crypto exchange Brasil Bitcoin halts operations after suspected $6.7M hack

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
