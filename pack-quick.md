# PACK 98 · built 2026-12-23 17:13:55 UTC / 2026-12-24 01:13:55 SGT · navigator v1.3 · PARTIAL

## SOURCES
- structure 2026-12-23 16:00:00 UTC / 2026-12-24 00:00:00 SGT OK · spot_flow 2026-12-23 17:13:45 UTC / 2026-12-24 01:13:45 SGT OK · derivs 2026-12-23 17:13:46 UTC / 2026-12-24 01:13:46 SGT OK · onchain 2026-12-22 00:00:00 UTC / 2026-12-22 08:00:00 SGT OK · flows 2026-12-22 00:00:00 UTC / 2026-12-22 08:00:00 SGT OK · macro 2026-12-21 00:00:00 UTC / 2026-12-21 08:00:00 SGT OK · kote 2026-12-22 00:00:00 UTC / 2026-12-22 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)
- Gaps: none

## 24H DELTA · trajectory vs. prior stored pack
- vs. stored pack 24.5h ago (2026-12-22 16:41:33 UTC / 2026-12-23 00:41:33 SGT): spot +3.17% · CB prem -8.9 → -13.1 bps · 24H Spot CVD -1,344 → +296 BTC · OKX funding +0.0068% → +0.0100% · OKX OI +1,136 BTC · DVOL +0.92 pts · wing skew -0.7 pts · L2 ±1% imb +0.9% → +1.2%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 470 1D / 427 4H / 1259 1H bars)
- Last closed 1D close: $48,033.77 · bar 2026-12-22 00:00:00 UTC / 2026-12-22 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $58,430.17 / $68,708.39 / $48,882.97
- Distance to SMA200 / EMA21 (1D close): -30.09% / -1.74% · live spot: -31.81% / -4.15%
- ATR14 (1D): $2,991.92 (6.23% of close) · ADX14 (1D): 42.3 · RSI14 (1D): 43.4
- Realised vol 30d (1D closes): 88.0% (100.0/100 of 1y)
- Last closed 1D spot volume: 32,812 BTC (130% of prior 9D SMA 25,204 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$51,100 (2026-12-09), $48,745 (2026-12-13), $47,478 (2026-12-19)] · lows [$40,833 (2026-12-05), $45,649 (2026-12-11), $42,507 (2026-12-16)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $51,100.24 (2026-12-09) · lower $42,507.00 (2026-12-16) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $46,677.58 (bar 2026-12-23 12:00:00 UTC / 2026-12-23 20:00:00 SGT) · ATR14 $1,072.40 · ADX14 22.1 · RSI14 53.3
- Observed 4H range (20 closed bars): $44,468.00 – $49,588.00 · close pos 43% · live spot pos 47%
- Observed 4H range (60 closed bars / 10d): $42,507.00 – $49,588.00 · close pos 59% · live spot pos 61%
- Observed 4H swing pivots (last 60 closed bars): highs [$47,442, $45,917, $49,588] · lows [$43,818, $46,148, $44,468]
- Last closed 1H close: $46,752.08 (bar 2026-12-23 16:00:00 UTC / 2026-12-24 00:00:00 SGT) · ATR14 $506.60
- Rolling VWAP (DERIVED from closed 1H bars): 7D $45,822.97 (+2.03%) · 30D $49,613.00 (-5.77%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $47,478 (2026-12-19 08:00Z) $46,326.62 (+0.92%) · from 1D swing low $42,507 (2026-12-16 18:00Z) $45,850.84 (+1.97%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA): POC $46,850 · VAH $51,900 · VAL $42,000
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$45,050, $59,650] · LVN [$49,950]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA): POC $45,150 · VAH $47,000 · VAL $44,600
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$47,050, $48,050] · LVN [$46,550]

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.14% @ 2026-12-23 17:13:45 UTC / 2026-12-24 01:13:45 SGT): binance $46,853.77 · coinbase $46,792.58 · kraken $46,796.10 · okx $46,859.40
- Coinbase premium (Coinbase USD vs binance USDT, live): -61.19 USD (-13.06 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -12.70 bps (24/24h closed 1H) · 7D avg -10.81 bps (167/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 1H -137 BTC · 4H -1,355 BTC · 24H +296 BTC · 7D +3,805 BTC · 30D -2,949 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 51.17% (net +768 BTC on 2026-12-22)
- Visible L2 Order-Book Depth (coinbase+okx+kraken [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 480 vs ask 475 BTC (imbalance +0.5%) | ±1.0%: bid 701 vs ask 685 BTC (imbalance +1.2%) | ±2.0%: bid 885 vs ask 739 BTC (imbalance +9.0%)
- Largest visible resting levels within ±3%: bid $46,444 (57.5 BTC on coinbase) · ask $47,162 (56.5 BTC on coinbase)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC + CoinGlass
- Funding rate (8h): OKX +0.0100% (ann +10.9%) · Deribit +0.0039% (ann +4.3%) · CoinGlass BTC-only avg +0.0082% (ann +9.0%) · CMC all-crypto avg (mcap >= $50M) +0.0062%
- OKX funding percentile: 100.0/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 33,012 BTC ($1.55B) · Deribit 14,796 BTC ($692.41M)
- Global BTC Futures OI (CoinGlass all-venues): $36.77B (24H +5.26% · OI/MCap 1Y pctl 96.0 · Fut/Spot vol 11.40x)
- Global 24H Venue Netflow (CoinGlass BTC): Spot -$74.1M · Futures +$1.5B · Taker Buy 51.0%
- OKX OI change (settled 4H marks): 4H +555 BTC (+1.72%) · 24H +969 BTC (+3.04%)
- Perp basis: OKX perp vs OKX spot -0.050% (perp $46,835.70) · Deribit perp vs index +0.028%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1H/1D bars): 1H -43 BTC · 4H +750 BTC · 24H +6,205 BTC · 7D +6,967 BTC · 30D -28,407 BTC
- OKX top-trader L/S account ratio (4H): 1.78 (64.1% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2026-12-23 17:13 UTC]): 64.47% (92.0/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -23.49 vol pts
- Deribit options (1JAN27 · 8.6 DTE, >=7 DTE target): ATM IV 57.1% · 25d approx skew (P $44,000 [OI 892] − C $50,000 [OI 1,276]): +8.2 vol pts · total option OI 490,074 contracts
- Deribit options positioning (DERIVED from live book summary): Put/Call OI ratio 0.698 · max pain $46,000 (1JAN27)
- Upcoming Deribit option expiries (next 14D OI contracts): 24DEC26 (0.6d): 2,127 · 25DEC26 (1.6d): 195,724 · 1JAN27 (8.6d): 13,067 | largest overall: 25DEC26 (1.6d, 195,724 contracts)
- BTC-Only Liquidations 24H (CoinGlass all-venues): $335.7M (longs $106.0M / 32% · shorts $229.7M)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $571.2M (longs $205.2M / 36% · shorts $366.0M · 24H +140.8%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$47,533 · 24H longs cluster ~$45,625 · 7D magnet ~$55,509 · 42.0% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-22): $48,090.28 · 30d -21.3%
- MVRV (CoinMetrics, as of 2026-12-22): 0.969 · 30d -15.6%
- Realised price: $49,635.82 (DERIVED: 2026-12-22 CoinMetrics close / MVRV — realised cap itself is not in free tier)
- Live spot / derived realised: 0.94x (-5.60%) (vs 2026-12-22 derived realised $49,635.82)
- Active addresses: 637,727 · 30d +12.8%
- Issuance to miners (USD): $20.0M · 30d -34.2%
- SOPR suite (Algoros own-node current-day snapshot, single ledger, as of 2026-12-23 16:23 UTC): SOPR 1.003 · aSOPR 1.006 · STH-SOPR 0.999 · LTH-SOPR 1.274
- STH Cost Basis / Realized Price (Algoros current-day snapshot, as of 2026-12-23 16:23 UTC): $57,562 (live spot -18.6% vs basis)
- MVRV Z-Score (Algoros current-day snapshot, as of 2026-12-23 16:23 UTC): -0.06
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-22): -6,261.51 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 22,636.29 BTC (2026-12-22) · Whale Ratio 0.318 (2026-12-22)
- Holder valuation (Kote Charts): NUPL -0.038 (2026-12-22) · Supply in Profit 53.7% (2026-12-23) · 2Y Realized Price $74,108 (2026-12-22)
- History in store: 421 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D -$54.0M (as of 2026-12-22) · 5D -$607.9M · 20D -$3.4B (20 trading days: 2026-11-24 to 2026-12-22, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $278.98B (as of 2026-12-23) · 7D -0.73% (-$2.05B) · 30D -1.19% (-$3.36B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-23, provisional intraday): 5.04% · 5d +2.92%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-21): 2.87% · 5d +3.24%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-23, provisional intraday): 106.40 · 5d -0.20%
- VIX (Yahoo, as of 2026-12-23, provisional intraday): 16.43 · 5d -30.88%
- S&P 500 (Yahoo, as of 2026-12-23, provisional intraday): 7,335.68 · 5d +5.18%
- Liquidity & Credit (FRED): US Net Liq $5,899.7B (DERIVED: WALCL−TGA−RRP) · WALCL $6,749.7B (2026-12-16) · TGA $849.7B (2026-12-16) · RRP $0.3B (2026-12-22) · ECB DFR 2.75% (2026-12-23) · HY OAS 3.58% (2026-12-22)
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.50
- USD Macro Calendar (ForexFactory, WEEKEND_ROLLOVER): ending week complete; ForexFactory nextweek feed unavailable (404)
- Catalyst schedule (curated local Tier 1/2, shock=OFF): Deribit Q4 Quarterly Options Expiry (T1, 2026-12-25, +38.8h) · US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +380.3h) · US CPI (Dec 2026) (T1, 2027-01-13, +500.3h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-23): 10/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52: Power-Law Gap -64.79% (Kote Charts, 2026-12-22) · BTC/Gold Z52 -1.34 (DERIVED 252d closed BTC/Gold, 2026-12-22)

