# BTC AI Navigator

> **One standard data pack + one master trading prompt = one complete AI-led BTC trading assessment.**

An AI-led, questionnaire-driven, evidence-based decision-support framework for bidirectional **BTC/USDT spot swing trading**.

---

## Architecture & Workflow

### 1. Market data pack
Your **Hermes Intelligence Desk** produces the standardised BTC data pack.

### 2. BTC AI Trading Navigator
Paste the complete prompt ([`prompts/btc-ai-trading-navigator-v1.0.md`](prompts/btc-ai-trading-navigator-v1.0.md)) together with the latest data pack into ChatGPT, Gemini or DeepSeek.

### 3. Completed AI assessment
The AI independently completes the three stages and selects the relevant trading questionnaires.

### 4. Your trading decision
Review its recommendation and manually execute your BTC/USDT spot limit orders where justified.

---

## Operating Procedure

1. Hermes generates the latest standardised BTC data pack.
2. You paste the complete data pack together with the BTC AI Trading Navigator prompt into your chosen AI.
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
├── README.md                                  # Operating procedure & workflow overview
├── prompts/
│   └── btc-ai-trading-navigator-v1.0.md       # Master prompt (Version 1.0) — ready to copy-paste
├── data-packs/                                # Standardised Hermes BTC data packs
│   └── README.md
└── assessments/                               # Archived AI assessments for cross-model comparison
    └── README.md
```

## Versioning Convention

- **Prompt versions**: Never overwrite an active prompt during comparisons. Create a new versioned file (e.g., `prompts/btc-ai-trading-navigator-v1.1.md`) when iterating on the prompt.
- **Data packs**: Save each Hermes data pack with a timestamped filename (e.g., `data-packs/2026-12-02-btc-data-pack.md`).
- **Assessments**: Group outputs by assessment date and model (e.g., `assessments/2026-12-02/gemini.md`, `chatgpt.md`, `deepseek.md`) to compare reasoning against the same fixed prompt version and data pack.
