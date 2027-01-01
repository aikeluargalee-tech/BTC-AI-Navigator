# PACK 150 · built 2027-01-01 00:26:10 UTC / 2027-01-01 08:26:10 SGT · navigator v1.3 · PARTIAL

## SOURCES
- structure 2026-12-31 23:00:00 UTC / 2027-01-01 07:00:00 SGT OK · spot_flow 2027-01-01 00:26:01 UTC / 2027-01-01 08:26:01 SGT OK · derivs 2027-01-01 00:26:02 UTC / 2027-01-01 08:26:02 SGT OK · onchain 2026-12-30 00:00:00 UTC / 2026-12-30 08:00:00 SGT OK · flows 2026-12-30 00:00:00 UTC / 2026-12-30 08:00:00 SGT OK · macro 2026-12-30 00:00:00 UTC / 2026-12-30 08:00:00 SGT OK · kote 2026-12-30 00:00:00 UTC / 2026-12-30 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)
- Gaps: none
- Operating state: NORMAL (EAC=RESOLVED) · CCAM coverage: 1H=NORMAL · 4H=NORMAL · 1D=NORMAL
- Status reasons: CALENDAR_WEEKEND_ROLLOVER(macro)

## PACK SNAPSHOT DELTA (21.8h window) · trajectory vs. prior stored pack
- vs. stored pack 21.8h ago (2026-12-31 02:36:05 UTC / 2026-12-31 10:36:05 SGT): spot -2.82% · CB prem -10.7 → -14.2 bps · 24H Spot CVD +1,855 → +1,526 BTC · OKX funding +0.0092% → +0.0033% · OKX OI +155 BTC · DVOL +1.97 pts · wing skew -0.1 pts · L2 ±1% imb -3.5% → +37.2%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 479 1D / 477 4H / 1458 1H bars)
- Last closed 1D close: $49,382.95 · bar 2026-12-31 00:00:00 UTC / 2026-12-31 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $53,580.36 / $68,075.11 / $49,011.56
- Distance to SMA200 / EMA21 (1D close): -27.46% / +0.76% · live spot: -27.38% / +0.87%
- ATR14 (1D): $2,531.90 (5.13% of close) · ADX14 (1D): 24.3 · RSI14 (1D): 48.5
- Realised vol 30d (1D closes): 91.2% (99.7/100 of 1y)
- Momentum (DERIVED closed 1D/1W): 1D MACD(12,26,9) -1,058.0 / sig -1,960.1 / hist +902.0 · 1W (67w): RSI14 31.1 · MACD hist -3,259.2
- Stored-window drawdown (479d 1D bars): -60.87% vs peak $126,200 (2025-10-06) · trough since peak $40,833 (2026-12-05)
- Last closed 1D spot volume: 27,405 BTC (123% of prior 9D SMA 22,199 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$48,745 (2026-12-13), $47,478 (2026-12-19), $50,705 (2026-12-25)] · lows [$42,507 (2026-12-16), $44,468 (2026-12-21), $47,676 (2026-12-28)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $50,704.68 (2026-12-25) · lower $47,676.34 (2026-12-28) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $49,382.95 (bar 2026-12-31 20:00:00 UTC / 2027-01-01 04:00:00 SGT) · ATR14 $881.04 · ADX14 19.8 · RSI14 51.3
- Observed 4H range (20 closed bars): $47,703.30 – $51,691.63 · close pos 42% · live spot pos 44%
- Observed 4H range (60 closed bars / 10d): $44,640.09 – $51,691.63 · close pos 67% · live spot pos 68%
- Observed 4H swing pivots (last 60 closed bars): highs [$50,419, $49,300, $51,692] · lows [$47,736, $47,703, $48,198]
- Last closed 1H close: $49,382.95 (bar 2026-12-31 23:00:00 UTC / 2027-01-01 07:00:00 SGT) · ATR14 $435.40
- Rolling VWAP (DERIVED from closed 1H bars): 7D $49,370.89 (+0.02%) · 30D $47,996.13 (+2.89%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $50,705 (2026-12-25 10:00Z) $49,335.91 (+0.10%) · from 1D swing low $47,676 (2026-12-28 07:00Z) $49,234.53 (+0.30%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $46,850 · VAH $50,000 · VAL $43,200
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$45,050, $49,350] · LVN [$49,050]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $49,350 · VAH $50,000 · VAL $48,100
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$50,950] · LVN [none]
- Volume Profile 24H (DERIVED hourly-bin approx, 24/24h closed 1H, $100 bins, 70% VA): POC $51,050 · VAH $51,500 · VAL $49,900
- POC Migration (24h rolling shift, DERIVED hourly-bin approx): 24H +$2,400 (+24 bins) · 7D +$700 (+7 bins) · 30D $0 (+0 bins)
- Anchored Volume Profiles (DERIVED hourly-bin approx): swing_high_1d (158h, 100% cov): POC $48,650 / VA $48,100-$50,000 · swing_low_1d (89h, 100% cov): POC $48,650 / VA $47,700-$49,600
- Spot-Relative S/R Zones (DERIVED closed 1h/4h/1d/1w, width $109): above [$49,588 (0.3%, 1src, crossing), $49,734 (0.6%, 1src, crossing)] · inside [none] · below [$49,350-$49,371 (0.1%, 2src, untested), $49,235-$49,336 (0.2%, 5src, untested)]
- VP <-> S/R Confluence (<= $100, hourly-bin approx): VP30D HVN $49,350 (below, overlap) · VP7D POC $49,350 (below, overlap) · VP30D HVN $49,350 (below, near) · VP7D POC $49,350 (below, near)
- Priority Zone Test Evidence (closed 1H windows in JSON): above:$49,588-$49,588(crossing,4b) · below:$49,350-$49,371(untested,0b)

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.14% @ 2027-01-01 00:26:01 UTC / 2027-01-01 08:26:01 SGT): binance $49,439.49 · coinbase $49,369.04 · kraken $49,382.70 · okx $49,431.70
- Coinbase premium (Coinbase USD vs binance USDT, live): -70.45 USD (-14.25 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -13.50 bps (24/24h closed 1H) · 7D avg -9.79 bps (168/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 1H -38 BTC · 4H +119 BTC · 24H +1,526 BTC · 7D +1,188 BTC · 30D -6,714 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 52.78% (net +1,526 BTC on 2026-12-31)
- Visible L2 Order-Book Depth (coinbase+okx+kraken+binance [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 767 vs ask 424 BTC (imbalance +28.8%) | ±1.0%: bid 1,131 vs ask 518 BTC (imbalance +37.2%) | ±2.0%: bid 1,500 vs ask 1,057 BTC (imbalance +17.3%)
- Largest visible resting levels within ±3%: bid $48,800 (87.9 BTC on coinbase) · ask $50,088 (150.1 BTC on binance)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC + CoinGlass
- Funding rate (8h): OKX +0.0033% forecast (ann +3.6%, last settled +0.0042%) · Deribit +0.0027% (ann +3.0%) · CoinGlass BTC-only avg -0.0030% (ann -3.3%) · CMC all-crypto avg (mcap >= $50M) -0.0043%
- OKX funding percentile: 42.2/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 33,898 BTC ($1.67B) · Deribit 11,549 BTC ($570.20M)
- Global BTC Futures OI (CoinGlass all-venues): $35.06B (24H -1.68% · OI/MCap 1Y pctl 46.0 · Fut/Spot vol 11.93x)
- Global 24H Venue Netflow (CoinGlass BTC): Spot -$51.3M · Futures +$164.9M · Taker Buy 50.1%
- OKX OI change (settled 4H marks): 4H -582 BTC (-1.69%) · 24H +1,788 BTC (+5.57%)
- Perp basis: OKX perp vs OKX spot -0.055% (perp $49,404.60) · Deribit perp vs index +0.001%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1H/1D bars): 1H -431 BTC · 4H -841 BTC · 24H +876 BTC · 7D +3,193 BTC · 30D -17,948 BTC
- OKX top-trader L/S account ratio (4H): 1.51 (60.1% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2027-01-01 00:26 UTC]): 60.39% (89.2/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -30.77 vol pts
- Deribit options (8JAN27 · 7.3 DTE, >=7 DTE target): ATM IV 55.0% · 25d approx skew (P $47,000 [OI 177] − C $52,000 [OI 1,040]): +2.4 vol pts · total option OI 338,456 contracts
- Deribit options positioning (DERIVED from live book summary): Put/Call OI ratio 0.795 · max pain $49,000 (8JAN27)
- Upcoming Deribit option expiries (next 14D OI contracts): 1JAN27 (0.3d): 18,620 · 8JAN27 (7.3d): 10,801 · 15JAN27 (14.3d): 5,470 | largest overall: 26MAR27 (84.3d, 96,432 contracts)
- Per-expiry Deribit summary (target vs largest kept separate): 1JAN27(0.3d): OI 18,620, P/C 1.40, MP $48,500 · 8JAN27(7.3d): OI 10,801, P/C 0.73, MP $49,000 · 29JAN27(28.3d): OI 87,502, P/C 0.80, MP $52,000 · 26MAR27(84.3d): OI 96,432, P/C 0.56, MP $55,000
- BTC-Only Liquidations 24H (CoinGlass all-venues): $290.7M (longs $97.2M / 33% · shorts $193.4M)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $702.5M (longs $320.4M / 46% · shorts $382.1M · 24H +58.9%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$52,168 · 24H longs cluster ~$48,307 · 7D magnet ~$56,939 · 49.5% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-31): $49,262.85 · 30d -17.3%
- MVRV (CoinMetrics, as of 2026-12-30): 1.011 · 30d -10.2%
- Realised price: $49,294.58 (DERIVED: 2026-12-30 CoinMetrics close $49,853.65 / MVRV 1.0113 — realised cap itself is not in free tier)
- Live spot / derived realised: 1.00x (+0.29%) (vs 2026-12-30 derived realised $49,294.58)
- Active addresses: 671,128 · 30d -6.0%
- Issuance to miners (USD): $24.5M · 30d +3.4%
- SOPR suite (Algoros own-node current-day snapshot, single ledger, as of 2027-01-01 00:21 UTC): SOPR 0.992 · aSOPR 0.977 · STH-SOPR 0.997 · LTH-SOPR 0.769
- STH Cost Basis / Realized Price (Algoros current-day snapshot, as of 2027-01-01 00:21 UTC): $56,779 (live spot -12.9% vs basis)
- MVRV Z-Score (Algoros current-day snapshot, as of 2027-01-01 00:21 UTC): 0.02
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-30): -3,267.46 BTC · 7D sum -65,929.95 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 13,673.39 BTC (2026-12-30) · Whale Ratio 0.317 (2026-12-30)
- Holder valuation (Kote Charts): NUPL 0.012 (2026-12-30) · Supply in Profit 55.6% (2026-12-31) · 2Y Realized Price $73,194 (2026-12-30)
- History in store: 429 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D +$51.0M (as of 2026-12-30) · 5D +$508.3M · 20D -$1.1B (20 trading days: 2026-12-02 to 2026-12-30, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $279.09B (as of 2026-12-31) · 7D +0.18% (+$493.00M) · 30D -0.26% (-$736.57M)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-31): 5.20% · 5d +3.42%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-30): 2.90% · 5d +1.40%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-31, provisional intraday): 107.45 · 5d +1.01%
- VIX (Yahoo, as of 2026-12-31): 17.69 · 5d +12.82%
- S&P 500 (Yahoo, as of 2026-12-31): 7,265.61 · 5d -1.53%
- Liquidity & Credit (FRED): US Net Liq $5,828.9B (DERIVED: WALCL−TGA−RRP) · WALCL $6,750.6B (2026-12-30) · TGA $899.4B (2026-12-30) · RRP $22.3B (2026-12-31) · ECB DFR 2.75% (2026-12-30) · HY OAS 3.56% (2026-12-30)
- Fed Policy & Inflation (FRED published actuals, no consensus): Fed target 4.00-4.25% (2026-12-31) · CPI YoY 3.73% (prior 4.08%, 2026-11-01) · Core PCE YoY 3.41% (2026-11-01)
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.47
- USD Macro Calendar (ForexFactory, WEEKEND_ROLLOVER): ending week complete; ForexFactory nextweek feed unavailable (404)
- Catalyst schedule (curated local Tier 1/2, shock=OFF): US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +181.1h) · US CPI (Dec 2026) (T1, 2027-01-13, +301.1h) · FOMC Rate Decision (T1, 2027-01-27, +642.6h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2027-01-01): 19/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52: Power-Law Gap -63.45% (Kote Charts, 2026-12-30) · BTC/Gold Z52 -0.93 (Kote Charts, 2026-12-30)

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
- Mempool backlog (mempool.space): 181,844 txs · 47.09 vMB · total fees 0.0688 BTC
- Mining & difficulty (mempool.space): hashrate 971.0 EH/s (30d -1.70%) · epoch 37.2% · est retarget +8.57% · 1266 blocks left · avg block 553s
- Tip canary (L13, mempool.space vs blockstream.info): 982542 vs 982542 · MATCH

## 9 INTRADAY RISK, CCAM/EAC & MARKET CONDITIONS · F1–F11
- Rolling 24H Binance BTCUSDT (rolling_24h_live_ticker): $48,874.01 – $51,691.63 (chg -2.68% · vol 25,860.8 BTC)
- Matched Window Summary (Binance spot / OKX perp): 15m: px +0.11% / sCVD -7 / pCVD +28 | 1h: px -0.45% / sCVD -38 / pCVD -431 | 4h: px +0.08% / sCVD +119 / pCVD -841 | 24h: px -1.23% / sCVD +1,526 / pCVD +876
- Candle-Close Anomaly Monitor (CCAM 6m/24m/144m): 1H=NORMAL · 4H=NORMAL · 1D=NORMAL · EAC=RESOLVED
- USDT/USD Peg Canary (OK): coinbase $0.99865 (-13.5 bps) · kraken $0.99872 (-12.8 bps)
- Latest RSS Headlines (event time unknown; pub time in JSON): [CryptoSlate] OpenAI’s Codex sent private code changes to its servers despite users disab | [CryptoSlate] Adam Back wants Bitcoin to protect small holdings as if they could become f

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
