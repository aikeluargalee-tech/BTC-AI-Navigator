# PACK 65 · built 2026-12-14 07:47:29 UTC / 2026-12-14 15:47:29 SGT · navigator v1.3 · COMPLETE

## SOURCES
- structure 2026-12-14 06:00:00 UTC / 2026-12-14 14:00:00 SGT OK · spot_flow 2026-12-14 07:47:21 UTC / 2026-12-14 15:47:21 SGT OK · derivs 2026-12-14 07:47:22 UTC / 2026-12-14 15:47:22 SGT OK · onchain 2026-12-13 00:00:00 UTC / 2026-12-13 08:00:00 SGT OK · flows 2026-12-11 00:00:00 UTC / 2026-12-11 08:00:00 SGT OK · macro 2026-12-10 00:00:00 UTC / 2026-12-10 08:00:00 SGT OK · kote 2026-12-12 00:00:00 UTC / 2026-12-12 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)
- Gaps: none

## PACK SNAPSHOT DELTA (29.0h window) · trajectory vs. prior stored pack
- vs. stored pack 29.0h ago (2026-12-13 02:50:00 UTC / 2026-12-13 10:50:00 SGT): spot -1.25% · CB prem -3.5 → -6.2 bps · 24H Spot CVD -1,984 → -1,458 BTC · OKX funding -0.0077% → -0.0001% · OKX OI -417 BTC · DVOL -1.83 pts · wing skew +2.0 pts · L2 ±1% imb +9.7% → +16.3%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 461 1D / 370 4H / 1033 1H bars)
- Last closed 1D close: $47,601.21 · bar 2026-12-13 00:00:00 UTC / 2026-12-13 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $64,418.18 / $69,761.50 / $52,937.13
- Distance to SMA200 / EMA21 (1D close): -31.77% / -10.08% · live spot: -32.18% / -10.63%
- ATR14 (1D): $3,298.72 (6.93% of close) · ADX14 (1D): 49.4 · RSI14 (1D): 32.0
- Realised vol 30d (1D closes): 85.8% (99.2/100 of 1y)
- Last closed 1D spot volume: 15,637 BTC (29% of prior 9D SMA 54,714 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$62,249 (2026-11-27), $61,500 (2026-12-01), $51,100 (2026-12-09)] · lows [$57,873 (2026-11-30), $40,833 (2026-12-05), $45,649 (2026-12-11)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $51,100.24 (2026-12-09) · lower NONE_ABOVE_FLOOR (floor $40,832.87 is nearest 7-bar low) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $47,364.02 (bar 2026-12-14 00:00:00 UTC / 2026-12-14 08:00:00 SGT) · ATR14 $890.48 · ADX14 10.7 · RSI14 46.5
- Observed 4H range (20 closed bars): $45,649.23 – $48,745.12 · close pos 55% · live spot pos 54%
- Observed 4H range (60 closed bars / 10d): $40,832.87 – $52,762.34 · close pos 55% · live spot pos 54%
- Observed 4H swing pivots (last 60 closed bars): highs [$51,100, $48,288, $48,745] · lows [$46,191, $45,649, $47,405]
- Last closed 1H close: $47,470.03 (bar 2026-12-14 06:00:00 UTC / 2026-12-14 14:00:00 SGT) · ATR14 $359.98
- Rolling VWAP (DERIVED from closed 1H bars): 7D $47,936.06 (-0.97%) · 30D $53,698.97 (-11.60%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $51,100 (2026-12-09 17:00Z) $47,935.56 (-0.97%) · from 1D swing low $45,649 (2026-12-11 15:00Z) $47,520.52 (-0.11%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA): POC $47,550 · VAH $59,700 · VAL $41,100
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$59,450, $60,550] · LVN [$55,150, $57,250]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA): POC $47,550 · VAH $48,400 · VAL $46,400
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$50,450] · LVN [none]

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.07% @ 2026-12-14 07:47:21 UTC / 2026-12-14 15:47:21 SGT): binance $47,309.38 · coinbase $47,279.96 · kraken $47,289.00 · okx $47,312.80
- Coinbase premium (Coinbase USD vs binance USDT, live): -29.42 USD (-6.22 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -6.32 bps (24/24h closed 1H) · 7D avg -5.72 bps (168/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 24H -1,458 BTC · 7D -11,912 BTC · 30D -19,781 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 46.98% (net -945 BTC on 2026-12-13)
- Visible L2 Order-Book Depth (coinbase+okx+kraken [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 474 vs ask 417 BTC (imbalance +6.4%) | ±1.0%: bid 718 vs ask 517 BTC (imbalance +16.3%) | ±2.0%: bid 1,000 vs ask 636 BTC (imbalance +22.3%)
- Largest visible resting levels within ±3%: bid $46,842 (48.5 BTC on coinbase) · ask $47,387 (42.2 BTC on kraken)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC
- Funding rate (8h): OKX -0.0001% (ann -0.1%) · Deribit -0.0004% (ann -0.5%) · CMC all-crypto avg (mcap >= $50M) +0.0007%
- OKX funding percentile: 17.0/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 32,304 BTC ($1.53B) · Deribit 16,219 BTC ($766.86M)
- OKX OI change (settled 4H marks): 4H -265 BTC (-0.82%) · 24H -994 BTC (-2.99%)
- Perp basis: OKX perp vs OKX spot -0.048% (perp $47,290.30) · Deribit perp vs index -0.021%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1D bars): 7D +8,361 BTC · 30D -35,507 BTC
- OKX top-trader L/S account ratio (4H): 1.71 (63.1% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2026-12-14 07:47 UTC]): 66.41% (96.0/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -19.36 vol pts
- Deribit options (25DEC26 · 11.0 DTE, >=7 DTE target): ATM IV 61.5% · 25d approx skew (P $44,000 [OI 4,644] − C $51,000 [OI 191]): +13.7 vol pts · total option OI 469,470 contracts
- Upcoming Deribit option expiries (next 14D OI contracts): 14DEC26 (0.0d): 3,273 · 18DEC26 (4.0d): 31,597 · 25DEC26 (11.0d): 205,704 | largest overall: 25DEC26 (11.0d, 205,704 contracts)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $108.6M (longs $75.9M / 70% · shorts $32.7M · 24H -57.8%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$51,625 · 24H longs cluster ~$46,795 · 7D magnet ~$57,132 · 50.0% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-13): $47,662.06 · 30d -30.0%
- MVRV (CoinMetrics, as of 2026-12-13): 0.937 · 30d -26.0%
- Realised price: $50,850.63 (DERIVED: 2026-12-13 CoinMetrics close / MVRV — realised cap itself is not in free tier)
- Live spot / derived realised: 0.93x (-6.96%) (vs 2026-12-13 derived realised $50,850.63)
- Active addresses: 567,861 · 30d -17.6%
- Issuance to miners (USD): $25.0M · 30d +4.1%
- SOPR suite (Algoros own-node current-day snapshot, single ledger, as of 2026-12-13 00:00 UTC): SOPR 0.951 · aSOPR 0.919 · STH-SOPR 0.996 · LTH-SOPR 0.749
- STH Cost Basis / Realized Price (Algoros current-day snapshot, as of 2026-12-13 00:00 UTC): $61,354 (live spot -22.9% vs basis)
- MVRV Z-Score (Algoros current-day snapshot, as of 2026-12-13 00:00 UTC): -0.11
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-12): +20,214.41 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 25,466.43 BTC (2026-12-12) · Whale Ratio 0.720 (2026-12-12)
- Holder valuation (Kote Charts): NUPL -0.072 (2026-12-12) · Supply in Profit 47.4% (2026-12-13) · 2Y Realized Price $77,249 (2026-12-12)
- History in store: 412 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D -$197.0M (as of 2026-12-11) · 5D +$620.1M · 20D -$4.3B (20 trading days: 2026-11-13 to 2026-12-11, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $281.45B (as of 2026-12-14) · 7D +0.90% (+$2.51B) · 30D -1.79% (-$5.13B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-11): 4.88% · 5d -2.77%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-10): 2.80% · 5d -5.08%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-14, provisional intraday): 105.59 · 5d +0.91%
- VIX (Yahoo, as of 2026-12-11): 23.25 · 5d +7.29%
- S&P 500 (Yahoo, as of 2026-12-11): 7,066.17 · 5d -3.16%
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.52
- USD Macro Calendar (ForexFactory, OK): next High: Core PPI m/m (2026-12-15 13:30 UTC, in 29.7h) · upcoming High/Med: 7
- Catalyst schedule (curated local Tier 1/2, shock=OFF): Deribit Q4 Quarterly Options Expiry (T1, 2026-12-25, +264.2h) · US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +605.7h) · US CPI (Dec 2026) (T1, 2027-01-13, +725.7h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-14): 6/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52: Power-Law Gap -64.98% (Kote Charts, 2026-12-13) · BTC/Gold Z52 -1.78 (DERIVED 252d closed BTC/Gold, 2026-12-11)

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
