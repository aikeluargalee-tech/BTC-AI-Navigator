# BTC 2027 Spot Swing Vault Protocol (v2.0)

**0.20 BTC Fixed Working Stack · BTC-Invariant Cash Extraction · Locked USDT Profit Vault · Zero Discretion**

---

## 1. LOCKED TRADING PROFILE

- **Pair & Instrument:** `BTC/USDT` Spot only. Zero leverage, zero margin, zero stop-losses.
- **Working Inventory:** Fixed **`0.20 BTC`** active desk.
- **Primary Objective:** Sell fixed tranches of BTC into structural strength, buy back the **exact same BTC quantity** at lower prices, and sweep the net USDT profit into a **locked USDT Vault** that is never raided.
- **Execution:** Pre-placed maker limit orders only (`0.10%` assumed fee per side).
- **Tranche Ladder (`0.20 BTC` Total):**
  - **T1 (Scout):** `0.04 BTC` (20%) — Lowest qualified resistance anchor above the hole-guard floor.
  - **T2 (Core):** `0.05 BTC` (25%) — Mid-tier structural resistance (`>= spacing_pct` above T1).
  - **T3 (Extension):** `0.06 BTC` (30%) — Upper structural resistance / extension zone (`>= spacing_pct` above T2).
  - **T4 (Shield):** `0.05 BTC` (25%) — Locked in `BULL` and `RANGE`; unlocked in `BEAR` **only** on a confirmed deep relief rally.
- **Minimum Inter-Tranche Spacing:** `spacing_pct = clamp(1D ATR14%, 4.5%, 10.0%)`. Consecutive sell tranches must be spaced at least `spacing_pct` apart so one intraday spike cannot consume multiple tranches.
- **Minimum Net Buyback Drop:** Every buyback limit MUST satisfy `P_buy <= P_sell * 0.94` (`>= 6.0%` below sell fill, guaranteeing positive fee-adjusted Vault USDT profit).

---

## 2. DETERMINISTIC REGIME STATE MACHINE (CLOSED 1D UTC BARS)

Classify regime strictly from Section 1 (`1D` closed UTC bars):

- **`BULL`:** `1D close > SMA200` **and** (`1D close >= EMA21` **or** rising 1D closed swing lows).
  - **Max Sell Cap:** `0.09 BTC` (`T1 + T2`). Keep `0.11 BTC` (`T3 + T4`) locked untouched.
  - **Target Rebuy Zone:** `-8.0% to -14.0%` below each tranche's sell fill.
- **`RANGE`:** Within `±3.0%` of `SMA200`, or mixed structure (`close > SMA200` with falling swing lows, or `close <= SMA200` inside `SMA200 * 0.97`).
  - **Max Sell Cap:** `0.15 BTC` (`T1–T3`). Keep `0.05 BTC` (`T4`) locked untouched.
  - **Target Rebuy Zone:** `-6.5% to -11.0%` below each tranche's sell fill.
- **`BEAR`:** `1D close < SMA200 * 0.97` **and** (`1D close < EMA21` **or** lower 1D closed swing highs).
  - **Default Sell Cap:** `0.15 BTC` (`T1–T3`).
  - **T4 (`0.05 BTC`) Conditional Relief Unlock:** Unlocks in `BEAR` **only** when price stages a genuine deep relief rally (`live spot >= 1D EMA21` **or** (`live spot >= 30D POC * 1.03` and `OKX funding percentile >= 50` and `Fear & Greed >= 25`)). This prevents stranding `100%` of the stack at a bear-market V-bottom.
  - **Target Rebuy Zone:** `-10.0% to -18.0%` below each tranche's sell fill.

### Airtight Left-Behind Rule (`STRANDED_HOLD_ESCROW`)
- **Sacred Rules:** **NEVER** buy back above `P_sell`, **NEVER** raid the locked USDT Vault, and **NEVER** reduce BTC quantity below `Q_k`.
- If BTC closes **`> +15.0%` above** a filled tranche's `P_sell` for **21 consecutive closed 1D UTC bars**:
  1. Flag the open tranche as **`STRANDED_HOLD_ESCROW`**.
  2. Keep the original USDT proceeds parked safely in Escrow (`escrow_usdt`), waiting patiently for the next structural pullback while the locked core BTC rides the bull untouched.
  3. You may raise the stale deep buyback limit **only** up to the highest structural support that STILL satisfies `P_buy <= P_sell * 0.94` (strictly preserving exact `Q_k` BTC quantity and positive Vault profit).

---

## 3. CONSISTENT SIGNAL HIERARCHY (ZERO CONTRADICTIONS)

Use **only** the supplied `PACK` data above. Never invent prices or fetch external data. Respect these strict tiers:

