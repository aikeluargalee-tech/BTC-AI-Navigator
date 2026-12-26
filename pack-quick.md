# PACK 128 · built 2026-12-26 18:02:16 UTC / 2026-12-27 02:02:16 SGT · navigator v1.3 · PARTIAL

## SOURCES
- structure 2026-12-26 17:00:00 UTC / 2026-12-27 01:00:00 SGT OK · spot_flow 2026-12-26 18:02:06 UTC / 2026-12-27 02:02:06 SGT OK · derivs 2026-12-26 18:02:07 UTC / 2026-12-27 02:02:07 SGT OK · onchain 2026-12-25 00:00:00 UTC / 2026-12-25 08:00:00 SGT OK · flows 2026-12-24 00:00:00 UTC / 2026-12-24 08:00:00 SGT OK · macro 2026-12-22 00:00:00 UTC / 2026-12-22 08:00:00 SGT OK · kote 2026-12-25 00:00:00 UTC / 2026-12-25 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)
- Gaps: none
- Operating state: NORMAL (EAC=RESOLVED) · CCAM coverage: 1H=NORMAL · 4H=NORMAL · 1D=NORMAL
- Status reasons: CALENDAR_WEEKEND_ROLLOVER(macro)

## 24H DELTA · trajectory vs. prior stored pack
- vs. stored pack 22.6h ago (2026-12-25 19:25:19 UTC / 2026-12-26 03:25:19 SGT): spot -0.00% · CB prem -7.6 → -9.2 bps · 24H Spot CVD +1,564 → -758 BTC · OKX funding +0.0032% → +0.0004% · OKX OI +184 BTC · DVOL +0.63 pts · wing skew -0.5 pts · L2 ±1% imb -1.4% → -4.7%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 473 1D / 445 4H / 1332 1H bars)
- Last closed 1D close: $49,907.12 · bar 2026-12-25 00:00:00 UTC / 2026-12-25 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $56,673.01 / $68,502.82 / $48,866.96
- Distance to SMA200 / EMA21 (1D close): -27.15% / +2.13% · live spot: -27.84% / +1.15%
- ATR14 (1D): $2,838.13 (5.69% of close) · ADX14 (1D): 35.1 · RSI14 (1D): 49.1
- Realised vol 30d (1D closes): 89.8% (100.0/100 of 1y)
- Momentum (DERIVED closed 1D/1W): 1D MACD(12,26,9) -2,344.3 / sig -3,532.2 / hist +1,187.9 · 1W (66w): RSI14 27.1 · MACD hist -3,536.3
- Stored-window drawdown (473d 1D bars): -60.45% vs peak $126,200 (2025-10-06) · trough since peak $40,833 (2026-12-05)
- Last closed 1D spot volume: 23,880 BTC (94% of prior 9D SMA 25,528 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$51,100 (2026-12-09), $48,745 (2026-12-13), $47,478 (2026-12-19)] · lows [$45,649 (2026-12-11), $42,507 (2026-12-16), $44,468 (2026-12-21)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $51,100.24 (2026-12-09) · lower $42,507.00 (2026-12-16) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $49,379.53 (bar 2026-12-26 12:00:00 UTC / 2026-12-26 20:00:00 SGT) · ATR14 $926.02 · ADX14 41.2 · RSI14 58.6
- Observed 4H range (20 closed bars): $46,132.61 – $50,704.68 · close pos 71% · live spot pos 72%
- Observed 4H range (60 closed bars / 10d): $42,507.00 – $50,704.68 · close pos 84% · live spot pos 84%
- Observed 4H swing pivots (last 60 closed bars): highs [$49,588, $49,965, $50,705] · lows [$44,468, $46,133, $49,126]
- Last closed 1H close: $49,391.54 (bar 2026-12-26 17:00:00 UTC / 2026-12-27 01:00:00 SGT) · ATR14 $325.24
- Rolling VWAP (DERIVED from closed 1H bars): 7D $47,492.23 (+4.00%) · 30D $48,942.10 (+0.92%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $47,478 (2026-12-19 08:00Z) $47,479.49 (+4.03%) · from 1D swing low $44,468 (2026-12-21 20:00Z) $47,915.78 (+3.08%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $46,850 · VAH $50,900 · VAL $42,500
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$45,050, $49,450] · LVN [$49,050, $50,650]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $49,450 · VAH $50,500 · VAL $46,300
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$45,250, $47,050] · LVN [$47,750]
- Volume Profile 24H (DERIVED hourly-bin approx, 24/24h closed 1H, $100 bins, 70% VA): POC $49,350 · VAH $49,800 · VAL $48,900
- POC Migration (24h rolling shift, DERIVED hourly-bin approx): 24H -$100 (-1 bins) · 7D +$2,300 (+23 bins) · 30D $0 (+0 bins)
- Anchored Volume Profiles (DERIVED hourly-bin approx): swing_high_1d (178h, 100% cov): POC $47,150 / VA $44,700-$48,900 · swing_low_1d (118h, 100% cov): POC $49,450 / VA $47,000-$50,500
- Spot-Relative S/R Zones (DERIVED closed 1h/4h/1d/1w, width $81): above [$49,450 (0.0%, 1src, untested), $49,555-$49,588 (0.3%, 2src, untested)] · inside [none] · below [$49,277-$49,350 (0.2%, 2src, untested), $49,100-$49,126 (0.6%, 2src, crossing)]
- VP <-> S/R Confluence (<= $100, hourly-bin approx): VP30D HVN $49,450 (above, overlap) · VP7D POC $49,450 (above, overlap) · VP30D HVN $49,450 (below, near) · VP7D POC $49,450 (below, near)
- Priority Zone Test Evidence (closed 1H windows in JSON): above:$49,450-$49,450(untested,0b) · below:$49,277-$49,350(untested,0b)

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.10% @ 2026-12-26 18:02:06 UTC / 2026-12-27 02:02:06 SGT): binance $49,428.84 · coinbase $49,383.22 · kraken $49,382.20 · okx $49,431.30
- Coinbase premium (Coinbase USD vs binance USDT, live): -45.62 USD (-9.23 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -8.46 bps (24/24h closed 1H) · 7D avg -9.49 bps (168/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 1H -22 BTC · 4H -84 BTC · 24H -758 BTC · 7D -790 BTC · 30D -3,166 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 51.96% (net +938 BTC on 2026-12-25)
- Visible L2 Order-Book Depth (coinbase+okx+kraken+binance [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 698 vs ask 771 BTC (imbalance -4.9%) | ±1.0%: bid 956 vs ask 1,050 BTC (imbalance -4.7%) | ±2.0%: bid 1,645 vs ask 1,371 BTC (imbalance +9.1%)
- Largest visible resting levels within ±3%: bid $48,588 (150.1 BTC on binance) · ask $50,500 (127.5 BTC on binance)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC + CoinGlass
- Funding rate (8h): OKX +0.0004% forecast (ann +0.5%, last settled +0.0013%) · Deribit +0.0070% (ann +7.7%) · CoinGlass BTC-only avg +0.0030% (ann +3.3%) · CMC all-crypto avg (mcap >= $50M) +0.0020%
- OKX funding percentile: 21.1/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 35,083 BTC ($1.73B) · Deribit 13,208 BTC ($652.28M)
- Global BTC Futures OI (CoinGlass all-venues): $35.64B (24H -8.89% · OI/MCap 1Y pctl 56.0 · Fut/Spot vol 12.11x)
- Global 24H Venue Netflow (CoinGlass BTC): Spot -$38.8M · Futures +$133.8M · Taker Buy 50.2%
- OKX OI change (settled 4H marks): 4H +278 BTC (+0.80%) · 24H +86 BTC (+0.25%)
- Perp basis: OKX perp vs OKX spot -0.048% (perp $49,407.40) · Deribit perp vs index +0.040%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1H/1D bars): 1H -66 BTC · 4H -567 BTC · 24H -612 BTC · 7D +2,503 BTC · 30D -23,899 BTC
- OKX top-trader L/S account ratio (4H): 1.29 (56.4% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2026-12-26 18:02 UTC]): 60.96% (91.2/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -28.89 vol pts
- Deribit options (8JAN27 · 12.6 DTE, >=7 DTE target): ATM IV 58.1% · 25d approx skew (P $46,000 [OI 709] − C $53,000 [OI 264]): +6.2 vol pts · total option OI 315,919 contracts
- Deribit options positioning (DERIVED from live book summary): Put/Call OI ratio 0.786 · max pain $47,000 (8JAN27)
- Upcoming Deribit option expiries (next 14D OI contracts): 28DEC26 (1.6d): 2,082 · 1JAN27 (5.6d): 17,362 · 8JAN27 (12.6d): 6,590 | largest overall: 26MAR27 (89.6d, 90,600 contracts)
- Per-expiry Deribit summary (target vs largest kept separate): 28DEC26(1.6d): OI 2,082, P/C 1.19, MP $49,500 · 1JAN27(5.6d): OI 17,362, P/C 1.33, MP $47,000 · 8JAN27(12.6d): OI 6,590, P/C 0.64, MP $47,000 · 26MAR27(89.6d): OI 90,600, P/C 0.56, MP $55,000
- BTC-Only Liquidations 24H (CoinGlass all-venues): $61.0M (longs $35.8M / 59% · shorts $25.3M)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $112.3M (longs $63.2M / 56% · shorts $49.1M · 24H -63.1%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$50,589 · 24H longs cluster ~$47,956 · 7D magnet ~$40,810 · 51.0% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-25): $49,891.29 · 30d -17.2%
- MVRV (CoinMetrics, as of 2026-12-25): 1.009 · 30d -11.2%
- Realised price: $49,441.71 (DERIVED: 2026-12-25 CoinMetrics close $49,891.29 / MVRV 1.0091 — realised cap itself is not in free tier)
- Live spot / derived realised: 1.00x (-0.03%) (vs 2026-12-25 derived realised $49,441.71)
- Active addresses: 507,616 · 30d -28.4%
- Issuance to miners (USD): $19.5M · 30d -35.3%
- SOPR suite (Algoros own-node current-day snapshot, single ledger, as of 2026-12-26 17:48 UTC): SOPR 0.998 · aSOPR 0.996 · STH-SOPR 1.004 · LTH-SOPR 0.742
- STH Cost Basis / Realized Price (Algoros current-day snapshot, as of 2026-12-26 17:48 UTC): $57,114 (live spot -13.5% vs basis)
- MVRV Z-Score (Algoros current-day snapshot, as of 2026-12-26 17:48 UTC): 0.01
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-25): -3,851.22 BTC · 7D sum -110,229.11 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 6,088.55 BTC (2026-12-25) · Whale Ratio 0.302 (2026-12-25)
- Holder valuation (Kote Charts): NUPL 0.007 (2026-12-25) · Supply in Profit 54.8% (2026-12-26) · 2Y Realized Price $73,539 (2026-12-25)
- History in store: 424 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D +$281.7M (as of 2026-12-24) · 5D +$75.6M · 20D -$2.4B (20 trading days: 2026-11-27 to 2026-12-24, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $279.32B (as of 2026-12-26) · 7D +0.05% (+$145.96M) · 30D -0.89% (-$2.50B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-24): 5.03% · 5d +1.15%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-22): 2.86% · 5d +3.25%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-24): 106.06 · 5d +0.01%
- VIX (Yahoo, as of 2026-12-24): 14.82 · 5d -27.28%
- S&P 500 (Yahoo, as of 2026-12-24): 7,430.93 · 5d +3.26%
- Liquidity & Credit (FRED): US Net Liq $5,899.2B (DERIVED: WALCL−TGA−RRP) · WALCL $6,749.7B (2026-12-16) · TGA $849.7B (2026-12-16) · RRP $0.8B (2026-12-24) · ECB DFR 2.75% (2026-12-23) · HY OAS 3.55% (2026-12-23)
- Fed Policy & Inflation (FRED published actuals, no consensus): Fed target 4.00-4.25% (2026-12-26) · CPI YoY 3.73% (prior 4.08%, 2026-11-01) · Core PCE YoY 3.41% (2026-11-01)
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.50
- USD Macro Calendar (ForexFactory, WEEKEND_ROLLOVER): ending week complete; ForexFactory nextweek feed unavailable (404)
- Catalyst schedule (curated local Tier 1/2, shock=OFF): US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +307.5h) · US CPI (Dec 2026) (T1, 2027-01-13, +427.5h) · FOMC Rate Decision (T1, 2027-01-27, +769.0h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-26): 15/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52: Power-Law Gap -63.43% (Kote Charts, 2026-12-25) · BTC/Gold Z52 -1.17 (Kote Charts, 2026-12-25)

