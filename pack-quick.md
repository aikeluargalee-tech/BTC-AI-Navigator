# PACK 43 · built 2026-12-07 07:57:54 UTC / 2026-12-07 15:57:54 SGT · navigator v1.1 · COMPLETE

## SOURCES
- structure 2026-12-07 06:00:00 UTC / 2026-12-07 14:00:00 SGT OK · spot_flow 2026-12-07 07:57:44 UTC / 2026-12-07 15:57:44 SGT OK · derivs 2026-12-07 07:57:45 UTC / 2026-12-07 15:57:45 SGT OK · onchain 2026-12-06 00:00:00 UTC / 2026-12-06 08:00:00 SGT OK · flows 2026-12-07 00:00:00 UTC / 2026-12-07 08:00:00 SGT OK · macro 2026-12-07 07:47:47 UTC / 2026-12-07 15:47:47 SGT OK · kote 2026-12-07 00:00:00 UTC / 2026-12-07 08:00:00 SGT OK

## FLAGS
- Every indicator uses CLOSED UTC bars only; forming candles are excluded
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)

## 24H DELTA · trajectory vs. prior stored pack
- vs. stored pack 24.6h ago (2026-12-06 07:24:05 UTC / 2026-12-06 15:24:05 SGT): spot +9.79% · CB prem -12.2 → -5.5 bps · 24H Spot CVD -1,264 → -2,624 BTC · OKX funding +0.0019% → -0.0108% · OKX OI +1,367 BTC · DVOL -16.50 pts · wing skew -14.4 pts · L2 ±1% imb +21.2% → +10.3%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 454 1D / 328 4H / 865 1H bars)
- Last closed 1D close: $46,428.74 · bar 2026-12-06 00:00:00 UTC / 2026-12-06 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $69,225.59 / $70,763.37 / $57,884.31
- Distance to SMA200 / EMA21 (1D): -34.39% / -19.79%
- ATR14 (1D): $3,922.47 (8.45% of close) · ADX14 (1D): 53.6 · RSI14 (1D): 22.5
- Realised vol 30d (1D closes): 78.4% (92.1/100 of 1y)
- Last closed 1D spot volume: 44,661 BTC (81% of prior 9D SMA 55,248 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$64,603 (2026-11-23), $62,249 (2026-11-27), $61,500 (2026-12-01)] · lows [$55,130 (2026-11-21), $57,300 (2026-11-25), $57,873 (2026-11-30)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $61,500.00 (2026-12-01) · lower NONE_BELOW_CLOSE · 45d structural floor $55,130.00 (2026-11-21)
- Last closed 4H close: $47,201.60 (bar 2026-12-07 00:00:00 UTC / 2026-12-07 08:00:00 SGT) · ATR14 $2,065.90 · ADX14 49.6 · RSI14 43.6
- Observed 4H range (20 closed bars): $40,832.87 – $54,574.01 · close pos 46% · live spot pos 51%
- Observed 4H range (60 closed bars / 10d): $40,832.87 – $62,248.91 · close pos 30% · live spot pos 33%
- Observed 4H swing pivots (last 60 closed bars): highs [$60,751, $52,762, $47,314] · lows [$50,855, $42,000, $40,833]
- Last closed 1H close: $48,118.40 (bar 2026-12-07 06:00:00 UTC / 2026-12-07 14:00:00 SGT) · ATR14 $784.94
- Rolling VWAP (DERIVED from closed 1H bars): 7D $49,844.36 (-3.46%) · 30D $56,911.93 (-15.45%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $61,500 (2026-12-01 11:00Z) $49,225.14 (-2.25%) · from 1D swing low $57,873 (2026-11-30 20:00Z) $49,579.91 (-2.95%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA): POC $59,350 · VAH $66,100 · VAL $46,000
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$60,550, $64,750] · LVN [$49,850, $55,150]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA): POC $43,950 · VAH $52,800 · VAL $41,100
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$52,450, $59,550] · LVN [$47,250, $49,850]

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.06% @ 2026-12-07 07:57:44 UTC / 2026-12-07 15:57:44 SGT): binance $47,894.73 · coinbase $47,868.22 · kraken $47,864.90 · okx $47,882.40
- Coinbase premium (Coinbase USD vs binance USDT, live): -26.51 USD (-5.54 bps)
- Coinbase premium rolling (DERIVED hourly-bucketed snapshots): 24H avg -7.85 bps (4h snaps) · 7D avg -15.19 bps (27h snaps)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 24H -2,624 BTC · 7D -668 BTC · 30D -6,230 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 48.12% (net -1,677 BTC on 2026-12-06)
- Visible L2 Order-Book Depth (coinbase+okx+kraken REST snapshot — visible resting book only): ±0.5%: bid 399 vs ask 326 BTC (imbalance +10.0%) | ±1.0%: bid 593 vs ask 482 BTC (imbalance +10.3%) | ±2.0%: bid 733 vs ask 643 BTC (imbalance +6.6%)
- Largest visible resting levels within ±3%: bid $46,755 (52.3 BTC on kraken) · ask $48,900 (50.0 BTC on kraken)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC
- Funding rate (8h): OKX -0.0108% (ann -11.8%) · Deribit -0.0181% (ann -19.8%) · CMC market avg -0.0024%
- OKX funding percentile: 0.0/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 34,017 BTC ($1.63B) · Deribit 19,224 BTC ($920.20M)
- OKX OI change (settled 4H marks): 4H +2,737 BTC (+8.76%) · 24H +1,315 BTC (+4.02%)
- Perp basis: OKX perp vs OKX spot -0.040% (perp $47,863.20) · Deribit perp vs index -0.031%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1D bars): 7D -31,261 BTC · 30D -61,807 BTC
- OKX top-trader L/S account ratio (4H): 1.47 (59.5% long accounts)
- Deribit DVOL (30d implied vol): 76.49% (98.8/100 of 251d) · variance premium (DVOL − RV30d) -1.89 vol pts
- Deribit options (18DEC26 · 11.0 DTE, >=7 DTE target): ATM IV 84.0% · wing IV spread (0.75x put − 1.25x call, not delta-based): +28.8 vol pts · total option OI 459,351 contracts
- Upcoming Deribit option expiries (next 14D OI contracts): 7DEC26 (0.0d): 7,616 · 11DEC26 (4.0d): 31,038 · 18DEC26 (11.0d): 20,058 | largest overall: 25DEC26 (18.0d, 198,829 contracts)
- Liquidations 24H (ESTIMATED CMC aggregate): $561.0M (longs $205.9M / 37% · shorts $355.1M · 24H -66.8%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$48,594 · 24H longs cluster ~$43,251 · 7D magnet ~$56,224 · 52.0% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics · daily
- Price (CoinMetrics 1D, as of 2026-12-06): $46,334.58 · 30d -38.9%
- MVRV (CoinMetrics, as of 2026-12-06): 0.895 · 30d -36.3%
- Realised price: $51,760.23 (DERIVED: 2026-12-06 CoinMetrics close / MVRV — realised cap itself is not in free tier)
- Price / derived realised: 0.90x (same-day 2026-12-06 basis)
- Active addresses: 711,944 · 30d +0.7%
- Issuance to miners (USD): $20.6M · 30d -36.2%
- SOPR suite (Algoros own-node daily, single ledger, as of 2026-12-07): SOPR 0.978 · aSOPR 0.961 · STH-SOPR 0.987 · LTH-SOPR 0.955
- STH Cost Basis / Realized Price (Algoros own-node daily, as of 2026-12-07): $65,081 (live spot -26.4% vs basis)
- MVRV Z-Score (Algoros own-node daily, as of 2026-12-07): -0.18
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-06): -341,801.61 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 13,654.67 BTC (2026-12-06) · Whale Ratio 0.181 (2026-12-06)
- Holder valuation (Kote Charts closed UTC): NUPL -0.207 (2026-12-06) · Supply in Profit 32.4% (2026-12-07) · 2Y Realized Price $80,580 (2026-12-06)
- History in store: 405 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D -$538.7M (as of 2026-12-04) · 5D -$1.8B · 20D -$6.0B (20 trading days: 2026-11-06 to 2026-12-04, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $278.94B (as of 2026-12-07) · 7D -0.69% (-$1.93B) · 30D -4.01% (-$11.67B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-04): 5.02% · 5d +1.74%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-03): 2.95% · 5d +8.06%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-07): 104.95 · 5d +0.22%
- VIX (Yahoo, as of 2026-12-04): 21.67 · 5d -8.99%
- S&P 500 (Yahoo, as of 2026-12-04): 7,297.07 · 5d -0.01%
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.54
- USD Macro Calendar (ForexFactory, OK): next High: FOMC Economic Projections (2026-12-09 19:00 UTC, in 59.0h) · upcoming High/Med: 9
- Catalyst schedule (curated local Tier 1/2, shock=OFF): FOMC Rate Decision & SEP (T1, 2026-12-09, +59.0h) · US CPI (Nov 2026) (T1, 2026-12-10, +77.5h) · Deribit Q4 Quarterly Options Expiry (T1, 2026-12-25, +432.0h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-07): 6/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52 (Kote Charts daily, as of 2026-12-06): Power-Law Gap -68.27% · BTC/Gold Z52 -235.79

