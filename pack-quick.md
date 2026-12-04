# PACK 27 · built 2026-12-04 08:44:12 UTC / 2026-12-04 16:44:12 SGT · navigator v1.1 · COMPLETE

## SOURCES
- structure 2026-12-04 07:00:00 UTC / 2026-12-04 15:00:00 SGT OK · spot_flow 2026-12-04 08:44:02 UTC / 2026-12-04 16:44:02 SGT OK · derivs 2026-12-04 08:44:03 UTC / 2026-12-04 16:44:03 SGT OK · onchain 2026-12-03 00:00:00 UTC / 2026-12-03 08:00:00 SGT OK · flows 2026-12-04 00:00:00 UTC / 2026-12-04 08:00:00 SGT OK · macro 2026-12-04 08:34:05 UTC / 2026-12-04 16:34:05 SGT OK

## FLAGS
- Every indicator uses CLOSED UTC bars only; forming candles are excluded
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite (SOPR/aSOPR/STH/LTH) uses Algoros single-ledger daily node; exchange netflow remains UNAVAILABLE — paid on-chain tier only

## 24H DELTA · trajectory vs. prior stored pack
- vs. stored pack 25.3h ago (2026-12-03 07:25:41 UTC / 2026-12-03 15:25:41 SGT): spot -9.68% · CB prem -21.6 → -12.8 bps · 24H Spot CVD +1,622 → +2,115 BTC · OKX funding +0.0014% → +0.0037% · OKX OI +1,776 BTC · DVOL +31.98 pts · wing skew -2.7 pts · L2 ±1% imb +14.9% → +11.0%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 451 1D / 311 4H / 794 1H bars)
- Last closed 1D close: $52,853.16 · bar 2026-12-03 00:00:00 UTC / 2026-12-03 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $71,432.49 / $71,245.28 / $62,137.48
- Distance to SMA200 / EMA21 (1D): -25.82% / -14.94%
- ATR14 (1D): $3,190.67 (6.04% of close) · ADX14 (1D): 49.3 · RSI14 (1D): 18.0
- Realised vol 30d (1D closes): 56.8% (91.5/100 of 1y)
- Last closed 1D spot volume: 126,859 BTC (647% of prior 9D SMA 19,618 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$64,603 (2026-11-23), $62,249 (2026-11-27), $61,500 (2026-12-01)] · lows [$55,130 (2026-11-21), $57,300 (2026-11-25), $57,873 (2026-11-30)]
- Last closed 4H close: $50,624.86 (bar 2026-12-04 04:00:00 UTC / 2026-12-04 12:00:00 SGT) · ATR14 $1,901.14 · ADX14 35.2 · RSI14 28.7
- Observed 4H range (20 closed bars): $50,192.00 – $61,500.00 · close pos 4% · live spot pos 5%
- Observed 4H range (60 closed bars / 10d): $50,192.00 – $62,248.91 · close pos 4% · live spot pos 5%
- Observed 4H swing pivots (last 60 closed bars): highs [$61,000, $61,500, $60,751] · lows [$57,873, $59,501, $50,855]
- Last closed 1H close: $50,624.86 (bar 2026-12-04 07:00:00 UTC / 2026-12-04 15:00:00 SGT) · ATR14 $1,146.90
- Rolling VWAP (DERIVED from closed 1H bars): 7D $56,103.53 (-9.77%) · 30D $62,612.17 (-19.15%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $61,500 (2026-12-01 11:00Z) $54,602.68 (-7.29%) · from 1D swing low $57,873 (2026-11-30 20:00Z) $55,034.42 (-8.01%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA): POC $59,350 · VAH $66,100 · VAL $52,400
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$60,550, $64,750] · LVN [$55,150, $57,250]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA): POC $59,550 · VAH $61,900 · VAL $52,900
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$52,550, $56,150] · LVN [$55,450, $57,750]

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (DIVERGE, spread 0.18% @ 2026-12-04 08:44:02 UTC / 2026-12-04 16:44:02 SGT): binance $50,763.44 · coinbase $50,698.41 · kraken $50,700.00 · okx $50,788.80
- Coinbase premium (Coinbase USD vs binance USDT, live): -65.03 USD (-12.81 bps)
- Coinbase premium rolling (DERIVED from stored hourly snapshots): 24H avg -21.05 bps (14 snaps)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 24H +2,115 BTC · 7D +6,039 BTC · 30D -1,510 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 50.18% (net +460 BTC on 2026-12-03)
- Visible L2 Order-Book Depth (coinbase+okx+kraken REST snapshot — visible resting book only): ±0.5%: bid 306 vs ask 236 BTC (imbalance +13.0%) | ±1.0%: bid 402 vs ask 323 BTC (imbalance +11.0%) | ±2.0%: bid 1,078 vs ask 396 BTC (imbalance +46.3%)
- Largest visible resting levels within ±3%: bid $50,000 (329.4 BTC on coinbase) · ask $51,761 (47.2 BTC on kraken)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC
- Funding rate (8h): OKX +0.0037% (ann +4.0%) · Deribit -0.0292% (ann -32.0%)
- OKX funding percentile: 39.3/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 37,588 BTC ($1.91B) · Deribit 17,020 BTC ($862.71M)
- OKX OI change (settled 4H marks): 4H +354 BTC (+0.95%) · 24H -262 BTC (-0.69%)
- Perp basis: OKX perp vs OKX spot -0.023% (perp $50,765.10) · Deribit perp vs index -0.122%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed UTC days): 7D -23,408 BTC · 30D -64,809 BTC
- OKX top-trader L/S account ratio (4H): 2.53 (71.7% long accounts)
- Deribit DVOL (30d implied vol): 90.05% (100.0/100 of 251d) · variance premium (DVOL − RV30d) +33.27 vol pts
- Deribit options (18DEC26 · 14.0 DTE, >=7 DTE target): ATM IV 95.0% · wing IV spread (0.75x put − 1.25x call, not delta-based): +56.0 vol pts · total option OI 413,422 contracts
- Upcoming Deribit option expiries (next 14D OI contracts): 5DEC26 (1.0d): 3,904 · 11DEC26 (7.0d): 24,221 · 18DEC26 (14.0d): 11,467 | largest overall: 25DEC26 (21.0d, 197,773 contracts)
- Liquidations 24H (ESTIMATED CMC aggregate): $3.5B (longs $3.0B / 84% · shorts $560.0M · 24H +288.4%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$52,324 · 24H longs cluster ~$50,701 · 7D magnet ~$60,343 · 40.9% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics · daily
- Price (CoinMetrics 1D, as of 2026-12-03): $52,984.74 · 30d -31.8%
- MVRV (CoinMetrics, as of 2026-12-03): 1.011 · 30d -29.7%
- Realised price: $52,426.43 (DERIVED: 2026-12-03 CoinMetrics close / MVRV — realised cap itself is not in free tier)
- Price / derived realised: 1.01x (same-day basis)
- Active addresses: 866,735 · 30d +26.7%
- Issuance to miners (USD): $22.4M · 30d -34.2%
- SOPR suite (Algoros own-node daily, single ledger, as of 2026-12-04): SOPR 0.949 · aSOPR 0.892 · STH-SOPR 0.965 · LTH-SOPR 0.692
- STH Cost Basis / Realized Price (Algoros own-node daily, as of 2026-12-04): $69,665 (live spot -27.1% vs basis)
- MVRV Z-Score (Algoros own-node daily, as of 2026-12-04): 0.01
- Exchange netflow: UNAVAILABLE — paid on-chain tier only (not estimated from price)
- History in store: 402 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D -$299.7M (as of 2026-12-03) · 5D -$1.2B · 20D -$5.5B (20 trading days: 2026-11-05 to 2026-12-03, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $280.04B (as of 2026-12-04) · 7D -0.51% (-$1.45B) · 30D -4.43% (-$12.98B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-03): 5.08% · 5d +4.70%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-02): 2.91% · 5d +4.30%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-04): 105.11 · 5d +1.06%
- VIX (Yahoo, as of 2026-12-04): 21.40 · 5d -10.12%
- S&P 500 (Yahoo, as of 2026-12-03): 7,405.98 · 5d +3.11%
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.55
- USD Macro Calendar (ForexFactory, OK): next High: Average Hourly Earnings m/m (2026-12-04 13:30 UTC, in 4.8h) · upcoming High/Med: 5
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
