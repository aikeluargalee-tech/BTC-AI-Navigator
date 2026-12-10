# PACK 54 · built 2026-12-10 09:31:27 UTC / 2026-12-10 17:31:27 SGT · navigator v1.3 · COMPLETE

## SOURCES
- structure 2026-12-10 08:00:00 UTC / 2026-12-10 16:00:00 SGT OK · spot_flow 2026-12-10 09:31:19 UTC / 2026-12-10 17:31:19 SGT OK · derivs 2026-12-10 09:31:20 UTC / 2026-12-10 17:31:20 SGT OK · onchain 2026-12-09 00:00:00 UTC / 2026-12-09 08:00:00 SGT OK · flows 2026-12-10 00:00:00 UTC / 2026-12-10 08:00:00 SGT OK · macro 2026-12-10 09:21:20 UTC / 2026-12-10 17:21:20 SGT OK · kote 2026-12-09 00:00:00 UTC / 2026-12-09 08:00:00 SGT OK

## FLAGS
- Every indicator uses CLOSED UTC bars only; forming candles are excluded
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)

## 24H DELTA · trajectory vs. prior stored pack
- vs. stored pack 27.8h ago (2026-12-09 05:40:47 UTC / 2026-12-09 13:40:47 SGT): spot +0.09% · CB prem -8.5 → -3.8 bps · 24H Spot CVD -912 → -2,775 BTC · OKX funding +0.0037% → +0.0014% · OKX OI +158 BTC · DVOL -4.08 pts · wing skew -1.2 pts · L2 ±1% imb -1.8% → +3.5%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 457 1D / 347 4H / 939 1H bars)
- Last closed 1D close: $50,433.05 · bar 2026-12-09 00:00:00 UTC / 2026-12-09 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $67,187.72 / $70,339.78 / $55,548.92
- Distance to SMA200 / EMA21 (1D): -28.30% / -9.21%
- ATR14 (1D): $3,755.21 (7.45% of close) · ADX14 (1D): 53.0 · RSI14 (1D): 34.5
- Realised vol 30d (1D closes): 83.7% (99.7/100 of 1y)
- Last closed 1D spot volume: 41,122 BTC (65% of prior 9D SMA 62,963 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$64,603 (2026-11-23), $62,249 (2026-11-27), $61,500 (2026-12-01)] · lows [$57,300 (2026-11-25), $57,873 (2026-11-30), $40,833 (2026-12-05)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $61,500.00 (2026-12-01) · lower NONE_BELOW_CLOSE · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $48,477.46 (bar 2026-12-10 04:00:00 UTC / 2026-12-10 12:00:00 SGT) · ATR14 $1,524.64 · ADX14 24.4 · RSI14 49.8
- Observed 4H range (20 closed bars): $45,867.57 – $51,100.24 · close pos 50% · live spot pos 34%
- Observed 4H range (60 closed bars / 10d): $40,832.87 – $61,500.00 · close pos 37% · live spot pos 33%
- Observed 4H swing pivots (last 60 closed bars): highs [$48,767, $48,168, $51,100] · lows [$46,067, $46,550, $46,191]
- Last closed 1H close: $47,625.01 (bar 2026-12-10 08:00:00 UTC / 2026-12-10 16:00:00 SGT) · ATR14 $644.31
- Rolling VWAP (DERIVED from closed 1H bars): 7D $48,036.24 (-0.86%) · 30D $55,492.98 (-14.18%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $61,500 (2026-12-01 11:00Z) $49,052.97 (-2.91%) · from 1D swing low $40,833 (2026-12-05 13:00Z) $46,590.03 (+2.22%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA): POC $59,350 · VAH $66,100 · VAL $47,300
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$47,650, $60,550] · LVN [$55,150, $57,250]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA): POC $47,550 · VAH $54,100 · VAL $44,800
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$44,150, $52,450] · LVN [$45,650, $49,250]

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.06% @ 2026-12-10 09:31:19 UTC / 2026-12-10 17:31:19 SGT): binance $47,643.36 · coinbase $47,625.34 · kraken $47,622.30 · okx $47,652.50
- Coinbase premium (Coinbase USD vs binance USDT, live): -18.02 USD (-3.78 bps)
- Coinbase premium rolling (DERIVED hourly-bucketed snapshots): 24H avg -2.13 bps (6h snaps) · 7D avg -11.68 bps (32h snaps)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 24H -2,775 BTC · 7D -12,742 BTC · 30D -13,916 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 48.95% (net -867 BTC on 2026-12-09)
- Visible L2 Order-Book Depth (coinbase+okx+kraken REST snapshot — visible resting book only): ±0.5%: bid 412 vs ask 410 BTC (imbalance +0.2%) | ±1.0%: bid 701 vs ask 653 BTC (imbalance +3.5%) | ±2.0%: bid 1,052 vs ask 720 BTC (imbalance +18.7%)
- Largest visible resting levels within ±3%: bid $47,000 (50.0 BTC on kraken) · ask $48,019 (48.0 BTC on coinbase)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC
- Funding rate (8h): OKX +0.0014% (ann +1.5%) · Deribit -0.0143% (ann -15.6%) · CMC market avg +0.0025%
- OKX funding percentile: 22.6/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 31,001 BTC ($1.48B) · Deribit 15,840 BTC ($754.37M)
- OKX OI change (settled 4H marks): 4H -243 BTC (-0.78%) · 24H -1,301 BTC (-4.03%)
- Perp basis: OKX perp vs OKX spot -0.054% (perp $47,626.60) · Deribit perp vs index -0.074%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1D bars): 7D -22,133 BTC · 30D -49,636 BTC
- OKX top-trader L/S account ratio (4H): 1.45 (59.2% long accounts)
- Deribit DVOL (30d implied vol): 70.60% (97.6/100 of 251d) · variance premium (DVOL − RV30d) -13.15 vol pts
- Deribit options (18DEC26 · 7.9 DTE, >=7 DTE target): ATM IV 76.3% · wing IV spread (0.75x put − 1.25x call, not delta-based): +42.2 vol pts · total option OI 485,810 contracts
- Upcoming Deribit option expiries (next 14D OI contracts): 11DEC26 (0.9d): 36,013 · 12DEC26 (1.9d): 911 · 18DEC26 (7.9d): 24,850 | largest overall: 25DEC26 (14.9d, 204,067 contracts)
- Liquidations 24H (ESTIMATED CMC aggregate): $735.9M (longs $417.7M / 57% · shorts $318.2M · 24H +179.7%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$53,568 · 24H longs cluster ~$44,608 · 7D magnet ~$37,951 · 49.1% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics · daily
- Price (CoinMetrics 1D, as of 2026-12-09): $50,439.56 · 30d -32.9%
- MVRV (CoinMetrics, as of 2026-12-09): 0.982 · 30d -29.6%
- Realised price: $51,370.09 (DERIVED: 2026-12-09 CoinMetrics close / MVRV — realised cap itself is not in free tier)
- Price / derived realised: 0.98x (same-day 2026-12-09 basis)
- Active addresses: 644,551 · 30d -4.7%
- Issuance to miners (USD): $20.8M · 30d -20.2%
- SOPR suite (Algoros own-node daily, single ledger, as of 2026-12-10): SOPR 0.958 · aSOPR 0.932 · STH-SOPR 0.980 · LTH-SOPR 0.571
- STH Cost Basis / Realized Price (Algoros own-node daily, as of 2026-12-10): $63,743 (live spot -25.3% vs basis)
- MVRV Z-Score (Algoros own-node daily, as of 2026-12-10): -0.03
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-09): -20,802.57 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 40,027.29 BTC (2026-12-09) · Whale Ratio 0.358 (2026-12-09)
- Holder valuation (Kote Charts): NUPL -0.020 (2026-12-09) · Supply in Profit 39.2% (2026-12-10) · 2Y Realized Price $79,107 (2026-12-09)
- History in store: 408 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D +$177.1M (as of 2026-12-09) · 5D -$408.6M · 20D -$4.4B (20 trading days: 2026-11-11 to 2026-12-09, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $281.16B (as of 2026-12-10) · 7D +0.14% (+$389.82M) · 30D -2.90% (-$8.39B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-09): 4.94% · 5d -2.74%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-08): 2.88% · 5d 0.00%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-10): 104.81 · 5d -0.08%
- VIX (Yahoo, as of 2026-12-10): 21.59 · 5d +16.96%
- S&P 500 (Yahoo, as of 2026-12-09): 7,258.07 · 5d -1.93%
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.49
- USD Macro Calendar (ForexFactory, OK): next High: CPI m/m (2026-12-10 13:30 UTC, in 4.0h) · upcoming High/Med: 5
- Catalyst schedule (curated local Tier 1/2, shock=OFF): US CPI (Nov 2026) (T1, 2026-12-10, +4.0h) · Deribit Q4 Quarterly Options Expiry (T1, 2026-12-25, +358.5h) · US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +700.0h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-10): 5/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52: Power-Law Gap -62.82% (Kote Charts, 2026-12-09) · BTC/Gold Z52 -1.49 (DERIVED 252d closed BTC/Gold, 2026-12-09)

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