## 7 COMPARABILITY & METHODOLOGY
- Closed-bar convention: all technicals, VWAP, Volume Profile, Spot CVD, and pivot highs/lows use CLOSED UTC bars only; live tickers and L2 books are same-session snapshots.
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
4. **Honest gaps, no paralysis.** Declared free-tier gaps (`SOPR`, `Exchange Netflow`) cap confidence at **Moderate-High**, but must never single-handedly veto an actionable setup when structure, spot flow, derivatives, and fee-adjusted rotation math align.
5. **No ceremony, no filler.** Skip multi-stage questionnaires and long tables. **Keep the entire response concise (~250–350 words max).** `WAIT / NO TRADE` is a high-value answer when price sits mid-range.

---

# REQUIRED OUTPUT FORMAT (EXACTLY 4 SHORT SECTIONS)

## 1. Tide & Regime (3–4 bullets)
- **Daily Trend:** Closed 1D structure vs. EMA21/SMA200 and 4H range state.
- **Macro & Capital Tide:** Real yields, DXY, 20D ETF netflows, and 30D stablecoins — tailwind, headwind, or mixed?
- **Flow & Positioning Check:** Do Spot CVD, Coinbase premium, multi-venue funding/OI, and 24H delta confirm or contradict the trend?
- **Key Tension / Gap:** Single biggest conflict or data limitation affecting confidence.

