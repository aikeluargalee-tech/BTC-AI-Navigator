# PACK 151 · built 2027-01-01 08:10:20 UTC / 2027-01-01 16:10:20 SGT · navigator v1.3 · PARTIAL

## SOURCES
- structure 2027-01-01 07:00:00 UTC / 2027-01-01 15:00:00 SGT OK · spot_flow 2027-01-01 08:10:11 UTC / 2027-01-01 16:10:11 SGT OK · derivs 2027-01-01 08:10:12 UTC / 2027-01-01 16:10:12 SGT OK · onchain 2026-12-31 00:00:00 UTC / 2026-12-31 08:00:00 SGT OK · flows 2026-12-30 00:00:00 UTC / 2026-12-30 08:00:00 SGT OK · macro 2026-12-30 00:00:00 UTC / 2026-12-30 08:00:00 SGT OK · kote 2026-12-31 00:00:00 UTC / 2026-12-31 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)
- Gaps: none
- Operating state: NORMAL (EAC=RESOLVED) · CCAM coverage: 1H=NORMAL · 4H=NORMAL · 1D=NORMAL
- Status reasons: CALENDAR_WEEKEND_ROLLOVER(macro)

## PACK SNAPSHOT DELTA (21.5h window) · trajectory vs. prior stored pack
- vs. stored pack 21.5h ago (2026-12-31 10:41:55 UTC / 2026-12-31 18:41:55 SGT): spot -3.22% · CB prem -14.6 → -13.4 bps · 24H Spot CVD +1,656 → +771 BTC · OKX funding +0.0038% → +0.0030% · OKX OI -813 BTC · DVOL -0.45 pts · wing skew +5.9 pts · L2 ±1% imb -2.9% → +20.2%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 479 1D / 479 4H / 1466 1H bars)
- Last closed 1D close: $49,382.95 · bar 2026-12-31 00:00:00 UTC / 2026-12-31 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $53,580.36 / $68,075.11 / $49,011.56
- Distance to SMA200 / EMA21 (1D close): -27.46% / +0.76% · live spot: -27.44% / +0.79%
- ATR14 (1D): $2,531.90 (5.13% of close) · ADX14 (1D): 24.3 · RSI14 (1D): 48.5
- Realised vol 30d (1D closes): 91.2% (99.7/100 of 1y)
- Momentum (DERIVED closed 1D/1W): 1D MACD(12,26,9) -1,058.0 / sig -1,960.1 / hist +902.0 · 1W (67w): RSI14 31.1 · MACD hist -3,259.2
- Stored-window drawdown (479d 1D bars): -60.87% vs peak $126,200 (2025-10-06) · trough since peak $40,833 (2026-12-05)
- Last closed 1D spot volume: 27,405 BTC (123% of prior 9D SMA 22,199 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$48,745 (2026-12-13), $47,478 (2026-12-19), $50,705 (2026-12-25)] · lows [$42,507 (2026-12-16), $44,468 (2026-12-21), $47,676 (2026-12-28)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $50,704.68 (2026-12-25) · lower $47,676.34 (2026-12-28) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $49,422.96 (bar 2027-01-01 04:00:00 UTC / 2027-01-01 12:00:00 SGT) · ATR14 $812.95 · ADX14 17.3 · RSI14 51.6
- Observed 4H range (20 closed bars): $47,703.30 – $51,691.63 · close pos 43% · live spot pos 42%
- Observed 4H range (60 closed bars / 10d): $44,836.09 – $51,691.63 · close pos 67% · live spot pos 67%
- Observed 4H swing pivots (last 60 closed bars): highs [$50,419, $49,300, $51,692] · lows [$47,703, $48,198, $48,874]
- Last closed 1H close: $49,422.96 (bar 2027-01-01 07:00:00 UTC / 2027-01-01 15:00:00 SGT) · ATR14 $332.25
- Rolling VWAP (DERIVED from closed 1H bars): 7D $49,355.96 (+0.14%) · 30D $47,943.39 (+3.09%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $50,705 (2026-12-25 10:00Z) $49,333.62 (+0.18%) · from 1D swing low $47,676 (2026-12-28 07:00Z) $49,237.18 (+0.38%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $46,850 · VAH $50,000 · VAL $43,300
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$45,050, $49,350] · LVN [$48,950]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $49,350 · VAH $50,000 · VAL $48,100
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$50,950] · LVN [none]
- Volume Profile 24H (DERIVED hourly-bin approx, 24/24h closed 1H, $100 bins, 70% VA): POC $49,250 · VAH $50,700 · VAL $48,800
- POC Migration (24h rolling shift, DERIVED hourly-bin approx): 24H +$400 (+4 bins) · 7D +$700 (+7 bins) · 30D $0 (+0 bins)
- Anchored Volume Profiles (DERIVED hourly-bin approx): swing_high_1d (166h, 100% cov): POC $49,350 / VA $48,100-$49,900 · swing_low_1d (97h, 100% cov): POC $48,650 / VA $47,800-$49,500
- Spot-Relative S/R Zones (DERIVED closed 1h/4h/1d/1w, width $83): above [$49,588 (0.4%, 1src, crossing), $49,729-$49,734 (0.7%, 2src, untested)] · inside [none] · below [$49,334-$49,356 (0.1%, 3src, untested), $49,237-$49,300 (0.2%, 4src, untested)]
- VP <-> S/R Confluence (<= $100, hourly-bin approx): VP30D HVN $49,350 (below, overlap) · VP7D POC $49,350 (below, overlap) · VP30D HVN $49,350 (below, near) · VP7D POC $49,350 (below, near)
- Priority Zone Test Evidence (closed 1H windows in JSON): above:$49,588-$49,588(crossing,10b) · below:$49,334-$49,356(untested,0b)

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.13% @ 2027-01-01 08:10:11 UTC / 2027-01-01 16:10:11 SGT): binance $49,396.39 · coinbase $49,330.01 · kraken $49,332.40 · okx $49,394.90
- Coinbase premium (Coinbase USD vs binance USDT, live): -66.38 USD (-13.44 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -14.25 bps (24/24h closed 1H) · 7D avg -10.15 bps (168/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 1H +149 BTC · 4H +272 BTC · 24H +771 BTC · 7D +481 BTC · 30D -6,714 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 52.78% (net +1,526 BTC on 2026-12-31)
- Visible L2 Order-Book Depth (coinbase+okx+kraken+binance [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 657 vs ask 541 BTC (imbalance +9.7%) | ±1.0%: bid 1,021 vs ask 678 BTC (imbalance +20.2%) | ±2.0%: bid 1,445 vs ask 1,244 BTC (imbalance +7.5%)
- Largest visible resting levels within ±3%: bid $48,800 (88.4 BTC on coinbase) · ask $50,088 (150.1 BTC on binance)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC + CoinGlass
- Funding rate (8h): OKX +0.0030% forecast (ann +3.3%, last settled +0.0034%) · Deribit -0.0001% (ann -0.2%) · CoinGlass BTC-only avg -0.0016% (ann -1.8%) · CMC all-crypto avg (mcap >= $50M) +0.0005%
- OKX funding percentile: 40.4/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 34,783 BTC ($1.72B) · Deribit 11,501 BTC ($567.40M)
- Global BTC Futures OI (CoinGlass all-venues): $35.09B (24H -4.15% · OI/MCap 1Y pctl 48.0 · Fut/Spot vol 11.66x)
- Global 24H Venue Netflow (CoinGlass BTC): Spot -$44.4M · Futures -$277.4M · Taker Buy 49.7%
- OKX OI change (settled 4H marks): 4H +137 BTC (+0.40%) · 24H -1,389 BTC (-3.90%)
- Perp basis: OKX perp vs OKX spot -0.050% (perp $49,370.00) · Deribit perp vs index +0.004%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1H/1D bars): 1H -167 BTC · 4H +433 BTC · 24H -609 BTC · 7D +3,193 BTC · 30D -17,948 BTC
- OKX top-trader L/S account ratio (4H): 1.49 (59.8% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2027-01-01 08:10 UTC]): 58.49% (88.4/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -32.67 vol pts
- Deribit options (15JAN27 · 14.0 DTE, >=7 DTE target): ATM IV 55.3% · 25d approx skew (P $46,000 [OI 162] − C $53,000 [OI 2]): +5.9 vol pts · total option OI 322,420 contracts
- Deribit options positioning (DERIVED from live book summary): Put/Call OI ratio 0.774 · max pain $50,000 (15JAN27)
- Upcoming Deribit option expiries (next 14D OI contracts): 2JAN27 (1.0d): 1,668 · 8JAN27 (7.0d): 11,957 · 15JAN27 (14.0d): 5,687 | largest overall: 26MAR27 (84.0d, 96,961 contracts)
- Per-expiry Deribit summary (target vs largest kept separate): 8JAN27(7.0d): OI 11,957, P/C 0.89, MP $49,000 · 15JAN27(14.0d): OI 5,687, P/C 1.14, MP $50,000 · 29JAN27(28.0d): OI 87,625, P/C 0.80, MP $52,000 · 26MAR27(84.0d): OI 96,961, P/C 0.56, MP $55,000
- BTC-Only Liquidations 24H (CoinGlass all-venues): $102.6M (longs $90.3M / 88% · shorts $12.4M)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $237.6M (longs $188.2M / 79% · shorts $49.4M · 24H -72.0%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$52,219 · 24H longs cluster ~$48,550 · 7D magnet ~$57,162 · 48.9% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-31): $49,262.85 · 30d -17.3%
- MVRV (CoinMetrics, as of 2026-12-31): 1.000 · 30d -11.3%
- Realised price: $49,264.11 (DERIVED: 2026-12-31 CoinMetrics close $49,262.85 / MVRV 1.0000 — realised cap itself is not in free tier)
- Live spot / derived realised: 1.00x (+0.27%) (vs 2026-12-31 derived realised $49,264.11)
- Active addresses: 640,842 · 30d -19.2%
- Issuance to miners (USD): $24.3M · 30d -6.7%
- SOPR suite (Algoros own-node current-day snapshot, single ledger, as of 2027-01-01 01:16 UTC): SOPR 0.992 · aSOPR 0.982 · STH-SOPR 1.000 · LTH-SOPR 0.669
- STH Cost Basis / Realized Price (Algoros current-day snapshot, as of 2027-01-01 01:16 UTC): $56,750 (live spot -13.0% vs basis)
- MVRV Z-Score (Algoros current-day snapshot, as of 2027-01-01 01:16 UTC): -0.00
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-31): -5,781.16 BTC · 7D sum -58,301.45 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 24,809.76 BTC (2026-12-31) · Whale Ratio 0.341 (2026-12-31)
- Holder valuation (Kote Charts): NUPL -0.000 (2026-12-31) · Supply in Profit 55.0% (2027-01-01) · 2Y Realized Price $73,097 (2026-12-31)
- History in store: 430 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D +$51.0M (as of 2026-12-30) · 5D +$508.3M · 20D -$1.1B (20 trading days: 2026-12-02 to 2026-12-30, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $278.57B (as of 2027-01-01) · 7D -0.20% (-$553.87M) · 30D -0.87% (-$2.46B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-31): 5.20% · 5d +3.42%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-30): 2.90% · 5d +1.40%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-31): 107.44 · 5d +1.01%
- VIX (Yahoo, as of 2026-12-31): 17.69 · 5d +12.82%
- S&P 500 (Yahoo, as of 2026-12-31): 7,265.61 · 5d -1.53%
- Liquidity & Credit (FRED): US Net Liq $5,828.9B (DERIVED: WALCL−TGA−RRP) · WALCL $6,750.6B (2026-12-30) · TGA $899.4B (2026-12-30) · RRP $22.3B (2026-12-31) · ECB DFR 2.75% (2026-12-30) · HY OAS 3.56% (2026-12-30)
- Fed Policy & Inflation (FRED published actuals, no consensus): Fed target 4.00-4.25% (2026-12-31) · CPI YoY 3.73% (prior 4.08%, 2026-11-01) · Core PCE YoY 3.41% (2026-11-01)
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.47
- USD Macro Calendar (ForexFactory, WEEKEND_ROLLOVER): ending week complete; ForexFactory nextweek feed unavailable (404)
- Catalyst schedule (curated local Tier 1/2, shock=OFF): US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +173.3h) · US CPI (Dec 2026) (T1, 2027-01-13, +293.3h) · FOMC Rate Decision (T1, 2027-01-27, +634.8h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2027-01-01): 19/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52: Power-Law Gap -63.92% (Kote Charts, 2026-12-31) · BTC/Gold Z52 -1.09 (Kote Charts, 2026-12-31)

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
- Mempool backlog (mempool.space): 180,745 txs · 47.05 vMB · total fees 0.0679 BTC
- Mining & difficulty (mempool.space): hashrate 978.5 EH/s (30d -1.70%) · epoch 39.8% · est retarget +8.79% · 1214 blocks left · avg block 552s
- Tip canary (L13, mempool.space vs blockstream.info): 982594 vs 982594 · MATCH

## 9 INTRADAY RISK, CCAM/EAC & MARKET CONDITIONS · F1–F11
- Rolling 24H Binance BTCUSDT (rolling_24h_live_ticker): $48,874.01 – $51,246.72 (chg -3.36% · vol 20,782.0 BTC)
- Matched Window Summary (Binance spot / OKX perp): 15m: px +0.14% / sCVD +64 / pCVD +49 | 1h: px +0.07% / sCVD +149 / pCVD -167 | 4h: px +0.40% / sCVD +272 / pCVD +433 | 24h: px -3.59% / sCVD +771 / pCVD -610
- Candle-Close Anomaly Monitor (CCAM 6m/24m/144m): 1H=NORMAL · 4H=NORMAL · 1D=NORMAL · EAC=RESOLVED
- USDT/USD Peg Canary (OK): coinbase $0.99869 (-13.1 bps) · kraken $0.99867 (-13.3 bps)
- Latest RSS Headlines (event time unknown; pub time in JSON): [CryptoSlate] New York eases stablecoin listing restrictions that have been in place sinc | [CryptoSlate] Bitcoin is moving almost perfectly against a liquidity signal traders use t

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