## 7 COMPARABILITY & METHODOLOGY
- Closed-bar convention: all kline-derived technicals, VWAP, Volume Profile, Spot CVD, and pivot highs/lows use CLOSED UTC bars only; live tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots.
- Volume Profile approximation: DERIVED by spreading each closed 1H bar's volume uniformly across its high–low $100 bins with a single-bin greedy 70% Value Area (may differ slightly from exchange/1m profiles).
- RV30 & Valuation methods (B5): RV30 uses annualised sample stdev of 30 daily log returns (sqrt(365), %); percentile spans up to 365 rolling 1D windows; MVRV-Z uses Algoros own-node; Power-Law deviation uses Kote Charts closed UTC; drawdown scope equals stored 1D history only.
- Order book vs liquidations: Section 2 L2 depth reflects visible resting exchange orders; Section 3 liquidation clusters are CoinMarketCap model ESTIMATES — never conflate them.
- On-chain price vs venue spot: CoinMetrics daily series settles ~T-1 day; never treat CoinMetrics vs live spot as a venue premium.
- On-chain ledger separation: CoinMetrics, Algoros, and Kote Charts (kotecharts.com, non-commercial attribution) are independent indexers with distinct cohort rules — never blend thresholds across vendors.
- Macro dates: Yahoo Finance reflects latest/current US market session (provisional while market is open); FRED DFII10 (real yield) carries FRED's natural 1-2 business-day publication lag.

