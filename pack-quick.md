# PACK 64 · built 2026-12-13 17:30:07 UTC / 2026-12-14 01:30:07 SGT · navigator v1.3 · PARTIAL

## SOURCES
- structure 2026-12-13 16:00:00 UTC / 2026-12-14 00:00:00 SGT OK · spot_flow 2026-12-13 17:30:00 UTC / 2026-12-14 01:30:00 SGT OK · derivs 2026-12-13 17:30:01 UTC / 2026-12-14 01:30:01 SGT OK · onchain 2026-12-12 00:00:00 UTC / 2026-12-12 08:00:00 SGT OK · flows 2026-12-11 00:00:00 UTC / 2026-12-11 08:00:00 SGT OK · macro 2026-12-10 00:00:00 UTC / 2026-12-10 08:00:00 SGT OK · kote 2026-12-12 00:00:00 UTC / 2026-12-12 08:00:00 SGT PARTIAL

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite (SOPR/aSOPR/STH/LTH) uses Algoros single-ledger daily node; exchange netflow remains UNAVAILABLE — paid on-chain tier only
- Gaps: exchange_netflow, whale_to_exchange_btc, exchange_whale_ratio

## PACK SNAPSHOT DELTA (30.5h window) · trajectory vs. prior stored pack
- vs. stored pack 30.5h ago (2026-12-12 11:02:03 UTC / 2026-12-12 19:02:03 SGT): spot +0.32% · CB prem -5.9 → -6.3 bps · 24H Spot CVD -1,889 → -1,689 BTC · OKX funding -0.0028% → -0.0027% · OKX OI +615 BTC · DVOL -1.39 pts · wing skew -3.2 pts · L2 ±1% imb +10.5% → +10.6%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 460 1D / 367 4H / 1019 1H bars)
- Last closed 1D close: $47,625.38 · bar 2026-12-12 00:00:00 UTC / 2026-12-12 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $65,083.91 / $69,895.74 / $53,470.72
- Distance to SMA200 / EMA21 (1D close): -31.86% / -10.93% · live spot: -31.59% / -10.58%
- ATR14 (1D): $3,452.11 (7.25% of close) · ADX14 (1D): 50.5 · RSI14 (1D): 32.1
- Realised vol 30d (1D closes): 86.4% (100.0/100 of 1y)
- Last closed 1D spot volume: 16,120 BTC (24% of prior 9D SMA 67,019 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$62,249 (2026-11-27), $61,500 (2026-12-01), $51,100 (2026-12-09)] · lows [$57,300 (2026-11-25), $57,873 (2026-11-30), $40,833 (2026-12-05)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $51,100.24 (2026-12-09) · lower NONE_ABOVE_FLOOR (floor $40,832.87 is nearest 7-bar low) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $47,861.15 (bar 2026-12-13 12:00:00 UTC / 2026-12-13 20:00:00 SGT) · ATR14 $937.53 · ADX14 12.2 · RSI14 50.6
- Observed 4H range (20 closed bars): $45,649.23 – $48,823.55 · close pos 70% · live spot pos 68%
- Observed 4H range (60 closed bars / 10d): $40,832.87 – $55,059.75 · close pos 49% · live spot pos 49%
- Observed 4H swing pivots (last 60 closed bars): highs [$51,100, $48,288, $48,745] · lows [$46,191, $45,649, $47,405]
- Last closed 1H close: $47,664.16 (bar 2026-12-13 16:00:00 UTC / 2026-12-14 00:00:00 SGT) · ATR14 $345.03
- Rolling VWAP (DERIVED from closed 1H bars): 7D $47,829.36 (-0.35%) · 30D $53,885.18 (-11.54%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $51,100 (2026-12-09 17:00Z) $47,957.03 (-0.61%) · from 1D swing low $40,833 (2026-12-05 13:00Z) $46,795.06 (+1.86%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA): POC $47,550 · VAH $59,800 · VAL $41,100
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$59,450, $60,550] · LVN [$55,150, $57,250]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA): POC $47,550 · VAH $48,400 · VAL $46,400
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$50,450] · LVN [none]

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.07% @ 2026-12-13 17:30:00 UTC / 2026-12-14 01:30:00 SGT): binance $47,815.46 · coinbase $47,785.18 · kraken $47,783.00 · okx $47,813.00
- Coinbase premium (Coinbase USD vs binance USDT, live): -30.28 USD (-6.33 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -4.73 bps (24/24h closed 1H) · 7D avg -5.76 bps (168/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 24H -1,689 BTC · 7D -14,402 BTC · 30D -19,715 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 43.74% (net -2,019 BTC on 2026-12-12)
- Visible L2 Order-Book Depth (coinbase+okx+kraken [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 524 vs ask 453 BTC (imbalance +7.2%) | ±1.0%: bid 699 vs ask 565 BTC (imbalance +10.6%) | ±2.0%: bid 893 vs ask 705 BTC (imbalance +11.8%)
- Largest visible resting levels within ±3%: bid $47,362 (49.4 BTC on coinbase) · ask $47,884 (41.8 BTC on kraken)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC
- Funding rate (8h): OKX -0.0027% (ann -2.9%) · Deribit -0.0005% (ann -0.6%) · CMC all-crypto avg (mcap >= $50M) +0.0010%
- OKX funding percentile: 5.6/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 32,810 BTC ($1.57B) · Deribit 16,278 BTC ($777.85M)
- OKX OI change (settled 4H marks): 4H +451 BTC (+1.39%) · 24H +191 BTC (+0.59%)
- Perp basis: OKX perp vs OKX spot -0.041% (perp $47,793.40) · Deribit perp vs index -0.005%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1D bars): 7D +8,361 BTC · 30D -35,507 BTC
- OKX top-trader L/S account ratio (4H): 1.63 (62.0% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2026-12-13 17:30 UTC]): 66.74% (96.0/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -19.68 vol pts
- Deribit options (25DEC26 · 11.6 DTE, >=7 DTE target): ATM IV 61.8% · 25d approx skew (P $45,000 [OI 7,327] − C $52,000 [OI 1,620]): +11.7 vol pts · total option OI 468,510 contracts
- Upcoming Deribit option expiries (next 14D OI contracts): 14DEC26 (0.6d): 3,098 · 18DEC26 (4.6d): 31,448 · 25DEC26 (11.6d): 205,867 | largest overall: 25DEC26 (11.6d, 205,867 contracts)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $263.8M (longs $175.2M / 66% · shorts $88.7M · 24H +118.0%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$48,179 · 24H longs cluster ~$47,349 · 7D magnet ~$48,910 · 57.6% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-12): $47,567.58 · 30d -33.3%
- MVRV (CoinMetrics, as of 2026-12-12): 0.934 · 30d -29.5%
- Realised price: $50,931.94 (DERIVED: 2026-12-12 CoinMetrics close / MVRV — realised cap itself is not in free tier)
- Live spot / derived realised: 0.94x (-6.12%) (vs 2026-12-12 derived realised $50,931.94)
- Active addresses: 608,174 · 30d -10.0%
- Issuance to miners (USD): $23.0M · 30d -13.1%
- SOPR suite (Algoros own-node current-day snapshot, single ledger, as of 2026-12-13 16:57 UTC): SOPR 0.951 · aSOPR 0.919 · STH-SOPR 0.996 · LTH-SOPR 0.749
- STH Cost Basis / Realized Price (Algoros current-day snapshot, as of 2026-12-13 16:57 UTC): $61,354 (live spot -22.1% vs basis)
- MVRV Z-Score (Algoros current-day snapshot, as of 2026-12-13 16:57 UTC): -0.11
- Exchange netflow: UNAVAILABLE — Kote Charts exchange-netflow missing or stale (>72h)
- Exchange whale flow (Kote Charts): UNAVAILABLE — whale-to-exchange / whale-ratio missing or stale (>72h)
- Holder valuation (Kote Charts): NUPL -0.072 (2026-12-12) · Supply in Profit 48.8% (2026-12-13) · 2Y Realized Price $77,249 (2026-12-12)
- History in store: 411 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D -$197.0M (as of 2026-12-11) · 5D +$620.1M · 20D -$4.3B (20 trading days: 2026-11-13 to 2026-12-11, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $281.45B (as of 2026-12-13) · 7D +1.04% (+$2.89B) · 30D -2.05% (-$5.89B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-11): 4.88% · 5d -2.77%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-10): 2.80% · 5d -5.08%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-11): 105.51 · 5d +0.51%
- VIX (Yahoo, as of 2026-12-11): 23.25 · 5d +7.29%
- S&P 500 (Yahoo, as of 2026-12-11): 7,066.17 · 5d -3.16%
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.52
- USD Macro Calendar (ForexFactory, OK): next High: Core PPI m/m (2026-12-15 13:30 UTC, in 44.0h) · upcoming High/Med: 7
- Catalyst schedule (curated local Tier 1/2, shock=OFF): Deribit Q4 Quarterly Options Expiry (T1, 2026-12-25, +278.5h) · US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +620.0h) · US CPI (Dec 2026) (T1, 2027-01-13, +740.0h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-13): 7/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52: Power-Law Gap -64.94% (Kote Charts, 2026-12-12) · BTC/Gold Z52 -1.78 (DERIVED 252d closed BTC/Gold, 2026-12-11)

## 7 COMPARABILITY & METHODOLOGY
- Closed-bar convention: all kline-derived technicals, VWAP, Volume Profile, Spot CVD, and pivot highs/lows use CLOSED UTC bars only; live tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots.
- Volume Profile approximation: DERIVED by spreading each closed 1H bar's volume uniformly across its high–low $100 bins with a single-bin greedy 70% Value Area (may differ slightly from exchange/1m profiles).
- Order book vs liquidations: Section 2 L2 depth reflects visible resting exchange orders; Section 3 liquidation clusters are CoinMarketCap model ESTIMATES — never conflate them.
- On-chain price vs venue spot: CoinMetrics daily series settles ~T-1 day; never treat CoinMetrics vs live spot as a venue premium.
- On-chain ledger separation: CoinMetrics, Algoros, and Kote Charts (kotecharts.com, non-commercial attribution) are independent indexers with distinct cohort rules — never blend thresholds across vendors.
- Macro dates: Yahoo Finance reflects latest/current US market session (provisional while market is open); FRED DFII10 (real yield) carries FRED's natural 1-2 business-day publication lag.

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
