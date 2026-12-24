# PACK 104 · built 2026-12-24 11:25:13 UTC / 2026-12-24 19:25:13 SGT · navigator v1.3 · PARTIAL

## SOURCES
- structure 2026-12-24 10:00:00 UTC / 2026-12-24 18:00:00 SGT OK · spot_flow 2026-12-24 11:25:04 UTC / 2026-12-24 19:25:04 SGT OK · derivs 2026-12-24 11:25:05 UTC / 2026-12-24 19:25:05 SGT OK · onchain 2026-12-23 00:00:00 UTC / 2026-12-23 08:00:00 SGT OK · flows 2026-12-23 00:00:00 UTC / 2026-12-23 08:00:00 SGT OK · macro 2026-12-22 00:00:00 UTC / 2026-12-22 08:00:00 SGT OK · kote 2026-12-23 00:00:00 UTC / 2026-12-23 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)
- Gaps: none

## 24H DELTA · trajectory vs. prior stored pack
- vs. stored pack 25.5h ago (2026-12-23 09:52:16 UTC / 2026-12-23 17:52:16 SGT): spot +2.21% · CB prem -12.2 → -9.9 bps · 24H Spot CVD +1,036 → -951 BTC · OKX funding +0.0100% → +0.0035% · OKX OI +1,191 BTC · wing skew -4.6 pts · L2 ±1% imb +3.3% → -0.3%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 471 1D / 431 4H / 1277 1H bars)
- Last closed 1D close: $47,067.71 · bar 2026-12-23 00:00:00 UTC / 2026-12-23 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $57,822.45 / $68,639.31 / $48,717.95
- Distance to SMA200 / EMA21 (1D close): -31.43% / -3.39% · live spot: -29.76% / -1.04%
- ATR14 (1D): $2,922.08 (6.21% of close) · ADX14 (1D): 40.3 · RSI14 (1D): 41.3
- Realised vol 30d (1D closes): 88.0% (100.0/100 of 1y)
- Last closed 1D spot volume: 22,682 BTC (84% of prior 9D SMA 27,112 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$51,100 (2026-12-09), $48,745 (2026-12-13), $47,478 (2026-12-19)] · lows [$45,649 (2026-12-11), $42,507 (2026-12-16), $44,468 (2026-12-21)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $51,100.24 (2026-12-09) · lower $42,507.00 (2026-12-16) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $47,820.59 (bar 2026-12-24 04:00:00 UTC / 2026-12-24 12:00:00 SGT) · ATR14 $946.71 · ADX14 24.6 · RSI14 60.5
- Observed 4H range (20 closed bars): $44,468.00 – $49,588.00 · close pos 65% · live spot pos 73%
- Observed 4H range (60 closed bars / 10d): $42,507.00 – $49,588.00 · close pos 75% · live spot pos 81%
- Observed 4H swing pivots (last 60 closed bars): highs [$47,442, $45,917, $49,588] · lows [$46,148, $44,468, $46,133]
- Last closed 1H close: $48,223.17 (bar 2026-12-24 10:00:00 UTC / 2026-12-24 18:00:00 SGT) · ATR14 $378.38
- Rolling VWAP (DERIVED from closed 1H bars): 7D $46,167.10 (+4.45%) · 30D $49,431.75 (-2.44%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $47,478 (2026-12-19 08:00Z) $46,471.41 (+3.77%) · from 1D swing low $44,468 (2026-12-21 20:00Z) $46,664.71 (+3.34%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA): POC $46,850 · VAH $51,700 · VAL $42,000
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$45,050, $59,550] · LVN [$49,950]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA): POC $47,150 · VAH $47,400 · VAL $45,100
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$45,350] · LVN [none]

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.11% @ 2026-12-24 11:25:04 UTC / 2026-12-24 19:25:04 SGT): binance $48,209.89 · coinbase $48,162.18 · kraken $48,157.10 · okx $48,206.30
- Coinbase premium (Coinbase USD vs binance USDT, live): -47.71 USD (-9.90 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -12.34 bps (24/24h closed 1H) · 7D avg -10.68 bps (167/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 1H -108 BTC · 4H +34 BTC · 24H -951 BTC · 7D +466 BTC · 30D -4,731 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 46.15% (net -1,748 BTC on 2026-12-23)
- Visible L2 Order-Book Depth (coinbase+okx+kraken [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 488 vs ask 491 BTC (imbalance -0.3%) | ±1.0%: bid 734 vs ask 738 BTC (imbalance -0.3%) | ±2.0%: bid 781 vs ask 839 BTC (imbalance -3.6%)
- Largest visible resting levels within ±3%: bid $46,775 (63.0 BTC on kraken) · ask $48,597 (58.6 BTC on coinbase)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC + CoinGlass
- Funding rate (8h): OKX +0.0035% (ann +3.9%) · Deribit +0.0001% (ann +0.1%) · CoinGlass BTC-only avg +0.0074% (ann +8.1%) · CMC all-crypto avg (mcap >= $50M) +0.0066%
- OKX funding percentile: 45.2/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 33,247 BTC ($1.60B) · Deribit 14,426 BTC ($694.83M)
- Global BTC Futures OI (CoinGlass all-venues): $38.06B (24H +3.68% · OI/MCap 1Y pctl 97.0 · Fut/Spot vol 12.33x)
- Global 24H Venue Netflow (CoinGlass BTC): Spot -$107.5M · Futures +$531.7M · Taker Buy 50.6%
- OKX OI change (settled 4H marks): 4H -175 BTC (-0.54%) · 24H +456 BTC (+1.42%)
- Perp basis: OKX perp vs OKX spot -0.036% (perp $48,188.80) · Deribit perp vs index +0.012%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1H/1D bars): 1H -657 BTC · 4H +262 BTC · 24H +2,078 BTC · 7D +6,967 BTC · 30D -28,407 BTC
- OKX top-trader L/S account ratio (4H): 1.51 (60.2% long accounts)
- Deribit options (1JAN27 · 7.9 DTE, >=7 DTE target): ATM IV 55.5% · 25d approx skew (P $46,000 [OI 1,332] − C $51,000 [OI 957]): +4.6 vol pts · total option OI 491,163 contracts
- Deribit options positioning (DERIVED from live book summary): Put/Call OI ratio 0.693 · max pain $46,000 (1JAN27)
- Upcoming Deribit option expiries (next 14D OI contracts): 25DEC26 (0.9d): 195,157 · 26DEC26 (1.9d): 1,286 · 1JAN27 (7.9d): 13,224 | largest overall: 25DEC26 (0.9d, 195,157 contracts)
- BTC-Only Liquidations 24H (CoinGlass all-venues): $86.9M (longs $39.6M / 46% · shorts $47.3M)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $193.5M (longs $82.7M / 43% · shorts $110.8M · 24H -64.1%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$52,217 · 24H longs cluster ~$45,503 · 7D magnet ~$56,353 · 43.3% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-23): $46,998.79 · 30d -23.3%
- MVRV (CoinMetrics, as of 2026-12-23): 0.951 · 30d -17.5%
- Realised price: $49,443.82 (DERIVED: 2026-12-23 CoinMetrics close / MVRV — realised cap itself is not in free tier)
- Live spot / derived realised: 0.98x (-2.50%) (vs 2026-12-23 derived realised $49,443.82)
- Active addresses: 620,193 · 30d -10.2%
- Issuance to miners (USD): $17.2M · 30d -46.6%
- SOPR suite (Algoros own-node current-day snapshot, single ledger, as of 2026-12-24 03:39 UTC): SOPR 0.926 · aSOPR 0.859 · STH-SOPR 0.974 · LTH-SOPR 0.579
- STH Cost Basis / Realized Price (Algoros current-day snapshot, as of 2026-12-24 03:39 UTC): $57,146 (live spot -15.6% vs basis)
- MVRV Z-Score (Algoros current-day snapshot, as of 2026-12-24 03:39 UTC): -0.08
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-23): -54,548.66 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 16,311.37 BTC (2026-12-23) · Whale Ratio 0.399 (2026-12-23)
- Holder valuation (Kote Charts): NUPL -0.054 (2026-12-23) · Supply in Profit 50.8% (2026-12-24) · 2Y Realized Price $73,643 (2026-12-23)
- History in store: 422 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D +$28.4M (as of 2026-12-23) · 5D -$297.9M · 20D -$3.1B (20 trading days: 2026-11-25 to 2026-12-23, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $278.65B (as of 2026-12-24) · 7D -0.63% (-$1.75B) · 30D -1.48% (-$4.18B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-23): 5.03% · 5d +2.72%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-22): 2.86% · 5d +3.25%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-24): 106.28 · 5d +0.21%
- VIX (Yahoo, as of 2026-12-24, provisional intraday): 15.57 · 5d -23.60%
- S&P 500 (Yahoo, as of 2026-12-23): 7,378.44 · 5d +5.80%
- Liquidity & Credit (FRED): US Net Liq $5,898.6B (DERIVED: WALCL−TGA−RRP) · WALCL $6,749.7B (2026-12-16) · TGA $849.7B (2026-12-16) · RRP $1.4B (2026-12-23) · ECB DFR 2.75% (2026-12-23) · HY OAS 3.58% (2026-12-22)
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.50
- USD Macro Calendar (ForexFactory, WEEKEND_ROLLOVER): ending week complete; ForexFactory nextweek feed unavailable (404)
- Catalyst schedule (curated local Tier 1/2, shock=OFF): Deribit Q4 Quarterly Options Expiry (T1, 2026-12-25, +20.6h) · US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +362.1h) · US CPI (Dec 2026) (T1, 2027-01-13, +482.1h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-24): 13/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52: Power-Law Gap -65.51% (Kote Charts, 2026-12-23) · BTC/Gold Z52 -1.47 (Kote Charts, 2026-12-23)

