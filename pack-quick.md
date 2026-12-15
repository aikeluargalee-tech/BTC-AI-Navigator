# PACK 67 · built 2026-12-15 13:46:11 UTC / 2026-12-15 21:46:11 SGT · navigator v1.3 · COMPLETE

## SOURCES
- structure 2026-12-15 12:00:00 UTC / 2026-12-15 20:00:00 SGT OK · spot_flow 2026-12-15 13:46:02 UTC / 2026-12-15 21:46:02 SGT OK · derivs 2026-12-15 13:46:03 UTC / 2026-12-15 21:46:03 SGT OK · onchain 2026-12-14 00:00:00 UTC / 2026-12-14 08:00:00 SGT OK · flows 2026-12-14 00:00:00 UTC / 2026-12-14 08:00:00 SGT OK · macro 2026-12-11 00:00:00 UTC / 2026-12-11 08:00:00 SGT OK · kote 2026-12-14 00:00:00 UTC / 2026-12-14 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)
- Gaps: none

## PACK SNAPSHOT DELTA (30.0h window) · trajectory vs. prior stored pack
- vs. stored pack 30.0h ago (2026-12-14 07:47:29 UTC / 2026-12-14 15:47:29 SGT): spot -3.15% · CB prem -6.2 → -8.3 bps · 24H Spot CVD -1,458 → +1,577 BTC · OKX funding -0.0001% → -0.0036% · OKX OI -1,185 BTC · DVOL +3.70 pts · wing skew -0.8 pts · L2 ±1% imb +16.3% → +14.0%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 462 1D / 378 4H / 1063 1H bars)
- Last closed 1D close: $45,740.22 · bar 2026-12-14 00:00:00 UTC / 2026-12-14 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $63,729.90 / $69,622.12 / $52,282.86
- Distance to SMA200 / EMA21 (1D close): -34.30% / -12.51% · live spot: -34.19% / -12.36%
- ATR14 (1D): $3,275.73 (7.16% of close) · ADX14 (1D): 48.8 · RSI14 (1D): 29.4
- Realised vol 30d (1D closes): 84.4% (98.9/100 of 1y)
- Last closed 1D spot volume: 23,989 BTC (57% of prior 9D SMA 42,414 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$62,249 (2026-11-27), $61,500 (2026-12-01), $51,100 (2026-12-09)] · lows [$57,873 (2026-11-30), $40,833 (2026-12-05), $45,649 (2026-12-11)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $51,100.24 (2026-12-09) · lower NONE_ABOVE_FLOOR (floor $40,832.87 is nearest 7-bar low) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $45,349.48 (bar 2026-12-15 08:00:00 UTC / 2026-12-15 16:00:00 SGT) · ATR14 $1,008.97 · ADX14 22.6 · RSI14 38.5
- Observed 4H range (20 closed bars): $43,675.00 – $48,745.12 · close pos 33% · live spot pos 42%
- Observed 4H range (60 closed bars / 10d): $40,832.87 – $51,100.24 · close pos 44% · live spot pos 49%
- Observed 4H swing pivots (last 60 closed bars): highs [$51,100, $48,288, $48,745] · lows [$46,191, $45,649, $47,405]
- Last closed 1H close: $45,876.70 (bar 2026-12-15 12:00:00 UTC / 2026-12-15 20:00:00 SGT) · ATR14 $548.01
- Rolling VWAP (DERIVED from closed 1H bars): 7D $47,510.04 (-3.44%) · 30D $52,905.75 (-13.29%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $51,100 (2026-12-09 17:00Z) $47,275.74 (-2.96%) · from 1D swing low $45,649 (2026-12-11 15:00Z) $46,601.13 (-1.55%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA): POC $47,550 · VAH $59,200 · VAL $41,100
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$59,450, $60,550] · LVN [$55,150, $57,250]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA): POC $47,650 · VAH $49,400 · VAL $46,100
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$45,650, $50,450] · LVN [$49,250]

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.13% @ 2026-12-15 13:46:02 UTC / 2026-12-15 21:46:02 SGT): binance $45,819.58 · coinbase $45,781.55 · kraken $45,761.50 · okx $45,820.10
- Coinbase premium (Coinbase USD vs binance USDT, live): -38.03 USD (-8.30 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -9.03 bps (24/24h closed 1H) · 7D avg -6.35 bps (168/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 24H +1,577 BTC · 7D -6,335 BTC · 30D -15,882 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 53.21% (net +1,540 BTC on 2026-12-14)
- Visible L2 Order-Book Depth (coinbase+okx+kraken [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 431 vs ask 390 BTC (imbalance +5.0%) | ±1.0%: bid 664 vs ask 501 BTC (imbalance +14.0%) | ±2.0%: bid 826 vs ask 646 BTC (imbalance +12.2%)
- Largest visible resting levels within ±3%: bid $45,381 (44.4 BTC on coinbase) · ask $46,499 (58.7 BTC on kraken)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC
- Funding rate (8h): OKX -0.0036% (ann -3.9%) · Deribit -0.0227% (ann -24.9%) · CMC all-crypto avg (mcap >= $50M) +0.0019%
- OKX funding percentile: 4.4/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 31,119 BTC ($1.43B) · Deribit 17,009 BTC ($778.68M)
- OKX OI change (settled 4H marks): 4H -1,258 BTC (-3.83%) · 24H -776 BTC (-2.39%)
- Perp basis: OKX perp vs OKX spot -0.039% (perp $45,800.00) · Deribit perp vs index -0.021%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1D bars): 7D +3,557 BTC · 30D -33,141 BTC
- OKX top-trader L/S account ratio (4H): 1.66 (62.3% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2026-12-15 13:46 UTC]): 70.11% (97.2/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -14.31 vol pts
- Deribit options (25DEC26 · 9.8 DTE, >=7 DTE target): ATM IV 65.7% · 25d approx skew (P $43,000 [OI 893] − C $50,000 [OI 1,802]): +13.0 vol pts · total option OI 482,857 contracts
- Upcoming Deribit option expiries (next 14D OI contracts): 16DEC26 (0.8d): 2,790 · 18DEC26 (2.8d): 32,119 · 25DEC26 (9.8d): 210,093 | largest overall: 25DEC26 (9.8d, 210,093 contracts)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $752.8M (longs $587.4M / 78% · shorts $165.3M · 24H +443.6%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$46,487 · 24H longs cluster ~$42,956 · 7D magnet ~$55,377 · 41.1% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-14): $45,643.53 · 30d -28.5%
- MVRV (CoinMetrics, as of 2026-12-14): 0.899 · 30d -24.3%
- Realised price: $50,775.94 (DERIVED: 2026-12-14 CoinMetrics close / MVRV — realised cap itself is not in free tier)
- Live spot / derived realised: 0.90x (-9.76%) (vs 2026-12-14 derived realised $50,775.94)
- Active addresses: 698,245 · 30d +11.0%
- Issuance to miners (USD): $20.7M · 30d -23.7%
- SOPR suite (Algoros own-node current-day snapshot, single ledger, as of 2026-12-13 00:00 UTC): SOPR 0.951 · aSOPR 0.919 · STH-SOPR 0.996 · LTH-SOPR 0.749
- STH Cost Basis / Realized Price (Algoros current-day snapshot, as of 2026-12-13 00:00 UTC): $61,354 (live spot -25.3% vs basis)
- MVRV Z-Score (Algoros current-day snapshot, as of 2026-12-13 00:00 UTC): -0.11
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-14): -4,830.49 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 22,126.98 BTC (2026-12-14) · Whale Ratio 0.330 (2026-12-14)
- Holder valuation (Kote Charts): NUPL -0.113 (2026-12-14) · Supply in Profit 40.5% (2026-12-15) · 2Y Realized Price $76,880 (2026-12-14)
- History in store: 413 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D -$283.4M (as of 2026-12-14) · 5D +$81.8M · 20D -$4.4B (20 trading days: 2026-11-16 to 2026-12-14, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $281.23B (as of 2026-12-15) · 7D +0.52% (+$1.45B) · 30D -1.87% (-$5.37B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-15, provisional intraday): 4.87% · 5d -2.62%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-11): 2.79% · 5d -3.79%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-15, provisional intraday): 106.01 · 5d +1.22%
- VIX (Yahoo, as of 2026-12-15, provisional intraday): 23.35 · 5d +6.96%
- S&P 500 (Yahoo, as of 2026-12-14): 6,984.58 · 5d -3.29%
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.54
- USD Macro Calendar (ForexFactory, OK): next High: Core Retail Sales m/m (2026-12-16 13:30 UTC, in 23.7h) · upcoming High/Med: 7
- Catalyst schedule (curated local Tier 1/2, shock=OFF): Deribit Q4 Quarterly Options Expiry (T1, 2026-12-25, +234.2h) · US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +575.7h) · US CPI (Dec 2026) (T1, 2027-01-13, +695.7h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-15): 5/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52: Power-Law Gap -66.36% (Kote Charts, 2026-12-14) · BTC/Gold Z52 -1.83 (DERIVED 252d closed BTC/Gold, 2026-12-14)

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
