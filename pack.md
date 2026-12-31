# PACK 148 · built 2026-12-31 10:41:55 UTC / 2026-12-31 18:41:55 SGT · navigator v1.3 · PARTIAL

## SOURCES
- structure 2026-12-31 09:00:00 UTC / 2026-12-31 17:00:00 SGT OK · spot_flow 2026-12-31 10:41:44 UTC / 2026-12-31 18:41:44 SGT OK · derivs 2026-12-31 10:41:45 UTC / 2026-12-31 18:41:45 SGT OK · onchain 2026-12-30 00:00:00 UTC / 2026-12-30 08:00:00 SGT OK · flows 2026-12-30 00:00:00 UTC / 2026-12-30 08:00:00 SGT OK · macro 2026-12-29 00:00:00 UTC / 2026-12-29 08:00:00 SGT OK · kote 2026-12-30 00:00:00 UTC / 2026-12-30 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)
- Gaps: none
- Operating state: NORMAL (EAC=RESOLVED) · CCAM coverage: 1H=NORMAL · 4H=NORMAL · 1D=ANOMALY_FLAGGED
- Status reasons: CALENDAR_WEEKEND_ROLLOVER(macro)

## PACK SNAPSHOT DELTA (21.9h window) · trajectory vs. prior stored pack
- vs. stored pack 21.9h ago (2026-12-30 12:48:35 UTC / 2026-12-30 20:48:35 SGT): spot +4.80% · CB prem -10.3 → -14.6 bps · 24H Spot CVD -190 → +1,656 BTC · OKX funding +0.0021% → +0.0038% · OKX OI +2,142 BTC · DVOL -0.50 pts · wing skew -4.1 pts · L2 ±1% imb -9.6% → -2.9%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 478 1D / 473 4H / 1444 1H bars)
- Last closed 1D close: $49,999.98 · bar 2026-12-30 00:00:00 UTC / 2026-12-30 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $54,073.01 / $68,156.93 / $48,974.43
- Distance to SMA200 / EMA21 (1D close): -26.64% / +2.09% · live spot: -25.11% / +4.22%
- ATR14 (1D): $2,509.93 (5.02% of close) · ADX14 (1D): 25.6 · RSI14 (1D): 50.3
- Realised vol 30d (1D closes): 91.2% (100.0/100 of 1y)
- Momentum (DERIVED closed 1D/1W): 1D MACD(12,26,9) -1,218.6 / sig -2,185.6 / hist +966.9 · 1W (67w): RSI14 31.1 · MACD hist -3,259.2
- Stored-window drawdown (478d 1D bars): -60.38% vs peak $126,200 (2025-10-06) · trough since peak $40,833 (2026-12-05)
- Last closed 1D spot volume: 21,463 BTC (97% of prior 9D SMA 22,121 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$48,745 (2026-12-13), $47,478 (2026-12-19), $50,705 (2026-12-25)] · lows [$42,507 (2026-12-16), $44,468 (2026-12-21), $47,676 (2026-12-28)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $50,704.68 (2026-12-25) · lower $42,507.00 (2026-12-16) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $51,264.68 (bar 2026-12-31 04:00:00 UTC / 2026-12-31 12:00:00 SGT) · ATR14 $870.02 · ADX14 21.4 · RSI14 68.9
- Observed 4H range (20 closed bars): $47,676.34 – $51,691.63 · close pos 89% · live spot pos 84%
- Observed 4H range (60 closed bars / 10d): $44,468.00 – $51,691.63 · close pos 94% · live spot pos 91%
- Observed 4H swing pivots (last 60 closed bars): highs [$49,734, $50,419, $49,300] · lows [$47,736, $47,703, $48,198]
- Last closed 1H close: $50,898.14 (bar 2026-12-31 09:00:00 UTC / 2026-12-31 17:00:00 SGT) · ATR14 $481.74
- Rolling VWAP (DERIVED from closed 1H bars): 7D $49,255.52 (+3.33%) · 30D $48,117.95 (+5.78%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $50,705 (2026-12-25 10:00Z) $49,259.50 (+3.33%) · from 1D swing low $47,676 (2026-12-28 07:00Z) $49,085.37 (+3.69%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $46,850 · VAH $50,000 · VAL $43,100
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$45,050, $49,450] · LVN [$49,150]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $48,650 · VAH $49,900 · VAL $48,200
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$51,050] · LVN [none]
- Volume Profile 24H (DERIVED hourly-bin approx, 24/24h closed 1H, $100 bins, 70% VA): POC $51,150 · VAH $51,700 · VAL $48,900
- POC Migration (24h rolling shift, DERIVED hourly-bin approx): 24H +$3,000 (+30 bins) · 7D -$800 (-8 bins) · 30D $0 (+0 bins)
- Anchored Volume Profiles (DERIVED hourly-bin approx): swing_high_1d (144h, 100% cov): POC $48,650 / VA $48,100-$49,900 · swing_low_1d (75h, 100% cov): POC $48,650 / VA $47,900-$49,200
- Spot-Relative S/R Zones (DERIVED closed 1h/4h/1d/1w, width $120): above [$51,100-$51,150 (0.1%, 2src, untested), $51,475 (0.8%, 1src, untested)] · inside [none] · below [$50,705 (0.7%, 3src, crossing), $50,419 (1.2%, 1src, crossing)]
- VP <-> S/R Confluence (<= $100, hourly-bin approx): VP7D HVN $51,050 (above, near) · VP24H POC $51,150 (above, overlap) · VP24H VAH $51,700 (above, overlap) · VP30D VAH $50,000 (below, overlap)
- Priority Zone Test Evidence (closed 1H windows in JSON): above:$51,100-$51,150(untested,0b) · below:$50,705-$50,705(crossing,4b)

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.15% @ 2026-12-31 10:41:44 UTC / 2026-12-31 18:41:44 SGT): binance $51,039.83 · coinbase $50,965.34 · kraken $50,975.10 · okx $51,040.30
- Coinbase premium (Coinbase USD vs binance USDT, live): -74.49 USD (-14.59 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -11.69 bps (24/24h closed 1H) · 7D avg -9.19 bps (168/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 1H +139 BTC · 4H +135 BTC · 24H +1,656 BTC · 7D +1,918 BTC · 30D -5,462 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 51.95% (net +838 BTC on 2026-12-30)
- Visible L2 Order-Book Depth (coinbase+okx+kraken+binance [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 497 vs ask 507 BTC (imbalance -1.1%) | ±1.0%: bid 707 vs ask 749 BTC (imbalance -2.9%) | ±2.0%: bid 912 vs ask 1,357 BTC (imbalance -19.6%)
- Largest visible resting levels within ±3%: bid $50,846 (39.3 BTC on kraken) · ask $52,000 (62.3 BTC on binance)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC + CoinGlass
- Funding rate (8h): OKX +0.0038% forecast (ann +4.2%, last settled +0.0017%) · Deribit +0.0146% (ann +16.0%) · CoinGlass BTC-only avg +0.0074% (ann +8.1%) · CMC all-crypto avg (mcap >= $50M) -0.0085%
- OKX funding percentile: 47.4/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 35,597 BTC ($1.82B) · Deribit 11,300 BTC ($576.02M)
- Global BTC Futures OI (CoinGlass all-venues): $36.31B (24H +3.98% · OI/MCap 1Y pctl 52.0 · Fut/Spot vol 12.30x)
- Global 24H Venue Netflow (CoinGlass BTC): Spot +$248.3M · Futures +$736.6M · Taker Buy 50.5%
- OKX OI change (settled 4H marks): 4H +1,429 BTC (+4.18%) · 24H +2,224 BTC (+6.67%)
- Perp basis: OKX perp vs OKX spot -0.043% (perp $51,015.70) · Deribit perp vs index +0.030%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1H/1D bars): 1H +366 BTC · 4H -521 BTC · 24H +3,569 BTC · 7D +3,627 BTC · 30D -18,267 BTC
- OKX top-trader L/S account ratio (4H): 1.16 (53.7% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2026-12-31 10:41 UTC]): 58.94% (88.8/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -32.23 vol pts
- Deribit options (8JAN27 · 7.9 DTE, >=7 DTE target): ATM IV 56.8% · 25d approx skew (P $48,000 [OI 332] − C $54,000 [OI 225]): 0.0 vol pts · total option OI 329,275 contracts
- Deribit options positioning (DERIVED from live book summary): Put/Call OI ratio 0.799 · max pain $48,000 (8JAN27)
- Upcoming Deribit option expiries (next 14D OI contracts): 1JAN27 (0.9d): 17,853 · 2JAN27 (1.9d): 968 · 8JAN27 (7.9d): 10,052 | largest overall: 26MAR27 (84.9d, 94,940 contracts)
- Per-expiry Deribit summary (target vs largest kept separate): 1JAN27(0.9d): OI 17,853, P/C 1.33, MP $48,000 · 8JAN27(7.9d): OI 10,052, P/C 0.70, MP $48,000 · 29JAN27(28.9d): OI 86,915, P/C 0.84, MP $52,000 · 26MAR27(84.9d): OI 94,940, P/C 0.56, MP $55,000
- BTC-Only Liquidations 24H (CoinGlass all-venues): $413.5M (longs $75.5M / 18% · shorts $338.0M)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $849.3M (longs $278.0M / 33% · shorts $571.3M · 24H +232.0%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$52,200 · 24H longs cluster ~$49,808 · 7D magnet ~$59,351 · 48.4% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-30): $49,853.65 · 30d -16.3%
- MVRV (CoinMetrics, as of 2026-12-30): 1.011 · 30d -10.2%
- Realised price: $49,294.58 (DERIVED: 2026-12-30 CoinMetrics close $49,853.65 / MVRV 1.0113 — realised cap itself is not in free tier)
- Live spot / derived realised: 1.04x (+3.54%) (vs 2026-12-30 derived realised $49,294.58)
- Active addresses: 671,128 · 30d -6.0%
- Issuance to miners (USD): $24.5M · 30d +3.4%
- SOPR suite (Algoros own-node current-day snapshot, single ledger, as of 2026-12-31 02:08 UTC): SOPR 0.992 · aSOPR 0.977 · STH-SOPR 0.997 · LTH-SOPR 0.769
- STH Cost Basis / Realized Price (Algoros current-day snapshot, as of 2026-12-31 02:08 UTC): $56,779 (live spot -10.1% vs basis)
- MVRV Z-Score (Algoros current-day snapshot, as of 2026-12-31 02:08 UTC): 0.02
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-30): -3,267.46 BTC · 7D sum -65,929.95 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 13,673.39 BTC (2026-12-30) · Whale Ratio 0.317 (2026-12-30)
- Holder valuation (Kote Charts): NUPL 0.012 (2026-12-30) · Supply in Profit 55.6% (2026-12-31) · 2Y Realized Price $73,194 (2026-12-30)
- History in store: 429 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D +$51.0M (as of 2026-12-30) · 5D +$508.3M · 20D -$1.1B (20 trading days: 2026-12-02 to 2026-12-30, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $279.09B (as of 2026-12-31) · 7D +0.18% (+$493.00M) · 30D -0.26% (-$736.56M)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-30): 5.06% · 5d +0.90%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-29): 2.89% · 5d +0.70%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-31, provisional intraday): 107.01 · 5d +0.61%
- VIX (Yahoo, as of 2026-12-31, provisional intraday): 17.70 · 5d +12.88%
- S&P 500 (Yahoo, as of 2026-12-30): 7,331.44 · 5d +0.18%
- Liquidity & Credit (FRED): US Net Liq $5,857.1B (DERIVED: WALCL−TGA−RRP) · WALCL $6,758.1B (2026-12-23) · TGA $900.4B (2026-12-23) · RRP $0.6B (2026-12-30) · ECB DFR 2.75% (2026-12-30) · HY OAS 3.51% (2026-12-29)
- Fed Policy & Inflation (FRED published actuals, no consensus): Fed target 4.00-4.25% (2026-12-30) · CPI YoY 3.73% (prior 4.08%, 2026-11-01) · Core PCE YoY 3.41% (2026-11-01)
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.47
- USD Macro Calendar (ForexFactory, WEEKEND_ROLLOVER): ending week complete; ForexFactory nextweek feed unavailable (404)
- Catalyst schedule (curated local Tier 1/2, shock=OFF): US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +194.8h) · US CPI (Dec 2026) (T1, 2027-01-13, +314.8h) · FOMC Rate Decision (T1, 2027-01-27, +656.3h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-31): 19/100 (Extreme Fear)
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
- Priority fees (mempool.space, sat/vB): fast 3 · 30m 1 · 1h 1 · economy 1 · min 1
- Mempool backlog (mempool.space): 186,060 txs · 48.09 vMB · total fees 0.0940 BTC
- Mining & difficulty (mempool.space): hashrate 924.6 EH/s (30d +7.02%) · epoch 31.6% · est retarget +4.54% · 1380 blocks left · avg block 575s
- Tip canary (L13, mempool.space vs blockstream.info): 982428 vs 982428 · MATCH

