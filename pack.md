# PACK 120 · built 2026-12-25 13:37:08 UTC / 2026-12-25 21:37:08 SGT · navigator v1.3 · PARTIAL

## SOURCES
- structure 2026-12-25 12:00:00 UTC / 2026-12-25 20:00:00 SGT OK · spot_flow 2026-12-25 13:36:55 UTC / 2026-12-25 21:36:55 SGT OK · derivs 2026-12-25 13:36:56 UTC / 2026-12-25 21:36:56 SGT OK · onchain 2026-12-24 00:00:00 UTC / 2026-12-24 08:00:00 SGT OK · flows 2026-12-24 00:00:00 UTC / 2026-12-24 08:00:00 SGT OK · macro 2026-12-22 00:00:00 UTC / 2026-12-22 08:00:00 SGT OK · kote 2026-12-24 00:00:00 UTC / 2026-12-24 08:00:00 SGT OK

## FLAGS
- Every kline-derived indicator uses CLOSED UTC bars only (forming candles excluded); live spot tickers, L2 books, DVOL, and Algoros SOPR reflect current-session snapshots
- Derived values say DERIVED; estimated liquidation figures say ESTIMATED and are strictly separate from visible L2 order books
- SOPR suite uses Algoros single-ledger daily node; exchange netflow and Kote cycle/on-chain metrics use Kote Charts (independent closed-UTC-day ledger)
- Gaps: none
- Operating state: OBSERVATORY_ONLY (EAC=OBSERVATORY_ONLY) · CCAM coverage: 1H=ANOMALY_FLAGGED · 4H=NORMAL · 1D=ANOMALY_FLAGGED
- Status reasons: CALENDAR_WEEKEND_ROLLOVER(macro)

## PACK SNAPSHOT DELTA (21.8h window) · trajectory vs. prior stored pack
- vs. stored pack 21.8h ago (2026-12-24 15:47:38 UTC / 2026-12-24 23:47:38 SGT): spot +0.86% · CB prem -2.0 → -4.7 bps · 24H Spot CVD +319 → +2,154 BTC · OKX funding +0.0100% → +0.0027% · OKX OI +1,152 BTC · DVOL -3.74 pts · wing skew +2.9 pts · L2 ±1% imb +13.2% → -5.8%

