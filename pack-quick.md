# PACK 30 · built 2026-12-05 00:54:44 UTC / 2026-12-05 08:54:44 SGT · navigator v1.1 · COMPLETE

## SOURCES
- structure 2026-12-04 23:00:00 UTC / 2026-12-05 07:00:00 SGT OK · spot_flow 2026-12-05 00:54:37 UTC / 2026-12-05 08:54:37 SGT OK · derivs 2026-12-05 00:54:38 UTC / 2026-12-05 08:54:38 SGT OK · onchain 2026-12-04 00:00:00 UTC / 2026-12-04 08:00:00 SGT OK · flows 2026-12-04 00:00:00 UTC / 2026-12-04 08:00:00 SGT OK · macro 2026-12-05 00:00:00 UTC / 2026-12-05 08:00:00 SGT OK

## FLAGS
- Every indicator uses CLOSED UTC bars only; forming candles are excluded
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite (SOPR/aSOPR/STH/LTH) uses Algoros single-ledger daily node; exchange netflow remains UNAVAILABLE — paid on-chain tier only

## 24H DELTA · trajectory vs. prior stored pack
- vs. stored pack 22.9h ago (2026-12-04 01:59:15 UTC / 2026-12-04 09:59:15 SGT): spot -15.65% · CB prem -20.6 → -16.7 bps · 24H Spot CVD +224 → -1,085 BTC · OKX funding +0.0076% → -0.0034% · OKX OI -3,780 BTC · DVOL +29.52 pts · wing skew -3.8 pts · L2 ±1% imb +19.4% → +5.8%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 452 1D / 315 4H / 810 1H bars)
- Last closed 1D close: $45,500.00 · bar 2026-12-04 00:00:00 UTC / 2026-12-04 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $70,697.57 / $71,087.77 / $60,624.99
- Distance to SMA200 / EMA21 (1D): -35.99% / -24.95%
- ATR14 (1D): $3,794.02 (8.34% of close) · ADX14 (1D): 51.0 · RSI14 (1D): 12.6
- Realised vol 30d (1D closes): 71.5% (92.1/100 of 1y)
- Last closed 1D spot volume: 126,344 BTC (401% of prior 9D SMA 31,524 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$64,603 (2026-11-23), $62,249 (2026-11-27), $61,500 (2026-12-01)] · lows [$55,130 (2026-11-21), $57,300 (2026-11-25), $57,873 (2026-11-30)]
- Last closed 4H close: $45,500.00 (bar 2026-12-04 20:00:00 UTC / 2026-12-05 04:00:00 SGT) · ATR14 $2,328.43 · ADX14 43.7 · RSI14 21.6
- Observed 4H range (20 closed bars): $42,000.00 – $61,142.01 · close pos 18% · live spot pos 13%
- Observed 4H range (60 closed bars / 10d): $42,000.00 – $62,248.91 · close pos 17% · live spot pos 12%
- Observed 4H swing pivots (last 60 closed bars): highs [$61,500, $60,751, $52,762] · lows [$57,873, $59,501, $50,855]
- Last closed 1H close: $45,500.00 (bar 2026-12-04 23:00:00 UTC / 2026-12-05 07:00:00 SGT) · ATR14 $1,542.39
- Rolling VWAP (DERIVED from closed 1H bars): 7D $53,780.30 (-15.40%) · 30D $60,719.66 (-25.07%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $61,500 (2026-12-01 11:00Z) $52,510.75 (-13.35%) · from 1D swing low $57,873 (2026-11-30 20:00Z) $52,913.34 (-14.01%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA): POC $59,350 · VAH $66,100 · VAL $51,300
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$60,550, $64,750] · LVN [$55,150, $57,250]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA): POC $59,350 · VAH $61,500 · VAL $51,500
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$48,750, $52,450] · LVN [$55,450, $57,750]

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (DIVERGE, spread 0.17% @ 2026-12-05 00:54:37 UTC / 2026-12-05 08:54:37 SGT): binance $44,450.77 · coinbase $44,376.62 · kraken $44,380.30 · okx $44,444.90
- Coinbase premium (Coinbase USD vs binance USDT, live): -74.15 USD (-16.68 bps)
- Coinbase premium rolling (DERIVED from stored hourly snapshots): 24H avg -20.08 bps (6 snaps)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 24H -1,085 BTC · 7D +3,986 BTC · 30D -4,365 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 49.57% (net -1,085 BTC on 2026-12-04)
- Visible L2 Order-Book Depth (coinbase+okx+kraken REST snapshot — visible resting book only): ±0.5%: bid 186 vs ask 217 BTC (imbalance -7.7%) | ±1.0%: bid 298 vs ask 265 BTC (imbalance +5.8%) | ±2.0%: bid 460 vs ask 411 BTC (imbalance +5.6%)
- Largest visible resting levels within ±3%: bid $43,116 (30.0 BTC on kraken) · ask $45,483 (51.6 BTC on kraken)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC
- Funding rate (8h): OKX -0.0034% (ann -3.8%) · Deribit -0.0504% (ann -55.1%)
- OKX funding percentile: 2.6/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 33,066 BTC ($1.47B) · Deribit 20,817 BTC ($924.09M)
- OKX OI change (settled 4H marks): 4H +95 BTC (+0.29%) · 24H -3,940 BTC (-10.64%)
- Perp basis: OKX perp vs OKX spot -0.018% (perp $44,438.00) · Deribit perp vs index -0.108%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed UTC days): 7D -32,773 BTC · 30D -66,429 BTC
- OKX top-trader L/S account ratio (4H): 2.20 (68.7% long accounts)
- Deribit DVOL (30d implied vol): 104.07% (99.6/100 of 251d) · variance premium (DVOL − RV30d) +32.60 vol pts
- Deribit options (18DEC26 · 13.3 DTE, >=7 DTE target): ATM IV 116.5% · wing IV spread (0.75x put − 1.25x call, not delta-based): +51.4 vol pts · total option OI 429,956 contracts
- Upcoming Deribit option expiries (next 14D OI contracts): 5DEC26 (0.3d): 5,965 · 11DEC26 (6.3d): 26,329 · 18DEC26 (13.3d): 13,689 | largest overall: 25DEC26 (20.3d, 200,461 contracts)
- Liquidations 24H (ESTIMATED CMC aggregate): $3.9B (longs $3.4B / 88% · shorts $479.4M · 24H +0.3%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$46,059 · 24H longs cluster ~$42,167 · 7D magnet ~$54,149 · 36.4% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics · daily
- Price (CoinMetrics 1D, as of 2026-12-04): $45,168.27 · 30d -43.9%
- MVRV (CoinMetrics, as of 2026-12-03): 1.011 · 30d -29.7%
- Active addresses: 866,735 · 30d +26.7%
- Issuance to miners (USD): $22.4M · 30d -34.2%
- SOPR suite (Algoros own-node daily, single ledger, as of 2026-12-05): SOPR 0.949 · aSOPR 0.892 · STH-SOPR 0.965 · LTH-SOPR 0.692
- STH Cost Basis / Realized Price (Algoros own-node daily, as of 2026-12-05): $69,665 (live spot -36.2% vs basis)
- MVRV Z-Score (Algoros own-node daily, as of 2026-12-05): 0.01
- Exchange netflow: UNAVAILABLE — paid on-chain tier only (not estimated from price)
- History in store: 402 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D -$10.3M (as of 2026-12-04) · 5D -$1.3B · 20D -$5.5B (20 trading days: 2026-11-06 to 2026-12-04, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $280.04B (as of 2026-12-04) · 7D -0.51% (-$1.45B) · 30D -4.43% (-$12.98B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-04): 5.02% · 5d +1.74%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-03): 2.95% · 5d +8.06%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-04): 104.94 · 5d +0.90%
- VIX (Yahoo, as of 2026-12-04): 21.67 · 5d -8.99%
- S&P 500 (Yahoo, as of 2026-12-04): 7,297.07 · 5d -0.01%
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.54
- USD Macro Calendar (ForexFactory, OK): no upcoming High event · upcoming High/Med: 0
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-05): 9/100 (Extreme Fear)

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
