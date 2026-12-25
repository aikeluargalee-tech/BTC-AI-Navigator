# PACK 111 · built 2026-12-25 06:25:52 UTC / 2026-12-25 14:25:52 SGT · navigator v1.3 · PARTIAL

## SOURCES
- structure 2026-12-25 05:00:00 UTC / 2026-12-25 13:00:00 SGT OK · spot_flow 2026-12-25 06:25:41 UTC / 2026-12-25 14:25:41 SGT OK · derivs 2026-12-25 06:25:42 UTC / 2026-12-25 14:25:42 SGT OK · onchain 2026-12-24 00:00:00 UTC / 2026-12-24 08:00:00 SGT OK · flows 2026-12-24 00:00:00 UTC / 2026-12-24 08:00:00 SGT OK · macro 2026-12-22 00:00:00 UTC / 2026-12-22 08:00:00 SGT OK · kote 2026-12-24 00:00:00 UTC / 2026-12-24 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)
- Gaps: none
- Status reasons: CALENDAR_WEEKEND_ROLLOVER(macro)

## 24H DELTA · trajectory vs. prior stored pack
- vs. stored pack 22.2h ago (2026-12-24 08:15:48 UTC / 2026-12-24 16:15:48 SGT): spot +3.76% · CB prem -13.0 → -7.1 bps · 24H Spot CVD -1,139 → +1,709 BTC · OKX funding +0.0029% → -0.0005% · OKX OI +1,870 BTC · DVOL +0.59 pts · wing skew -0.2 pts · L2 ±1% imb -3.1% → -20.3%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 472 1D / 436 4H / 1296 1H bars)
- Last closed 1D close: $49,212.94 · bar 2026-12-24 00:00:00 UTC / 2026-12-24 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $57,196.63 / $68,568.71 / $48,762.95
- Distance to SMA200 / EMA21 (1D close): -28.23% / +0.92% · live spot: -27.45% / +2.02%
- ATR14 (1D): $2,933.01 (5.96% of close) · ADX14 (1D): 37.8 · RSI14 (1D): 47.3
- Realised vol 30d (1D closes): 89.8% (100.0/100 of 1y)
- Last closed 1D spot volume: 30,220 BTC (112% of prior 9D SMA 26,967 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$51,100 (2026-12-09), $48,745 (2026-12-13), $47,478 (2026-12-19)] · lows [$45,649 (2026-12-11), $42,507 (2026-12-16), $44,468 (2026-12-21)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $51,100.24 (2026-12-09) · lower $42,507.00 (2026-12-16) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $49,372.75 (bar 2026-12-25 00:00:00 UTC / 2026-12-25 08:00:00 SGT) · ATR14 $1,018.86 · ADX14 33.5 · RSI14 64.7
- Observed 4H range (20 closed bars): $44,468.00 – $49,964.84 · close pos 89% · live spot pos 96%
- Observed 4H range (60 closed bars / 10d): $42,507.00 – $49,964.84 · close pos 92% · live spot pos 97%
- Observed 4H swing pivots (last 60 closed bars): highs [$45,917, $49,588, $49,965] · lows [$46,148, $44,468, $46,133]
- Last closed 1H close: $49,697.45 (bar 2026-12-25 05:00:00 UTC / 2026-12-25 13:00:00 SGT) · ATR14 $442.41
- Rolling VWAP (DERIVED from closed 1H bars): 7D $46,726.87 (+6.36%) · 30D $49,282.04 (+0.84%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $47,478 (2026-12-19 08:00Z) $46,979.91 (+5.78%) · from 1D swing low $44,468 (2026-12-21 20:00Z) $47,340.71 (+4.98%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $46,850 · VAH $51,300 · VAL $42,000
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$45,050, $59,550] · LVN [$49,050, $50,050]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $47,150 · VAH $47,500 · VAL $44,600
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$45,250, $48,450] · LVN [$46,150]
- Volume Profile 24H (DERIVED hourly-bin approx, 24/24h closed 1H, $100 bins, 70% VA): POC $49,450 · VAH $50,000 · VAL $48,400
- POC Migration (24h rolling shift, DERIVED hourly-bin approx): 24H +$2,300 (+23 bins) · 7D +$1,900 (+19 bins) · 30D $0 (+0 bins)
- Spot-Relative S/R Zones (DERIVED closed 1h/4h/1d/1w, width $111): above [$49,965-$50,000 (0.4%, 4src, untested), $51,100 (2.7%, 1src, untested)] · inside [none] · below [$49,588 (0.3%, 2src, crossing), $49,450 (0.6%, 1src, untested)]
- VP <-> S/R Confluence (<= $100, hourly-bin approx): VP24H VAH $50,000 (above, overlap) · VP24H POC $49,450 (below, overlap) · VP30D LVN $50,050 (above, near) · VP24H HVN $48,450 (below, near)

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.09% @ 2026-12-25 06:25:41 UTC / 2026-12-25 14:25:41 SGT): binance $49,747.86 · coinbase $49,712.47 · kraken $49,704.70 · okx $49,739.20
- Coinbase premium (Coinbase USD vs binance USDT, live): -35.39 USD (-7.11 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -7.76 bps (24/24h closed 1H) · 7D avg -9.92 bps (167/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 1H +100 BTC · 4H +81 BTC · 24H +1,709 BTC · 7D +837 BTC · 30D -4,046 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 52.37% (net +1,431 BTC on 2026-12-24)
- Visible L2 Order-Book Depth (coinbase+okx+kraken+binance [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 706 vs ask 888 BTC (imbalance -11.4%) | ±1.0%: bid 972 vs ask 1,468 BTC (imbalance -20.3%) | ±2.0%: bid 1,171 vs ask 1,782 BTC (imbalance -20.7%)
- Largest visible resting levels within ±3%: bid $49,302 (52.2 BTC on coinbase) · ask $50,000 (115.1 BTC on binance)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC + CoinGlass
- Funding rate (8h): OKX -0.0005% forecast (ann -0.5%, last settled +0.0021%) · Deribit +0.0007% (ann +0.8%) · CoinGlass BTC-only avg +0.0045% (ann +4.9%) · CMC all-crypto avg (mcap >= $50M) +0.0042%
- OKX funding percentile: 16.3/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 34,248 BTC ($1.70B) · Deribit 14,137 BTC ($702.76M)
- Global BTC Futures OI (CoinGlass all-venues): $38.85B (24H +2.75% · OI/MCap 1Y pctl 95.0 · Fut/Spot vol 11.27x)
- Global 24H Venue Netflow (CoinGlass BTC): Spot +$328.5M · Futures -$80.4M · Taker Buy 49.9%
- OKX OI change (settled 4H marks): 4H +289 BTC (+0.87%) · 24H +922 BTC (+2.82%)
- Perp basis: OKX perp vs OKX spot -0.044% (perp $49,717.30) · Deribit perp vs index +0.019%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1H/1D bars): 1H +926 BTC · 4H +76 BTC · 24H +1,081 BTC · 7D +6,388 BTC · 30D -21,784 BTC
- OKX top-trader L/S account ratio (4H): 1.27 (55.9% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2026-12-25 06:25 UTC]): 63.53% (91.6/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -26.22 vol pts
- Deribit options (1JAN27 · 7.1 DTE, >=7 DTE target): ATM IV 55.5% · 25d approx skew (P $47,000 [OI 168] − C $53,000 [OI 1,046]): +6.6 vol pts · total option OI 496,771 contracts
- Deribit options positioning (DERIVED from live book summary): Put/Call OI ratio 0.690 · max pain $46,000 (1JAN27)
- Upcoming Deribit option expiries (next 14D OI contracts): 25DEC26 (0.1d): 194,933 · 1JAN27 (7.1d): 14,056 · 8JAN27 (14.1d): 4,313 | largest overall: 25DEC26 (0.1d, 194,933 contracts)
- BTC-Only Liquidations 24H (CoinGlass all-venues): $170.9M (longs $45.0M / 26% · shorts $125.9M)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $347.5M (longs $105.6M / 30% · shorts $241.8M · 24H +114.8%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$53,632 · 24H longs cluster ~$47,804 · 7D magnet ~$56,910 · 45.2% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-24): $49,214.60 · 30d -17.7%
- MVRV (CoinMetrics, as of 2026-12-24): 0.995 · 30d -11.6%
- Realised price: $49,447.73 (DERIVED: 2026-12-24 CoinMetrics close $49,214.60 / MVRV 0.9953 — realised cap itself is not in free tier)
- Live spot / derived realised: 1.01x (+0.61%) (vs 2026-12-24 derived realised $49,447.73)
- Active addresses: 629,916 · 30d -7.4%
- Issuance to miners (USD): $19.2M · 30d -27.5%
- SOPR suite (Algoros own-node current-day snapshot, single ledger, as of 2026-12-25 06:18 UTC): SOPR 0.990 · aSOPR 0.976 · STH-SOPR 1.002 · LTH-SOPR 0.618
- STH Cost Basis / Realized Price (Algoros current-day snapshot, as of 2026-12-25 06:18 UTC): $57,110 (live spot -12.9% vs basis)
- MVRV Z-Score (Algoros current-day snapshot, as of 2026-12-25 06:18 UTC): -0.01
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-24): -13,409.67 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 18,290.51 BTC (2026-12-24) · Whale Ratio 0.265 (2026-12-24)
- Holder valuation (Kote Charts): NUPL -0.007 (2026-12-24) · Supply in Profit 54.6% (2026-12-25) · 2Y Realized Price $73,567 (2026-12-24)
- History in store: 423 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D +$146.0M (as of 2026-12-24) · 5D -$60.1M · 20D -$2.5B (20 trading days: 2026-11-27 to 2026-12-24, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $279.18B (as of 2026-12-25) · 7D -0.49% (-$1.36B) · 30D -1.02% (-$2.89B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-24): 5.03% · 5d +1.15%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-22): 2.86% · 5d +3.25%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-24): 106.06 · 5d +0.01%
- VIX (Yahoo, as of 2026-12-24): 14.82 · 5d -27.28%
- S&P 500 (Yahoo, as of 2026-12-24): 7,430.93 · 5d +3.26%
- Liquidity & Credit (FRED): US Net Liq $5,899.2B (DERIVED: WALCL−TGA−RRP) · WALCL $6,749.7B (2026-12-16) · TGA $849.7B (2026-12-16) · RRP $0.8B (2026-12-24) · ECB DFR 2.75% (2026-12-23) · HY OAS 3.55% (2026-12-23)
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.50
- USD Macro Calendar (ForexFactory, WEEKEND_ROLLOVER): ending week complete; ForexFactory nextweek feed unavailable (404)
- Catalyst schedule (curated local Tier 1/2, shock=OFF): Deribit Q4 Quarterly Options Expiry (T1, 2026-12-25, +1.6h) · US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +343.1h) · US CPI (Dec 2026) (T1, 2027-01-13, +463.1h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-25): 15/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52: Power-Law Gap -63.92% (Kote Charts, 2026-12-24) · BTC/Gold Z52 -1.25 (Kote Charts, 2026-12-24)

