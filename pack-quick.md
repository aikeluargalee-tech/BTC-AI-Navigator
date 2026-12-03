# PACK 18 · built 2026-12-03 11:37:12 UTC / 2026-12-03 19:37:12 SGT · navigator v1.1 · COMPLETE

## SOURCES
- structure 2026-12-03 10:00:00 UTC / 2026-12-03 18:00:00 SGT OK · spot_flow 2026-12-03 11:37:06 UTC / 2026-12-03 19:37:06 SGT OK · derivs 2026-12-03 11:37:07 UTC / 2026-12-03 19:37:07 SGT OK · onchain 2026-12-02 00:00:00 UTC / 2026-12-02 08:00:00 SGT OK · flows 2026-12-03 00:00:00 UTC / 2026-12-03 08:00:00 SGT OK · macro 2026-12-03 11:27:06 UTC / 2026-12-03 19:27:06 SGT OK

## FLAGS
- Every indicator uses CLOSED UTC bars only; forming candles are excluded
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite (SOPR/aSOPR/STH/LTH) uses Algoros single-ledger daily node; exchange netflow remains UNAVAILABLE — paid on-chain tier only

## 24H DELTA · trajectory vs. prior stored pack
- vs. stored pack 19.5h ago (2026-12-02 16:04:24 UTC / 2026-12-03 00:04:24 SGT): spot -11.69% · CB prem -10.7 → -24.4 bps · 24H Spot CVD +2,227 → -779 BTC · OKX funding +0.0065% → -0.0023% · OKX OI +3,439 BTC · DVOL +23.89 pts · wing skew +26.2 pts · L2 ±1% imb +2.5% → +16.5%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 450 1D / 305 4H / 773 1H bars)
- Last closed 1D close: $58,934.83 · bar 2026-12-02 00:00:00 UTC / 2026-12-02 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $72,009.07 / $71,368.30 / $63,065.92
- Distance to SMA200 / EMA21 (1D): -17.42% / -6.55%
- ATR14 (1D): $2,760.35 (4.68% of close) · ADX14 (1D): 48.4 · RSI14 (1D): 26.8
- Realised vol 30d (1D closes): 45.4% (73.5/100 of 1y)
- Last closed 1D spot volume: 18,424 BTC (89% of prior 9D SMA 20,626 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$81,196 (2026-11-04), $64,603 (2026-11-23), $62,249 (2026-11-27)] · lows [$55,130 (2026-11-21), $57,300 (2026-11-25), $57,873 (2026-11-30)]
- Last closed 4H close: $56,173.55 (bar 2026-12-03 04:00:00 UTC / 2026-12-03 12:00:00 SGT) · ATR14 $1,169.93 · ADX14 16.9 · RSI14 29.5
- Observed 4H range (20 closed bars): $55,866.00 – $61,500.00 · close pos 5% · live spot pos 0%
- Observed 4H range (60 closed bars / 10d): $55,866.00 – $64,603.12 · close pos 4% · live spot pos 0%
- Observed 4H swing pivots (last 60 closed bars): highs [$61,000, $61,500, $60,751] · lows [$58,237, $57,873, $59,501]
- Last closed 1H close: $52,929.20 (bar 2026-12-03 10:00:00 UTC / 2026-12-03 18:00:00 SGT) · ATR14 $909.04
- Rolling VWAP (DERIVED from closed 1H bars): 7D $58,672.07 (-9.79%) · 30D $64,414.31 (-17.83%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $62,249 (2026-11-27 08:00Z) $58,478.21 (-9.49%) · from 1D swing low $57,873 (2026-11-30 20:00Z) $57,738.48 (-8.33%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA): POC $59,350 · VAH $66,200 · VAL $53,700
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$60,550, $64,750] · LVN [$54,550, $57,250]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA): POC $59,550 · VAH $61,800 · VAL $58,400
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$60,550, $61,550] · LVN [$61,350]

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (DIVERGE, spread 0.24% @ 2026-12-03 11:37:06 UTC / 2026-12-03 19:37:06 SGT): binance $52,633.59 · coinbase $52,505.25 · kraken $52,526.90 · okx $52,633.50
- Coinbase premium (Coinbase USD vs binance USDT, live): -128.34 USD (-24.38 bps)
- Coinbase premium rolling (DERIVED from stored hourly snapshots): 24H avg -16.36 bps (18 snaps)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 24H -779 BTC · 7D +2,275 BTC · 30D -2,193 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 54.76% (net +1,752 BTC on 2026-12-02)
- Visible L2 Order-Book Depth (coinbase+okx+kraken REST snapshot — visible resting book only): ±0.5%: bid 190 vs ask 195 BTC (imbalance -1.3%) | ±1.0%: bid 392 vs ask 281 BTC (imbalance +16.5%) | ±2.0%: bid 593 vs ask 469 BTC (imbalance +11.7%)
- Largest visible resting levels within ±3%: bid $52,000 (85.2 BTC on coinbase) · ask $53,564 (47.7 BTC on kraken)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC
- Funding rate (8h): OKX -0.0023% (ann -2.5%) · Deribit -0.0450% (ann -49.2%)
- OKX funding percentile: 3.3/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 37,562 BTC ($1.98B) · Deribit 15,670 BTC ($822.99M)
- OKX OI change (settled 4H marks): 4H +827 BTC (+2.25%) · 24H +3,787 BTC (+11.22%)
- Perp basis: OKX perp vs OKX spot -0.070% (perp $52,606.40) · Deribit perp vs index -0.057%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed UTC days): 7D -18,091 BTC · 30D -55,772 BTC
- OKX top-trader L/S account ratio (4H): 2.68 (72.8% long accounts)
- Deribit DVOL (30d implied vol): 71.65% (100.0/100 of 251d) · variance premium (DVOL − RV30d) +26.29 vol pts
- Deribit options (11DEC26 · 7.8 DTE, >=7 DTE target): ATM IV 83.3% · wing IV spread (0.75x put − 1.25x call, not delta-based): +55.4 vol pts · total option OI 377,072 contracts
- Upcoming Deribit option expiries (next 14D OI contracts): 4DEC26 (0.8d): 29,442 · 5DEC26 (1.8d): 1,089 · 11DEC26 (7.8d): 16,070 | largest overall: 25DEC26 (21.8d, 175,534 contracts)
- Liquidations 24H (ESTIMATED CMC aggregate): $2.3B (longs $2.1B / 93% · shorts $168.7M · 24H +804.0%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$55,774 · 24H longs cluster ~$51,550 · 7D magnet ~$59,149 · 50.6% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics · daily
- Price (CoinMetrics 1D, as of 2026-12-02): $58,913.25 · 30d -23.2%
- MVRV (CoinMetrics, as of 2026-12-02): 1.116 · 30d -21.4%
- Realised price: $52,799.39 (DERIVED: 2026-12-02 CoinMetrics close / MVRV — realised cap itself is not in free tier)
- Price / derived realised: 1.12x (same-day basis)
- Active addresses: 697,100 · 30d +0.9%
- Issuance to miners (USD): $26.9M · 30d -11.7%
- SOPR suite (Algoros own-node daily, single ledger, as of 2026-12-03): SOPR 0.986 · aSOPR 0.968 · STH-SOPR 0.989 · LTH-SOPR 0.898
- STH Cost Basis / Realized Price (Algoros own-node daily, as of 2026-12-03): $71,147 (live spot -26.0% vs basis)
- MVRV Z-Score (Algoros own-node daily, as of 2026-12-03): 0.19
- Exchange netflow: UNAVAILABLE — paid on-chain tier only (not estimated from price)
- History in store: 401 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D +$191.1M (as of 2026-12-02) · 5D -$1.4B · 20D -$5.1B (20 trading days: 2026-11-04 to 2026-12-02, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $280.77B (as of 2026-12-03) · 7D -0.37% (-$1.05B) · 30D -4.47% (-$13.13B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-02): 5.08% · 5d +3.51%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-01): 2.88% · 5d +3.23%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-03): 104.86 · 5d +1.15%
- VIX (Yahoo, as of 2026-12-03): 20.34 · 5d -24.10%
- S&P 500 (Yahoo, as of 2026-12-02): 7,401.26 · 5d +2.78%
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.63
- USD Macro Calendar (ForexFactory, OK): next High: Average Hourly Earnings m/m (2026-12-04 13:30 UTC, in 25.9h) · upcoming High/Med: 6
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-03): 13/100 (Extreme Fear)

## 7 COMPARABILITY & METHODOLOGY
- Closed-bar convention: all technicals, VWAP, Volume Profile, Spot CVD, and pivot highs/lows use CLOSED UTC bars only; live tickers and L2 books are same-session snapshots.
- Order book vs liquidations: Section 2 L2 depth reflects visible resting exchange orders; Section 3 liquidation clusters are CoinMarketCap model ESTIMATES — never conflate them.
- On-chain price vs venue spot: CoinMetrics daily series settles ~T-1 day; never treat CoinMetrics vs live spot as a venue premium.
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
