# PACK 50 · built 2026-12-09 23:26:48 UTC / 2026-12-10 07:26:48 SGT · navigator v1.1 · COMPLETE

## SOURCES
- structure 2026-12-09 22:00:00 UTC / 2026-12-10 06:00:00 SGT OK · spot_flow 2026-12-09 23:26:40 UTC / 2026-12-10 07:26:40 SGT OK · derivs 2026-12-09 23:26:40 UTC / 2026-12-10 07:26:40 SGT OK · onchain 2026-12-08 00:00:00 UTC / 2026-12-08 08:00:00 SGT OK · flows 2026-12-09 00:00:00 UTC / 2026-12-09 08:00:00 SGT OK · macro 2026-12-09 23:04:59 UTC / 2026-12-10 07:04:59 SGT OK · kote 2026-12-09 00:00:00 UTC / 2026-12-09 08:00:00 SGT OK

## FLAGS
- Every indicator uses CLOSED UTC bars only; forming candles are excluded
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)

## 24H DELTA · trajectory vs. prior stored pack
- vs. stored pack 27.1h ago (2026-12-08 20:21:44 UTC / 2026-12-09 04:21:44 SGT): spot +5.57% · CB prem -4.8 → -2.0 bps · 24H Spot CVD -1,654 → -841 BTC · OKX funding -0.0002% → -0.0029% · OKX OI +1,435 BTC · DVOL -6.04 pts · wing skew -2.7 pts · L2 ±1% imb +5.8% → -0.7%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 456 1D / 344 4H / 929 1H bars)
- Last closed 1D close: $47,328.08 · bar 2026-12-08 00:00:00 UTC / 2026-12-08 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $67,839.62 / $70,471.38 / $56,060.50
- Distance to SMA200 / EMA21 (1D): -32.84% / -15.58%
- ATR14 (1D): $3,715.65 (7.85% of close) · ADX14 (1D): 54.1 · RSI14 (1D): 25.4
- Realised vol 30d (1D closes): 79.4% (92.3/100 of 1y)
- Last closed 1D spot volume: 25,944 BTC (42% of prior 9D SMA 62,113 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$64,603 (2026-11-23), $62,249 (2026-11-27), $61,500 (2026-12-01)] · lows [$57,300 (2026-11-25), $57,873 (2026-11-30), $40,833 (2026-12-05)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $61,500.00 (2026-12-01) · lower NONE_BELOW_CLOSE · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $49,916.86 (bar 2026-12-09 16:00:00 UTC / 2026-12-10 00:00:00 SGT) · ATR14 $1,595.57 · ADX14 29.3 · RSI14 57.9
- Observed 4H range (20 closed bars): $44,849.57 – $51,100.24 · close pos 81% · live spot pos 89%
- Observed 4H range (60 closed bars / 10d): $40,832.87 – $61,500.00 · close pos 44% · live spot pos 46%
- Observed 4H swing pivots (last 60 closed bars): highs [$47,314, $48,767, $48,168] · lows [$46,067, $46,550, $46,191]
- Last closed 1H close: $50,366.90 (bar 2026-12-09 22:00:00 UTC / 2026-12-10 06:00:00 SGT) · ATR14 $735.84
- Rolling VWAP (DERIVED from closed 1H bars): 7D $48,459.95 (+3.94%) · 30D $55,650.51 (-9.49%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $61,500 (2026-12-01 11:00Z) $49,054.26 (+2.68%) · from 1D swing low $40,833 (2026-12-05 13:00Z) $46,426.84 (+8.49%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA): POC $59,350 · VAH $66,100 · VAL $47,200
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$47,650, $60,550] · LVN [$55,150, $57,250]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA): POC $47,550 · VAH $51,500 · VAL $41,900
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$44,150, $52,450] · LVN [$45,650, $49,150]

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.05% @ 2026-12-09 23:26:40 UTC / 2026-12-10 07:26:40 SGT): binance $50,382.57 · coinbase $50,372.40 · kraken $50,359.50 · okx $50,376.40
- Coinbase premium (Coinbase USD vs binance USDT, live): -10.17 USD (-2.02 bps)
- Coinbase premium rolling (DERIVED hourly-bucketed snapshots): 24H avg -3.82 bps (4h snaps) · 7D avg -13.06 bps (33h snaps)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 24H -841 BTC · 7D -10,425 BTC · 30D -11,391 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 48.79% (net -626 BTC on 2026-12-08)
- Visible L2 Order-Book Depth (coinbase+okx+kraken REST snapshot — visible resting book only): ±0.5%: bid 438 vs ask 489 BTC (imbalance -5.5%) | ±1.0%: bid 707 vs ask 717 BTC (imbalance -0.7%) | ±2.0%: bid 861 vs ask 793 BTC (imbalance +4.1%)
- Largest visible resting levels within ±3%: bid $49,884 (49.0 BTC on coinbase) · ask $50,801 (46.2 BTC on coinbase)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC
- Funding rate (8h): OKX -0.0029% (ann -3.2%) · Deribit -0.0036% (ann -4.0%) · CMC market avg -0.0009%
- OKX funding percentile: 4.1/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 32,262 BTC ($1.62B) · Deribit 15,509 BTC ($781.24M)
- OKX OI change (settled 4H marks): 4H -174 BTC (-0.54%) · 24H +1,611 BTC (+5.26%)
- Perp basis: OKX perp vs OKX spot -0.057% (perp $50,349.90) · Deribit perp vs index -0.017%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1D bars): 7D -22,133 BTC · 30D -49,636 BTC
- OKX top-trader L/S account ratio (4H): 1.12 (52.8% long accounts)
- Deribit DVOL (30d implied vol): 69.55% (97.6/100 of 251d) · variance premium (DVOL − RV30d) -9.87 vol pts
- Deribit options (18DEC26 · 8.4 DTE, >=7 DTE target): ATM IV 71.3% · wing IV spread (0.75x put − 1.25x call, not delta-based): +40.1 vol pts · total option OI 486,570 contracts
- Upcoming Deribit option expiries (next 14D OI contracts): 10DEC26 (0.4d): 2,816 · 11DEC26 (1.4d): 36,024 · 18DEC26 (8.4d): 24,639 | largest overall: 25DEC26 (15.4d, 204,399 contracts)
- Liquidations 24H (ESTIMATED CMC aggregate): $685.5M (longs $330.5M / 48% · shorts $355.1M · 24H +179.0%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$50,898 · 24H longs cluster ~$45,728 · 7D magnet ~$45,795 · 37.2% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics · daily
- Price (CoinMetrics 1D, as of 2026-12-08): $47,362.33 · 30d -36.8%
- MVRV (CoinMetrics, as of 2026-12-08): 0.920 · 30d -33.8%
- Realised price: $51,476.00 (DERIVED: 2026-12-08 CoinMetrics close / MVRV — realised cap itself is not in free tier)
- Price / derived realised: 0.92x (same-day 2026-12-08 basis)
- Active addresses: 680,881 · 30d +9.9%
- Issuance to miners (USD): $19.8M · 30d -23.7%
- SOPR suite (Algoros own-node daily, single ledger, as of 2026-12-09): SOPR 0.941 · aSOPR 0.886 · STH-SOPR 0.979 · LTH-SOPR 0.572
- STH Cost Basis / Realized Price (Algoros own-node daily, as of 2026-12-09): $64,112 (live spot -21.4% vs basis)
- MVRV Z-Score (Algoros own-node daily, as of 2026-12-09): -0.14
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-08): -513.75 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 70,825.21 BTC (2026-12-08) · Whale Ratio 0.300 (2026-12-08)
- Holder valuation (Kote Charts closed UTC): NUPL -0.090 (2026-12-08) · Supply in Profit 36.8% (2026-12-09) · 2Y Realized Price $79,356 (2026-12-08)
- History in store: 407 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D +$418.2M (as of 2026-12-08) · 5D -$394.6M · 20D -$4.7B (20 trading days: 2026-11-10 to 2026-12-08, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $280.53B (as of 2026-12-09) · 7D -0.20% (-$554.11M) · 30D -3.41% (-$9.90B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-09): 4.94% · 5d -2.74%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-08): 2.88% · 5d 0.00%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-09): 104.58 · 5d -0.44%
- VIX (Yahoo, as of 2026-12-09): 20.73 · 5d +12.79%
- S&P 500 (Yahoo, as of 2026-12-09): 7,258.07 · 5d -1.93%
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.51
- USD Macro Calendar (ForexFactory, OK): next High: CPI m/m (2026-12-10 13:30 UTC, in 14.1h) · upcoming High/Med: 5
- Catalyst schedule (curated local Tier 1/2, shock=OFF): US CPI (Nov 2026) (T1, 2026-12-10, +14.1h) · Deribit Q4 Quarterly Options Expiry (T1, 2026-12-25, +368.6h) · US Non-Farm Payrolls (Dec 2026) (T2, 2027-01-08, +710.1h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-09): 5/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52 (Kote Charts daily, as of 2026-12-08): Power-Law Gap -65.12% · BTC/Gold Z52 -180.43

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