## 8 NETWORK & PLUMBING · mempool.space + blockstream.info
- Priority fees (mempool.space, sat/vB): fast 1 · 30m 1 · 1h 1 · economy 1 · min 1
- Mempool backlog (mempool.space): 135,897 txs · 40.33 vMB · total fees 0.0528 BTC
- Mining & difficulty (mempool.space): hashrate 851.2 EH/s (30d -6.14%) · epoch 96.1% · est retarget -6.85% · 79 blocks left · avg block 644s
- Tip canary (L13, mempool.space vs blockstream.info): 981713 vs 981713 · MATCH

## 9 INTRADAY RISK, CCAM/EAC & MARKET CONDITIONS · F1–F11
- Rolling 24H Binance BTCUSDT (rolling_24h_live_ticker): $48,688.00 – $50,299.00 (chg +0.00% · vol 15,547.6 BTC)
- Matched Window Summary (Binance spot / OKX perp): 15m: px -0.03% / sCVD -34 / pCVD -27 | 1h: px +0.06% / sCVD -22 / pCVD -66 | 4h: px -0.13% / sCVD -84 / pCVD -567 | 24h: px -0.02% / sCVD -758 / pCVD -612
- Candle-Close Anomaly Monitor (CCAM 6m/24m/144m): 1H=NORMAL · 4H=NORMAL · 1D=NORMAL · EAC=RESOLVED
- USDT/USD Peg Canary (OK): coinbase $0.99906 (-9.4 bps) · kraken $0.99902 (-9.8 bps)
- Latest RSS Headlines (event time unknown; pub time in JSON): [CryptoSlate] Two XRP Ledger pools earned 36.7% of weekly AMM fees with under 1% of liqui | [Decrypt] The Year in XRP 2026: Ripple Becomes a Bank as XRP Breaks Below $1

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
