# PACK 94 · built 2026-12-22 16:41:33 UTC / 2026-12-23 00:41:33 SGT · navigator v1.3 · COMPLETE

## SOURCES
- structure 2026-12-22 15:00:00 UTC / 2026-12-22 23:00:00 SGT OK · spot_flow 2026-12-22 16:41:22 UTC / 2026-12-23 00:41:22 SGT OK · derivs 2026-12-22 16:41:23 UTC / 2026-12-23 00:41:23 SGT OK · onchain 2026-12-21 00:00:00 UTC / 2026-12-21 08:00:00 SGT OK · flows 2026-12-21 00:00:00 UTC / 2026-12-21 08:00:00 SGT OK · macro 2026-12-18 00:00:00 UTC / 2026-12-18 08:00:00 SGT OK · kote 2026-12-21 00:00:00 UTC / 2026-12-21 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)
- Gaps: none

## PACK SNAPSHOT DELTA (21.8h window) · trajectory vs. prior stored pack
- vs. stored pack 21.8h ago (2026-12-21 18:53:18 UTC / 2026-12-22 02:53:18 SGT): spot +1.14% · CB prem -11.5 → -8.9 bps · 24H Spot CVD -1,461 → -1,344 BTC · OKX funding +0.0039% → +0.0068% · OKX OI -198 BTC · DVOL -2.95 pts · wing skew +0.4 pts · L2 ±1% imb +14.0% → +0.9%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 469 1D / 421 4H / 1234 1H bars)
- Last closed 1D close: $45,047.52 · bar 2026-12-21 00:00:00 UTC / 2026-12-21 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $59,005.82 / $68,773.51 / $48,967.89
- Distance to SMA200 / EMA21 (1D close): -34.50% / -8.01% · live spot: -33.97% / -7.26%
- ATR14 (1D): $2,841.46 (6.31% of close) · ADX14 (1D): 44.4 · RSI14 (1D): 33.8
- Realised vol 30d (1D closes): 84.6% (97.8/100 of 1y)
- Last closed 1D spot volume: 20,757 BTC (84% of prior 9D SMA 24,689 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$51,100 (2026-12-09), $48,745 (2026-12-13), $47,478 (2026-12-19)] · lows [$40,833 (2026-12-05), $45,649 (2026-12-11), $42,507 (2026-12-16)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $51,100.24 (2026-12-09) · lower $42,507.00 (2026-12-16) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $45,562.22 (bar 2026-12-22 12:00:00 UTC / 2026-12-22 20:00:00 SGT) · ATR14 $901.54 · ADX14 12.7 · RSI14 48.3
- Observed 4H range (20 closed bars): $44,468.00 – $47,478.00 · close pos 36% · live spot pos 31%
- Observed 4H range (60 closed bars / 10d): $42,507.00 – $48,745.12 · close pos 49% · live spot pos 47%
- Observed 4H swing pivots (last 60 closed bars): highs [$47,478, $47,442, $45,917] · lows [$43,818, $46,148, $44,468]
- Last closed 1H close: $45,562.22 (bar 2026-12-22 15:00:00 UTC / 2026-12-22 23:00:00 SGT) · ATR14 $404.00
- Rolling VWAP (DERIVED from closed 1H bars): 7D $45,225.34 (+0.74%) · 30D $50,013.24 (-8.90%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $47,478 (2026-12-19 08:00Z) $45,862.30 (-0.65%) · from 1D swing low $42,507 (2026-12-16 18:00Z) $45,517.58 (+0.10%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA): POC $44,950 · VAH $52,500 · VAL $42,000
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$47,650, $59,650] · LVN [$49,250, $52,050]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA): POC $45,150 · VAH $46,500 · VAL $44,200
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$42,750, $46,950] · LVN [none]

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.10% @ 2026-12-22 16:41:22 UTC / 2026-12-23 00:41:22 SGT): binance $45,413.39 · coinbase $45,372.76 · kraken $45,368.30 · okx $45,415.90
- Coinbase premium (Coinbase USD vs binance USDT, live): -40.63 USD (-8.95 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -11.80 bps (24/24h closed 1H) · 7D avg -10.93 bps (167/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 1H -136 BTC · 4H -308 BTC · 24H -1,344 BTC · 7D +3,961 BTC · 30D -3,416 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 46.66% (net -1,386 BTC on 2026-12-21)
- Visible L2 Order-Book Depth (coinbase+okx+kraken [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 519 vs ask 437 BTC (imbalance +8.5%) | ±1.0%: bid 733 vs ask 719 BTC (imbalance +0.9%) | ±2.0%: bid 898 vs ask 829 BTC (imbalance +4.0%)
- Largest visible resting levels within ±3%: bid $45,044 (56.3 BTC on coinbase) · ask $45,761 (54.2 BTC on coinbase)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC + CoinGlass
- Funding rate (8h): OKX +0.0068% (ann +7.4%) · Deribit +0.0018% (ann +1.9%) · CoinGlass BTC-only avg +0.0061% (ann +6.7%) · CMC all-crypto avg (mcap >= $50M) +0.0041%
- OKX funding percentile: 77.0/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 31,876 BTC ($1.45B) · Deribit 15,621 BTC ($708.68M)
- Global BTC Futures OI (CoinGlass all-venues): $35.05B (24H -1.47% · OI/MCap 1Y pctl 92.0 · Fut/Spot vol 12.28x)
- Global 24H Venue Netflow (CoinGlass BTC): Spot -$166.0M · Futures -$638.7M · Taker Buy 49.3%
- OKX OI change (settled 4H marks): 4H +171 BTC (+0.54%) · 24H -129 BTC (-0.40%)
- Perp basis: OKX perp vs OKX spot -0.038% (perp $45,398.50) · Deribit perp vs index +0.024%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1H/1D bars): 1H +323 BTC · 4H +611 BTC · 24H -280 BTC · 7D -1,986 BTC · 30D -27,188 BTC
- OKX top-trader L/S account ratio (4H): 1.76 (63.7% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2026-12-22 16:41 UTC]): 63.55% (92.4/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -21.01 vol pts
- Deribit options (1JAN27 · 9.6 DTE, >=7 DTE target): ATM IV 59.1% · 25d approx skew (P $43,000 [OI 150] − C $49,000 [OI 849]): +9.0 vol pts · total option OI 474,602 contracts
- Deribit options positioning (DERIVED from live book summary): Put/Call OI ratio 0.723 · max pain $46,000 (1JAN27)
- Upcoming Deribit option expiries (next 14D OI contracts): 23DEC26 (0.6d): 1,245 · 25DEC26 (2.6d): 197,148 · 1JAN27 (9.6d): 12,184 | largest overall: 25DEC26 (2.6d, 197,148 contracts)
- BTC-Only Liquidations 24H (CoinGlass all-venues): $85.0M (longs $41.6M / 49% · shorts $43.4M)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $241.1M (longs $151.5M / 63% · shorts $89.6M · 24H -33.0%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$45,911 · 24H longs cluster ~$43,776 · 7D magnet ~$52,563 · 47.1% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-21): $44,962.18 · 30d -25.2%
- MVRV (CoinMetrics, as of 2026-12-21): 0.905 · 30d -19.9%
- Realised price: $49,673.83 (DERIVED: 2026-12-21 CoinMetrics close / MVRV — realised cap itself is not in free tier)
- Live spot / derived realised: 0.91x (-8.58%) (vs 2026-12-21 derived realised $49,673.83)
- Active addresses: 603,942 · 30d -14.1%
- Issuance to miners (USD): $16.6M · 30d -46.2%
- SOPR suite (Algoros own-node current-day snapshot, single ledger, as of 2026-12-22 15:41 UTC): SOPR 0.938 · aSOPR 0.892 · STH-SOPR 0.968 · LTH-SOPR 0.532
- STH Cost Basis / Realized Price (Algoros current-day snapshot, as of 2026-12-22 15:41 UTC): $57,627 (live spot -21.2% vs basis)
- MVRV Z-Score (Algoros current-day snapshot, as of 2026-12-22 15:41 UTC): -0.15
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-21): -5,024.15 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 17,652.66 BTC (2026-12-21) · Whale Ratio 0.215 (2026-12-21)
- Holder valuation (Kote Charts): NUPL -0.106 (2026-12-21) · Supply in Profit 43.3% (2026-12-22) · 2Y Realized Price $74,163 (2026-12-21)
- History in store: 420 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D -$193.1M (as of 2026-12-21) · 5D -$804.7M · 20D -$3.9B (20 trading days: 2026-11-23 to 2026-12-21, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $279.33B (as of 2026-12-22) · 7D -0.68% (-$1.92B) · 30D -1.30% (-$3.67B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-22, provisional intraday): 5.01% · 5d +3.60%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-18): 2.84% · 5d +1.79%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-22, provisional intraday): 106.17 · 5d +0.43%
- VIX (Yahoo, as of 2026-12-22, provisional intraday): 17.89 · 5d -29.57%
- S&P 500 (Yahoo, as of 2026-12-22, provisional intraday): 7,302.40 · 5d +5.93%
- Liquidity & Credit (FRED): US Net Liq $5,899.7B (DERIVED: WALCL−TGA−RRP) · WALCL $6,749.7B (2026-12-16) · TGA $849.7B (2026-12-16) · RRP $0.3B (2026-12-21) · ECB DFR 2.50% (2026-12-22) · HY OAS 3.57% (2026-12-21)
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.53
- USD Macro Calendar (ForexFactory, OK): next High: Core PCE Price Index m/m (2026-12-23 13:30 UTC, in 20.8h) · upcoming High/Med: 3
- Catalyst schedule (curated local Tier 1/2, shock=OFF): Deribit Q4 Quarterly Options Expiry (T1, 2026-12-25, +63.3h) · US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +404.8h) · US CPI (Dec 2026) (T1, 2027-01-13, +524.8h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-22): 12/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52: Power-Law Gap -66.96% (Kote Charts, 2026-12-21) · BTC/Gold Z52 -1.74 (DERIVED 252d closed BTC/Gold, 2026-12-21)

