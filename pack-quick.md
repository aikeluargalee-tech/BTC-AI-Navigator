# PACK 34 · built 2026-12-05 17:55:31 UTC / 2026-12-06 01:55:31 SGT · navigator v1.1 · COMPLETE

## SOURCES
- structure 2026-12-05 16:00:00 UTC / 2026-12-06 00:00:00 SGT OK · spot_flow 2026-12-05 17:55:24 UTC / 2026-12-06 01:55:24 SGT OK · derivs 2026-12-05 17:55:25 UTC / 2026-12-06 01:55:25 SGT OK · onchain 2026-12-04 00:00:00 UTC / 2026-12-04 08:00:00 SGT OK · flows 2026-12-05 00:00:00 UTC / 2026-12-05 08:00:00 SGT OK · macro 2026-12-05 00:00:00 UTC / 2026-12-05 08:00:00 SGT OK

## FLAGS
- Every indicator uses CLOSED UTC bars only; forming candles are excluded
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite (SOPR/aSOPR/STH/LTH) uses Algoros single-ledger daily node; exchange netflow remains UNAVAILABLE — paid on-chain tier only

## 24H DELTA · trajectory vs. prior stored pack
- vs. stored pack 24.0h ago (2026-12-04 17:54:46 UTC / 2026-12-05 01:54:46 SGT): spot -11.65% · CB prem -20.3 → -12.8 bps · 24H Spot CVD +4,163 → -6,749 BTC · OKX funding +0.0100% → +0.0033% · OKX OI -5,399 BTC · DVOL +22.27 pts · wing skew -4.2 pts · L2 ±1% imb +27.1% → +9.1%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 452 1D / 319 4H / 827 1H bars)
- Last closed 1D close: $45,500.00 · bar 2026-12-04 00:00:00 UTC / 2026-12-04 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $70,697.57 / $71,087.77 / $60,624.99
- Distance to SMA200 / EMA21 (1D): -35.99% / -24.95%
- ATR14 (1D): $3,794.02 (8.34% of close) · ADX14 (1D): 51.0 · RSI14 (1D): 12.6
- Realised vol 30d (1D closes): 71.5% (92.1/100 of 1y)
- Last closed 1D spot volume: 126,344 BTC (401% of prior 9D SMA 31,524 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$64,603 (2026-11-23), $62,249 (2026-11-27), $61,500 (2026-12-01)] · lows [$55,130 (2026-11-21), $57,300 (2026-11-25), $57,873 (2026-11-30)]
- Last closed 4H close: $42,266.05 (bar 2026-12-05 12:00:00 UTC / 2026-12-05 20:00:00 SGT) · ATR14 $2,424.30 · ADX14 53.0 · RSI14 19.9
- Observed 4H range (20 closed bars): $40,832.87 – $60,751.05 · close pos 7% · live spot pos 18%
- Observed 4H range (60 closed bars / 10d): $40,832.87 – $62,248.91 · close pos 7% · live spot pos 17%
- Observed 4H swing pivots (last 60 closed bars): highs [$61,500, $60,751, $52,762] · lows [$59,501, $50,855, $42,000]
- Last closed 1H close: $43,361.30 (bar 2026-12-05 16:00:00 UTC / 2026-12-06 00:00:00 SGT) · ATR14 $1,512.59
- Rolling VWAP (DERIVED from closed 1H bars): 7D $51,132.43 (-15.20%) · 30D $58,343.08 (-25.68%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $61,500 (2026-12-01 11:00Z) $49,969.37 (-13.22%) · from 1D swing low $57,873 (2026-11-30 20:00Z) $50,360.94 (-13.90%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA): POC $59,350 · VAH $66,200 · VAL $47,000
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$60,550, $64,750] · LVN [$49,850, $55,150]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA): POC $52,550 · VAH $57,700 · VAL $43,000
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$51,550, $59,450] · LVN [$46,850, $55,450]

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.14% @ 2026-12-05 17:55:24 UTC / 2026-12-06 01:55:24 SGT): binance $44,450.37 · coinbase $44,393.65 · kraken $44,397.60 · okx $44,454.30
- Coinbase premium (Coinbase USD vs binance USDT, live): -56.72 USD (-12.76 bps)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 24H -6,749 BTC · 7D +965 BTC · 30D -4,365 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 49.57% (net -1,085 BTC on 2026-12-04)
- Visible L2 Order-Book Depth (coinbase+okx+kraken REST snapshot — visible resting book only): ±0.5%: bid 247 vs ask 204 BTC (imbalance +9.4%) | ±1.0%: bid 387 vs ask 323 BTC (imbalance +9.1%) | ±2.0%: bid 482 vs ask 422 BTC (imbalance +6.6%)
- Largest visible resting levels within ±3%: bid $43,123 (32.0 BTC on kraken) · ask $45,450 (51.7 BTC on kraken)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC
- Funding rate (8h): OKX +0.0033% (ann +3.7%) · Deribit -0.1176% (ann -128.8%)
- OKX funding percentile: 34.1/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 32,065 BTC ($1.42B) · Deribit 22,790 BTC ($1.01B)
- OKX OI change (settled 4H marks): 4H -785 BTC (-2.39%) · 24H -5,675 BTC (-15.02%)
- Perp basis: OKX perp vs OKX spot -0.042% (perp $44,416.50) · Deribit perp vs index -0.114%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed UTC days): 7D -35,335 BTC · 30D -68,992 BTC
- OKX top-trader L/S account ratio (4H): 2.11 (67.8% long accounts)
- Deribit DVOL (30d implied vol): 99.04% (99.6/100 of 251d) · variance premium (DVOL − RV30d) +27.57 vol pts
- Deribit options (18DEC26 · 12.6 DTE, >=7 DTE target): ATM IV 112.3% · wing IV spread (0.75x put − 1.25x call, not delta-based): +34.0 vol pts · total option OI 444,655 contracts
- Upcoming Deribit option expiries (next 14D OI contracts): 7DEC26 (1.6d): 6,059 · 11DEC26 (5.6d): 29,269 · 18DEC26 (12.6d): 17,260 | largest overall: 25DEC26 (19.6d, 199,080 contracts)
- Liquidations 24H (ESTIMATED CMC aggregate): $5.2B (longs $4.5B / 86% · shorts $746.7M · 24H +458.5%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$49,414 · 24H longs cluster ~$43,993 · 7D magnet ~$53,344 · 45.5% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics · daily
- Price (CoinMetrics 1D, as of 2026-12-04): $45,168.27 · 30d -43.9%
- MVRV (CoinMetrics, as of 2026-12-04): 0.868 · 30d -41.8%
- Realised price: $52,058.92 (DERIVED: 2026-12-04 CoinMetrics close / MVRV — realised cap itself is not in free tier)
- Price / derived realised: 0.87x (same-day basis)
- Active addresses: 883,672 · 30d +35.8%
- Issuance to miners (USD): $18.3M · 30d -49.0%
- SOPR suite (Algoros own-node daily, single ledger, as of 2026-12-05): SOPR 0.951 · aSOPR 0.902 · STH-SOPR 0.967 · LTH-SOPR 0.639
- STH Cost Basis / Realized Price (Algoros own-node daily, as of 2026-12-05): $68,546 (live spot -35.2% vs basis)
- MVRV Z-Score (Algoros own-node daily, as of 2026-12-05): -0.22
- Exchange netflow: UNAVAILABLE — paid on-chain tier only (not estimated from price)
- History in store: 403 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D -$538.7M (as of 2026-12-04) · 5D -$1.8B · 20D -$6.0B (20 trading days: 2026-11-06 to 2026-12-04, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $279.44B (as of 2026-12-05) · 7D -0.81% (-$2.27B) · 30D -4.51% (-$13.19B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-04): 5.02% · 5d +1.74%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-03): 2.95% · 5d +8.06%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-04): 104.90 · 5d +0.86%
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
