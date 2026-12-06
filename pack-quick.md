# PACK 41 · built 2026-12-06 17:03:59 UTC / 2026-12-07 01:03:59 SGT · navigator v1.1 · COMPLETE

## SOURCES
- structure 2026-12-06 16:00:00 UTC / 2026-12-07 00:00:00 SGT OK · spot_flow 2026-12-06 17:03:48 UTC / 2026-12-07 01:03:48 SGT OK · derivs 2026-12-06 17:03:49 UTC / 2026-12-07 01:03:49 SGT OK · onchain 2026-12-05 00:00:00 UTC / 2026-12-05 08:00:00 SGT OK · flows 2026-12-06 00:00:00 UTC / 2026-12-06 08:00:00 SGT OK · macro 2026-12-06 00:00:00 UTC / 2026-12-06 08:00:00 SGT OK · kote 2026-12-06 00:00:00 UTC / 2026-12-06 08:00:00 SGT OK

## FLAGS
- Every indicator uses CLOSED UTC bars only; forming candles are excluded
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)

## 24H DELTA · trajectory vs. prior stored pack
- vs. stored pack 23.1h ago (2026-12-05 17:55:31 UTC / 2026-12-06 01:55:31 SGT): spot +4.93% · CB prem -12.8 → -6.2 bps · 24H Spot CVD -6,749 → +1,412 BTC · OKX funding +0.0033% → -0.0059% · OKX OI -1,353 BTC · DVOL -7.92 pts · wing skew +4.0 pts · L2 ±1% imb +9.1% → +0.6%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 453 1D / 325 4H / 851 1H bars)
- Last closed 1D close: $43,078.71 · bar 2026-12-05 00:00:00 UTC / 2026-12-05 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $69,926.84 / $70,918.99 / $59,029.87
- Distance to SMA200 / EMA21 (1D): -39.26% / -27.02%
- ATR14 (1D): $3,887.63 (9.02% of close) · ADX14 (1D): 52.7 · RSI14 (1D): 11.4
- Realised vol 30d (1D closes): 71.4% (91.8/100 of 1y)
- Last closed 1D spot volume: 130,652 BTC (307% of prior 9D SMA 42,563 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$64,603 (2026-11-23), $62,249 (2026-11-27), $61,500 (2026-12-01)] · lows [$55,130 (2026-11-21), $57,300 (2026-11-25), $57,873 (2026-11-30)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $61,500.00 (2026-12-01) · lower NONE_BELOW_CLOSE · 45d structural floor $55,130.00 (2026-11-21)
- Last closed 4H close: $46,416.87 (bar 2026-12-06 12:00:00 UTC / 2026-12-06 20:00:00 SGT) · ATR14 $2,232.94 · ADX14 54.4 · RSI14 39.8
- Observed 4H range (20 closed bars): $40,832.87 – $56,476.92 · close pos 36% · live spot pos 37%
- Observed 4H range (60 closed bars / 10d): $40,832.87 – $62,248.91 · close pos 26% · live spot pos 27%
- Observed 4H swing pivots (last 60 closed bars): highs [$61,500, $60,751, $52,762] · lows [$50,855, $42,000, $40,833]
- Last closed 1H close: $46,689.86 (bar 2026-12-06 16:00:00 UTC / 2026-12-07 00:00:00 SGT) · ATR14 $992.59
- Rolling VWAP (DERIVED from closed 1H bars): 7D $50,215.18 (-7.02%) · 30D $57,272.90 (-18.48%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $61,500 (2026-12-01 11:00Z) $49,351.86 (-5.39%) · from 1D swing low $57,873 (2026-11-30 20:00Z) $49,721.12 (-6.10%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA): POC $59,350 · VAH $66,200 · VAL $45,600
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$60,550, $64,750] · LVN [$47,250, $55,150]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA): POC $43,950 · VAH $53,100 · VAL $40,800
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$52,450, $59,550] · LVN [$47,250, $49,850]

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.08% @ 2026-12-06 17:03:48 UTC / 2026-12-07 01:03:48 SGT): binance $46,639.56 · coinbase $46,610.81 · kraken $46,603.40 · okx $46,637.50
- Coinbase premium (Coinbase USD vs binance USDT, live): -28.75 USD (-6.16 bps)
- Coinbase premium rolling (DERIVED hourly-bucketed snapshots): 24H avg -11.19 bps (8h snaps) · 7D avg -15.87 bps (25h snaps)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 24H +1,412 BTC · 7D +2,548 BTC · 30D -3,532 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 49.26% (net -1,929 BTC on 2026-12-05)
- Visible L2 Order-Book Depth (coinbase+okx+kraken REST snapshot — visible resting book only): ±0.5%: bid 406 vs ask 343 BTC (imbalance +8.4%) | ±1.0%: bid 597 vs ask 590 BTC (imbalance +0.6%) | ±2.0%: bid 827 vs ask 749 BTC (imbalance +4.9%)
- Largest visible resting levels within ±3%: bid $45,897 (52.5 BTC on kraken) · ask $47,623 (50.6 BTC on kraken)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC
- Funding rate (8h): OKX -0.0059% (ann -6.5%) · Deribit -0.0214% (ann -23.4%) · CMC market avg -0.0018%
- OKX funding percentile: 0.7/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 30,712 BTC ($1.43B) · Deribit 20,355 BTC ($948.77M)
- OKX OI change (settled 4H marks): 4H +96 BTC (+0.31%) · 24H -1,010 BTC (-3.19%)
- Perp basis: OKX perp vs OKX spot -0.059% (perp $46,609.80) · Deribit perp vs index -0.073%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1D bars): 7D -31,261 BTC · 30D -61,807 BTC
- OKX top-trader L/S account ratio (4H): 1.82 (64.6% long accounts)
- Deribit DVOL (30d implied vol): 91.12% (99.2/100 of 251d) · variance premium (DVOL − RV30d) +19.76 vol pts
- Deribit options (18DEC26 · 11.6 DTE, >=7 DTE target): ATM IV 103.9% · wing IV spread (0.75x put − 1.25x call, not delta-based): +38.1 vol pts · total option OI 448,860 contracts
- Upcoming Deribit option expiries (next 14D OI contracts): 7DEC26 (0.6d): 6,882 · 11DEC26 (4.6d): 30,665 · 18DEC26 (11.6d): 18,759 | largest overall: 25DEC26 (18.6d, 197,820 contracts)
- Liquidations 24H (ESTIMATED CMC aggregate): $570.1M (longs $194.3M / 34% · shorts $375.8M · 24H -88.9%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$49,896 · 24H longs cluster ~$42,621 · 7D magnet ~$55,114 · 37.9% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics · daily
- Price (CoinMetrics 1D, as of 2026-12-05): $42,835.44 · 30d -43.5%
- MVRV (CoinMetrics, as of 2026-12-05): 0.827 · 30d -41.1%
- Realised price: $51,798.99 (DERIVED: 2026-12-05 CoinMetrics close / MVRV — realised cap itself is not in free tier)
- Price / derived realised: 0.83x (same-day 2026-12-05 basis)
- Active addresses: 867,809 · 30d +18.8%
- Issuance to miners (USD): $18.3M · 30d -41.4%
- SOPR suite (Algoros own-node daily, single ledger, as of 2026-12-06): SOPR 0.931 · aSOPR 0.863 · STH-SOPR 0.941 · LTH-SOPR 0.737
- STH Cost Basis / Realized Price (Algoros own-node daily, as of 2026-12-06): $66,827 (live spot -30.2% vs basis)
- MVRV Z-Score (Algoros own-node daily, as of 2026-12-06): -0.29
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-05): -16,460.55 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 89,666.06 BTC (2026-12-05) · Whale Ratio 0.260 (2026-12-05)
- Holder valuation (Kote Charts closed UTC): NUPL -0.151 (2026-12-05) · Supply in Profit 33.5% (2026-12-06) · 2Y Realized Price $82,083 (2026-12-05)
- History in store: 404 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D -$538.7M (as of 2026-12-04) · 5D -$1.8B · 20D -$6.0B (20 trading days: 2026-11-06 to 2026-12-04, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $278.56B (as of 2026-12-06) · 7D -0.92% (-$2.60B) · 30D -4.46% (-$13.02B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-04): 5.02% · 5d +1.74%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-03): 2.95% · 5d +8.06%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-04): 104.90 · 5d +0.86%
- VIX (Yahoo, as of 2026-12-04): 21.67 · 5d -8.99%
- S&P 500 (Yahoo, as of 2026-12-04): 7,297.07 · 5d -0.01%
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.54
- USD Macro Calendar (ForexFactory, OK): next High: FOMC Economic Projections (2026-12-09 19:00 UTC, in 73.9h) · upcoming High/Med: 9
- Catalyst schedule (curated local Tier 1/2, shock=OFF): FOMC Rate Decision & SEP (T1, 2026-12-09, +73.9h) · US CPI (Nov 2026) (T1, 2026-12-10, +92.4h) · Deribit Q4 Quarterly Options Expiry (T1, 2026-12-25, +446.9h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-06): 8/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52 (Kote Charts daily, as of 2026-12-05): Power-Law Gap -66.66% · BTC/Gold Z52 -212.79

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