## 7 COMPARABILITY & METHODOLOGY
- Closed-bar convention: all kline-derived technicals, VWAP, Volume Profile, Spot CVD, and pivot highs/lows use CLOSED UTC bars only; live tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots.
- Volume Profile approximation: DERIVED by spreading each closed 1H bar's volume uniformly across its high–low $100 bins with a single-bin greedy 70% Value Area (may differ slightly from exchange/1m profiles).
- Order book vs liquidations: Section 2 L2 depth reflects visible resting exchange orders; Section 3 liquidation clusters are CoinMarketCap model ESTIMATES — never conflate them.
- On-chain price vs venue spot: CoinMetrics daily series settles ~T-1 day; never treat CoinMetrics vs live spot as a venue premium.
- On-chain ledger separation: CoinMetrics, Algoros, and Kote Charts (kotecharts.com, non-commercial attribution) are independent indexers with distinct cohort rules — never blend thresholds across vendors.
- Macro dates: Yahoo Finance reflects latest/current US market session (provisional while market is open); FRED DFII10 (real yield) carries FRED's natural 1-2 business-day publication lag.

## 8 NETWORK & PLUMBING · mempool.space + blockstream.info
- Priority fees (mempool.space, sat/vB): fast 6 · 30m 5 · 1h 4 · economy 2 · min 1
- Mempool backlog (mempool.space): 100,421 txs · 41.82 vMB · total fees 0.1508 BTC
- Mining & difficulty (mempool.space): hashrate 862.9 EH/s (30d -25.86%) · epoch 70.2% · est retarget -5.38% · 601 blocks left · avg block 635s
- Tip canary (L13, mempool.space vs blockstream.info): 981191 vs 981191 · MATCH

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
