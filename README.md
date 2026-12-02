# BTC AI Navigator

**Live Webpage:** https://aikeluargalee-tech.github.io/BTC-AI-Navigator/

> **One standard data pack + one master trading prompt = one complete AI-led BTC trading assessment.**

An AI-led, questionnaire-driven, evidence-based decision-support framework for bidirectional **BTC/USDT spot swing trading**.

---

## How the Webpage Works

[`index.html`](index.html) automatically assembles a single copy-ready pack in **data-first, prompt-second** order:

1. **Live BTC Data Pack (Top):** Fetches the latest standardised, self-collected BTC data pack from [`btc-hermit`](https://github.com/aikeluargalee-tech/btc-hermit) (`pack.md` + `pack.json` — collected directly from OKX, Coinbase, Kraken, Deribit, DefiLlama, CoinMetrics, and FRED) and **removes `btc-hermit`'s top prompt**, keeping only `# PACK · ...` and all standardised data metrics.
2. **BTC AI Trading Navigator Prompt (Bottom):** Appends [`prompts/btc-ai-trading-navigator-v1.0.md`](prompts/btc-ai-trading-navigator-v1.0.md) verbatim after a `---` separator.
3. **One-Click Copy:** Click **Copy Pack** and paste into ChatGPT, Gemini, or DeepSeek so the AI reads the data metrics first and then independently executes Stages 1–3.
4. **On-Demand Rebuild:** Click **Refresh ⇢ rebuild** to open [`btc-hermit`'s build workflow](https://github.com/aikeluargalee-tech/btc-hermit/actions/workflows/build.yml) (~18s self-contained build refreshing all live sections at once; also runs automatically every hour at `:11 UTC`).

---

## Architecture & Workflow

### 1. Market data pack
Your self-reliant **Hermes / [`btc-hermit`](https://github.com/aikeluargalee-tech/btc-hermit)** engine produces the standardised BTC data pack directly from primary exchanges and feeds.

### 2. BTC AI Trading Navigator
Open https://aikeluargalee-tech.github.io/BTC-AI-Navigator/, click **Copy Pack**, and paste the combined pack (data metrics first + [`prompts/btc-ai-trading-navigator-v1.0.md`](prompts/btc-ai-trading-navigator-v1.0.md) at the bottom) into ChatGPT, Gemini or DeepSeek.

### 3. Completed AI assessment
The AI independently completes the three stages and selects the relevant trading questionnaires.

### 4. Your trading decision
Review its recommendation and manually execute your BTC/USDT spot limit orders where justified.

---

## Operating Procedure

1. `btc-hermit` generates the latest standardised BTC data pack.
2. You copy the complete data-first pack + BTC AI Trading Navigator prompt from the webpage and paste it into your chosen AI.
3. The AI independently completes all three stages.
4. You receive the completed questionnaire, trading scenarios and final decision.

### One Important Principle

**Standardise the data, not the thinking.**

Keep the data-pack format consistent between analyses, while allowing each AI to investigate and interpret the evidence independently.

Keep the Navigator prompt version fixed during comparisons. Update the data pack for each new assessment.

---

## Repository Structure

```text
BTC-AI-Navigator/
├── index.html                                 # Live webpage (data first from btc-hermit, Navigator prompt bottom)
├── README.md                                  # Operating procedure & workflow overview
├── prompts/
│   └── btc-ai-trading-navigator-v1.0.md       # Master prompt (Version 1.0) — single source of truth
├── data-packs/                                # Optional archived BTC data packs
│   └── README.md
└── assessments/                               # Archived AI assessments for cross-model comparison
    └── README.md
```

## Versioning Convention

- **Prompt versions**: Never overwrite an active prompt during comparisons. Create a new versioned file (e.g., `prompts/btc-ai-trading-navigator-v1.1.md`) and update `PROMPT_PATH` / `PROMPT_VER` in `index.html` when intentionally switching versions.
- **Data packs**: Optionally archive snapshots with timestamped filenames (e.g., `data-packs/2026-12-02-btc-data-pack.md`).
- **Assessments**: Group outputs by assessment date and model (e.g., `assessments/2026-12-02/gemini.md`, `chatgpt.md`, `deepseek.md`) to compare reasoning against the same fixed prompt version and data pack.
