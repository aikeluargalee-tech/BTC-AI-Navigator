# PACK 59 · built 2026-12-11 08:19:17 UTC / 2026-12-11 16:19:17 SGT · navigator v1.3 · COMPLETE

## SOURCES
- structure 2026-12-11 07:00:00 UTC / 2026-12-11 15:00:00 SGT OK · spot_flow 2026-12-11 08:19:08 UTC / 2026-12-11 16:19:08 SGT OK · derivs 2026-12-11 08:19:09 UTC / 2026-12-11 16:19:09 SGT OK · onchain 2026-12-10 00:00:00 UTC / 2026-12-10 08:00:00 SGT OK · flows 2026-12-10 00:00:00 UTC / 2026-12-10 08:00:00 SGT OK · macro 2026-12-09 00:00:00 UTC / 2026-12-09 08:00:00 SGT OK · kote 2026-12-09 00:00:00 UTC / 2026-12-09 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)
- Gaps: none

## 24H DELTA · trajectory vs. prior stored pack
- vs. stored pack 22.8h ago (2026-12-10 09:31:27 UTC / 2026-12-10 17:31:27 SGT): spot -2.79% · CB prem -3.8 → -8.4 bps · 24H Spot CVD -2,775 → -587 BTC · OKX funding +0.0014% → -0.0027% · OKX OI -387 BTC · DVOL +0.81 pts · wing skew -25.1 pts · L2 ±1% imb +3.5% → +28.6%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 458 1D / 353 4H / 962 1H bars)
- Last closed 1D close: $46,920.25 · bar 2026-12-10 00:00:00 UTC / 2026-12-10 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $66,444.26 / $70,189.06 / $54,764.49
- Distance to SMA200 / EMA21 (1D close): -33.15% / -14.32% · live spot: -34.01% / -15.43%
- ATR14 (1D): $3,754.27 (8.00% of close) · ADX14 (1D): 52.1 · RSI14 (1D): 30.0
- Realised vol 30d (1D closes): 86.2% (100.0/100 of 1y)
- Last closed 1D spot volume: 32,143 BTC (49% of prior 9D SMA 65,003 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$64,603 (2026-11-23), $62,249 (2026-11-27), $61,500 (2026-12-01)] · lows [$57,300 (2026-11-25), $57,873 (2026-11-30), $40,833 (2026-12-05)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $61,500.00 (2026-12-01) · lower NONE_ABOVE_FLOOR (floor $40,832.87 is nearest 7-bar low) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $46,304.68 (bar 2026-12-11 04:00:00 UTC / 2026-12-11 12:00:00 SGT) · ATR14 $1,332.81 · ADX14 20.4 · RSI14 40.0
- Observed 4H range (20 closed bars): $46,191.05 – $51,100.24 · close pos 2% · live spot pos 3%
- Observed 4H range (60 closed bars / 10d): $40,832.87 – $61,500.00 · close pos 26% · live spot pos 27%
- Observed 4H swing pivots (last 60 closed bars): highs [$48,767, $48,168, $51,100] · lows [$46,067, $46,550, $46,191]
- Last closed 1H close: $46,304.68 (bar 2026-12-11 07:00:00 UTC / 2026-12-11 15:00:00 SGT) · ATR14 $524.01
- Rolling VWAP (DERIVED from closed 1H bars): 7D $46,555.98 (-0.54%) · 30D $54,980.53 (-15.78%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $61,500 (2026-12-01 11:00Z) $48,980.89 (-5.46%) · from 1D swing low $40,833 (2026-12-05 13:00Z) $46,690.12 (-0.83%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA): POC $59,350 · VAH $66,100 · VAL $47,400
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$47,550, $60,550] · LVN [$55,150, $57,250]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA): POC $47,550 · VAH $51,500 · VAL $44,300
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$44,150, $50,750] · LVN [$45,650, $49,250]

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.09% @ 2026-12-11 08:19:08 UTC / 2026-12-11 16:19:08 SGT): binance $46,316.06 · coinbase $46,277.25 · kraken $46,273.90 · okx $46,314.80
- Coinbase premium (Coinbase USD vs binance USDT, live): -38.81 USD (-8.38 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -7.23 bps (24/24h closed 1H) · 7D avg -9.04 bps (168/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 24H -587 BTC · 7D -14,639 BTC · 30D -16,821 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 46.21% (net -2,434 BTC on 2026-12-10)
- Visible L2 Order-Book Depth (coinbase+okx+kraken [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 490 vs ask 334 BTC (imbalance +18.9%) | ±1.0%: bid 760 vs ask 422 BTC (imbalance +28.6%) | ±2.0%: bid 1,105 vs ask 482 BTC (imbalance +39.3%)
- Largest visible resting levels within ±3%: bid $45,000 (85.7 BTC on coinbase) · ask $47,305 (32.0 BTC on kraken)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC
- Funding rate (8h): OKX -0.0027% (ann -3.0%) · Deribit -0.0089% (ann -9.8%) · CMC all-crypto avg (mcap >= $50M) -0.0004%
- OKX funding percentile: 4.4/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 30,615 BTC ($1.42B) · Deribit 16,501 BTC ($763.59M)
- OKX OI change (settled 4H marks): 4H -127 BTC (-0.41%) · 24H -541 BTC (-1.73%)
- Perp basis: OKX perp vs OKX spot -0.065% (perp $46,287.50) · Deribit perp vs index -0.072%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1D bars): 7D -7,398 BTC · 30D -48,645 BTC
- OKX top-trader L/S account ratio (4H): 1.65 (62.3% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2026-12-11 08:19 UTC]): 71.41% (97.2/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -14.79 vol pts
- Deribit options (25DEC26 · 14.0 DTE, >=7 DTE target): ATM IV 71.9% · 25d approx skew (P $43,000 [OI 1,056] − C $51,000 [OI 185]): +17.1 vol pts · total option OI 457,124 contracts
- Upcoming Deribit option expiries (next 14D OI contracts): 12DEC26 (1.0d): 2,077 · 18DEC26 (7.0d): 27,619 · 25DEC26 (14.0d): 204,416 | largest overall: 25DEC26 (14.0d, 204,416 contracts)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $387.4M (longs $295.6M / 76% · shorts $91.8M · 24H -44.5%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$48,528 · 24H longs cluster ~$45,862 · 7D magnet ~$44,800 · 48.4% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-10): $47,010.36 · 30d -36.2%
- MVRV (CoinMetrics, as of 2026-12-10): 0.916 · 30d -33.0%
- Realised price: $51,310.42 (DERIVED: 2026-12-10 CoinMetrics close / MVRV — realised cap itself is not in free tier)
- Live spot / derived realised: 0.90x (-9.73%) (vs 2026-12-10 derived realised $51,310.42)
- Active addresses: 664,662 · 30d -5.4%
- Issuance to miners (USD): $20.3M · 30d -34.8%
- SOPR suite (Algoros own-node current-day snapshot, single ledger, as of 2026-12-11 01:55 UTC): SOPR 0.990 · aSOPR 0.985 · STH-SOPR 0.960 · LTH-SOPR 1.160
- STH Cost Basis / Realized Price (Algoros current-day snapshot, as of 2026-12-11 01:55 UTC): $62,765 (live spot -26.2% vs basis)
- MVRV Z-Score (Algoros current-day snapshot, as of 2026-12-11 01:55 UTC): -0.15
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-09): -20,802.57 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 40,027.29 BTC (2026-12-09) · Whale Ratio 0.358 (2026-12-09)
- Holder valuation (Kote Charts): NUPL -0.097 (2026-12-10) · Supply in Profit 36.6% (2026-12-11) · 2Y Realized Price $78,270 (2026-12-10)
- History in store: 409 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D -$33.1M (as of 2026-12-10) · 5D +$278.4M · 20D -$4.2B (20 trading days: 2026-11-12 to 2026-12-10, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $280.97B (as of 2026-12-11) · 7D +0.33% (+$937.50M) · 30D -2.65% (-$7.65B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-10): 4.93% · 5d -2.90%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-09): 2.81% · 5d -3.44%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-11, provisional intraday): 105.26 · 5d +0.27%
- VIX (Yahoo, as of 2026-12-10): 26.23 · 5d +42.09%
- S&P 500 (Yahoo, as of 2026-12-10): 7,046.57 · 5d -4.85%
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.52
- USD Macro Calendar (ForexFactory, OK): no upcoming High event · upcoming High/Med: 1
- Catalyst schedule (curated local Tier 1/2, shock=OFF): Deribit Q4 Quarterly Options Expiry (T1, 2026-12-25, +335.7h) · US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +677.2h) · US CPI (Dec 2026) (T1, 2027-01-13, +797.2h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-11): 5/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52: Power-Law Gap -65.45% (Kote Charts, 2026-12-10) · BTC/Gold Z52 -1.80 (DERIVED 252d closed BTC/Gold, 2026-12-10)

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