## 7 COMPARABILITY & METHODOLOGY
- Closed-bar convention: all kline-derived technicals, VWAP, Volume Profile, Spot CVD, and pivot highs/lows use CLOSED UTC bars only; live tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots.
- Volume Profile approximation: DERIVED by spreading each closed 1H bar's volume uniformly across its high–low $100 bins with a single-bin greedy 70% Value Area (may differ slightly from exchange/1m profiles).
- Order book vs liquidations: Section 2 L2 depth reflects visible resting exchange orders; Section 3 liquidation clusters are CoinMarketCap model ESTIMATES — never conflate them.
- On-chain price vs venue spot: CoinMetrics daily series settles ~T-1 day; never treat CoinMetrics vs live spot as a venue premium.
- On-chain ledger separation: CoinMetrics, Algoros, and Kote Charts (kotecharts.com, non-commercial attribution) are independent indexers with distinct cohort rules — never blend thresholds across vendors.
- Macro dates: Yahoo Finance reflects latest/current US market session (provisional while market is open); FRED DFII10 (real yield) carries FRED's natural 1-2 business-day publication lag.

## 8 NETWORK & PLUMBING · mempool.space + blockstream.info
- Priority fees (mempool.space, sat/vB): fast 1 · 30m 1 · 1h 1 · economy 1 · min 1
- Mempool backlog (mempool.space): 87,564 txs · 36.68 vMB · total fees 0.0542 BTC
- Mining & difficulty (mempool.space): hashrate 834.0 EH/s (30d -22.28%) · epoch 86.6% · est retarget -6.48% · 271 blocks left · avg block 642s
- Tip canary (L13, mempool.space vs blockstream.info): 981521 vs 981521 · MATCH

## 9 INTRADAY RISK, CCAM/EAC & MARKET CONDITIONS · F1–F11
- Rolling 24H Binance BTCUSDT (rolling_24h_live_ticker): $47,546.50 – $49,964.84 (chg +3.83% · vol 31,628.1 BTC)
- Matched Window Summary (Binance spot / OKX perp): 15m: px +0.06% / sCVD +44 / pCVD -15 | 1h: px +0.70% / sCVD +100 / pCVD +926 | 4h: px +0.29% / sCVD +81 / pCVD +76 | 24h: px +4.09% / sCVD +1,709 / pCVD +1,081
- Candle-Close Anomaly Monitor (CCAM 6m/24m/144m): 1H=NORMAL · 4H=NORMAL · 1D=UNASSESSED · EAC=NO_QUALIFYING_EVENT
- USDT/USD Peg Canary (OK): coinbase $0.99941 (-5.9 bps) · kraken $0.99938 (-6.2 bps)
- Latest RSS Headlines (event time unknown; pub time in JSON): [Cointelegraph] Here’s what happened in crypto today | [Cointelegraph] 6 of the biggest crypto security questions this year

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