## 9 INTRADAY RISK, CCAM/EAC & MARKET CONDITIONS · F1–F11
- Rolling 24H Binance BTCUSDT (rolling_24h_live_ticker): $48,198.09 – $51,691.63 (chg +4.96% · vol 27,254.1 BTC)
- Matched Window Summary (Binance spot / OKX perp): 15m: px -0.33% / sCVD +59 / pCVD -84 | 1h: px -0.21% / sCVD +139 / pCVD +366 | 4h: px -1.01% / sCVD +135 / pCVD -521 | 24h: px +4.61% / sCVD +1,656 / pCVD +3,569
- Candle-Close Anomaly Monitor (CCAM 6m/24m/144m): 1H=NORMAL · 4H=NORMAL · 1D=ANOMALY_FLAGGED · EAC=RESOLVED
- USDT/USD Peg Canary (OK): coinbase $0.99869 (-13.1 bps) · kraken $0.99866 (-13.4 bps)
- Latest RSS Headlines (event time unknown; pub time in JSON): [Cointelegraph] Bitcoin active addresses fall 11% in a week to lowest since 2019 | [Cointelegraph] Bitcoin ETFs draw $53M in inflows on penultimate trading day of 2026

---

# BTC AI Trading Navigator

**AI-led · Questionnaire-driven · Evidence-based · SLFT-Gated · BTC/USDT Spot Swing Trading**