## 7 COMPARABILITY & METHODOLOGY
- Closed-bar convention: all kline-derived technicals, VWAP, Volume Profile, Spot CVD, and pivot highs/lows use CLOSED UTC bars only; live tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots.
- Volume Profile approximation: DERIVED by spreading each closed 1H bar's volume uniformly across its high–low $100 bins with a single-bin greedy 70% Value Area (may differ slightly from exchange/1m profiles).
- Order book vs liquidations: Section 2 L2 depth reflects visible resting exchange orders; Section 3 liquidation clusters are CoinMarketCap model ESTIMATES — never conflate them.
- On-chain price vs venue spot: CoinMetrics daily series settles ~T-1 day; never treat CoinMetrics vs live spot as a venue premium.
- On-chain ledger separation: CoinMetrics, Algoros, and Kote Charts (kotecharts.com, non-commercial attribution) are independent indexers with distinct cohort rules — never blend thresholds across vendors.
- Macro dates: Yahoo Finance reflects latest/current US market session (provisional while market is open); FRED DFII10 (real yield) carries FRED's natural 1-2 business-day publication lag.

## 8 NETWORK & PLUMBING · mempool.space + blockstream.info
- Priority fees (mempool.space, sat/vB): fast 6 · 30m 5 · 1h 1 · economy 1 · min 1
- Mempool backlog (mempool.space): 97,644 txs · 42.35 vMB · total fees 0.1510 BTC
- Mining & difficulty (mempool.space): hashrate 861.7 EH/s (30d -20.90%) · epoch 77.0% · est retarget -5.52% · 464 blocks left · avg block 636s
- Tip canary (L13, mempool.space vs blockstream.info): 981328 vs 981328 · MATCH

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
