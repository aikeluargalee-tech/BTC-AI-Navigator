# PACK 82 · built 2026-12-19 14:04:53 UTC / 2026-12-19 22:04:53 SGT · navigator v1.3 · PARTIAL

## SOURCES
- structure 2026-12-19 13:00:00 UTC / 2026-12-19 21:00:00 SGT OK · spot_flow 2026-12-19 14:04:45 UTC / 2026-12-19 22:04:45 SGT OK · derivs 2026-12-19 14:04:47 UTC / 2026-12-19 22:04:47 SGT OK · onchain 2026-12-18 00:00:00 UTC / 2026-12-18 08:00:00 SGT OK · flows 2026-12-18 00:00:00 UTC / 2026-12-18 08:00:00 SGT OK · macro 2026-12-17 00:00:00 UTC / 2026-12-17 08:00:00 SGT OK · kote 2026-12-18 00:00:00 UTC / 2026-12-18 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- Two paid-only on-chain pillars (real-time SOPR and exchange netflow) remain declared as gaps — not zeros
- Gaps: sopr, sth_sopr

## 24H DELTA · trajectory vs. prior stored pack
- vs. stored pack 24.3h ago (2026-12-18 13:48:42 UTC / 2026-12-18 21:48:42 SGT): spot +7.29% · CB prem -12.0 → -8.8 bps · 24H Spot CVD +263 → +2,050 BTC · OKX funding +0.0065% → +0.0054% · OKX OI +531 BTC · DVOL -1.66 pts · wing skew -6.4 pts · L2 ±1% imb +9.8% → -0.7%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 466 1D / 402 4H / 1160 1H bars)
- Last closed 1D close: $45,741.63 · bar 2026-12-18 00:00:00 UTC / 2026-12-18 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $60,900.57 / $69,054.62 / $49,909.12
- Distance to SMA200 / EMA21 (1D close): -33.76% / -8.35% · live spot: -31.53% / -5.26%
- ATR14 (1D): $3,093.07 (6.76% of close) · ADX14 (1D): 47.3 · RSI14 (1D): 33.2
- Realised vol 30d (1D closes): 85.1% (98.9/100 of 1y)
- Last closed 1D spot volume: 27,390 BTC (94% of prior 9D SMA 29,291 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$61,500 (2026-12-01), $51,100 (2026-12-09), $48,745 (2026-12-13)] · lows [$40,833 (2026-12-05), $45,649 (2026-12-11), $42,507 (2026-12-16)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $51,100.24 (2026-12-09) · lower NONE_ABOVE_FLOOR (floor $40,832.87 is nearest 7-bar low) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $47,230.51 (bar 2026-12-19 08:00:00 UTC / 2026-12-19 16:00:00 SGT) · ATR14 $1,044.93 · ADX14 19.7 · RSI14 61.9
- Observed 4H range (20 closed bars): $42,507.00 – $47,478.00 · close pos 95% · live spot pos 96%
- Observed 4H range (60 closed bars / 10d): $42,507.00 – $51,100.24 · close pos 55% · live spot pos 56%
- Observed 4H swing pivots (last 60 closed bars): highs [$48,745, $46,185, $46,493] · lows [$43,675, $42,507, $43,818]
- Last closed 1H close: $47,299.10 (bar 2026-12-19 13:00:00 UTC / 2026-12-19 21:00:00 SGT) · ATR14 $418.31
- Rolling VWAP (DERIVED from closed 1H bars): 7D $45,527.95 (+3.89%) · 30D $51,177.04 (-7.58%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $48,745 (2026-12-13 05:00Z) $45,413.21 (+4.15%) · from 1D swing low $42,507 (2026-12-16 18:00Z) $45,323.29 (+4.36%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA): POC $47,550 · VAH $56,300 · VAL $41,100
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$44,950, $59,450] · LVN [$49,250, $55,150]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA): POC $45,150 · VAH $46,900 · VAL $43,600
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$42,750, $47,850] · LVN [$46,450]

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.09% @ 2026-12-19 14:04:45 UTC / 2026-12-19 22:04:45 SGT): binance $47,283.41 · coinbase $47,241.98 · kraken $47,242.90 · okx $47,278.00
- Coinbase premium (Coinbase USD vs binance USDT, live): -41.43 USD (-8.76 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -9.05 bps (24/24h closed 1H) · 7D avg -9.91 bps (168/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 24H +2,050 BTC · 7D +6,151 BTC · 30D -11,504 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 50.36% (net +199 BTC on 2026-12-18)
- Visible L2 Order-Book Depth (coinbase+okx+kraken [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 451 vs ask 444 BTC (imbalance +0.8%) | ±1.0%: bid 659 vs ask 669 BTC (imbalance -0.7%) | ±2.0%: bid 714 vs ask 804 BTC (imbalance -5.9%)
- Largest visible resting levels within ±3%: bid $46,871 (49.1 BTC on coinbase) · ask $48,590 (166.0 BTC on coinbase)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC
- Funding rate (8h): OKX +0.0054% (ann +5.9%) · Deribit +0.0006% (ann +0.6%) · CMC all-crypto avg (mcap >= $50M) +0.0058%
- OKX funding percentile: 61.1/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 32,512 BTC ($1.54B) · Deribit 14,992 BTC ($708.34M)
- OKX OI change (settled 4H marks): 4H +336 BTC (+1.04%) · 24H +635 BTC (+1.99%)
- Perp basis: OKX perp vs OKX spot -0.053% (perp $47,262.90) · Deribit perp vs index +0.027%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1D bars): 7D -1,990 BTC · 30D -33,409 BTC
- OKX top-trader L/S account ratio (4H): 1.51 (60.2% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2026-12-19 14:04 UTC]): 66.12% (94.0/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -18.96 vol pts
- Deribit options (1JAN27 · 12.7 DTE, >=7 DTE target): ATM IV 63.7% · 25d approx skew (P $44,000 [OI 748] − C $52,000 [OI 375]): +6.4 vol pts · total option OI 480,686 contracts
- Upcoming Deribit option expiries (next 14D OI contracts): 20DEC26 (0.7d): 2,559 · 25DEC26 (5.7d): 210,523 · 1JAN27 (12.7d): 9,643 | largest overall: 25DEC26 (5.7d, 210,523 contracts)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $449.7M (longs $68.9M / 15% · shorts $380.8M · 24H -2.6%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$48,612 · 24H longs cluster ~$44,634 · 7D magnet ~$57,314 · 36.2% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-18): $45,730.25 · 30d -27.3%
- MVRV (CoinMetrics, as of 2026-12-18): 0.919 · 30d -21.9%
- Realised price: $49,773.87 (DERIVED: 2026-12-18 CoinMetrics close / MVRV — realised cap itself is not in free tier)
- Live spot / derived realised: 0.95x (-5.00%) (vs 2026-12-18 derived realised $49,773.87)
- Active addresses: 671,557 · 30d -2.4%
- Issuance to miners (USD): $16.9M · 30d -45.4%
- SOPR / STH-SOPR: UNAVAILABLE — Algoros daily SOPR page unreachable or stale (>72h)
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-18): -31,734.78 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 25,932.72 BTC (2026-12-18) · Whale Ratio 0.342 (2026-12-18)
- Holder valuation (Kote Charts): NUPL -0.091 (2026-12-18) · Supply in Profit 45.3% (2026-12-19) · 2Y Realized Price $74,605 (2026-12-18)
- History in store: 417 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D +$12.6M (as of 2026-12-18) · 5D -$895.0M · 20D -$3.9B (20 trading days: 2026-11-20 to 2026-12-18, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $279.18B (as of 2026-12-19) · 7D -0.72% (-$2.03B) · 30D -1.99% (-$5.66B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-18): 4.98% · 5d +1.97%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-17): 2.86% · 5d +2.14%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-18): 106.29 · 5d +0.74%
- VIX (Yahoo, as of 2026-12-18): 17.39 · 5d -25.20%
- S&P 500 (Yahoo, as of 2026-12-18): 7,301.33 · 5d +3.33%
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.54
- USD Macro Calendar (ForexFactory, WEEKEND_ROLLOVER): ending week complete; ForexFactory nextweek feed unavailable (404)
- Catalyst schedule (curated local Tier 1/2, shock=OFF): Deribit Q4 Quarterly Options Expiry (T1, 2026-12-25, +137.9h) · US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +479.4h) · US CPI (Dec 2026) (T1, 2027-01-13, +599.4h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-19): 12/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52: Power-Law Gap -66.41% (Kote Charts, 2026-12-18) · BTC/Gold Z52 -1.74 (DERIVED 252d closed BTC/Gold, 2026-12-18)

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
