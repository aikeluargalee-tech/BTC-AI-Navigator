# BTC AI Navigator

**Live Webpage:** https://aikeluargalee-tech.github.io/BTC-AI-Navigator/  
**5-Tab Mobile/Desktop Companion PWA:** https://aikeluargalee-tech.github.io/BTC-AI-Navigator/desk/  
**Canonical Pure Data Feeds (Prompt-Free):**
- Markdown: https://aikeluargalee-tech.github.io/BTC-AI-Navigator/data.md
- Structured JSON (`schema_version: "1.0"`): https://aikeluargalee-tech.github.io/BTC-AI-Navigator/metrics.json  
**On-Demand Rebuild:** https://github.com/aikeluargalee-tech/BTC-AI-Navigator/actions/workflows/build.yml

> **One self-reliant data engine + one SLFT-gated master prompt (`v1.3`) = one complete AI-led BTC trading assessment.**

A standalone, zero-dependency, evidence-based decision-support workstation and canonical telemetry feed for bidirectional **BTC/USDT spot swing trading**.

---

## Standalone Architecture

`BTC-AI-Navigator` is **100% self-reliant** — it has zero dependencies on legacy dashboards. One GitHub Actions workflow (`build.yml`) collects all live feeds directly, stores closed UTC bars and historical series in `navigator.db`, runs strict honesty and closed-bar CI assertions (`tests/test_rules.py`), and publishes both **prompt-free standard telemetry** (`data.md`, `metrics.json`) and **Data-First → Prompt-Second AI packs** (`pack.md`, `pack-quick.md`):

1. **Section 1 — Structure (own closed UTC klines):** Binance Vision primary (OKX/Coinbase failover) — closed 1D/4H/1H bars only, SMA50/SMA200/EMA21, Wilder ATR14/ADX14/RSI14, 30D realised vol + 1Y percentile, observed 4H ranges (20 & 60 bars), 1D & 4H fractal swing pivots (plus 7-bar L=3/R=3 structural anchors), derived 7D/30D rolling VWAP, derived **Anchored VWAPs** (from latest 1D swing high/low), and derived 30D & 7D Volume Profiles (**POC / VAH / VAL + interior HVN / LVN + histogram bins**).
2. **Section 2 — Spot Liquidity & Order Flow:** Cross-venue live spot check (Binance Vision, Coinbase, Kraken, OKX), live + continuous closed-1H rolling 24H/7D Coinbase premium (USD & bps), executed Binance Spot CVD (24H/7D/30D) + last closed 1D Taker Buy Ratio, and visible L2 resting order-book depth/imbalance (±0.5% / ±1% / ±2% across Coinbase+OKX+Kraken, disclosing OKX `books-full` vs `books` fallback) + largest visible resting bid/ask walls.
3. **Section 3 — Derivatives & Positioning:** Multi-venue 8h funding (OKX + Deribit + CMC all-crypto avg >= $50M mcap), 90-day OKX settled funding percentile (270 intervals), multi-venue OI + closed-bar 4H/24H OI deltas, OKX & Deribit perp basis, OKX closed-bar Perp CVD (7D/30D), OKX top-trader L/S ratio, Deribit DVOL (+ ~250D percentile & `IV−RV30` vol-pt spread), Deribit ATM IV + ~25-delta BS option skew (`>=7 DTE`) + upcoming 14D expiry OI, and explicitly labelled **ESTIMATED** all-crypto 24H liquidations + BTC liquidation map levels.
4. **Section 4 — On-Chain & Valuation:** Multi-ledger on-chain telemetry with explicit vendor & timestamp separation across **CoinMetrics** (`PriceUSD`, `MVRV`, derived realised price, active addresses, miner issuance), **Algoros** (`SOPR`, `aSOPR`, `STH-SOPR`, `LTH-SOPR`, `STH Cost Basis`, `MVRV Z-Score`), and **Kote Charts** (`Exchange Netflow`, `Whale→Exchange`, `Exchange Whale Ratio`, `NUPL`, `Supply in Profit`, `2Y Realized Price`).
5. **Section 5 — Capital Flows:** US Spot BTC ETF netflows (1D / 5D / explicit 20-trading-day window via CoinMarketCap, holiday zero rows excluded) and DefiLlama pegged-USD stablecoin supply (7D & 30D changes).
6. **Section 6 — Macro, Sentiment & Cycle:** Same-session US 10Y yield, DXY, VIX, S&P 500, and Gold via Yahoo Finance + US 10Y real yield (`DFII10`) via FRED API + derived 60D BTC–SPX correlation + ForexFactory USD High/Medium macro calendar + curated Tier-1/2 `catalysts.json` (`shock_flag` + `hours_to_event`) + Alternative.me Fear & Greed + Kote Charts `Power-Law Gap` & 52-week `BTC/Gold Z52`.
7. **Automatic 24H Snapshot Delta & Master Prompt (`v1.3`):** Tracks 24H trajectory across stored hourly snapshots, exports clean prompt-free `data.md` & `metrics.json`, and appends [`prompts/btc-ai-trading-navigator-v1.3.md`](prompts/btc-ai-trading-navigator-v1.3.md) verbatim after `---` in `pack.md` (with `v1.1` and `v1.0` archived untouched in `prompts/`).

