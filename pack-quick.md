# PACK 96 · built 2026-12-23 02:15:42 UTC / 2026-12-23 10:15:42 SGT · navigator v1.3 · COMPLETE

## SOURCES
- structure 2026-12-23 01:00:00 UTC / 2026-12-23 09:00:00 SGT OK · spot_flow 2026-12-23 02:15:33 UTC / 2026-12-23 10:15:33 SGT OK · derivs 2026-12-23 02:15:34 UTC / 2026-12-23 10:15:34 SGT OK · onchain 2026-12-21 00:00:00 UTC / 2026-12-21 08:00:00 SGT OK · flows 2026-12-22 00:00:00 UTC / 2026-12-22 08:00:00 SGT OK · macro 2026-12-21 00:00:00 UTC / 2026-12-21 08:00:00 SGT OK · kote 2026-12-21 00:00:00 UTC / 2026-12-21 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)
- Gaps: none

## 24H DELTA · trajectory vs. prior stored pack
- vs. stored pack 24.9h ago (2026-12-22 01:21:22 UTC / 2026-12-22 09:21:22 SGT): spot +4.57% · CB prem -11.0 → -13.7 bps · 24H Spot CVD -1,717 → +1,057 BTC · OKX funding +0.0004% → +0.0100% · OKX OI -262 BTC · DVOL +3.14 pts · wing skew +0.1 pts · L2 ±1% imb +6.2% → -5.4%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 470 1D / 423 4H / 1244 1H bars)
- Last closed 1D close: $48,033.77 · bar 2026-12-22 00:00:00 UTC / 2026-12-22 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $58,430.17 / $68,708.39 / $48,882.97
- Distance to SMA200 / EMA21 (1D close): -30.09% / -1.74% · live spot: -31.61% / -3.87%
- ATR14 (1D): $2,991.92 (6.23% of close) · ADX14 (1D): 42.3 · RSI14 (1D): 43.4
- Realised vol 30d (1D closes): 88.0% (100.0/100 of 1y)
- Last closed 1D spot volume: 32,812 BTC (130% of prior 9D SMA 25,204 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$51,100 (2026-12-09), $48,745 (2026-12-13), $47,478 (2026-12-19)] · lows [$40,833 (2026-12-05), $45,649 (2026-12-11), $42,507 (2026-12-16)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $51,100.24 (2026-12-09) · lower $42,507.00 (2026-12-16) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $48,033.77 (bar 2026-12-22 20:00:00 UTC / 2026-12-23 04:00:00 SGT) · ATR14 $1,122.04 · ADX14 15.1 · RSI14 64.5
- Observed 4H range (20 closed bars): $44,468.00 – $49,588.00 · close pos 70% · live spot pos 49%
- Observed 4H range (60 closed bars / 10d): $42,507.00 – $49,588.00 · close pos 78% · live spot pos 63%
- Observed 4H swing pivots (last 60 closed bars): highs [$47,478, $47,442, $45,917] · lows [$43,818, $46,148, $44,468]
- Last closed 1H close: $47,237.17 (bar 2026-12-23 01:00:00 UTC / 2026-12-23 09:00:00 SGT) · ATR14 $648.98
- Rolling VWAP (DERIVED from closed 1H bars): 7D $45,466.57 (+3.89%) · 30D $49,899.05 (-5.33%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $47,478 (2026-12-19 08:00Z) $46,207.54 (+2.23%) · from 1D swing low $42,507 (2026-12-16 18:00Z) $45,742.76 (+3.27%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA): POC $45,150 · VAH $52,400 · VAL $42,000
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$47,650, $59,650] · LVN [$49,950, $52,050]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA): POC $45,150 · VAH $47,000 · VAL $44,300
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$44,050, $47,050] · LVN [$46,650]

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.14% @ 2026-12-23 02:15:33 UTC / 2026-12-23 10:15:33 SGT): binance $46,992.76 · coinbase $46,928.44 · kraken $46,935.10 · okx $46,990.20
- Coinbase premium (Coinbase USD vs binance USDT, live): -64.32 USD (-13.69 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -11.91 bps (24/24h closed 1H) · 7D avg -10.90 bps (167/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 1H -225 BTC · 4H +426 BTC · 24H +1,057 BTC · 7D +4,959 BTC · 30D -2,949 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 51.17% (net +768 BTC on 2026-12-22)
- Visible L2 Order-Book Depth (coinbase+okx+kraken [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 363 vs ask 549 BTC (imbalance -20.4%) | ±1.0%: bid 626 vs ask 697 BTC (imbalance -5.4%) | ±2.0%: bid 822 vs ask 753 BTC (imbalance +4.4%)
- Largest visible resting levels within ±3%: bid $46,547 (47.6 BTC on coinbase) · ask $47,000 (166.4 BTC on okx)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC + CoinGlass
- Funding rate (8h): OKX +0.0100% (ann +10.9%) · Deribit +0.0122% (ann +13.4%) · CoinGlass BTC-only avg +0.0096% (ann +10.5%) · CMC all-crypto avg (mcap >= $50M) +0.0067%
- OKX funding percentile: 100.0/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 31,152 BTC ($1.46B) · Deribit 15,079 BTC ($707.69M)
- Global BTC Futures OI (CoinGlass all-venues): $36.21B (24H +1.60% · OI/MCap 1Y pctl 93.0 · Fut/Spot vol 11.46x)
- Global 24H Venue Netflow (CoinGlass BTC): Spot -$29.4M · Futures +$858.7M · Taker Buy 50.6%
- OKX OI change (settled 4H marks): 4H -225 BTC (-0.72%) · 24H -193 BTC (-0.62%)
- Perp basis: OKX perp vs OKX spot -0.036% (perp $46,970.90) · Deribit perp vs index +0.029%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1H/1D bars): 1H +279 BTC · 4H +880 BTC · 24H +4,023 BTC · 7D -1,986 BTC · 30D -27,188 BTC
- OKX top-trader L/S account ratio (4H): 1.72 (63.2% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2026-12-23 02:15 UTC]): 69.20% (95.2/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -18.76 vol pts
- Deribit options (1JAN27 · 9.2 DTE, >=7 DTE target): ATM IV 63.5% · 25d approx skew (P $44,000 [OI 888] − C $50,000 [OI 1,316]): +9.0 vol pts · total option OI 477,145 contracts
- Deribit options positioning (DERIVED from live book summary): Put/Call OI ratio 0.713 · max pain $46,000 (1JAN27)
- Upcoming Deribit option expiries (next 14D OI contracts): 23DEC26 (0.2d): 1,706 · 25DEC26 (2.2d): 195,061 · 1JAN27 (9.2d): 12,460 | largest overall: 25DEC26 (2.2d, 195,061 contracts)
- BTC-Only Liquidations 24H (CoinGlass all-venues): $349.1M (longs $93.0M / 27% · shorts $256.2M)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $630.1M (longs $229.1M / 36% · shorts $400.9M · 24H +183.3%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$52,190 · 24H longs cluster ~$45,450 · 7D magnet ~$56,840 · 46.5% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-22): $48,090.28 · 30d -21.3%
- MVRV (CoinMetrics, as of 2026-12-21): 0.905 · 30d -19.9%
- Realised price: $49,673.83 (DERIVED: 2026-12-21 CoinMetrics close / MVRV — realised cap itself is not in free tier)
- Live spot / derived realised: 0.95x (-5.40%) (vs 2026-12-21 derived realised $49,673.83)
- Active addresses: 637,727 · 30d +12.8%
- Issuance to miners (USD): $20.0M · 30d -34.2%
- SOPR suite (Algoros own-node current-day snapshot, single ledger, as of 2026-12-23 02:01 UTC): SOPR 1.003 · aSOPR 1.006 · STH-SOPR 0.999 · LTH-SOPR 1.274
- STH Cost Basis / Realized Price (Algoros current-day snapshot, as of 2026-12-23 02:01 UTC): $57,562 (live spot -18.4% vs basis)
- MVRV Z-Score (Algoros current-day snapshot, as of 2026-12-23 02:01 UTC): -0.06
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-22): -6,261.51 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 22,636.29 BTC (2026-12-22) · Whale Ratio 0.318 (2026-12-22)
- Holder valuation (Kote Charts): NUPL -0.038 (2026-12-22) · Supply in Profit 53.7% (2026-12-23) · 2Y Realized Price $74,108 (2026-12-22)
- History in store: 420 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D -$58.3M (as of 2026-12-22) · 5D -$612.2M · 20D -$3.4B (20 trading days: 2026-11-24 to 2026-12-22, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $278.98B (as of 2026-12-23) · 7D -0.73% (-$2.05B) · 30D -1.19% (-$3.36B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-22): 5.01% · 5d +3.55%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-21): 2.87% · 5d +3.24%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-23, provisional intraday): 106.18 · 5d -0.41%
- VIX (Yahoo, as of 2026-12-22): 17.35 · 5d -31.69%
- S&P 500 (Yahoo, as of 2026-12-22): 7,318.07 · 5d +6.16%
- Liquidity & Credit (FRED): US Net Liq $5,899.7B (DERIVED: WALCL−TGA−RRP) · WALCL $6,749.7B (2026-12-16) · TGA $849.7B (2026-12-16) · RRP $0.3B (2026-12-22) · ECB DFR 2.50% (2026-12-22) · HY OAS 3.57% (2026-12-21)
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.50
- USD Macro Calendar (ForexFactory, OK): next High: Core PCE Price Index m/m (2026-12-23 13:30 UTC, in 11.2h) · upcoming High/Med: 3
- Catalyst schedule (curated local Tier 1/2, shock=OFF): Deribit Q4 Quarterly Options Expiry (T1, 2026-12-25, +53.7h) · US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +395.2h) · US CPI (Dec 2026) (T1, 2027-01-13, +515.2h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-23): 10/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52: Power-Law Gap -66.96% (Kote Charts, 2026-12-21) · BTC/Gold Z52 -1.34 (DERIVED 252d closed BTC/Gold, 2026-12-22)