## 7 COMPARABILITY & METHODOLOGY
- Closed-bar convention: all kline-derived technicals, VWAP, Volume Profile, Spot CVD, and pivot highs/lows use CLOSED UTC bars only; live tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots.
- Volume Profile approximation: DERIVED by spreading each closed 1H bar's volume uniformly across its high–low $100 bins with a single-bin greedy 70% Value Area (may differ slightly from exchange/1m profiles).
- Order book vs liquidations: Section 2 L2 depth reflects visible resting exchange orders; Section 3 liquidation clusters are CoinMarketCap model ESTIMATES — never conflate them.
- On-chain price vs venue spot: CoinMetrics daily series settles ~T-1 day; never treat CoinMetrics vs live spot as a venue premium.
- On-chain ledger separation: CoinMetrics, Algoros, and Kote Charts (kotecharts.com, non-commercial attribution) are independent indexers with distinct cohort rules — never blend thresholds across vendors.
- Macro dates: Yahoo Finance reflects latest/current US market session (provisional while market is open); FRED DFII10 (real yield) carries FRED's natural 1-2 business-day publication lag.

## 8 NETWORK & PLUMBING · mempool.space + blockstream.info
- Priority fees (mempool.space, sat/vB): fast 3 · 30m 1 · 1h 1 · economy 1 · min 1
- Mempool backlog (mempool.space): 87,915 txs · 37.80 vMB · total fees 0.0865 BTC
- Mining & difficulty (mempool.space): hashrate 859.0 EH/s (30d -17.26%) · epoch 82.0% · est retarget -5.64% · 363 blocks left · avg block 636s
- Tip canary (L13, mempool.space vs blockstream.info): 981429 vs 981429 · MATCH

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
