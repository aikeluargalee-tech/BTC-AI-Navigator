# PACK 91 · built 2026-12-22 01:21:22 UTC / 2026-12-22 09:21:22 SGT · navigator v1.3 · COMPLETE

## SOURCES
- structure 2026-12-22 00:00:00 UTC / 2026-12-22 08:00:00 SGT OK · spot_flow 2026-12-22 01:21:11 UTC / 2026-12-22 09:21:11 SGT OK · derivs 2026-12-22 01:21:12 UTC / 2026-12-22 09:21:12 SGT OK · onchain 2026-12-20 00:00:00 UTC / 2026-12-20 08:00:00 SGT OK · flows 2026-12-18 00:00:00 UTC / 2026-12-18 08:00:00 SGT OK · macro 2026-12-18 00:00:00 UTC / 2026-12-18 08:00:00 SGT OK · kote 2026-12-20 00:00:00 UTC / 2026-12-20 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)
- Gaps: none

## PACK SNAPSHOT DELTA (20.1h window) · trajectory vs. prior stored pack
- vs. stored pack 20.1h ago (2026-12-21 05:14:29 UTC / 2026-12-21 13:14:29 SGT): spot -1.58% · CB prem -8.6 → -11.0 bps · 24H Spot CVD +216 → -1,717 BTC · OKX funding +0.0044% → +0.0004% · OKX OI +224 BTC · DVOL -3.63 pts · wing skew +0.1 pts · L2 ±1% imb +1.8% → +6.2%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 469 1D / 417 4H / 1219 1H bars)
- Last closed 1D close: $45,047.52 · bar 2026-12-21 00:00:00 UTC / 2026-12-21 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $59,005.82 / $68,773.51 / $48,967.89
- Distance to SMA200 / EMA21 (1D close): -34.50% / -8.01% · live spot: -34.66% / -8.23%
- ATR14 (1D): $2,841.46 (6.31% of close) · ADX14 (1D): 44.4 · RSI14 (1D): 33.8
- Realised vol 30d (1D closes): 84.6% (97.8/100 of 1y)
- Last closed 1D spot volume: 20,757 BTC (84% of prior 9D SMA 24,689 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$51,100 (2026-12-09), $48,745 (2026-12-13), $47,478 (2026-12-19)] · lows [$40,833 (2026-12-05), $45,649 (2026-12-11), $42,507 (2026-12-16)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $51,100.24 (2026-12-09) · lower $42,507.00 (2026-12-16) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $45,047.52 (bar 2026-12-21 20:00:00 UTC / 2026-12-22 04:00:00 SGT) · ATR14 $886.74 · ADX14 14.7 · RSI14 41.9
- Observed 4H range (20 closed bars): $44,468.00 – $47,478.00 · close pos 19% · live spot pos 16%
- Observed 4H range (60 closed bars / 10d): $42,507.00 – $48,745.12 · close pos 41% · live spot pos 39%
- Observed 4H swing pivots (last 60 closed bars): highs [$46,493, $47,478, $47,442] · lows [$42,507, $43,818, $46,148]
- Last closed 1H close: $45,025.52 (bar 2026-12-22 00:00:00 UTC / 2026-12-22 08:00:00 SGT) · ATR14 $351.51
- Rolling VWAP (DERIVED from closed 1H bars): 7D $45,157.28 (-0.29%) · 30D $50,219.78 (-10.34%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $47,478 (2026-12-19 08:00Z) $46,036.64 (-2.20%) · from 1D swing low $42,507 (2026-12-16 18:00Z) $45,539.83 (-1.13%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA): POC $46,850 · VAH $52,800 · VAL $42,000
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$44,950, $59,550] · LVN [$49,250, $52,050]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA): POC $45,150 · VAH $46,100 · VAL $43,800
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$42,750, $46,950] · LVN [none]

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.13% @ 2026-12-22 01:21:11 UTC / 2026-12-22 09:21:11 SGT): binance $44,939.62 · coinbase $44,890.32 · kraken $44,889.90 · okx $44,949.40
- Coinbase premium (Coinbase USD vs binance USDT, live): -49.30 USD (-10.97 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -10.54 bps (24/24h closed 1H) · 7D avg -10.79 bps (167/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 24H -1,717 BTC · 7D +4,339 BTC · 30D -3,416 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 46.66% (net -1,386 BTC on 2026-12-21)
- Visible L2 Order-Book Depth (coinbase+okx+kraken [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 447 vs ask 409 BTC (imbalance +4.5%) | ±1.0%: bid 737 vs ask 651 BTC (imbalance +6.2%) | ±2.0%: bid 1,099 vs ask 758 BTC (imbalance +18.4%)
- Largest visible resting levels within ±3%: bid $44,000 (297.6 BTC on okx) · ask $45,235 (47.2 BTC on coinbase)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC + CoinGlass
- Funding rate (8h): OKX +0.0004% (ann +0.5%) · Deribit +0.0010% (ann +1.1%) · CoinGlass BTC-only avg +0.0034% (ann +3.7%) · CMC all-crypto avg (mcap >= $50M) +0.0023%
- OKX funding percentile: 22.2/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 31,414 BTC ($1.41B) · Deribit 15,484 BTC ($695.16M)
- Global BTC Futures OI (CoinGlass all-venues): $35.62B (24H +2.27% · OI/MCap 1Y pctl 97.0 · Fut/Spot vol 12.78x)
- Global 24H Venue Netflow (CoinGlass BTC): Spot -$322.0M · Futures -$813.3M · Taker Buy 49.2%
- OKX OI change (settled 4H marks): 4H -653 BTC (-2.05%) · 24H +1,015 BTC (+3.35%)
- Perp basis: OKX perp vs OKX spot -0.059% (perp $44,923.10) · Deribit perp vs index +0.016%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1D bars): 7D -6,006 BTC · 30D -22,951 BTC
- OKX top-trader L/S account ratio (4H): 2.12 (68.0% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2026-12-22 01:21 UTC]): 66.06% (93.2/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -18.50 vol pts
- Deribit options (1JAN27 · 10.3 DTE, >=7 DTE target): ATM IV 62.6% · 25d approx skew (P $42,000 [OI 1,346] − C $48,000 [OI 347]): +8.8 vol pts · total option OI 481,042 contracts
- Deribit options positioning (DERIVED from live book summary): Put/Call OI ratio 0.756 · max pain $46,000 (1JAN27)
- Upcoming Deribit option expiries (next 14D OI contracts): 22DEC26 (0.3d): 2,293 · 25DEC26 (3.3d): 204,057 · 1JAN27 (10.3d): 11,940 | largest overall: 25DEC26 (3.3d, 204,057 contracts)
- BTC-Only Liquidations 24H (CoinGlass all-venues): $90.9M (longs $75.2M / 83% · shorts $15.7M)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $223.6M (longs $171.2M / 77% · shorts $52.4M · 24H -53.9%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$47,578 · 24H longs cluster ~$42,952 · 7D magnet ~$53,458 · 51.6% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-21): $44,962.18 · 30d -25.2%
- MVRV (CoinMetrics, as of 2026-12-20): 0.930 · 30d -15.8%
- Realised price: $49,802.98 (DERIVED: 2026-12-20 CoinMetrics close / MVRV — realised cap itself is not in free tier)
- Live spot / derived realised: 0.90x (-9.77%) (vs 2026-12-20 derived realised $49,802.98)
- Active addresses: 603,942 · 30d -14.1%
- Issuance to miners (USD): $19.7M · 30d -26.7%
- SOPR suite (Algoros own-node current-day snapshot, single ledger, as of 2026-12-22 00:07 UTC): SOPR 1.024 · aSOPR 1.079 · STH-SOPR 0.995 · LTH-SOPR 3.082
- STH Cost Basis / Realized Price (Algoros current-day snapshot, as of 2026-12-22 00:07 UTC): $57,921 (live spot -22.4% vs basis)
- MVRV Z-Score (Algoros current-day snapshot, as of 2026-12-22 00:07 UTC): -0.11
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-21): -5,024.15 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 17,652.66 BTC (2026-12-21) · Whale Ratio 0.215 (2026-12-21)
- Holder valuation (Kote Charts): NUPL -0.106 (2026-12-21) · Supply in Profit 43.3% (2026-12-22) · 2Y Realized Price $74,163 (2026-12-21)
- History in store: 419 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D +$12.6M (as of 2026-12-18) · 5D -$895.0M · 20D -$3.9B (20 trading days: 2026-11-20 to 2026-12-18, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $279.33B (as of 2026-12-22) · 7D -0.68% (-$1.90B) · 30D -1.02% (-$2.88B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-21): 5.01% · 5d +3.11%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-18): 2.84% · 5d +1.79%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-22, provisional intraday): 106.20 · 5d +0.45%
- VIX (Yahoo, as of 2026-12-21): 17.00 · 5d -30.92%
- S&P 500 (Yahoo, as of 2026-12-21): 7,349.16 · 5d +5.22%
- Liquidity & Credit (FRED): US Net Liq $5,899.7B (DERIVED: WALCL−TGA−RRP) · WALCL $6,749.7B (2026-12-16) · TGA $849.7B (2026-12-16) · RRP $0.3B (2026-12-21) · ECB DFR 2.50% (2026-12-21) · HY OAS 3.65% (2026-12-18)
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.53
- USD Macro Calendar (ForexFactory, OK): next High: Core PCE Price Index m/m (2026-12-23 13:30 UTC, in 36.1h) · upcoming High/Med: 4
- Catalyst schedule (curated local Tier 1/2, shock=OFF): Deribit Q4 Quarterly Options Expiry (T1, 2026-12-25, +78.6h) · US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +420.1h) · US CPI (Dec 2026) (T1, 2027-01-13, +540.1h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-22): 12/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52: Power-Law Gap -65.92% (Kote Charts, 2026-12-20) · BTC/Gold Z52 -1.75 (DERIVED 252d closed BTC/Gold, 2026-12-21)

