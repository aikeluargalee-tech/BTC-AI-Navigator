# PACK 152 · built 2027-01-01 22:41:41 UTC / 2027-01-02 06:41:41 SGT · navigator v1.3 · PARTIAL

## SOURCES
- structure 2027-01-01 21:00:00 UTC / 2027-01-02 05:00:00 SGT OK · spot_flow 2027-01-01 22:41:28 UTC / 2027-01-02 06:41:28 SGT OK · derivs 2027-01-01 22:41:29 UTC / 2027-01-02 06:41:29 SGT OK · onchain 2026-12-31 00:00:00 UTC / 2026-12-31 08:00:00 SGT OK · flows 2026-12-30 00:00:00 UTC / 2026-12-30 08:00:00 SGT OK · macro 2026-12-30 00:00:00 UTC / 2026-12-30 08:00:00 SGT OK · kote 2026-12-31 00:00:00 UTC / 2026-12-31 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)
- Gaps: none
- Operating state: NORMAL (EAC=NO_QUALIFYING_EVENT) · CCAM coverage: 1H=NORMAL · 4H=NORMAL · 1D=NORMAL
- Status reasons: CALENDAR_WEEKEND_ROLLOVER(macro)

## 24H DELTA · trajectory vs. prior stored pack
- vs. stored pack 22.3h ago (2027-01-01 00:26:10 UTC / 2027-01-01 08:26:10 SGT): spot -3.43% · CB prem -14.2 → -11.7 bps · 24H Spot CVD +1,526 → +51 BTC · OKX funding +0.0033% → -0.0025% · OKX OI -321 BTC · DVOL +0.49 pts · wing skew +3.5 pts · L2 ±1% imb +37.2% → +11.1%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 479 1D / 482 4H / 1480 1H bars)
- Last closed 1D close: $49,382.95 · bar 2026-12-31 00:00:00 UTC / 2026-12-31 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $53,580.36 / $68,075.11 / $49,011.56
- Distance to SMA200 / EMA21 (1D close): -27.46% / +0.76% · live spot: -29.87% / -2.59%
- ATR14 (1D): $2,531.90 (5.13% of close) · ADX14 (1D): 24.3 · RSI14 (1D): 48.5
- Realised vol 30d (1D closes): 91.2% (99.7/100 of 1y)
- Momentum (DERIVED closed 1D/1W): 1D MACD(12,26,9) -1,058.0 / sig -1,960.1 / hist +902.0 · 1W (67w): RSI14 31.1 · MACD hist -3,259.2
- Stored-window drawdown (479d 1D bars): -60.87% vs peak $126,200 (2025-10-06) · trough since peak $40,833 (2026-12-05)
- Last closed 1D spot volume: 27,405 BTC (123% of prior 9D SMA 22,199 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$48,745 (2026-12-13), $47,478 (2026-12-19), $50,705 (2026-12-25)] · lows [$42,507 (2026-12-16), $44,468 (2026-12-21), $47,676 (2026-12-28)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $50,704.68 (2026-12-25) · lower $47,676.34 (2026-12-28) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $49,089.83 (bar 2027-01-01 16:00:00 UTC / 2027-01-02 00:00:00 SGT) · ATR14 $765.99 · ADX14 15.5 · RSI14 48.4
- Observed 4H range (20 closed bars): $47,703.30 – $51,691.63 · close pos 35% · live spot pos 1%
- Observed 4H range (60 closed bars / 10d): $45,424.73 – $51,691.63 · close pos 58% · live spot pos 37%
- Observed 4H swing pivots (last 60 closed bars): highs [$49,300, $51,692, $49,657] · lows [$47,703, $48,198, $48,874]
- Last closed 1H close: $47,847.46 (bar 2027-01-01 21:00:00 UTC / 2027-01-02 05:00:00 SGT) · ATR14 $392.09
- Rolling VWAP (DERIVED from closed 1H bars): 7D $49,259.88 (-2.87%) · 30D $47,826.74 (+0.04%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $50,705 (2026-12-25 10:00Z) $49,299.19 (-2.94%) · from 1D swing low $47,676 (2026-12-28 07:00Z) $49,195.10 (-2.74%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $46,850 · VAH $50,000 · VAL $43,400
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$45,050, $49,350] · LVN [$48,950]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $49,150 · VAH $49,900 · VAL $48,100
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$51,050] · LVN [none]
- Volume Profile 24H (DERIVED hourly-bin approx, 24/24h closed 1H, $100 bins, 70% VA): POC $49,350 · VAH $49,600 · VAL $48,900
- POC Migration (24h rolling shift, DERIVED hourly-bin approx): 24H -$1,700 (-17 bins) · 7D -$200 (-2 bins) · 30D $0 (+0 bins)
- Anchored Volume Profiles (DERIVED hourly-bin approx): swing_high_1d (180h, 100% cov): POC $49,350 / VA $48,100-$49,900 · swing_low_1d (111h, 100% cov): POC $48,650 / VA $47,900-$49,500
- Spot-Relative S/R Zones (DERIVED closed 1h/4h/1d/1w, width $98): above [$47,827 (0.2%, 1src, untested), $48,100 (0.8%, 1src, untested)] · inside [none] · below [$47,676-$47,703 (0.1%, 5src, crossing), $46,850 (1.9%, 1src, untested)]
- VP <-> S/R Confluence (<= $100, hourly-bin approx): VP7D VAL $48,100 (above, overlap) · VP7D VAL $48,100 (above, near) · VP30D POC $46,850 (below, overlap) · VP24H VAL $48,900 (above, overlap)
- Priority Zone Test Evidence (closed 1H windows in JSON): above:$47,827-$47,827(untested,0b) · below:$47,676-$47,703(crossing,4b)

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.12% @ 2027-01-01 22:41:28 UTC / 2027-01-02 06:41:28 SGT): binance $47,743.70 · coinbase $47,687.68 · kraken $47,692.30 · okx $47,742.80
- Coinbase premium (Coinbase USD vs binance USDT, live): -56.02 USD (-11.73 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -13.37 bps (24/24h closed 1H) · 7D avg -10.70 bps (168/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 1H -161 BTC · 4H -358 BTC · 24H +51 BTC · 7D +339 BTC · 30D -6,714 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 52.78% (net +1,526 BTC on 2026-12-31)
- Visible L2 Order-Book Depth (coinbase+okx+kraken+binance [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 558 vs ask 572 BTC (imbalance -1.2%) | ±1.0%: bid 933 vs ask 747 BTC (imbalance +11.1%) | ±2.0%: bid 1,650 vs ask 833 BTC (imbalance +32.9%)
- Largest visible resting levels within ±3%: bid $47,000 (221.4 BTC on binance) · ask $47,791 (41.9 BTC on kraken)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC + CoinGlass
- Funding rate (8h): OKX -0.0025% forecast (ann -2.8%, last settled +0.0023%) · Deribit +0.0023% (ann +2.5%) · CoinGlass BTC-only avg -0.0012% (ann -1.3%) · CMC all-crypto avg (mcap >= $50M) -0.0060%
- OKX funding percentile: 6.7/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 33,577 BTC ($1.60B) · Deribit 11,933 BTC ($569.07M)
- Global BTC Futures OI (CoinGlass all-venues): $33.68B (24H -4.64% · OI/MCap 1Y pctl 43.0 · Fut/Spot vol 13.30x)
- Global 24H Venue Netflow (CoinGlass BTC): Spot -$115.8M · Futures -$1.8B · Taker Buy 47.6%
- OKX OI change (settled 4H marks): 4H -275 BTC (-0.77%) · 24H +735 BTC (+2.13%)
- Perp basis: OKX perp vs OKX spot -0.055% (perp $47,714.20) · Deribit perp vs index +0.005%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1H/1D bars): 1H -5,154 BTC · 4H -5,896 BTC · 24H -7,561 BTC · 7D +1,282 BTC · 30D -19,972 BTC
- OKX top-trader L/S account ratio (4H): 1.62 (61.9% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2027-01-01 22:41 UTC]): 60.88% (90.0/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -30.28 vol pts
- Deribit options (15JAN27 · 13.4 DTE, >=7 DTE target): ATM IV 58.4% · 25d approx skew (P $45,000 [OI 608] − C $52,000 [OI 180]): +5.9 vol pts · total option OI 324,899 contracts
- Deribit options positioning (DERIVED from live book summary): Put/Call OI ratio 0.771 · max pain $50,000 (15JAN27)
- Upcoming Deribit option expiries (next 14D OI contracts): 2JAN27 (0.4d): 2,079 · 8JAN27 (6.4d): 12,335 · 15JAN27 (13.4d): 6,225 | largest overall: 26MAR27 (83.4d, 97,124 contracts)
- Per-expiry Deribit summary (target vs largest kept separate): 8JAN27(6.4d): OI 12,335, P/C 0.91, MP $49,000 · 15JAN27(13.4d): OI 6,225, P/C 0.98, MP $50,000 · 29JAN27(27.4d): OI 87,571, P/C 0.81, MP $52,000 · 26MAR27(83.4d): OI 97,124, P/C 0.56, MP $55,000
- BTC-Only Liquidations 24H (CoinGlass all-venues): $148.4M (longs $133.5M / 90% · shorts $14.9M)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $261.6M (longs $210.2M / 80% · shorts $51.5M · 24H -69.0%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$48,931 · 24H longs cluster ~$46,984 · 7D magnet ~$45,297 · 32.8% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-31): $49,262.85 · 30d -17.3%
- MVRV (CoinMetrics, as of 2026-12-31): 1.000 · 30d -11.3%
- Realised price: $49,264.11 (DERIVED: 2026-12-31 CoinMetrics close $49,262.85 / MVRV 1.0000 — realised cap itself is not in free tier)
- Live spot / derived realised: 0.97x (-3.09%) (vs 2026-12-31 derived realised $49,264.11)
- Active addresses: 640,842 · 30d -19.2%
- Issuance to miners (USD): $24.3M · 30d -6.7%
- SOPR suite (Algoros own-node current-day snapshot, single ledger, as of 2027-01-01 13:59 UTC): SOPR 0.992 · aSOPR 0.982 · STH-SOPR 1.000 · LTH-SOPR 0.669
- STH Cost Basis / Realized Price (Algoros current-day snapshot, as of 2027-01-01 13:59 UTC): $56,750 (live spot -15.9% vs basis)
- MVRV Z-Score (Algoros current-day snapshot, as of 2027-01-01 13:59 UTC): -0.00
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
- Fed Policy & Inflation (FRED published actuals, no consensus): Fed target 4.00-4.25% (2027-01-01) · CPI YoY 3.73% (prior 4.08%, 2026-11-01) · Core PCE YoY 3.41% (2026-11-01)
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.47
- USD Macro Calendar (ForexFactory, WEEKEND_ROLLOVER): ending week complete; ForexFactory nextweek feed unavailable (404)
- Catalyst schedule (curated local Tier 1/2, shock=OFF): US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +158.8h) · US CPI (Dec 2026) (T1, 2027-01-13, +278.8h) · FOMC Rate Decision (T1, 2027-01-27, +620.3h)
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
- Priority fees (mempool.space, sat/vB): fast 2 · 30m 1 · 1h 1 · economy 1 · min 1
- Mempool backlog (mempool.space): 187,812 txs · 48.84 vMB · total fees 0.0858 BTC
- Mining & difficulty (mempool.space): hashrate 974.3 EH/s (30d -1.70%) · epoch 43.9% · est retarget +7.24% · 1132 blocks left · avg block 560s
- Tip canary (L13, mempool.space vs blockstream.info): 982676 vs 982676 · MATCH

## 9 INTRADAY RISK, CCAM/EAC & MARKET CONDITIONS · F1–F11
- Rolling 24H Binance BTCUSDT (rolling_24h_live_ticker): $47,473.68 – $49,694.31 (chg -3.77% · vol 15,968.9 BTC)
- Matched Window Summary (Binance spot / OKX perp): 15m: px +0.23% / sCVD +23 / pCVD +340 | 1h: px -2.08% / sCVD -161 / pCVD -5,154 | 4h: px -2.76% / sCVD -358 / pCVD -5,896 | 24h: px -3.18% / sCVD +51 / pCVD -7,561
- Candle-Close Anomaly Monitor (CCAM 6m/24m/144m): 1H=NORMAL · 4H=NORMAL · 1D=NORMAL · EAC=NO_QUALIFYING_EVENT
- USDT/USD Peg Canary (OK): coinbase $0.99874 (-12.6 bps) · kraken $0.99879 (-12.1 bps)
- Latest RSS Headlines (event time unknown; pub time in JSON): [CryptoSlate] Why an old Ethereum deposit file could cost a new validator its entire stak | [CryptoSlate] Why IRS relief may leave overseas Ethereum ETF investors with the same stak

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