## 7 COMPARABILITY & METHODOLOGY
- Closed-bar convention: all kline-derived technicals, VWAP, Volume Profile, Spot CVD, and pivot highs/lows use CLOSED UTC bars only; live tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots.
- Volume Profile approximation: DERIVED by spreading each closed 1H bar's volume uniformly across its high–low $100 bins with a single-bin greedy 70% Value Area (may differ slightly from exchange/1m profiles).
- Order book vs liquidations: Section 2 L2 depth reflects visible resting exchange orders; Section 3 liquidation clusters are CoinMarketCap model ESTIMATES — never conflate them.
- On-chain price vs venue spot: CoinMetrics daily series settles ~T-1 day; never treat CoinMetrics vs live spot as a venue premium.
- On-chain ledger separation: CoinMetrics, Algoros, and Kote Charts (kotecharts.com, non-commercial attribution) are independent indexers with distinct cohort rules — never blend thresholds across vendors.
- Macro dates: Yahoo Finance reflects latest/current US market session (provisional while market is open); FRED DFII10 (real yield) carries FRED's natural 1-2 business-day publication lag.

## 8 NETWORK & PLUMBING · mempool.space + blockstream.info
- Priority fees (mempool.space, sat/vB): fast 2 · 30m 1 · 1h 1 · economy 1 · min 1
- Mempool backlog (mempool.space): 93,165 txs · 40.08 vMB · total fees 0.0717 BTC
- Mining & difficulty (mempool.space): hashrate 870.7 EH/s (30d -20.90%) · epoch 73.6% · est retarget -4.50% · 533 blocks left · avg block 629s
- Tip canary (L13, mempool.space vs blockstream.info): 981259 vs 981259 · MATCH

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