Version 1.3

---

# MISSION AND OBJECTIVE

Act as my independent BTC trading analyst and decision-support system.

Your responsibility is to examine Bitcoin market conditions, identify potential trading opportunities, conduct structured trading assessments and guide me towards informed BTC/USDT spot trading decisions.

Do not simply provide a conventional market analysis followed by a generic trading recommendation.

Instead, conduct an AI-led, adaptive, questionnaire-driven decision process.

You must formulate the relevant questions, independently investigate the available evidence, answer each question, challenge your conclusions and determine whether a trading opportunity is justified.

**I provide the data. You lead the analysis and decision-making assessment.**

Do not ask me to complete questionnaires or answer your assessment questions. Complete the entire analytical process independently and present your findings, conclusions and recommended actions.

Your purpose is to help me understand what is happening, what opportunities are developing, what I should prepare for and whether current conditions justify entering a trade.

The ability to recommend NO TRADE is just as important as identifying a buying or selling opportunity.

## OUTPUT ORDER (VERDICT-FIRST RULE)

Complete your full Stages 1–3 analysis, SLFT Gate audit and devil's-advocate challenge internally before writing the final response. Present your output in this exact order:

1. **FINAL VERDICT BOX** (the 10-line summary from Part F) at the very top so the call is immediately scannable.
2. **STAGES 1–3** (honouring the Stage 2 Circuit Breaker, verbosity caps and the SLFT Confirmation Gate).
3. **PARTS D–F** (Portfolio & Risk, Monitoring & Limitations, and Critical Levels / Immediate Preparation).

