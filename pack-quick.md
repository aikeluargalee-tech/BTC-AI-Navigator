# PACK 62 · built 2026-12-12 11:02:03 UTC / 2026-12-12 19:02:03 SGT · navigator v1.3 · PARTIAL

## SOURCES
- structure 2026-12-12 10:00:00 UTC / 2026-12-12 18:00:00 SGT OK · spot_flow 2026-12-12 11:01:54 UTC / 2026-12-12 19:01:54 SGT OK · derivs 2026-12-12 11:01:55 UTC / 2026-12-12 19:01:55 SGT OK · onchain 2026-12-11 00:00:00 UTC / 2026-12-11 08:00:00 SGT OK · flows 2026-12-11 00:00:00 UTC / 2026-12-11 08:00:00 SGT OK · macro 2026-12-10 00:00:00 UTC / 2026-12-10 08:00:00 SGT OK · kote 2026-12-11 00:00:00 UTC / 2026-12-11 08:00:00 SGT PARTIAL

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite (SOPR/aSOPR/STH/LTH) uses Algoros single-ledger daily node; exchange netflow remains UNAVAILABLE — paid on-chain tier only
- Gaps: exchange_netflow, whale_to_exchange_btc, exchange_whale_ratio

## PACK SNAPSHOT DELTA (26.7h window) · trajectory vs. prior stored pack
- vs. stored pack 26.7h ago (2026-12-11 08:19:17 UTC / 2026-12-11 16:19:17 SGT): spot +2.91% · CB prem -8.4 → -5.9 bps · 24H Spot CVD -587 → -1,889 BTC · OKX funding -0.0027% → -0.0028% · OKX OI +1,581 BTC · DVOL -3.28 pts · wing skew -2.2 pts · L2 ±1% imb +28.6% → +10.5%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 459 1D / 359 4H / 989 1H bars)
- Last closed 1D close: $46,962.88 · bar 2026-12-11 00:00:00 UTC / 2026-12-11 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $65,755.20 / $70,037.27 / $54,055.25
- Distance to SMA200 / EMA21 (1D close): -32.95% / -13.12% · live spot: -31.95% / -11.83%
- ATR14 (1D): $3,614.10 (7.70% of close) · ADX14 (1D): 51.5 · RSI14 (1D): 30.1
- Realised vol 30d (1D closes): 86.1% (99.7/100 of 1y)
- Last closed 1D spot volume: 27,851 BTC (42% of prior 9D SMA 65,971 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$62,249 (2026-11-27), $61,500 (2026-12-01), $51,100 (2026-12-09)] · lows [$57,300 (2026-11-25), $57,873 (2026-11-30), $40,833 (2026-12-05)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $61,500.00 (2026-12-01) · lower NONE_ABOVE_FLOOR (floor $40,832.87 is nearest 7-bar low) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $47,491.45 (bar 2026-12-12 04:00:00 UTC / 2026-12-12 12:00:00 SGT) · ATR14 $1,114.78 · ADX14 19.4 · RSI14 48.7
- Observed 4H range (20 closed bars): $45,649.23 – $51,100.24 · close pos 34% · live spot pos 37%
- Observed 4H range (60 closed bars / 10d): $40,832.87 – $60,751.05 · close pos 33% · live spot pos 34%
- Observed 4H swing pivots (last 60 closed bars): highs [$48,767, $48,168, $51,100] · lows [$46,550, $46,191, $45,649]
- Last closed 1H close: $47,717.00 (bar 2026-12-12 10:00:00 UTC / 2026-12-12 18:00:00 SGT) · ATR14 $357.48
- Rolling VWAP (DERIVED from closed 1H bars): 7D $46,409.71 (+2.82%) · 30D $54,548.85 (-12.52%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $51,100 (2026-12-09 17:00Z) $47,954.29 (-0.49%) · from 1D swing low $40,833 (2026-12-05 13:00Z) $46,703.87 (+2.17%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA): POC $47,550 · VAH $60,100 · VAL $41,100
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$59,450, $60,550] · LVN [$55,150, $57,250]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA): POC $47,550 · VAH $51,000 · VAL $45,700
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$43,250, $50,450] · LVN [$49,250]

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.06% @ 2026-12-12 11:01:54 UTC / 2026-12-12 19:01:54 SGT): binance $47,662.68 · coinbase $47,634.33 · kraken $47,632.20 · okx $47,661.40
- Coinbase premium (Coinbase USD vs binance USDT, live): -28.35 USD (-5.95 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -6.50 bps (24/24h closed 1H) · 7D avg -7.19 bps (168/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 24H -1,889 BTC · 7D -11,634 BTC · 30D -17,993 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 48.53% (net -820 BTC on 2026-12-11)
- Visible L2 Order-Book Depth (coinbase+okx+kraken [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 492 vs ask 408 BTC (imbalance +9.4%) | ±1.0%: bid 674 vs ask 545 BTC (imbalance +10.5%) | ±2.0%: bid 804 vs ask 658 BTC (imbalance +10.0%)
- Largest visible resting levels within ±3%: bid $47,197 (45.2 BTC on coinbase) · ask $47,748 (41.9 BTC on kraken)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC
- Funding rate (8h): OKX -0.0028% (ann -3.1%) · Deribit -0.0039% (ann -4.2%) · CMC all-crypto avg (mcap >= $50M) -0.0031%
- OKX funding percentile: 4.8/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 32,195 BTC ($1.53B) · Deribit 16,635 BTC ($792.42M)
- OKX OI change (settled 4H marks): 4H +534 BTC (+1.67%) · 24H +1,789 BTC (+5.84%)
- Perp basis: OKX perp vs OKX spot -0.049% (perp $47,637.90) · Deribit perp vs index -0.036%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1D bars): 7D -2,732 BTC · 30D -49,140 BTC
- OKX top-trader L/S account ratio (4H): 1.71 (63.1% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2026-12-12 11:01 UTC]): 68.13% (96.4/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -18.02 vol pts
- Deribit options (25DEC26 · 12.9 DTE, >=7 DTE target): ATM IV 61.9% · 25d approx skew (P $44,000 [OI 4,639] − C $52,000 [OI 1,651]): +14.9 vol pts · total option OI 466,248 contracts
- Upcoming Deribit option expiries (next 14D OI contracts): 13DEC26 (0.9d): 2,887 · 18DEC26 (5.9d): 30,825 · 25DEC26 (12.9d): 205,056 | largest overall: 25DEC26 (12.9d, 205,056 contracts)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $234.4M (longs $105.9M / 45% · shorts $128.5M · 24H -36.2%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$48,362 · 24H longs cluster ~$46,428 · 7D magnet ~$46,336 · 34.1% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-11): $46,899.61 · 30d -36.5%
- MVRV (CoinMetrics, as of 2026-12-11): 0.919 · 30d -32.9%
- Realised price: $51,039.46 (DERIVED: 2026-12-11 CoinMetrics close / MVRV — realised cap itself is not in free tier)
- Live spot / derived realised: 0.93x (-6.62%) (vs 2026-12-11 derived realised $51,039.46)
- Active addresses: 709,686 · 30d +9.9%
- Issuance to miners (USD): $16.9M · 30d -45.5%
- SOPR suite (Algoros own-node current-day snapshot, single ledger, as of 2026-12-12 04:12 UTC): SOPR 0.905 · aSOPR 0.860 · STH-SOPR 0.917 · LTH-SOPR 0.661
- STH Cost Basis / Realized Price (Algoros current-day snapshot, as of 2026-12-12 04:12 UTC): $61,719 (live spot -22.8% vs basis)
- MVRV Z-Score (Algoros current-day snapshot, as of 2026-12-12 04:12 UTC): -0.14
- Exchange netflow: UNAVAILABLE — Kote Charts exchange-netflow missing or stale (>72h)
- Exchange whale flow (Kote Charts): UNAVAILABLE — whale-to-exchange / whale-ratio missing or stale (>72h)
- Holder valuation (Kote Charts): NUPL -0.089 (2026-12-11) · Supply in Profit 46.5% (2026-12-12) · 2Y Realized Price $77,687 (2026-12-11)
- History in store: 410 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D -$197.0M (as of 2026-12-11) · 5D +$620.1M · 20D -$4.3B (20 trading days: 2026-11-13 to 2026-12-11, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $281.23B (as of 2026-12-12) · 7D +0.64% (+$1.78B) · 30D -2.43% (-$7.00B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-11): 4.88% · 5d -2.77%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-10): 2.80% · 5d -5.08%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-11): 105.51 · 5d +0.51%
- VIX (Yahoo, as of 2026-12-11): 23.25 · 5d +7.29%
- S&P 500 (Yahoo, as of 2026-12-11): 7,066.17 · 5d -3.16%
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.52
- USD Macro Calendar (ForexFactory, WEEKEND_ROLLOVER): ending week complete; ForexFactory nextweek feed unavailable (404)
- Catalyst schedule (curated local Tier 1/2, shock=OFF): Deribit Q4 Quarterly Options Expiry (T1, 2026-12-25, +309.0h) · US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +650.5h) · US CPI (Dec 2026) (T1, 2027-01-13, +770.5h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-12): 7/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52: Power-Law Gap -65.42% (Kote Charts, 2026-12-11) · BTC/Gold Z52 -1.78 (DERIVED 252d closed BTC/Gold, 2026-12-11)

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
