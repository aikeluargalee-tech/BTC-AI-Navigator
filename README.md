# BTC AI Navigator

**Live Webpage:** https://aikeluargalee-tech.github.io/BTC-AI-Navigator/  
**On-Demand Rebuild:** https://github.com/aikeluargalee-tech/BTC-AI-Navigator/actions/workflows/build.yml

> **One self-reliant data engine + one fixed master prompt = one complete AI-led BTC trading assessment.**

A standalone, zero-dependency, evidence-based decision-support workstation for bidirectional **BTC/USDT spot swing trading**.

---

## Standalone Architecture

`BTC-AI-Navigator` is **100% self-reliant** — it has zero dependencies on any external repos (`btc-monocle`, `btc-hermit`, `Metric33`, etc.). One GitHub Actions workflow (`build.yml`) collects all live feeds directly, stores closed UTC bars and historical series in `navigator.db`, runs strict honesty checks (`tests/test_rules.py`), and publishes `pack.md` + `pack.json` in **Data-First → Prompt-Second** order:

1. **Section 1 — Structure (own closed UTC klines):** Binance Vision primary (OKX/Coinbase failover) — closed 1D/4H/1H bars only, SMA50/SMA200/EMA21, Wilder ATR14/ADX14/RSI14, 30D realised vol + 1Y percentile, observed 4H ranges (20 & 60 bars), 1D & 4H fractal swing pivots, derived 7D/30D rolling VWAP, derived **Anchored VWAPs** (from latest 1D swing high/low), and derived 30D Volume Profile (**POC / VAH / VAL + interior HVN / LVN**).
2. **Section 2 — Spot Liquidity & Order Flow:** Cross-venue live spot check (Binance Vision, Coinbase, Kraken, OKX), live + rolling 24H/7D Coinbase premium (USD & bps), executed Spot CVD (24H/7D/30D) + last closed 1D Taker Buy Ratio, and visible L2 resting order-book depth/imbalance (±0.5% / ±1% / ±2%) + largest visible resting bid/ask walls.
3. **Section 3 — Derivatives & Positioning:** Multi-venue 8h funding (OKX + Deribit + CMC market avg), ~93-day OKX funding percentile (~279+ samples), multi-venue OI + 4H/24H OI deltas, OKX & Deribit perp basis, OKX Perp CVD (7D/30D), OKX top-trader L/S ratio, Deribit DVOL (+ 251D percentile & variance premium), Deribit ATM IV + wing IV spread (`>=7 DTE`) + upcoming 14D expiry OI, and explicitly labelled **ESTIMATED** 24H liquidations + liquidation map levels.
4. **Section 4 — On-Chain & Valuation:** CoinMetrics daily MVRV, derived realised price (`close / MVRV`), active addresses, miner issuance — with paid-only real-time SOPR and exchange netflow transparently declared `UNAVAILABLE`.
5. **Section 5 — Capital Flows:** US Spot BTC ETF netflows (1D / 5D / 20D settled via CoinMarketCap) and DefiLlama pegged-USD stablecoin supply (instant 7D & 30D changes).
6. **Section 6 — Macro:** Same-day / latest market-session US 10Y yield, DXY, VIX, and S&P 500 via Yahoo Finance + US 10Y real yield (`DFII10`) via FRED API + derived 60D BTC–SPX correlation.
7. **Automatic 24H Snapshot Delta & Master Prompt (Bottom):** Tracks 24H trajectory across stored hourly snapshots and appends [`prompts/btc-ai-trading-navigator-v1.1.md`](prompts/btc-ai-trading-navigator-v1.1.md) verbatim after `---` (with `v1.0` archived in `prompts/`).

---

## Operating Procedure

1. Open https://aikeluargalee-tech.github.io/BTC-AI-Navigator/ (auto-rebuilds hourly at `:11 UTC`, or click **Refresh ⇢ rebuild** → **Run workflow** → **Re-read** for an immediate live snapshot).
2. Click **Copy Pack** and paste into ChatGPT, Gemini, Qwen, or DeepSeek.
3. The AI independently completes all three stages and selects the relevant questionnaires.
4. Review the assessment and manually execute BTC/USDT spot limit orders only where justified.

### Core Principle
**Standardise the data, not the thinking.** Keep the Navigator prompt version fixed during cross-model comparisons; refresh the data pack for each new assessment.

---

## Repository Structure

```text
BTC-AI-Navigator/
├── .github/workflows/build.yml                # Hourly + on-demand standalone build & CI rules
├── run.py                                     # Build runner (collect -> compute -> compose -> verify)
├── sources.py                                 # Self-reliant pure-stdlib collectors
├── store.py                                   # Append-only SQLite store (navigator.db)
├── compute.py                                 # Closed-UTC technicals, VWAP, Volume Profile, CVD, pivots
├── pack.py                                    # Neutral data-pack formatter
├── tests/test_rules.py                        # Honesty & integrity CI assertions
├── index.html                                 # One-click Copy Pack web UI
├── prompts/
│   └── btc-ai-trading-navigator-v1.0.md       # Fixed master prompt (Version 1.0)
├── navigator.db                               # SQLite historical store
├── pack.md                                    # Built pack (Data FIRST + Navigator v1.0 BOTTOM)
├── pack.json                                  # Metadata consumed by index.html
├── data-packs/                                # Optional archived packs
└── assessments/                               # Optional archived AI outputs
```