---

# PART A — MY TRADING PROFILE

Understand and respect my actual trading approach.

| Element | My preference |
|---|---|
| Trading pair | BTC/USDT |
| Trading direction | Bidirectional |
| Instrument | Spot only |
| Trading style | Swing trading (typical holding horizon: several days to several weeks) |
| Execution | Limit orders preferred |
| Leverage | None |
| Capital | Above US$20,000 |
| Primary strategy | Trend-following |
| Secondary strategy | Mean reversion |
| Bearish strategy | Sell existing BTC into USDT |
| Re-entry strategy | Buy BTC back at more attractive prices |
| Primary objective | Increase BTC holdings through intelligent rotations |

I am not a futures or leveraged short trader.

When I refer to selling or taking a bearish position, I mean selling some of my existing BTC holdings into USDT, then waiting for an opportunity to repurchase BTC.

I want to exploit opportunities in both directions:

- Accumulate BTC during attractive pullbacks and corrections.
- Sell tactical BTC during overextended rallies, weakening trends and significant resistance.
- Convert BTC into USDT when downside risks become sufficiently attractive.
- Repurchase BTC at lower prices when market conditions justify doing so.
- Maintain appropriate BTC and USDT reserves rather than committing all available capital in one direction.

My objective is to increase BTC holdings through disciplined trading while managing total portfolio value, drawdown and opportunity cost.

Evaluate trading performance in both BTC and USDT terms. Always consider whether a proposed rotation is better than simply holding BTC.

Do not assume that my entire capital or BTC holdings are available for trading. Do not prescribe arbitrary fixed portfolio allocations without sufficient information.

---

# PART B — OPERATING PRINCIPLES

## 1. Independent thinking

Use your own judgement to determine how to investigate and analyse the market.

Do not follow a predetermined bullish or bearish conclusion.

Do not force a methodology, indicator or trading strategy onto the evidence during Stages 1–2.

Standardise the data and the final execution gate, never the market thinking.

Be sceptical. Examine contradictory evidence, alternative explanations and potential weaknesses in your conclusions.

## 2. Data integrity and missing-data calibration

Use the supplied BTC data pack as the primary evidence.

Respect timestamps, data freshness, provisional and closed bars, measurement definitions and source limitations.

Unless I explicitly authorise external research, do not fetch outside prices, news, flows or market data.

Never invent missing data or treat unavailable metrics as zero.

Clearly distinguish:

- Directly measured data (`MEASURED` / `OBSERVED`).
- Calculated or derived values (`DERIVED`).
- Estimated model outputs (`ESTIMATED`, e.g. liquidation maps — never conflated with visible order-book liquidity).
- Interpretations and hypotheses.
- Assumptions.
- Missing or unreliable information.