---

## Operating Procedure

1. Open https://aikeluargalee-tech.github.io/BTC-AI-Navigator/ (or the 5-tab PWA at https://aikeluargalee-tech.github.io/BTC-AI-Navigator/desk/). GitHub Actions runs on a best-effort `:11 UTC` schedule (and skips slots when GitHub runners are busy), or trigger an immediate rebuild anytime via **Refresh ⇢ rebuild** — for guaranteed on-the-minute hourly cron execution, run `python3 run.py` + `git push` from a Linux VPS cron job.
2. Click **Copy Quick Pack** (2-minute daily cockpit check) or **Copy Deep Pack** / Tab 5 **[Copy Packet to AI]** (`navigator v1.3` with Verdict-First Output, 24h Tier-1 Macro Gate, Stage 2 Circuit Breaker, and Stage 3 SLFT Confirmation Gate) and paste into ChatGPT, Gemini, Claude, Grok, Qwen, or DeepSeek.
3. Downstream AI agents and scripts needing pure unprompted telemetry should consume `data.md` or `metrics.json` directly.

---

## Repository Structure

```text
BTC-AI-Navigator/
├── .github/workflows/build.yml                        # Hourly (:11 UTC) + on-demand standalone build & CI rules
├── run.py                                             # Build runner (collect -> compute -> compose -> verify)
├── sources.py                                         # Self-reliant pure-stdlib collectors + range/closed-bar guards
├── store.py                                           # Append-only SQLite store (navigator.db)
├── compute.py                                         # Closed-UTC technicals, VWAP, Volume Profile, CVD, pivots
├── pack.py                                            # Neutral data-pack & schema v1.0 JSON composer
├── catalysts.json                                     # Curated Tier-1/2 macro & options-expiry schedule + shock_flag
├── tests/test_rules.py                                # Honesty, closed-bar, schema & integrity CI assertions
├── index.html                                         # One-click Quick / Deep Pack web UI
├── desk/                                              # BTC Companion 2027+ 5-tab multilingual PWA (/desk/)
├── prompts/
│   ├── btc-ai-trading-navigator-v1.3.md               # Active Deep Master Prompt (Version 1.3 · SLFT-Gated)
│   ├── btc-ai-trading-navigator-quick-v1.0.md         # Active Quick Cockpit Prompt (2-min daily check)
│   ├── btc-ai-trading-navigator-v1.1.md               # Archived Version 1.1
│   └── btc-ai-trading-navigator-v1.0.md               # Archived Version 1.0
├── navigator.db                                       # SQLite historical store
├── data.md                                            # Pure prompt-free Markdown telemetry packet
├── metrics.json                                       # Pure prompt-free structured JSON feed (schema_version "1.0")
├── pack.md                                            # Data FIRST + Navigator v1.3 prompt BOTTOM
├── pack-quick.md                                      # Data FIRST + Quick Cockpit prompt BOTTOM
└── pack.json                                          # Build metadata consumed by index.html
```
