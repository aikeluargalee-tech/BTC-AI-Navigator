# PACK 25 · built 2026-12-04 02:46:51 UTC / 2026-12-04 10:46:51 SGT · navigator v1.1 · COMPLETE

## SOURCES
- structure 2026-12-04 01:00:00 UTC / 2026-12-04 09:00:00 SGT OK · spot_flow 2026-12-04 02:46:45 UTC / 2026-12-04 10:46:45 SGT OK · derivs 2026-12-04 02:46:46 UTC / 2026-12-04 10:46:46 SGT OK · onchain 2026-12-03 00:00:00 UTC / 2026-12-03 08:00:00 SGT OK · flows 2026-12-04 00:00:00 UTC / 2026-12-04 08:00:00 SGT OK · macro 2026-12-04 02:36:44 UTC / 2026-12-04 10:36:44 SGT OK

## FLAGS
- Every indicator uses CLOSED UTC bars only; forming candles are excluded
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite (SOPR/aSOPR/STH/LTH) uses Algoros single-ledger daily node; exchange netflow remains UNAVAILABLE — paid on-chain tier only

## 24H DELTA · trajectory vs. prior stored pack
- vs. stored pack 23.5h ago (2026-12-03 03:14:01 UTC / 2026-12-03 11:14:01 SGT): spot -12.55% · CB prem -13.4 → -24.2 bps · 24H Spot CVD +2,192 → +240 BTC · OKX funding +0.0043% → +0.0090% · OKX OI +2,968 BTC · DVOL +27.10 pts · wing skew +22.0 pts · L2 ±1% imb +6.8% → +15.8%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 451 1D / 309 4H / 788 1H bars)
- Last closed 1D close: $52,853.16 · bar 2026-12-03 00:00:00 UTC / 2026-12-03 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $71,432.49 / $71,245.28 / $62,137.48
- Distance to SMA200 / EMA21 (1D): -25.82% / -14.94%
- ATR14 (1D): $3,190.67 (6.04% of close) · ADX14 (1D): 49.3 · RSI14 (1D): 18.0
- Realised vol 30d (1D closes): 56.8% (91.5/100 of 1y)
- Last closed 1D spot volume: 126,859 BTC (647% of prior 9D SMA 19,618 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$64,603 (2026-11-23), $62,249 (2026-11-27), $61,500 (2026-12-01)] · lows [$55,130 (2026-11-21), $57,300 (2026-11-25), $57,873 (2026-11-30)]
- Last closed 4H close: $52,853.16 (bar 2026-12-03 20:00:00 UTC / 2026-12-04 04:00:00 SGT) · ATR14 $1,854.50 · ADX14 29.8 · RSI14 33.2
- Observed 4H range (20 closed bars): $50,855.00 – $61,500.00 · close pos 19% · live spot pos 10%
- Observed 4H range (60 closed bars / 10d): $50,855.00 – $62,248.91 · close pos 18% · live spot pos 10%
- Observed 4H swing pivots (last 60 closed bars): highs [$61,000, $61,500, $60,751] · lows [$57,873, $59,501, $50,855]
- Last closed 1H close: $52,542.89 (bar 2026-12-04 01:00:00 UTC / 2026-12-04 09:00:00 SGT) · ATR14 $1,253.59
- Rolling VWAP (DERIVED from closed 1H bars): 7D $56,631.51 (-7.22%) · 30D $63,037.08 (-16.65%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $61,500 (2026-12-01 11:00Z) $55,003.68 (-4.47%) · from 1D swing low $57,873 (2026-11-30 20:00Z) $55,452.26 (-5.25%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA): POC $59,350 · VAH $66,100 · VAL $52,600
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$60,550, $64,750] · LVN [$55,150, $57,250]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA): POC $59,550 · VAH $62,100 · VAL $53,400
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$52,850, $61,550] · LVN [$55,450, $57,750]

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (DIVERGE, spread 0.26% @ 2026-12-04 02:46:45 UTC / 2026-12-04 10:46:45 SGT): binance $51,956.00 · coinbase $51,830.17 · kraken $51,819.80 · okx $51,955.70
- Coinbase premium (Coinbase USD vs binance USDT, live): -125.83 USD (-24.22 bps)
- Coinbase premium rolling (DERIVED from stored hourly snapshots): 24H avg -18.94 bps (18 snaps)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 24H +240 BTC · 7D +5,336 BTC · 30D -1,510 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 50.18% (net +460 BTC on 2026-12-03)
- Visible L2 Order-Book Depth (coinbase+okx+kraken REST snapshot — visible resting book only): ±0.5%: bid 315 vs ask 259 BTC (imbalance +9.7%) | ±1.0%: bid 462 vs ask 336 BTC (imbalance +15.8%) | ±2.0%: bid 852 vs ask 427 BTC (imbalance +33.3%)
- Largest visible resting levels within ±3%: bid $51,000 (72.0 BTC on coinbase) · ask $53,225 (46.5 BTC on kraken)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC
- Funding rate (8h): OKX +0.0090% (ann +9.9%) · Deribit -0.0067% (ann -7.3%)
- OKX funding percentile: 80.7/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 36,892 BTC ($1.92B) · Deribit 16,864 BTC ($874.22M)
- OKX OI change (settled 4H marks): 4H -177 BTC (-0.48%) · 24H +2,895 BTC (+8.53%)
- Perp basis: OKX perp vs OKX spot -0.050% (perp $51,929.70) · Deribit perp vs index -0.051%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed UTC days): 7D -20,301 BTC · 30D -61,701 BTC
- OKX top-trader L/S account ratio (4H): 2.44 (70.9% long accounts)
- Deribit DVOL (30d implied vol): 77.31% (100.0/100 of 251d) · variance premium (DVOL − RV30d) +20.53 vol pts
- Deribit options (11DEC26 · 7.2 DTE, >=7 DTE target): ATM IV 91.3% · wing IV spread (0.75x put − 1.25x call, not delta-based): +52.6 vol pts · total option OI 433,051 contracts
- Upcoming Deribit option expiries (next 14D OI contracts): 4DEC26 (0.2d): 31,599 · 11DEC26 (7.2d): 23,605 · 18DEC26 (14.2d): 10,559 | largest overall: 25DEC26 (21.2d, 192,850 contracts)
- Liquidations 24H (ESTIMATED CMC aggregate): $3.9B (longs $3.3B / 86% · shorts $557.2M · 24H +1,444.0%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$53,334 · 24H longs cluster ~$50,671 · 7D magnet ~$60,229 · 41.7% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics · daily
- Price (CoinMetrics 1D, as of 2026-12-03): $52,984.74 · 30d -31.8%
- MVRV (CoinMetrics, as of 2026-12-03): 1.011 · 30d -29.7%
- Realised price: $52,426.43 (DERIVED: 2026-12-03 CoinMetrics close / MVRV — realised cap itself is not in free tier)
- Price / derived realised: 1.01x (same-day basis)
- Active addresses: 866,735 · 30d +26.7%
- Issuance to miners (USD): $22.4M · 30d -34.2%
- SOPR suite (Algoros own-node daily, single ledger, as of 2026-12-04): SOPR 0.949 · aSOPR 0.892 · STH-SOPR 0.965 · LTH-SOPR 0.692
- STH Cost Basis / Realized Price (Algoros own-node daily, as of 2026-12-04): $69,665 (live spot -25.4% vs basis)
- MVRV Z-Score (Algoros own-node daily, as of 2026-12-04): 0.01
- Exchange netflow: UNAVAILABLE — paid on-chain tier only (not estimated from price)
- History in store: 402 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D -$299.7M (as of 2026-12-03) · 5D -$1.2B · 20D -$5.5B (20 trading days: 2026-11-05 to 2026-12-03, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $280.04B (as of 2026-12-04) · 7D -0.51% (-$1.45B) · 30D -4.43% (-$12.98B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-03): 5.08% · 5d +4.70%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-02): 2.91% · 5d +4.30%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-04): 105.07 · 5d +1.02%
- VIX (Yahoo, as of 2026-12-03): 18.46 · 5d -31.12%
- S&P 500 (Yahoo, as of 2026-12-03): 7,405.98 · 5d +3.11%
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.55
- USD Macro Calendar (ForexFactory, OK): next High: Average Hourly Earnings m/m (2026-12-04 13:30 UTC, in 10.7h) · upcoming High/Med: 5
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-04): 6/100 (Extreme Fear)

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