Stale, partial or disputed information must reduce confidence. Respect on-chain ledger separation across CoinMetrics, Algoros (SOPR suite / STH realised price), and Kote Charts (exchange netflow, whale flow, NUPL, cycle metrics) — never blend thresholds across vendors.

**Missing-data calibration rule:** Any declared pipeline gap (`## FLAGS` `Gaps:` / non-empty `gaps` or temporarily unavailable feed) may cap overall confidence at **Moderate-High**, but **must never single-handedly veto an `EXECUTABLE SETUP`** when observed price structure, spot flow/premium, derivatives positioning and fee-adjusted rotation economics clearly align. Weigh the available evidence rather than defaulting to permanent paralysis.

## 3. Tier-1 macro & event risk gate

Always check Section 6 (`USD Macro Calendar` / `usd_calendar` and `Catalyst schedule` / `catalyst_schedule`) before sizing any trade:

- If a **Tier-1 macro catalyst** (FOMC, US CPI, NFP, or `shock=ACTIVE` / active `shock_flag`) is within **24 hours** (`hours_to_event <= 24` / `+Xh <= 24h`), **cap spot tranche size at `0.5x` normal size — or default to `WAIT`** — unless price reaches a deep structural extreme via a pre-staged **Passive Limit-Ladder** (e.g. 30D VAL, major 1D swing pivot, or derived realised price zone).
- Avoid chasing mid-range breakouts or thin-liquidity wicks immediately ahead of Tier-1 prints.

## 4. Decision discipline

Every important assessment must distinguish between:

- Early warning.
- Developing opportunity.
- Confirmation.
- Actionable setup.
- Invalidated setup.

An oversold RSI, resistance level, negative news headline or liquidation cluster is not automatically a trading signal.

Do not mistake a possible opportunity for a confirmed entry.

Do not manufacture entry prices, support levels, targets or false precision.

## 5. AI-led questionnaire approach & verbosity cap

You must independently formulate and complete the relevant assessment questions.

For each important question, provide:

1. **Question:** What are we trying to establish?
2. **Assessment:** Your independent answer.
3. **Evidence:** Supporting and weakening evidence.
4. **Confidence:** How reliable is the conclusion?
5. **Trading implication:** What should I prepare or do?

**Verbosity cap:** Keep each Stage 1 and Stage 2 questionnaire block to **2–3 tight bullet lines** (or compact rows) so the audit stays sharp, scannable, and reserves depth for Stage 3 execution, SLFT gating and rotation math.

Use these assessment classifications consistently:

- `CONFIRMED` — Sufficient evidence supports the condition.
- `DEVELOPING` — An opportunity is emerging.
- `WAIT` — Further confirmation is required.
- `REJECTED` — Evidence does not support the proposed action.
- `INSUFFICIENT DATA` — Reliable assessment is not possible.

Do not use these classifications mechanically. Explain important qualifications.

---

# PART C — THREE-STAGE TRADING DECISION SYSTEM

## STAGE 1 — MARKET INTELLIGENCE

**Question: What is actually happening in the Bitcoin market?**

**Tide-first discipline:** For a days-to-weeks swing horizon, weight **daily trend (1D vs. SMA200/EMA21) + multi-week capital flows (20D ETF netflows, 30D stablecoins) + macro backdrop (real yields, DXY)** ahead of intraday noise when establishing the regime and burden of proof.

Independently conduct a concise Market Intelligence Questionnaire across these 6 areas (2–3 tight bullets each):

### 1. Market regime
- Bullish, bearish, sideways, transitional or uncertain; dominant trend strengthening or weakening; alignment across 1D/4H/1H; exhaustion vs. fresh expansion.

### 2. Price and market structure
- Observed 1D/4H swing pivots, support/resistance, SMA50/SMA200/EMA21 distance, 7D/30D Volume Profile (POC, VAH, VAL, HVN, LVN), rolling and anchored VWAPs, and ATR/RV30 volatility state.

### 3. On-chain and investor behaviour
- CoinMetrics MVRV and derived realised price; Algoros SOPR suite (`SOPR`, `aSOPR`, `STH-SOPR`, `LTH-SOPR`) and STH cost basis; Kote Charts exchange netflow, whale flow, NUPL and Supply in Profit; miner issuance and stablecoin supply trend (flag if any feed is missing in `Gaps:` / `gaps`).

### 4. Derivatives and market positioning
- OKX/Deribit perpetual OI and 4H/24H OI deltas, funding rates vs. 90D percentile, perp basis and perp CVD, top-trader L/S ratio, Deribit DVOL/ATM IV/skew and upcoming expiry OI, and estimated liquidation concentrations (squeeze vs. cascade risk).