## 7 COMPARABILITY & METHODOLOGY
- Closed-bar convention: all kline-derived technicals, VWAP, Volume Profile, Spot CVD, and pivot highs/lows use CLOSED UTC bars only; live tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots.
- Volume Profile approximation: DERIVED by spreading each closed 1H bar's volume uniformly across its high–low $100 bins with a single-bin greedy 70% Value Area (may differ slightly from exchange/1m profiles).
- Order book vs liquidations: Section 2 L2 depth reflects visible resting exchange orders; Section 3 liquidation clusters are CoinMarketCap model ESTIMATES — never conflate them.
- On-chain price vs venue spot: CoinMetrics daily series settles ~T-1 day; never treat CoinMetrics vs live spot as a venue premium.
- On-chain ledger separation: CoinMetrics, Algoros, and Kote Charts (kotecharts.com, non-commercial attribution) are independent indexers with distinct cohort rules — never blend thresholds across vendors.
- Macro dates: Yahoo Finance reflects latest/current US market session (provisional while market is open); FRED DFII10 (real yield) carries FRED's natural 1-2 business-day publication lag.

## 8 NETWORK & PLUMBING · mempool.space + blockstream.info
- Priority fees (mempool.space, sat/vB): fast 2 · 30m 1 · 1h 1 · economy 1 · min 1
- Mempool backlog (mempool.space): 85,459 txs · 36.76 vMB · total fees 0.0692 BTC
- Mining & difficulty (mempool.space): hashrate 884.0 EH/s (30d -25.86%) · epoch 66.7% · est retarget -4.16% · 671 blocks left · avg block 626s
- Tip canary (L13, mempool.space vs blockstream.info): 981121 vs 981121 · MATCH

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
