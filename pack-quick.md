# PACK 78 · built 2026-12-18 18:51:14 UTC / 2026-12-19 02:51:14 SGT · navigator v1.3 · PARTIAL

## SOURCES
- structure 2026-12-18 17:00:00 UTC / 2026-12-19 01:00:00 SGT OK · spot_flow 2026-12-18 18:51:06 UTC / 2026-12-19 02:51:06 SGT OK · derivs 2026-12-18 18:51:07 UTC / 2026-12-19 02:51:07 SGT OK · onchain 2026-12-17 00:00:00 UTC / 2026-12-17 08:00:00 SGT OK · flows 2026-12-17 00:00:00 UTC / 2026-12-17 08:00:00 SGT OK · macro 2026-12-16 00:00:00 UTC / 2026-12-16 08:00:00 SGT OK · kote 2026-12-17 00:00:00 UTC / 2026-12-17 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- Two paid-only on-chain pillars (real-time SOPR and exchange netflow) remain declared as gaps — not zeros
- Gaps: sopr, sth_sopr

## PACK SNAPSHOT DELTA (21.7h window) · trajectory vs. prior stored pack
- vs. stored pack 21.7h ago (2026-12-17 21:10:49 UTC / 2026-12-18 05:10:49 SGT): spot -0.53% · CB prem -8.6 → -8.8 bps · 24H Spot CVD +4,232 → -242 BTC · OKX funding +0.0081% → +0.0046% · OKX OI -127 BTC · DVOL -2.15 pts · wing skew -1.9 pts · L2 ±1% imb +3.1% → -10.5%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 465 1D / 397 4H / 1140 1H bars)
- Last closed 1D close: $44,843.37 · bar 2026-12-17 00:00:00 UTC / 2026-12-17 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $61,545.58 / $69,182.96 / $50,325.87
- Distance to SMA200 / EMA21 (1D close): -35.18% / -10.89% · live spot: -33.77% / -8.95%
- ATR14 (1D): $3,146.06 (7.02% of close) · ADX14 (1D): 47.8 · RSI14 (1D): 30.0
- Realised vol 30d (1D closes): 84.6% (98.9/100 of 1y)
- Last closed 1D spot volume: 28,590 BTC (99% of prior 9D SMA 28,997 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$61,500 (2026-12-01), $51,100 (2026-12-09), $48,745 (2026-12-13)] · lows [$57,873 (2026-11-30), $40,833 (2026-12-05), $45,649 (2026-12-11)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $51,100.24 (2026-12-09) · lower NONE_ABOVE_FLOOR (floor $40,832.87 is nearest 7-bar low) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $45,370.62 (bar 2026-12-18 12:00:00 UTC / 2026-12-18 20:00:00 SGT) · ATR14 $1,119.60 · ADX14 20.2 · RSI14 50.0
- Observed 4H range (20 closed bars): $42,507.00 – $46,493.32 · close pos 72% · live spot pos 83%
- Observed 4H range (60 closed bars / 10d): $42,507.00 – $51,100.24 · close pos 33% · live spot pos 39%
- Observed 4H swing pivots (last 60 closed bars): highs [$48,745, $46,185, $46,493] · lows [$47,405, $43,675, $42,507]
- Last closed 1H close: $45,664.34 (bar 2026-12-18 17:00:00 UTC / 2026-12-19 01:00:00 SGT) · ATR14 $578.15
- Rolling VWAP (DERIVED from closed 1H bars): 7D $45,562.59 (+0.22%) · 30D $51,388.94 (-11.14%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $48,745 (2026-12-13 05:00Z) $45,293.20 (+0.82%) · from 1D swing low $45,649 (2026-12-11 15:00Z) $45,593.61 (+0.16%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA): POC $47,550 · VAH $57,000 · VAL $41,100
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$44,950, $59,450] · LVN [$49,250, $55,150]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA): POC $45,150 · VAH $46,900 · VAL $43,300
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$42,750, $47,750] · LVN [$46,350]

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.09% @ 2026-12-18 18:51:06 UTC / 2026-12-19 02:51:06 SGT): binance $45,820.62 · coinbase $45,780.23 · kraken $45,784.30 · okx $45,822.50
- Coinbase premium (Coinbase USD vs binance USDT, live): -40.39 USD (-8.81 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -13.18 bps (24/24h closed 1H) · 7D avg -9.60 bps (168/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 24H -242 BTC · 7D +3,243 BTC · 30D -11,573 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 55.77% (net +3,297 BTC on 2026-12-17)
- Visible L2 Order-Book Depth (coinbase+okx+kraken [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 524 vs ask 613 BTC (imbalance -7.8%) | ±1.0%: bid 713 vs ask 879 BTC (imbalance -10.5%) | ±2.0%: bid 836 vs ask 1,072 BTC (imbalance -12.3%)
- Largest visible resting levels within ±3%: bid $45,409 (54.5 BTC on coinbase) · ask $46,181 (51.8 BTC on coinbase)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC
- Funding rate (8h): OKX +0.0046% (ann +5.0%) · Deribit +0.0000% (ann +0.0%) · CMC all-crypto avg (mcap >= $50M) +0.0038%
- OKX funding percentile: 53.3/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 31,283 BTC ($1.43B) · Deribit 15,736 BTC ($720.40M)
- OKX OI change (settled 4H marks): 4H +119 BTC (+0.37%) · 24H +773 BTC (+2.47%)
- Perp basis: OKX perp vs OKX spot -0.049% (perp $45,800.00) · Deribit perp vs index -0.002%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1D bars): 7D -1,990 BTC · 30D -33,409 BTC
- OKX top-trader L/S account ratio (4H): 1.71 (63.0% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2026-12-18 18:51 UTC]): 65.07% (94.0/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -19.52 vol pts
- Deribit options (1JAN27 · 13.5 DTE, >=7 DTE target): ATM IV 61.4% · 25d approx skew (P $43,000 [OI 49] − C $50,000 [OI 816]): +11.1 vol pts · total option OI 478,853 contracts
- Upcoming Deribit option expiries (next 14D OI contracts): 19DEC26 (0.5d): 7,691 · 25DEC26 (6.5d): 209,823 · 1JAN27 (13.5d): 7,023 | largest overall: 25DEC26 (6.5d, 209,823 contracts)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $430.4M (longs $223.9M / 52% · shorts $206.5M · 24H -8.0%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$46,510 · 24H longs cluster ~$42,080 · 7D magnet ~$55,494 · 36.3% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-17): $44,877.31 · 30d -30.9%
- MVRV (CoinMetrics, as of 2026-12-17): 0.901 · 30d -25.6%
- Realised price: $49,794.06 (DERIVED: 2026-12-17 CoinMetrics close / MVRV — realised cap itself is not in free tier)
- Live spot / derived realised: 0.92x (-7.98%) (vs 2026-12-17 derived realised $49,794.06)
- Active addresses: 774,725 · 30d +15.7%
- Issuance to miners (USD): $17.8M · 30d -41.1%
- SOPR / STH-SOPR: UNAVAILABLE — Algoros daily SOPR page unreachable or stale (>72h)
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-17): -81,678.95 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 50,394.45 BTC (2026-12-17) · Whale Ratio 0.375 (2026-12-17)
- Holder valuation (Kote Charts): NUPL -0.115 (2026-12-17) · Supply in Profit 43.8% (2026-12-18) · 2Y Realized Price $74,831 (2026-12-17)
- History in store: 416 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D -$91.8M (as of 2026-12-17) · 5D -$1.1B · 20D -$4.5B (20 trading days: 2026-11-19 to 2026-12-17, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $280.54B (as of 2026-12-18) · 7D -0.16% (-$436.15M) · 30D -1.88% (-$5.37B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-18, provisional intraday): 4.98% · 5d +2.01%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-16): 2.81% · 5d 0.00%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-18, provisional intraday): 106.27 · 5d +0.72%
- VIX (Yahoo, as of 2026-12-18, provisional intraday): 18.06 · 5d -22.32%
- S&P 500 (Yahoo, as of 2026-12-18, provisional intraday): 7,296.13 · 5d +3.25%
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.53
- USD Macro Calendar (ForexFactory, WEEKEND_ROLLOVER): ending week complete; ForexFactory nextweek feed unavailable (404)
- Catalyst schedule (curated local Tier 1/2, shock=OFF): Deribit Q4 Quarterly Options Expiry (T1, 2026-12-25, +157.1h) · US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +498.6h) · US CPI (Dec 2026) (T1, 2027-01-13, +618.6h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-18): 10/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52: Power-Law Gap -67.08% (Kote Charts, 2026-12-17) · BTC/Gold Z52 -1.94 (DERIVED 252d closed BTC/Gold, 2026-12-17)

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