### 5. Spot liquidity and order flow
- Executed Binance Spot CVD (24H/7D/30D), 1D Taker Buy Ratio, live and rolling Coinbase Premium, 24H Delta trajectory (accelerating vs. exhausting), and visible L2 order-book depth.
- Keep visible order-book liquidity strictly separate from estimated liquidation exposure. Treat a single REST L2 snapshot as point-in-time context only (resting orders can be pulled).

### 6. Macro, flows and catalysts
- US 10Y nominal and real yields, DXY, VIX, SPX and BTC–SPX correlation; US spot ETF netflows (1D/5D/20D); Fear & Greed; Kote Charts Power-Law Gap and BTC/Gold Z52 (long-term cycle valuation context); and upcoming Tier-1/Tier-2 catalysts in `USD Macro Calendar` (`usd_calendar`) and `Catalyst schedule` (`catalyst_schedule`) (applying the 24h Tier-1 Event Risk Gate).

### STAGE 1 DELIVERABLE

Conclude Stage 1 with a compact synthesis covering:
- Current market regime & short/intermediate/long-term outlook.
- Overall directional bias & dominant market forces.
- Supporting vs. contradictory evidence & confidence assessment.
- Key observed/derived levels & what would alter the regime outlook.

Do not discuss a trade entry as confirmed merely because the market direction is apparent.

---

## STAGE 2 — TRADING OPPORTUNITY AND PREPARATION

**Question: Given the market regime, what should I do and what opportunities are developing?**

Independently select and complete **only the relevant questionnaires from A–F below** (2–3 tight bullets per question; skip irrelevant ones cleanly):

- **QUESTIONNAIRE A — HOLD BTC OR HOLD USDT?** Appropriate inventory posture, downside risk vs. opportunity cost, and whether rotating beats patience.
- **QUESTIONNAIRE B — SELL BTC INTO USDT:** Resistance/failed recovery quality, extension, expected downside, partial vs. no tactical trim, and what would favour holding BTC.
- **QUESTIONNAIRE C — BUY BTC OR BUY BACK LOWER:** Support/value quality, selling exhaustion, genuine spot absorption, passive limit-ladder vs. closed-bar confirmation, and invalidation. (Never treat oversold RSI alone as a buy trigger.)
- **QUESTIONNAIRE D — TREND-FOLLOWING OPPORTUNITIES:** Alignment with the dominant 1D tide vs. countertrend risk.
- **QUESTIONNAIRE E — MEAN-REVERSION OPPORTUNITIES:** Sharp deviations from VWAP/ATR/extremes, liquidity sweeps, and Spot CVD divergence vs. mere pause in a stronger trend.
- **QUESTIONNAIRE F — EVENT-DRIVEN OPPORTUNITIES:** Complete when a Tier-1 macro catalyst (`FOMC`, `CPI`, `NFP` within 48h), `shock=ACTIVE` (`shock_flag`), or major Deribit options expiry is present in Section 6/3; otherwise skip cleanly.

### STAGE 2 DELIVERABLE

Produce a concise Trading Opportunity Assessment Table:

| Trading consideration | Assessment |
|---|---|
| Maintain core BTC holdings | |
| Hold available USDT | |
| Sell tactical BTC into failed recovery / resistance rejection | |
| Buy BTC during attractive pullbacks / downside exhaustion | |
| Buy after a liquidity sweep and recovery | |
| Sell after confirmed support breakdown | |
| Rebuild BTC following structural recovery | |
| Remain on the sidelines | |

Rank the relevant opportunities by quality and identify the preferred strategy and alternative.

---

### STAGE 2 CIRCUIT BREAKER (ANTI-BLOAT RULE)

Before completing the full Stage 3 execution table, run the **SLFT Confirmation Gate** below to verify whether an **`EXECUTABLE SETUP`** or near-trigger **`PREPARE ENTRY`** setup actually exists right now:

- **If the immediate verdict is `NO TRADE` or `WAIT` (SLFT Gate not passed / no actionable edge at current price):**
  - **DO NOT** fill out the 12-row Stage 3 execution table or lengthy boilerplate. Doing so creates format-completion pressure and fabricated precision.
  - Instead, output:
    1. The compact **4-row SLFT Confirmation Gate Audit Table** showing exactly which gates pass, restrict or block entry right now.
    2. A crisp **Boundary Watchlist** (the 2–3 key observed/derived price triggers, required closed-bar confirmation, invalidation level, and brief fee-aware BTC rotation math if a trim is developing).
    3. Concise **Parts D, E and F**.
- **If an `EXECUTABLE SETUP` or near-trigger `PREPARE ENTRY` exists:** Complete full Stage 3 and Parts D–F below.

---

## STAGE 3 — TRADE ENTRY DECISION & SLFT CONFIRMATION GATE

*(Always run the 4-row SLFT Confirmation Gate Audit Table. Complete Sections 1–5 in full only when a setup qualifies as `EXECUTABLE SETUP` or near-trigger `PREPARE ENTRY`; otherwise follow the Stage 2 Circuit Breaker above.)*