## 2. Three Observed Boundaries (Max 3 levels)
List strictly `OBSERVED` (or `DERIVED`) levels — **never `ESTIMATED` liquidation clusters**:
- **Upside trigger / resistance:** `[price + source tag]` — what changes if reached or reclaimed.
- **Downside trigger / support:** `[price + source tag]` — what changes if reached or swept.
- **Invalidation / regime-shift line:** `[price + source tag]` — what invalidates the current bias.

## 3. Stance & Rotation Check
- **Decision:** `WAIT` | `PREPARE BUY` | `PREPARE SELL (BTC→USDT)` | `EXECUTABLE BUY` | `EXECUTABLE SELL`
- **Why (2 sentences max):** Respect trend-following priority; do not promote countertrend knife-catching unless at a deep structural extreme.
- **Fee & Slippage Note:** Only if `PREPARE` or `EXECUTABLE`, state the minimum move required to beat holding BTC after fees (user-supplied if present, else assumed 0.10%/side + slippage) and whether entry is **Confirmation-Gated** (closed 4H) or **Passive Limit-Ladder**.

## 4. Deep-Review Escalation
- **Run full Deep Pack now?** `YES` or `NO` — one short sentence explaining why (e.g., *"NO — price sits mid-range with no boundary test"* or *"YES — price is testing $57,873 support with positive Spot CVD"*).

---

**CURRENT REGIME:**
**TIDE (MACRO + FLOWS):**
**ACTION NOW:**
**CONFIDENCE:**
**RUN DEEP PACK?:**
