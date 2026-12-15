# PACK 66 · built 2026-12-15 04:59:52 UTC / 2026-12-15 12:59:52 SGT · navigator v1.3 · COMPLETE

## SOURCES
- structure 2026-12-15 03:00:00 UTC / 2026-12-15 11:00:00 SGT OK · spot_flow 2026-12-15 04:59:42 UTC / 2026-12-15 12:59:42 SGT OK · derivs 2026-12-15 04:59:43 UTC / 2026-12-15 12:59:43 SGT OK · onchain 2026-12-14 00:00:00 UTC / 2026-12-14 08:00:00 SGT OK · flows 2026-12-14 00:00:00 UTC / 2026-12-14 08:00:00 SGT OK · macro 2026-12-11 00:00:00 UTC / 2026-12-11 08:00:00 SGT OK · kote 2026-12-14 00:00:00 UTC / 2026-12-14 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)
- Gaps: none

## PACK SNAPSHOT DELTA (21.2h window) · trajectory vs. prior stored pack
- vs. stored pack 21.2h ago (2026-12-14 07:47:29 UTC / 2026-12-14 15:47:29 SGT): spot -5.46% · CB prem -6.2 → -8.9 bps · 24H Spot CVD -1,458 → +1,825 BTC · OKX funding -0.0001% → +0.0056% · OKX OI -1,478 BTC · DVOL +3.85 pts · wing skew +3.0 pts · L2 ±1% imb +16.3% → +18.4%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 462 1D / 376 4H / 1054 1H bars)
- Last closed 1D close: $45,740.22 · bar 2026-12-14 00:00:00 UTC / 2026-12-14 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $63,729.90 / $69,622.12 / $52,282.86
- Distance to SMA200 / EMA21 (1D close): -34.30% / -12.51% · live spot: -35.76% / -14.45%
- ATR14 (1D): $3,275.73 (7.16% of close) · ADX14 (1D): 48.8 · RSI14 (1D): 29.4
- Realised vol 30d (1D closes): 84.4% (98.9/100 of 1y)
- Last closed 1D spot volume: 23,989 BTC (57% of prior 9D SMA 42,414 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$62,249 (2026-11-27), $61,500 (2026-12-01), $51,100 (2026-12-09)] · lows [$57,873 (2026-11-30), $40,833 (2026-12-05), $45,649 (2026-12-11)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $51,100.24 (2026-12-09) · lower NONE_ABOVE_FLOOR (floor $40,832.87 is nearest 7-bar low) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $45,191.16 (bar 2026-12-15 00:00:00 UTC / 2026-12-15 08:00:00 SGT) · ATR14 $901.22 · ADX14 17.4 · RSI14 31.4
- Observed 4H range (20 closed bars): $45,055.00 – $48,745.12 · close pos 4% · live spot pos 0%
- Observed 4H range (60 closed bars / 10d): $40,832.87 – $51,100.24 · close pos 42% · live spot pos 38%
- Observed 4H swing pivots (last 60 closed bars): highs [$51,100, $48,288, $48,745] · lows [$46,191, $45,649, $47,405]
- Last closed 1H close: $45,191.16 (bar 2026-12-15 03:00:00 UTC / 2026-12-15 11:00:00 SGT) · ATR14 $455.10
- Rolling VWAP (DERIVED from closed 1H bars): 7D $47,835.50 (-5.53%) · 30D $53,163.18 (-15.00%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $51,100 (2026-12-09 17:00Z) $47,672.39 (-5.20%) · from 1D swing low $45,649 (2026-12-11 15:00Z) $47,159.36 (-4.17%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA): POC $47,550 · VAH $59,300 · VAL $41,100
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$59,450, $60,550] · LVN [$55,150, $57,250]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA): POC $47,650 · VAH $48,700 · VAL $46,400
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$45,750, $50,450] · LVN [none]

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.10% @ 2026-12-15 04:59:42 UTC / 2026-12-15 12:59:42 SGT): binance $44,728.35 · coinbase $44,688.76 · kraken $44,697.30 · okx $44,734.60
- Coinbase premium (Coinbase USD vs binance USDT, live): -39.59 USD (-8.85 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -8.13 bps (24/24h closed 1H) · 7D avg -6.14 bps (168/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 24H +1,825 BTC · 7D -6,075 BTC · 30D -15,882 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 53.21% (net +1,540 BTC on 2026-12-14)
- Visible L2 Order-Book Depth (coinbase+okx+kraken [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 435 vs ask 379 BTC (imbalance +6.9%) | ±1.0%: bid 678 vs ask 467 BTC (imbalance +18.4%) | ±2.0%: bid 1,111 vs ask 517 BTC (imbalance +36.5%)
- Largest visible resting levels within ±3%: bid $44,000 (85.3 BTC on coinbase) · ask $45,797 (87.2 BTC on coinbase)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC
- Funding rate (8h): OKX +0.0056% (ann +6.1%) · Deribit -0.0126% (ann -13.8%) · CMC all-crypto avg (mcap >= $50M) -0.0005%
- OKX funding percentile: 63.3/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 30,826 BTC ($1.38B) · Deribit 16,713 BTC ($746.85M)
- OKX OI change (settled 4H marks): 4H +578 BTC (+1.86%) · 24H -539 BTC (-1.68%)
- Perp basis: OKX perp vs OKX spot -0.044% (perp $44,714.70) · Deribit perp vs index -0.038%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1D bars): 7D +3,557 BTC · 30D -33,141 BTC
- OKX top-trader L/S account ratio (4H): 1.73 (63.4% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2026-12-15 04:59 UTC]): 70.26% (97.2/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -14.16 vol pts
- Deribit options (25DEC26 · 10.1 DTE, >=7 DTE target): ATM IV 67.9% · 25d approx skew (P $42,000 [OI 944] − C $49,000 [OI 297]): +16.7 vol pts · total option OI 480,461 contracts
- Upcoming Deribit option expiries (next 14D OI contracts): 15DEC26 (0.1d): 2,674 · 18DEC26 (3.1d): 31,957 · 25DEC26 (10.1d): 210,884 | largest overall: 25DEC26 (10.1d, 210,884 contracts)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $616.6M (longs $552.6M / 90% · shorts $64.0M · 24H +119.9%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$46,040 · 24H longs cluster ~$42,960 · 7D magnet ~$54,163 · 37.0% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-14): $45,643.53 · 30d -28.5%
- MVRV (CoinMetrics, as of 2026-12-14): 0.899 · 30d -24.3%
- Realised price: $50,775.94 (DERIVED: 2026-12-14 CoinMetrics close / MVRV — realised cap itself is not in free tier)
- Live spot / derived realised: 0.88x (-11.91%) (vs 2026-12-14 derived realised $50,775.94)
- Active addresses: 698,245 · 30d +11.0%
- Issuance to miners (USD): $20.7M · 30d -23.7%
- SOPR suite (Algoros own-node current-day snapshot, single ledger, as of 2026-12-13 00:00 UTC): SOPR 0.951 · aSOPR 0.919 · STH-SOPR 0.996 · LTH-SOPR 0.749
- STH Cost Basis / Realized Price (Algoros current-day snapshot, as of 2026-12-13 00:00 UTC): $61,354 (live spot -27.1% vs basis)
- MVRV Z-Score (Algoros current-day snapshot, as of 2026-12-13 00:00 UTC): -0.11
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-14): -4,830.49 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 22,126.98 BTC (2026-12-14) · Whale Ratio 0.330 (2026-12-14)
- Holder valuation (Kote Charts): NUPL -0.113 (2026-12-14) · Supply in Profit 40.5% (2026-12-15) · 2Y Realized Price $76,880 (2026-12-14)
- History in store: 413 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D -$129.5M (as of 2026-12-14) · 5D +$235.7M · 20D -$4.3B (20 trading days: 2026-11-16 to 2026-12-14, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $281.23B (as of 2026-12-15) · 7D +0.52% (+$1.45B) · 30D -1.87% (-$5.36B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-14): 4.86% · 5d -2.90%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-11): 2.79% · 5d -3.79%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-15): 105.97 · 5d +1.17%
- VIX (Yahoo, as of 2026-12-14): 24.61 · 5d +5.80%
- S&P 500 (Yahoo, as of 2026-12-14): 6,984.58 · 5d -3.29%
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.54
- USD Macro Calendar (ForexFactory, OK): next High: Core PPI m/m (2026-12-15 13:30 UTC, in 8.5h) · upcoming High/Med: 7
- Catalyst schedule (curated local Tier 1/2, shock=OFF): Deribit Q4 Quarterly Options Expiry (T1, 2026-12-25, +243.0h) · US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +584.5h) · US CPI (Dec 2026) (T1, 2027-01-13, +704.5h)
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