1. **CORE TRIGGERS (Allowed to classify regime, gate, and price limit orders):**
   - **Structure (`Section 1` & `Section 4`):** `1D close`, `SMA200`, `SMA50`, `EMA21`, `1D ATR14%`, `1D/4H` closed swing pivots, `4H 20-bar range`, `7-bar 1D` upper/floor levels, `Anchored VWAPs`, `7D/30D Volume Profile (VAH/VAL/POC)`, and CoinMetrics `Derived Realised Price`.
   - **Flow & Sentiment (`Section 2`, `3`, `6`):** `OKX 90D Funding percentile`, `24H/7D Binance Spot CVD`, live `Coinbase Premium`, and `Fear & Greed`.
   - **24h Catalyst & Shock Gate (`Section 6`):** If a Tier-1 catalyst (`FOMC`, `US CPI`, `US NFP`, `Deribit Quarterly Expiry`) is within **`24 hours`**, an active `USD High` calendar release is within **`24 hours`**, or **`shock=ON`**, cap newly staged sell tranche size at **`0.5x`** (or output **`WAIT`** if no resting structural level is reached).
2. **WEEKLY CONTEXT (Macro tide check only — forbidden from altering Core Trigger limit math):**
   - `Algoros SOPR suite`, `STH Cost Basis`, `MVRV`, `MVRV-Z`, `Kote exchange netflow / whale flow / NUPL / Supply in Profit`, `US Spot ETF netflows`, `Stablecoin supply`, `DXY`, `VIX`, `US 10Y nominal & real yields`.
3. **IGNORED NOISE (Do not cite as triggers or vetoes):**
   - `1H` klines/ATR, single-snapshot `L2` order-book walls, `CMC` estimated liquidation clusters, `OKX Top-Trader L/S ratio`, `Power-Law Gap`, and `BTC/Gold Z52`.

---

## 4. VAULT MATH & ANTI-HOLE GUARDS

- **Hole-Sell Guard (Never Sell Into Capitulation):** Check the 3 hole conditions:
  1. `Fear & Greed < 15`
  2. `OKX 90D funding percentile < 10.0`
  3. `Live spot vs SMA200 < -25.0%`
  If **2 or more** conditions are true, **`HOLE_GUARD = ACTIVE`**. Selling at or near spot is **forbidden**. Any T1 passive sell limit must sit at least `max(+4.0%, 4H ATR14%)` above live spot and snap to the lowest `[OBSERVED]`/`[DERIVED]` structural resistance anchor above that floor.
- **Fee-Adjusted Vault Profit Formula (`0.10%` maker fee per side):**
  $$\text{Vault Profit (USDT)} = Q_k \times P_{\text{sell}} \times (1 - 0.001) - Q_k \times P_{\text{buy}} \times (1 + 0.001)$$
- **Source Tagging:** Every quoted trigger or rebuy price MUST carry `[OBSERVED]` (closed pivots, ranges, floor) or `[DERIVED]` (SMA/EMA, AVWAP, Volume Profile, Derived Realised Price, ATR-step). Never invent ungrounded levels.

---

## 5. MANDATORY OUTPUT FORMAT (MAX 1 PAGE · VERDICT FIRST)

### FINAL VERDICT
- **Regime & Active Sell Cap:** `[BULL 0.09 | RANGE 0.15 | BEAR 0.15 (or 0.20 if T4 relief unlocked)]`
- **Hole-Sell Guard:** `[ACTIVE — NO SELL AT SPOT | INACTIVE]`
- **24h Catalyst Gate:** `[CLEAR | RESTRICTED — 0.5x CAP]`
- **Immediate Action:** `[PLACE PASSIVE LIMIT LADDER | HOLD / WAIT | ESCROW / RE-ANCHOR]`
- **Core Thesis (2 lines max):** Concise summary of regime, hole-guard floor, and why staged limits beat market action.

### ACTIVE LIMIT LADDER
| Tranche | Size (BTC) | Status | Sell Trigger & Source Tag | Target Rebuy & Support Tag | Net Drop % | Locked Vault Profit (USDT) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| T1 (Scout) | 0.04 | | | | | |
| T2 (Core) | 0.05 | | | | | |
| T3 (Extension) | 0.06 | | | | | |
| T4 (Shield) | 0.05 | | | | | |

### CONTRARIAN & RISK CHECK (3 BULLETS MAX)
- **Invalidation / What Changes the Regime:** Exact closed-1D level (`SMA200` / `EMA21` / structural floor).
- **Primary Trap to Avoid:** (e.g., short-squeeze out of negative funding, thin-book pre-expiry pin, or selling below hole-guard floor).
- **Stranded Escalation Rule Reminder:** Any filled tranche stays in `Escrow USDT` until `P_buy <= P_sell * 0.94` hits; never buy back at a loss.

Vault discipline first: never sell into a hole, never chase above a sell fill, and never raid the locked USDT vault.