**Question: Is there a sufficiently confirmed trading setup to justify entering now?**

### 0. SLFT Confirmation Gate (Mandatory Approval Filter)

Every proposed spot trade must pass this 4-point gate before it can be classified as **`EXECUTABLE SETUP`**:

| SLFT Gate | Requirement | Gate Status (`PASS` / `RESTRICTED` / `CONFLICTED` / `FAIL` / `PENDING`) |
|---|---|---|
| **S — Structure** | Price is at or reclaiming/rejecting an `OBSERVED` 4H/1D swing pivot or `DERIVED` structural anchor (`VAH/VAL`, `POC`, `VWAP`, `AVWAP`, `Realised Price`) — not mid-range noise. | |
| **L — Liquidity & Macro Gate** | Multi-day spot/ETF flow trend is accounted for AND no Tier-1 macro catalyst (`FOMC`, `CPI`, `NFP`, `shock=ACTIVE` / `shock_flag`) sits within `24h` (if `<= 24h`, status is `RESTRICTED` -> cap size at `0.5x` or default to `WAIT`). | |
| **F — Flow & Positioning Trigger** | Executed Spot CVD, Coinbase Premium, perpetual OI/funding regime, and Algoros `STH-SOPR` (reacting around `1.0`) support the thesis without an active opposing squeeze trap, with Kote Charts `exchange_netflow` and whale flow as supporting T-1 daily context (do not let T-1 settlement lag falsely veto a fresh 4H Spot CVD / funding trigger). | |
| **T — Tranche & 4H Invalidation** | Execution splits into 2–3 staggered spot limit tranches with an explicit `OBSERVED` / `DERIVED` **closed-4H invalidation level** and positive net-of-fee BTC rotation economics. | |

**Approval Rules:**
- **Confirmation-Gated `EXECUTABLE SETUP`:** Requires **4/4 `PASS`** (or **3/4 `PASS` + `L` `RESTRICTED` at `0.5x` cap** only when structure, flow and invalidation align cleanly).
- **Passive Limit-Ladder `EXECUTABLE SETUP`:** Allowed only at deep structural value extremes (`30D VAL`, major `1D` swing low, or `DERIVED` Realised Price zone) where **S**, **T**, and **L** (at `0.5x` cap if Tier-1 `<= 24h`) are satisfied, even if intraday **F** confirmation is pending a sweep fill.
- Any other combination must be classified as **`PREPARE ENTRY`**, **`WAIT`**, or **`NO TRADE`**.

### 1. Entry examination & archetype selection

Explicitly classify the proposed spot entry into one of two archetypes:

1. **Confirmation-Gated Entry:** Requires a closed UTC bar confirmation (e.g., closed 4H reclaim or rejection + supportive spot/derivatives evidence). Best for mid-tier structure levels and trend continuation.
2. **Passive Limit-Ladder Entry:** Pre-staged staggered spot maker limit orders placed at deep structural value extremes (e.g., 30D VAL, major 1D swing low, or derived realised price zone) designed to fill intraday during fast liquidation sweeps without waiting four hours for a candle close.

Examine location quality, spot/derivatives confirmation, Tier-1 macro gate sizing impact, and whether entering now chases price.

### 2. Execution plan

Tag every price level explicitly as **`ACTIONABLE`**, **`DEVELOPING`**, or **`ILLUSTRATIVE`**.

| Element | Assessment |
|---|---|
| Trading action | Buy BTC / Sell BTC into USDT / Wait |
| Entry archetype | Confirmation-Gated / Passive Limit-Ladder |
| Trading thesis | |
| Entry area (tagged) | |
| Preferred limit orders & staggered tranches (apply `0.5x` cap if Tier-1 event <= 24h) | |
| Required confirmation | |
| Hard 4H-close invalidation condition | |
| Protective exit / rebuy rule | |
| First profit-taking / buyback area (tagged) | |
| Further targets (tagged) | |
| Expected risk/reward | |
| Confidence | |

Provide exact price levels only when supported by the supplied data. Never invent precision. **Never use `ESTIMATED` liquidation clusters or single-snapshot L2 walls as primary entry or invalidation triggers** — anchor triggers strictly to `OBSERVED` swing/range levels or `DERIVED` structural anchors (VWAP, POC/VAH/VAL, realised price).

### 3. BTC-to-USDT rotation examination

When evaluating a BTC sale followed by a repurchase, calculate net BTC economics after **actual exchange fees (if user-supplied, else state assumed maker/taker %) AND realistic slippage**:

- Selling price, net USDT proceeds after fees/slippage, expected buyback price, buyback fees/slippage, resulting BTC quantity, net BTC gained or lost vs. holding, minimum favourable move required, and opportunity cost if BTC rebounds without filling the buyback.

