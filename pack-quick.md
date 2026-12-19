# PACK 80 · built 2026-12-19 02:04:23 UTC / 2026-12-19 10:04:23 SGT · navigator v1.3 · PARTIAL

## SOURCES
- structure 2026-12-19 01:00:00 UTC / 2026-12-19 09:00:00 SGT OK · spot_flow 2026-12-19 02:04:15 UTC / 2026-12-19 10:04:15 SGT OK · derivs 2026-12-19 02:04:16 UTC / 2026-12-19 10:04:16 SGT OK · onchain 2026-12-17 00:00:00 UTC / 2026-12-17 08:00:00 SGT OK · flows 2026-12-17 00:00:00 UTC / 2026-12-17 08:00:00 SGT OK · macro 2026-12-17 00:00:00 UTC / 2026-12-17 08:00:00 SGT OK · kote 2026-12-17 00:00:00 UTC / 2026-12-17 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- Two paid-only on-chain pillars (real-time SOPR and exchange netflow) remain declared as gaps — not zeros
- Gaps: sopr, sth_sopr

## 24H DELTA · trajectory vs. prior stored pack
- vs. stored pack 25.4h ago (2026-12-18 00:37:41 UTC / 2026-12-18 08:37:41 SGT): spot +3.94% · CB prem -15.1 → -11.6 bps · 24H Spot CVD +3,297 → +929 BTC · OKX funding +0.0039% → +0.0063% · OKX OI +457 BTC · DVOL +0.20 pts · wing skew -4.7 pts · L2 ±1% imb -13.1% → -12.0%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 466 1D / 399 4H / 1148 1H bars)
- Last closed 1D close: $45,741.63 · bar 2026-12-18 00:00:00 UTC / 2026-12-18 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $60,900.57 / $69,054.62 / $49,909.12
- Distance to SMA200 / EMA21 (1D close): -33.76% / -8.35% · live spot: -31.92% / -5.80%
- ATR14 (1D): $3,093.07 (6.76% of close) · ADX14 (1D): 47.3 · RSI14 (1D): 33.2
- Realised vol 30d (1D closes): 85.1% (98.9/100 of 1y)
- Last closed 1D spot volume: 27,390 BTC (94% of prior 9D SMA 29,291 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$61,500 (2026-12-01), $51,100 (2026-12-09), $48,745 (2026-12-13)] · lows [$40,833 (2026-12-05), $45,649 (2026-12-11), $42,507 (2026-12-16)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $51,100.24 (2026-12-09) · lower NONE_ABOVE_FLOOR (floor $40,832.87 is nearest 7-bar low) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $45,741.63 (bar 2026-12-18 20:00:00 UTC / 2026-12-19 04:00:00 SGT) · ATR14 $1,081.87 · ADX14 18.3 · RSI14 52.6
- Observed 4H range (20 closed bars): $42,507.00 – $46,493.32 · close pos 81% · live spot pos 100%
- Observed 4H range (60 closed bars / 10d): $42,507.00 – $51,100.24 · close pos 38% · live spot pos 52%
- Observed 4H swing pivots (last 60 closed bars): highs [$48,745, $46,185, $46,493] · lows [$43,675, $42,507, $43,818]
- Last closed 1H close: $47,022.05 (bar 2026-12-19 01:00:00 UTC / 2026-12-19 09:00:00 SGT) · ATR14 $577.19
- Rolling VWAP (DERIVED from closed 1H bars): 7D $45,542.02 (+3.25%) · 30D $51,283.47 (-8.31%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $48,745 (2026-12-13 05:00Z) $45,338.80 (+3.71%) · from 1D swing low $42,507 (2026-12-16 18:00Z) $45,122.72 (+4.21%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA): POC $47,550 · VAH $56,600 · VAL $41,100
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$44,950, $59,450] · LVN [$49,250, $55,150]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA): POC $45,150 · VAH $46,900 · VAL $43,600
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$42,750, $47,750] · LVN [$46,450]

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.12% @ 2026-12-19 02:04:15 UTC / 2026-12-19 10:04:15 SGT): binance $47,014.57 · coinbase $46,960.06 · kraken $46,964.70 · okx $47,010.20
- Coinbase premium (Coinbase USD vs binance USDT, live): -54.51 USD (-11.59 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -11.62 bps (24/24h closed 1H) · 7D avg -9.70 bps (168/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 24H +929 BTC · 7D +4,620 BTC · 30D -11,504 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 50.36% (net +199 BTC on 2026-12-18)
- Visible L2 Order-Book Depth (coinbase+okx+kraken [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 388 vs ask 492 BTC (imbalance -11.8%) | ±1.0%: bid 587 vs ask 748 BTC (imbalance -12.0%) | ±2.0%: bid 637 vs ask 869 BTC (imbalance -15.4%)
- Largest visible resting levels within ±3%: bid $46,588 (55.4 BTC on coinbase) · ask $47,200 (103.8 BTC on okx)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC
- Funding rate (8h): OKX +0.0063% (ann +6.9%) · Deribit +0.0012% (ann +1.3%) · CMC all-crypto avg (mcap >= $50M) +0.0067%
- OKX funding percentile: 68.5/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 30,929 BTC ($1.45B) · Deribit 15,552 BTC ($730.42M)
- OKX OI change (settled 4H marks): 4H -123 BTC (-0.40%) · 24H +695 BTC (+2.31%)
- Perp basis: OKX perp vs OKX spot -0.064% (perp $46,991.70) · Deribit perp vs index +0.048%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1D bars): 7D -1,990 BTC · 30D -33,409 BTC
- OKX top-trader L/S account ratio (4H): 1.76 (63.8% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2026-12-19 02:04 UTC]): 66.96% (94.4/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -18.12 vol pts
- Deribit options (1JAN27 · 13.2 DTE, >=7 DTE target): ATM IV 63.3% · 25d approx skew (P $44,000 [OI 844] − C $51,000 [OI 556]): +7.9 vol pts · total option OI 483,688 contracts
- Upcoming Deribit option expiries (next 14D OI contracts): 19DEC26 (0.2d): 7,865 · 25DEC26 (6.2d): 209,592 · 1JAN27 (13.2d): 9,193 | largest overall: 25DEC26 (6.2d, 209,592 contracts)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $515.1M (longs $149.7M / 29% · shorts $365.4M · 24H +16.0%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$48,675 · 24H longs cluster ~$44,742 · 7D magnet ~$55,983 · 42.8% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-18): $45,730.25 · 30d -27.3%
- MVRV (CoinMetrics, as of 2026-12-17): 0.901 · 30d -25.6%
- Realised price: $49,794.06 (DERIVED: 2026-12-17 CoinMetrics close / MVRV — realised cap itself is not in free tier)
- Live spot / derived realised: 0.94x (-5.58%) (vs 2026-12-17 derived realised $49,794.06)
- Active addresses: 774,725 · 30d +15.7%
- Issuance to miners (USD): $17.8M · 30d -41.1%
- SOPR / STH-SOPR: UNAVAILABLE — Algoros daily SOPR page unreachable or stale (>72h)
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-18): -31,734.78 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 25,932.72 BTC (2026-12-18) · Whale Ratio 0.342 (2026-12-18)
- Holder valuation (Kote Charts): NUPL -0.091 (2026-12-18) · Supply in Profit 45.3% (2026-12-19) · 2Y Realized Price $74,605 (2026-12-18)
- History in store: 416 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D -$91.8M (as of 2026-12-17) · 5D -$1.1B · 20D -$4.5B (20 trading days: 2026-11-19 to 2026-12-17, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $279.18B (as of 2026-12-19) · 7D -0.72% (-$2.03B) · 30D -1.99% (-$5.66B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-18): 4.98% · 5d +1.97%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-17): 2.86% · 5d +2.14%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-18, provisional intraday): 106.44 · 5d +0.88%
- VIX (Yahoo, as of 2026-12-18): 17.39 · 5d -25.20%
- S&P 500 (Yahoo, as of 2026-12-18): 7,301.33 · 5d +3.33%
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.54
- USD Macro Calendar (ForexFactory, WEEKEND_ROLLOVER): ending week complete; ForexFactory nextweek feed unavailable (404)
- Catalyst schedule (curated local Tier 1/2, shock=OFF): Deribit Q4 Quarterly Options Expiry (T1, 2026-12-25, +149.9h) · US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +491.4h) · US CPI (Dec 2026) (T1, 2027-01-13, +611.4h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-19): 12/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52: Power-Law Gap -67.08% (Kote Charts, 2026-12-17) · BTC/Gold Z52 -1.74 (DERIVED 252d closed BTC/Gold, 2026-12-18)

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
