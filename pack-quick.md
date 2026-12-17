# PACK 73 · built 2026-12-17 16:30:02 UTC / 2026-12-18 00:30:02 SGT · navigator v1.3 · PARTIAL

## SOURCES
- structure 2026-12-17 15:00:00 UTC / 2026-12-17 23:00:00 SGT OK · spot_flow 2026-12-17 16:29:54 UTC / 2026-12-18 00:29:54 SGT OK · derivs 2026-12-17 16:29:55 UTC / 2026-12-18 00:29:55 SGT OK · onchain 2026-12-16 00:00:00 UTC / 2026-12-16 08:00:00 SGT OK · flows 2026-12-16 00:00:00 UTC / 2026-12-16 08:00:00 SGT OK · macro 2026-12-15 00:00:00 UTC / 2026-12-15 08:00:00 SGT OK · kote 2026-12-16 00:00:00 UTC / 2026-12-16 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- Two paid-only on-chain pillars (real-time SOPR and exchange netflow) remain declared as gaps — not zeros
- Gaps: sopr, sth_sopr

## PACK SNAPSHOT DELTA (28.2h window) · trajectory vs. prior stored pack
- vs. stored pack 28.2h ago (2026-12-16 12:20:28 UTC / 2026-12-16 20:20:28 SGT): spot +3.76% · CB prem -13.5 → -11.6 bps · 24H Spot CVD +971 → +4,092 BTC · OKX funding +0.0045% → +0.0057% · OKX OI -260 BTC · DVOL -6.57 pts · wing skew -8.4 pts · L2 ±1% imb +2.6% → -0.9%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 464 1D / 391 4H / 1114 1H bars)
- Last closed 1D close: $44,038.03 · bar 2026-12-16 00:00:00 UTC / 2026-12-16 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $62,275.58 / $69,327.11 / $50,874.12
- Distance to SMA200 / EMA21 (1D close): -36.48% / -13.44% · live spot: -34.20% / -10.33%
- ATR14 (1D): $3,186.21 (7.24% of close) · ADX14 (1D): 48.5 · RSI14 (1D): 27.2
- Realised vol 30d (1D closes): 84.0% (98.6/100 of 1y)
- Last closed 1D spot volume: 34,991 BTC (115% of prior 9D SMA 30,397 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$61,500 (2026-12-01), $51,100 (2026-12-09), $48,745 (2026-12-13)] · lows [$57,873 (2026-11-30), $40,833 (2026-12-05), $45,649 (2026-12-11)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $51,100.24 (2026-12-09) · lower NONE_ABOVE_FLOOR (floor $40,832.87 is nearest 7-bar low) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $45,536.40 (bar 2026-12-17 12:00:00 UTC / 2026-12-17 20:00:00 SGT) · ATR14 $1,095.74 · ADX14 25.7 · RSI14 49.8
- Observed 4H range (20 closed bars): $42,507.00 – $47,406.68 · close pos 62% · live spot pos 64%
- Observed 4H range (60 closed bars / 10d): $42,507.00 – $51,100.24 · close pos 35% · live spot pos 36%
- Observed 4H swing pivots (last 60 closed bars): highs [$48,288, $48,745, $46,185] · lows [$47,405, $43,675, $42,507]
- Last closed 1H close: $45,536.40 (bar 2026-12-17 15:00:00 UTC / 2026-12-17 23:00:00 SGT) · ATR14 $559.14
- Rolling VWAP (DERIVED from closed 1H bars): 7D $45,846.08 (-0.68%) · 30D $51,810.67 (-12.11%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $48,745 (2026-12-13 05:00Z) $45,327.97 (+0.46%) · from 1D swing low $45,649 (2026-12-11 15:00Z) $45,678.26 (-0.31%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA): POC $47,550 · VAH $58,200 · VAL $41,100
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$44,950, $59,450] · LVN [$55,150, $57,250]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA): POC $46,850 · VAH $48,300 · VAL $44,900
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$44,050, $45,150] · LVN [none]

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.12% @ 2026-12-17 16:29:54 UTC / 2026-12-18 00:29:54 SGT): binance $45,619.43 · coinbase $45,566.57 · kraken $45,571.30 · okx $45,619.40
- Coinbase premium (Coinbase USD vs binance USDT, live): -52.86 USD (-11.59 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -13.38 bps (24/24h closed 1H) · 7D avg -8.77 bps (168/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 24H +4,092 BTC · 7D +2,233 BTC · 30D -11,990 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 52.06% (net +1,441 BTC on 2026-12-16)
- Visible L2 Order-Book Depth (coinbase+okx+kraken [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 464 vs ask 487 BTC (imbalance -2.4%) | ±1.0%: bid 681 vs ask 693 BTC (imbalance -0.9%) | ±2.0%: bid 870 vs ask 794 BTC (imbalance +4.6%)
- Largest visible resting levels within ±3%: bid $45,122 (52.4 BTC on coinbase) · ask $45,955 (49.0 BTC on coinbase)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC
- Funding rate (8h): OKX +0.0057% (ann +6.3%) · Deribit +0.0007% (ann +0.7%) · CMC all-crypto avg (mcap >= $50M) +0.0047%
- OKX funding percentile: 63.7/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 31,453 BTC ($1.43B) · Deribit 16,443 BTC ($749.28M)
- OKX OI change (settled 4H marks): 4H -1,502 BTC (-4.58%) · 24H -1,129 BTC (-3.48%)
- Perp basis: OKX perp vs OKX spot -0.044% (perp $45,599.10) · Deribit perp vs index +0.002%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1D bars): 7D -3,597 BTC · 30D -32,816 BTC
- OKX top-trader L/S account ratio (4H): 1.66 (62.3% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2026-12-17 16:29 UTC]): 67.87% (94.8/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -16.15 vol pts
- Deribit options (25DEC26 · 7.6 DTE, >=7 DTE target): ATM IV 67.0% · 25d approx skew (P $43,000 [OI 931] − C $49,000 [OI 532]): +12.0 vol pts · total option OI 503,141 contracts
- Upcoming Deribit option expiries (next 14D OI contracts): 18DEC26 (0.6d): 34,458 · 19DEC26 (1.6d): 6,702 · 25DEC26 (7.6d): 211,093 | largest overall: 25DEC26 (7.6d, 211,093 contracts)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $441.0M (longs $92.3M / 21% · shorts $348.7M · 24H +17.5%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$46,849 · 24H longs cluster ~$44,750 · 7D magnet ~$55,005 · 42.6% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-16): $43,946.87 · 30d -32.3%
- MVRV (CoinMetrics, as of 2026-12-16): 0.874 · 30d -27.9%
- Realised price: $50,299.86 (DERIVED: 2026-12-16 CoinMetrics close / MVRV — realised cap itself is not in free tier)
- Live spot / derived realised: 0.91x (-9.31%) (vs 2026-12-16 derived realised $50,299.86)
- Active addresses: 678,719 · 30d -0.2%
- Issuance to miners (USD): $19.5M · 30d -41.4%
- SOPR / STH-SOPR: UNAVAILABLE — Algoros daily SOPR page unreachable or stale (>72h)
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-16): -39,182.37 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 39,619.64 BTC (2026-12-16) · Whale Ratio 0.263 (2026-12-16)
- Holder valuation (Kote Charts): NUPL -0.146 (2026-12-16) · Supply in Profit 40.4% (2026-12-17) · 2Y Realized Price $75,817 (2026-12-16)
- History in store: 415 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D -$281.6M (as of 2026-12-16) · 5D -$1.0B · 20D -$4.7B (20 trading days: 2026-11-18 to 2026-12-16, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $280.30B (as of 2026-12-17) · 7D -0.31% (-$863.27M) · 30D -1.99% (-$5.69B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-17, provisional intraday): 4.97% · 5d +0.85%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-15): 2.77% · 5d -3.82%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-17, provisional intraday): 106.18 · 5d +0.48%
- VIX (Yahoo, as of 2026-12-17, provisional intraday): 20.99 · 5d -19.98%
- S&P 500 (Yahoo, as of 2026-12-17, provisional intraday): 7,153.46 · 5d +1.52%
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.52
- USD Macro Calendar (ForexFactory, OK): no upcoming High event · upcoming High/Med: 2
- Catalyst schedule (curated local Tier 1/2, shock=OFF): Deribit Q4 Quarterly Options Expiry (T1, 2026-12-25, +183.5h) · US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +525.0h) · US CPI (Dec 2026) (T1, 2027-01-13, +645.0h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-17): 8/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52: Power-Law Gap -67.65% (Kote Charts, 2026-12-16) · BTC/Gold Z52 -1.92 (DERIVED 252d closed BTC/Gold, 2026-12-16)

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