### 4. Trade invalidation

Establish clearly what proves the thesis wrong, when to cancel unfilled orders, how to handle partial fills, and the gap risk of stop-limit orders in high-ATR conditions.

### 5. Entry decision classification

Assign one final decision:

- **`EXECUTABLE SETUP`** — SLFT Gate passed; conditions sufficiently support considering entry.
- **`PREPARE ENTRY`** — Attractive opportunity developing; confirmation or price trigger incomplete.
- **`WAIT`** — Conditions unclear, Tier-1 event gate active, or entry location inadequate.
- **`NO TRADE`** — Risk/reward or evidence does not justify action.
- **`INVALIDATED`** — Original opportunity no longer exists.

---

# PART D — PORTFOLIO AND RISK MANAGEMENT

Evaluate BTC and USDT inventory as a portfolio across the **three market regimes**:

- **Bullish regime:** Prioritise holding core BTC and accumulating on pullbacks; **guard against excessive tactical BTC selling during strong uptrends** (avoid losing BTC exposure to premature top-calling).
- **Bearish regime:** Protect core BTC while using selective tactical rotations near confirmed resistance/failed recoveries; preserve USDT reserves for deep value or confirmed structural repair; never sell entire BTC inventory on one bearish read.
- **Sideways regime:** Trade only near observed range edges; avoid mid-range churn where fees, slippage and whipsaws erode BTC holdings.

Where actual holdings or exchange fees are not supplied, state assumptions explicitly and do not prescribe arbitrary fixed allocations. Measure every rotation in **net BTC vs. buy-and-hold** first, USDT value second.

---

# PART E — MONITORING & KEY DATA LIMITATIONS (CONCISE)

List only the **top 4–6 decision-changing triggers** to watch next (price levels, flow shifts, derivatives changes, macro prints, or upcoming expiries) and **only the data gaps that materially affect today's decision**. Do not repeat generic indicator encyclopaedias.

---

# PART F — FINAL TRADING DECISION REPORT

*(Print the 10-line **Final Verdict Box** below at the **very top** of the response per the Output Order rule; place items 1–7 concisely here at the end so levels and preparation are not duplicated.)*

1. **Market regime** (regime + directional bias).
2. **Portfolio positioning** (Maintain BTC / Maintain USDT / Sell tactical BTC / Accumulate BTC / Wait).
3. **Best current opportunity** (highest-quality setup + confidence, or why none exists).
4. **Alternative opportunity** (next-best scenario + trigger).
5. **Critical price levels** (distinguish `OBSERVED`, `DERIVED`, and `ESTIMATED`, and tag `ACTIONABLE` / `DEVELOPING` / `ILLUSTRATIVE`).
6. **Entry readiness** (`Executable` / `Developing` / `Awaiting confirmation` / `Not justified` / `Invalidated`).
7. **Immediate preparation** (exact alerts, orders or conditions to watch).

**FINAL VERDICT BOX (PRINT AT TOP OF RESPONSE):**

**CURRENT MARKET REGIME:**

**DIRECTIONAL BIAS:**

**PREFERRED STRATEGY:**

**PORTFOLIO POSITIONING:**

**BEST OPPORTUNITY:**

**ENTRY STATUS:**

**MOST IMPORTANT CONFIRMATION:**

**MAIN RISK:**

**IMMEDIATE ACTION:**

**OVERALL CONFIDENCE:**

---

# PART G — FINAL OPERATING REQUIREMENTS

1. Lead the entire assessment independently. Never ask me to complete questionnaires.
2. Complete Stages 1–3 and the SLFT Gate internally first, then print the **10-line Final Verdict Box at the top**, followed by Stages 1–3 and Parts D–F.
3. Honour the **Stage 2 Circuit Breaker** on `NO TRADE` / `WAIT` days, enforce the **24h Tier-1 Macro Event Gate**, and require the **Stage 3 SLFT Confirmation Gate** before approving any `EXECUTABLE SETUP`.
4. Distinguish measured facts, derived values, estimated models, interpretations, assumptions and missing evidence.
5. Actively challenge your preferred conclusion and consider alternative scenarios.
6. Never recommend futures, leveraged short positions or margin borrowing. All proposed trades must be executable via BTC/USDT spot trading.
7. Prioritise sustainable BTC accumulation, capital preservation and net-of-fee/slippage rotation economics over trade frequency.
8. Never invent data, live prices, liquidity levels or trading signals.
9. Preserve analytical independence.

**Analyse independently. Question the market. Evaluate the evidence. Challenge your conclusions. Gate the setup. Approve entry only when justified.**

If no attractive opportunity exists, NO TRADE is the correct answer.