## 1 STRUCTURE · own closed UTC klines · 1D / 4H / 1H
- Primary closed-bar venue: binance BTCUSDT (stored: 472 1D / 438 4H / 1303 1H bars)
- Last closed 1D close: $49,212.94 · bar 2026-12-24 00:00:00 UTC / 2026-12-24 08:00:00 SGT
- SMA50 / SMA200 / EMA21 (1D): $57,196.63 / $68,568.71 / $48,762.95
- Distance to SMA200 / EMA21 (1D close): -28.23% / +0.92% · live spot: -27.60% / +1.80%
- ATR14 (1D): $2,933.01 (5.96% of close) · ADX14 (1D): 37.8 · RSI14 (1D): 47.3
- Realised vol 30d (1D closes): 89.8% (100.0/100 of 1y)
- Momentum (DERIVED closed 1D/1W): 1D MACD(12,26,9) -2,762.3 / sig -3,829.2 / hist +1,066.9 · 1W (66w): RSI14 27.1 · MACD hist -3,536.3
- Stored-window drawdown (472d 1D bars): -61.00% vs peak $126,200 (2025-10-06) · trough since peak $40,833 (2026-12-05)
- Last closed 1D spot volume: 30,220 BTC (112% of prior 9D SMA 26,967 BTC)
- Observed 1D swing pivots (2-bar closed fractal): highs [$51,100 (2026-12-09), $48,745 (2026-12-13), $47,478 (2026-12-19)] · lows [$45,649 (2026-12-11), $42,507 (2026-12-16), $44,468 (2026-12-21)]
- 7-bar 1D fractal levels (L=3/R=3, 120d lookback): upper $51,100.24 (2026-12-09) · lower $42,507.00 (2026-12-16) · 45d structural floor $40,832.87 (2026-12-05)
- Last closed 4H close: $50,343.18 (bar 2026-12-25 08:00:00 UTC / 2026-12-25 16:00:00 SGT) · ATR14 $1,027.79 · ADX14 37.3 · RSI14 69.0
- Observed 4H range (20 closed bars): $44,640.09 – $50,704.68 · close pos 94% · live spot pos 82%
- Observed 4H range (60 closed bars / 10d): $42,507.00 – $50,704.68 · close pos 96% · live spot pos 87%
- Observed 4H swing pivots (last 60 closed bars): highs [$45,917, $49,588, $49,965] · lows [$46,148, $44,468, $46,133]
- Last closed 1H close: $50,273.54 (bar 2026-12-25 12:00:00 UTC / 2026-12-25 20:00:00 SGT) · ATR14 $444.74
- Rolling VWAP (DERIVED from closed 1H bars): 7D $47,001.87 (+6.96%) · 30D $49,221.32 (+2.14%)
- Anchored VWAP (DERIVED from exact closed 1H extremum): from 1D swing high $47,478 (2026-12-19 08:00Z) $47,199.21 (+6.51%) · from 1D swing low $44,468 (2026-12-21 20:00Z) $47,610.94 (+5.59%)
- Volume Profile 30D (DERIVED from 720 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $46,850 · VAH $51,100 · VAL $42,000
- Volume Profile 30D interior nodes (DERIVED, $100 bins): HVN [$45,050, $59,550] · LVN [$49,050, $50,050]
- Volume Profile 7D (DERIVED from 168 closed 1H bars, $100 bins, 70% VA; hourly-bin approx): POC $47,150 · VAH $48,000 · VAL $44,600
- Volume Profile 7D interior nodes (DERIVED, $100 bins): HVN [$45,250, $49,450] · LVN [$46,150]
- Volume Profile 24H (DERIVED hourly-bin approx, 24/24h closed 1H, $100 bins, 70% VA): POC $49,450 · VAH $50,500 · VAL $49,000
- POC Migration (24h rolling shift, DERIVED hourly-bin approx): 24H +$2,300 (+23 bins) · 7D $0 (+0 bins) · 30D $0 (+0 bins)
- Anchored Volume Profiles (DERIVED hourly-bin approx): swing_high_1d (149h, 100% cov): POC $47,150 / VA $44,700-$48,300 · swing_low_1d (89h, 100% cov): POC $47,150 / VA $46,600-$50,300
- Spot-Relative S/R Zones (DERIVED closed 1h/4h/1d/1w, width $111): above [$49,965 (0.7%, 2src, crossing), $50,500 (1.7%, 1src, untested)] · inside [none] · below [$49,588 (0.1%, 2src, crossing), $49,450 (0.4%, 1src, untested)]
- VP <-> S/R Confluence (<= $100, hourly-bin approx): VP24H POC $49,450 (below, overlap) · VP7D HVN $49,450 (below, overlap) · VP30D LVN $50,050 (above, near) · VP30D LVN $49,050 (below, near)
- Priority Zone Test Evidence (closed 1H windows in JSON): above:$49,965-$49,965(crossing,7b) · below:$49,588-$49,588(crossing,9b)

## 2 SPOT LIQUIDITY & ORDER FLOW · executed volume + live L2 books
- Live spot venues (AGREE, spread 0.07% @ 2026-12-25 13:36:55 UTC / 2026-12-25 21:36:55 SGT): binance $49,641.62 · coinbase $49,618.23 · kraken $49,622.90 · okx $49,650.50
- Coinbase premium (Coinbase USD vs binance USDT, live): -23.39 USD (-4.71 bps)
- Coinbase premium rolling (DERIVED continuous closed 1H klines): 24H avg -6.31 bps (24/24h closed 1H) · 7D avg -9.64 bps (167/168h closed 1H)
- Executed Spot CVD (MEASURED Binance BTCUSDT closed UTC bars): 1H -77 BTC · 4H +128 BTC · 24H +2,154 BTC · 7D +2,368 BTC · 30D -4,046 BTC
- Last closed 1D Spot Taker Buy Ratio (Binance): 52.37% (net +1,431 BTC on 2026-12-24)
- Visible L2 Order-Book Depth (coinbase+okx+kraken+binance [okx:books-full] REST snapshot — visible resting book only): ±0.5%: bid 613 vs ask 600 BTC (imbalance +1.1%) | ±1.0%: bid 746 vs ask 838 BTC (imbalance -5.8%) | ±2.0%: bid 981 vs ask 1,059 BTC (imbalance -3.8%)
- Largest visible resting levels within ±3%: bid $48,502 (20.0 BTC on binance) · ask $50,777 (151.6 BTC on binance)

## 3 DERIVATIVES & POSITIONING · OKX + Deribit + CMC + CoinGlass
- Funding rate (8h): OKX +0.0027% forecast (ann +3.0%, last settled -0.0022%) · Deribit +0.0063% (ann +6.9%) · CoinGlass BTC-only avg +0.0050% (ann +5.4%) · CMC all-crypto avg (mcap >= $50M) +0.0051%
- OKX funding percentile: 38.1/100 (270 settled 8h intervals = 90.0 days)
- Perpetual Open Interest: OKX 35,251 BTC ($1.75B) · Deribit 14,411 BTC ($715.12M)
- Global BTC Futures OI (CoinGlass all-venues): $39.10B (24H +1.39% · OI/MCap 1Y pctl 97.0 · Fut/Spot vol 10.94x)
- Global 24H Venue Netflow (CoinGlass BTC): Spot +$547.7M · Futures -$125.3M · Taker Buy 49.9%
- OKX OI change (settled 4H marks): 4H +1,041 BTC (+3.05%) · 24H +1,845 BTC (+5.54%)
- Perp basis: OKX perp vs OKX spot -0.063% (perp $49,618.50) · Deribit perp vs index +0.017%
- Perp CVD (MEASURED OKX BTC-USDT-SWAP closed 1H/1D bars): 1H -368 BTC · 4H +537 BTC · 24H +3,548 BTC · 7D +6,388 BTC · 30D -21,784 BTC
- OKX top-trader L/S account ratio (4H): 1.22 (55.0% long accounts)
- Deribit DVOL (30d implied vol [current-day snapshot @ 2026-12-25 13:36 UTC]): 59.74% (91.2/100 of 251d) · IV−RV30 spread (DVOL − RV30d) -30.01 vol pts
- Deribit options (8JAN27 · 13.8 DTE, >=7 DTE target): ATM IV 56.2% · 25d approx skew (P $46,000 [OI 158] − C $54,000 [OI 7]): +7.1 vol pts · total option OI 302,100 contracts
- Deribit options positioning (DERIVED from live book summary): Put/Call OI ratio 0.772 · max pain $47,000 (8JAN27)
- Upcoming Deribit option expiries (next 14D OI contracts): 26DEC26 (0.8d): 1,839 · 1JAN27 (6.8d): 14,061 · 8JAN27 (13.8d): 4,319 | largest overall: 26MAR27 (90.8d, 90,819 contracts)
- Per-expiry Deribit summary (target vs largest kept separate): 26DEC26(0.8d): OI 1,839, P/C 0.64, MP $48,000 · 1JAN27(6.8d): OI 14,061, P/C 1.24, MP $46,000 · 8JAN27(13.8d): OI 4,319, P/C 0.46, MP $47,000 · 26MAR27(90.8d): OI 90,819, P/C 0.58, MP $55,000
- BTC-Only Liquidations 24H (CoinGlass all-venues): $266.2M (longs $74.3M / 28% · shorts $191.8M)
- All-Crypto Liquidations 24H (ESTIMATED CMC market-wide, NOT BTC-only): $457.4M (longs $147.7M / 32% · shorts $309.7M · 24H +127.0%)
- Liquidation map key levels (ESTIMATED model, NOT order-book liquidity): 24H shorts cluster ~$52,223 · 24H longs cluster ~$48,432 · 7D magnet ~$41,008 · 50.7% above spot

## 4 ON-CHAIN & VALUATION · CoinMetrics + Algoros + Kote
- Price (CoinMetrics 1D, as of 2026-12-24): $49,214.60 · 30d -17.7%
- MVRV (CoinMetrics, as of 2026-12-24): 0.995 · 30d -11.6%
- Realised price: $49,447.73 (DERIVED: 2026-12-24 CoinMetrics close $49,214.60 / MVRV 0.9953 — realised cap itself is not in free tier)
- Live spot / derived realised: 1.00x (+0.39%) (vs 2026-12-24 derived realised $49,447.73)
- Active addresses: 629,916 · 30d -7.4%
- Issuance to miners (USD): $19.2M · 30d -27.5%
- SOPR suite (Algoros own-node current-day snapshot, single ledger, as of 2026-12-25 12:52 UTC): SOPR 0.990 · aSOPR 0.976 · STH-SOPR 1.002 · LTH-SOPR 0.618
- STH Cost Basis / Realized Price (Algoros current-day snapshot, as of 2026-12-25 12:52 UTC): $57,110 (live spot -13.1% vs basis)
- MVRV Z-Score (Algoros current-day snapshot, as of 2026-12-25 12:52 UTC): -0.01
- Exchange netflow (Kote Charts closed UTC, as of 2026-12-24): -13,409.67 BTC · 7D sum -138,112.68 BTC
- Exchange whale flow (Kote Charts closed UTC): Whale→Exchange 18,290.51 BTC (2026-12-24) · Whale Ratio 0.265 (2026-12-24)
- Holder valuation (Kote Charts): NUPL -0.007 (2026-12-24) · Supply in Profit 54.6% (2026-12-25) · 2Y Realized Price $73,567 (2026-12-24)
- History in store: 423 daily rows (CoinMetrics settles ~T-1 day)

## 5 CAPITAL FLOWS · US Spot ETFs + Stablecoins
- US Spot BTC ETF Netflow (MEASURED CMC daily settled, excludes MSBT): 1D +$281.7M (as of 2026-12-24) · 5D +$75.6M · 20D -$2.4B (20 trading days: 2026-11-27 to 2026-12-24, $0 holiday rows excluded)
- Stablecoin supply (pegged USD, DefiLlama daily): $279.18B (as of 2026-12-25) · 7D -0.49% (-$1.36B) · 30D -1.02% (-$2.89B)

## 6 MACRO · Yahoo Finance (market-session) + FRED (real yield)
- US 10Y yield (Yahoo, as of 2026-12-24): 5.03% · 5d +1.15%
- US 10Y real yield (DFII10) (FRED, as of 2026-12-22): 2.86% · 5d +3.25%
- US Dollar Index (DXY) (Yahoo, as of 2026-12-24): 106.06 · 5d +0.01%
- VIX (Yahoo, as of 2026-12-24): 14.82 · 5d -27.28%
- S&P 500 (Yahoo, as of 2026-12-24): 7,430.93 · 5d +3.26%
- Liquidity & Credit (FRED): US Net Liq $5,899.2B (DERIVED: WALCL−TGA−RRP) · WALCL $6,749.7B (2026-12-16) · TGA $849.7B (2026-12-16) · RRP $0.8B (2026-12-24) · ECB DFR 2.75% (2026-12-23) · HY OAS 3.55% (2026-12-23)
- Fed Policy & Inflation (FRED published actuals, no consensus): Fed target 4.00-4.25% (2026-12-25) · CPI YoY 3.73% (prior 4.08%, 2026-11-01) · Core PCE YoY 3.41% (2026-11-01)
- BTC–SPX correlation (60d closed daily returns, DERIVED): +0.50
- USD Macro Calendar (ForexFactory, WEEKEND_ROLLOVER): ending week complete; ForexFactory nextweek feed unavailable (404)
- Catalyst schedule (curated local Tier 1/2, shock=OFF): US Non-Farm Payrolls (Dec 2026) (T1, 2027-01-08, +335.9h) · US CPI (Dec 2026) (T1, 2027-01-13, +455.9h) · FOMC Rate Decision (T1, 2027-01-27, +797.4h)
- Crypto Fear & Greed Index (Alternative.me daily, as of 2026-12-25): 15/100 (Extreme Fear)
- Power-Law Cycle & BTC/Gold Z52: Power-Law Gap -63.92% (Kote Charts, 2026-12-24) · BTC/Gold Z52 -1.25 (Kote Charts, 2026-12-24)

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
- Mempool backlog (mempool.space): 79,501 txs · 35.97 vMB · total fees 0.0607 BTC
- Mining & difficulty (mempool.space): hashrate 842.9 EH/s (30d -22.28%) · epoch 88.2% · est retarget -6.81% · 237 blocks left · avg block 644s
- Tip canary (L13, mempool.space vs blockstream.info): 981555 vs 981555 · MATCH

## 9 INTRADAY RISK, CCAM/EAC & MARKET CONDITIONS · F1–F11
- Rolling 24H Binance BTCUSDT (rolling_24h_live_ticker): $48,155.23 – $50,704.68 (chg +2.30% · vol 35,099.4 BTC)
- Matched Window Summary (Binance spot / OKX perp): 15m: px -0.18% / sCVD -18 / pCVD -52 | 1h: px -0.14% / sCVD -77 / pCVD -368 | 4h: px +0.41% / sCVD +128 / pCVD +537 | 24h: px +3.65% / sCVD +2,154 / pCVD +3,548
- Candle-Close Anomaly Monitor (CCAM 6m/24m/144m): 1H=ANOMALY_FLAGGED · 4H=NORMAL · 1D=ANOMALY_FLAGGED · EAC=OBSERVATORY_ONLY
- USDT/USD Peg Canary (OK): coinbase $0.99942 (-5.8 bps) · kraken $0.99940 (-6.0 bps)
- Latest RSS Headlines (event time unknown; pub time in JSON): [Cointelegraph] Coinbase confirms exploit on Christmas, says user funds safe | [CryptoSlate] Michael Saylor’s Bitcoin security prediction faces a billion-dollar questio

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
