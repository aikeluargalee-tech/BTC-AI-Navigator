# P02.1 · BTC Companion 2027+ — Module Whitepaper

- **Module ID:** `P02.1` (lives inside `P02 · BTC-AI-Navigator`)
- **App Name:** **BTC Companion 2027+** (`desk/` sub-application)
- **Live URL:** `https://aikeluargalee-tech.github.io/BTC-AI-Navigator/desk/`
- **Current Build Version:** `v26` (`btc-companion-desk-v26`)
- **Verified Snapshot Referenced:** `PACK 144` (`2026-12-30 12:48:35 UTC` / `2026-12-30 20:48:35 SGT`, `complete: True`, commit `17aa173ca25b3c8efd253e9b57532b0fd2c329af`)
- **Document Written:** `2026-12-30 12:55 UTC` / `2026-12-30 20:55 SGT`

---

## 1. Identity & Scope

**BTC Companion 2027+ (`P02.1`)** is a single-page, Pro Terminal–only, installable **Progressive Web App (PWA)** designed as the human-readable 5-tab spot trading companion inside **`P02 · BTC-AI-Navigator`**.

- **What it IS:**
  - A zero-build static web app (`HTML + CSS + vanilla JS`) served directly from `BTC-AI-Navigator/desk/`.
  - Always-live Pro Terminal view (the earlier Simple/Beginner vs Pro toggle was removed so every card, quant table, and packet preview is visible immediately).
  - Fully localized across **7 languages** (`en`, `zh`, `id`, `ko`, `ja`, `es`, `fr`).
  - Completely decoupled from `M1`–`M4`, `P16`, `Q01`, and the archived `btc-spot-desk` (`btc-futures-protocol`) repo.
- **What it is NOT:**
  - It is **not** a trading execution bot, order router, or financial-advice service.
  - It does **not** hold private exchange keys or repository secrets in source code.

---

## 2. System Architecture & Data Flow

```mermaid
flowchart LR
  subgraph P02["P02 · BTC-AI-Navigator (GitHub Actions + Pages)"]
    RUN["run.py (cron: 11 * * * * / dispatch)"] --> MET["metrics.json"]
    RUN --> DATA["data.md"]
    RUN --> PACK["pack.md (fallback)"]
    RUN --> DB["navigator.db + history_1m.json"]
    RUN --> SMI["smi-verdict.json (isolated)"]
    PR["prompts/btc-ai-trading-navigator-v1.3.md"]
  end

  subgraph EXT["External Browser-Side Feeds (Read-Only)"]
    EX["Binance / Coinbase / Kraken / OKX\n(15s public spot tickers)"]
    GATE["/BTC-GATE-Protocol/pack.json\n(G → A → T → E filter & anchors)"]
  end

  subgraph DESK["P02.1 · BTC Companion 2027+ (/desk/ PWA v26)"]
    STATIC["spot_traps.json + traps_i18n.js + lang.js"]
    APP["app.js + style.css + sw.js"]
    VID["assets/*.mp4 (Tab 1, 2, 5)"]
    OWNER["Owner PAT (localStorage only)"]
  end

  MET --> APP
  DATA --> APP
  PR --> APP
  PACK -. fallback .-> APP
  EX --> APP
  GATE --> APP
  STATIC --> APP
  VID --> APP
  OWNER -. "POST workflow_dispatch" .-> RUN
```

### Primary Feeds Consumed by `/desk/`
| Source | Path / Endpoint | Refresh Cadence | Role |
|---|---|---|---|
| `P02` Quant Metrics | `../metrics.json` | Hourly (`build.yml` + wake sync) | MTF indicators, VP 30D/7D, L2 book, CMC liq, OKX/Deribit derivs & options, CoinMetrics MVRV, Algoros SOPR, ETF/macro/USD calendar |
| `P02` AI Data Pack | `../data.md` | Hourly | Structured snapshot bundled into Tab 5 `[Copy Packet to AI]` |
| `P02` Deep Prompt | `../prompts/btc-ai-trading-navigator-v1.3.md` | Static / repo versioned | Deep Assessment (`v1.3`) instructions bundled into Tab 5 (with `../pack.md` split fallback) |
| Spot Trap Guide | `./data/spot_traps.json` | Static | 16+1 Spot Traps, 5 pillars, 7 Core Spot Guardrails |
| Live Spot Tickers | Binance, Coinbase, Kraken, OKX public APIs | Every `15s` (when tab visible) | Live `#metaStrip` Spot, venue spread check, Tab 1/2 Bottom Line & Tab 4 magnet distances |
| Entry Gate Filter | `/BTC-GATE-Protocol/pack.json` (or `?gate=` override) | Loaded with `loadAll()` | Tab 1 `VERDICT`, `G/A/T/E` badges, observed Resistance/Support/Invalidation anchors |

---

## 3. UI Structure & All 5 Tabs

### Top Chrome
- **Titlebar (`#wsBrand`):** `BTC Companion 2027+` brand + `icon-192.png` (`20×20`), optional `+ Install App` button (`#btnInstallApp`), and hidden owner controls (`#btnOwnerRebuild`, `#btnOwnerConfig`) unlocked only when a local device PAT exists or via 5 rapid taps on `#wsBrand` / `?owner=1`.
- **Language Bar (`#langBar`):** 7 flag buttons (`en`, `zh`, `id`, `ko`, `ja`, `es`, `fr`), persisted in `localStorage` (`navigator_desk_lang`).
- **Meta Strip (`#metaStrip`):** Shows `OFFLINE` (when disconnected), `PARTIAL` (when `!m.complete`), `STALE (>2h)` (when `built_ts` > 2 hours old), `Updated` timestamps in **`UTC`** and **`SGT` (`UTC+8`)**, `formatBuildAge()` relative build age, and live 15s `Spot` price.

### Tab 1 · Decision & Spot (`#tab-overview`, `renderOverview` + `renderPlainRead`)
- **Bottom Line Card (`.bottom-card`):** Dynamic state machine driven by `trimTriggered`, `postureCls`, `etf5`, and upcoming catalyst (`calSoon` from `calNextHigh` / `nextTier1Catalyst`):
  - `bl_1_trim` / `bl_1_trim_below_val` — when `PROTECTIVE_TRIM` or `1D close < invalidation` is active (with explicit broken VAL wording when `spot < vp.val`).
  - `bl_1_wait` — when `postureCls === "dn"` and `etf5 < 0` (*"with `{etf5}` ETF outflows easing"*).
  - `bl_1_wait_event_in` — when `postureCls === "dn"` and `etf5 >= 0` (names the active catalyst and accurately labels `{etf5}` as **5D ETF inflows**).
  - `bl_1_wait_event_na` — when `postureCls === "dn"` and `etf5 == null`.
  - `bl_1_mixed` / `bl_1_up` — range-bound or supportive trend states.
- **Persistent Autoplay Video (`.video-card`):** `./assets/overview-video.mp4` (`autoplay muted loop playsinline controls preload="metadata"`), mounted via `ensureVideoSlots()` so 15s spot refreshes never interrupt playback.
- **Plain-English Market Read:** Posture badge (`WAIT`, `PROTECTIVE_TRIM`, `MIXED`, `UP`), 3 numbered summaries (Trend & Momentum, Big Money & Holders, Next Major Catalyst), and **Key Price Levels to Watch**.
- **Smart Floor Promotion:**
  1. If GATE `anchors.support` is present → shows `Floor (Support)` (flips red if `spot < support`).
  2. Else if `spot < vp.val` and `h4.range_20.low` exists → promotes **`4H Low (Active Floor)`** (or **`4H Low · BROKEN`** if `spot < low4h`) with subtitle **`30D VAL broken: $XX,XXX`**.
  3. Else if `spot < vp.val` with no 4H low → shows **`30D Value Floor · BROKEN`**.
  4. Else → shows **`30D Value Floor (VAL)`** with subtitle `4H low: $XX,XXX`.
- **Live Spot Venues & Coinbase Premium:** 4-venue grid (`Binance`, `Coinbase`, `Kraken`, `OKX`), spread agreement badge, live & 24H Coinbase Premium, 1D Spot Taker Buy Ratio.
- **Spot Entry Filter (`G → A → T → E`):** Renders GATE verdict, layer tags, reason, and observed Resistance/Support/Invalidation anchors with live `%` distance.
- **Key Market Signals Explained & Degraded Feeds:** Summary cards for 1D/ADX/RSI, US Spot ETF (1D/5D/20D), Spot/Perp CVD, MVRV/Algoros SOPR, next USD High event, plus any non-`OK` feed warnings.

### Tab 2 · Structure & VP (`#tab-structure`, `renderStructure` + `renderHistogram`)
- **Bottom Line Card:** Live-spot comparison against 30D VAL/VAH/POC (`bl_2_below` / `bl_2_in` / `bl_2_above`), refreshed every 15s.
- **Persistent Autoplay Video:** `./assets/structure-video.mp4` directly beneath `.bottom-card`; unaffected by `30D`/`7D` toggles or 15s live ticks.
- **Multi-Timeframe Indicators:** Closed UTC `1D`, `4H`, and `1H` bars (Close, Wilder ATR14/ADX14/RSI14, SMA50/200, EMA21, 20/60-bar range, 7D/30D VWAP, AVWAP High/Low).
- **Observed 1D Fractal Pivots (`k=2`):** Recent swing highs/lows with UTC dates and live `vs Spot %`.
- **Visible L2 Order Book vs CMC Estimated Liquidations:** Resting depth bands (`±%`), top bid/ask walls, and clearly tagged `ESTIMATED` 24H/7D liquidation pools.
- **Volume Profile Histogram (`$100` Bins, `70%` VA):** Switchable `30D Profile` / `7D Profile` with POC, VAH, VAL, HVN/LVN summary and full bar histogram.

### Tab 3 · Derivs & Flows (`#tab-flows`, `renderFlows`)
- **Bottom Line Card:** Distinguishes `bl_3_na` (`etf5 == null`), `bl_3_out_loss` (`etf5 < 0 && sopr < 1`), `bl_3_out_gain` (`etf5 < 0 && sopr >= 1`), and `bl_3_in` (`etf5 >= 0`).
- **Perpetuals & Executed CVD:** OKX/Deribit 8h funding, 90D percentile, perp OI, Binance Spot CVD, OKX Perp CVD & top-trader L/S.
- **Deribit Options & Volatility:** DVOL, variance premium (`DVOL−RV30`), target expiry ATM IV, wing skew, total OI, upcoming/largest expiries table.
- **On-Chain Valuation:** CoinMetrics MVRV + derived realised price, Algoros single-ledger SOPR (`SOPR`, `aSOPR`, `STH`, `LTH`), active addresses, miner issuance, and declared exchange-netflow data gap.
- **Capital Flows & Macro:** US Spot BTC ETF, DefiLlama pegged stablecoins, US 10Y / Real 10Y, DXY / VIX, and S&P 500 correlation (`min-width: 0` on `.card` prevents mobile `390×844` border clipping).

### Tab 4 · Calendar & Traps (`#tab-traps`, `evaluateTrapLights` + `renderTraps`)
- **Upcoming USD Macro Releases (ForexFactory):** UTC time, High/Medium impact badge, event, forecast, previous, plus fail-closed `UNAVAILABLE`/`CARRIED` states.
- **Auto-Lit Spot Trap Radar:** 7 automated alert checks (`t1` 4H chop, `t3` 1D EMA21 stretch, `t4` 7D liquidation magnet proximity, `t8` crowded longs, `t10` 7D Spot vs Perp CVD divergence, `t12` ETF 5D outflow, `t13` Tier-1 USD / Layer G proximity).
- **16+1 Spot Trap Field Guide:** Pillar filter buttons (`ALL`, `p1`–`p4`, `bonus`), expandable `<details>` cards showing localized Mistake + Defense across all 7 languages, plus formatted numbered `quick_steps` in English (with XSS-safe `fmtRich()` rendering `**bold**`, `*italic*`, and `` `code` ``).
- **7 Core Spot Guardrails:** Localized rules grid (`#1`–`#7`) with `fmtRich()` formatting.

### Tab 5 · AI Packet (`#tab-ai`, `renderAi` + `currentPacketText` + `isPacketComplete`)
- Bundles `../data.md` + `../prompts/btc-ai-trading-navigator-v1.3.md` (fallback split from `../pack.md`).
- Fails closed with **`INCOMPLETE`** badge, disabled `[Copy Packet to AI]` button, and `[Retry]` button if either piece failed to load.
- Expandable `Preview Packet` drawer and persistent bottom autoplay video (`./assets/ai-video.mp4`).

---

## 4. Internationalization (7 Languages)

- **Languages:** `en` (English), `zh` (中文), `id` (Bahasa Indonesia), `ko` (한국어), `ja` (日本語), `es` (Español), `fr` (Français).
- **`desk/lang.js`:** Base `DICT` merged with `EXT` (tables, badges, radar alerts) and `POLISH` (AVWAP labels, PWA install strings, offline/retry labels, Owner Mode strings, broken-VAL / active-4H-low labels, event-aware `WAIT` Bottom Line keys, `bl_3_na`).
- **`desk/traps_i18n.js`:** Exports `window.DeskTrapsI18n` (`pillar()`, `guardrail()`, `item()`) for all 5 pillars, 17 traps, and 7 guardrails.
- **Formatting helper:** `fmtRich(s)` escapes HTML first (`esc(s)`), then converts `**...**` → `<strong>`, `*...*` → `<em>`, and `` `...` `` → `<code>`.

---

## 5. Phase 1 PWA Architecture (`v26`)

- **Manifest (`desk/manifest.webmanifest`):** Strictly relative (`id: "./"`, `start_url: "./"`, `scope: "./"`), `display: "standalone"`, `background_color: "#0f2747"`, `theme_color: "#0043ce"`, and 3 icon entries (`192×192`, `512×512`, `512×512 maskable`).
- **Icons (`desk/assets/`):** `icon-192.png`, `icon-512.png`, `icon-maskable-512.png`, and `apple-touch-icon.png` (`180×180`), all carrying the retro **`2027+`** cobalt/gold design (`btc-desktop-v4-icon.png` remains on disk as legacy artifact).
- **Service Worker (`desk/sw.js`):**
  - `CACHE_NAME = "btc-companion-desk-v26"` with scope-relative `SCOPE_PREFIX = new URL("./", self.location).pathname` so it migrates unchanged from `/BTC-AI-Navigator/desk/` to a custom domain root `/`.
  - Pre-caches the small UI shell (HTML, CSS, JS, manifest, `spot_traps.json`, icons, flags) — **never** precaches the `~30.6 MB` of `.mp4` videos.
  - Bypasses non-GET requests, HTTP `Range` requests, `.mp4` files, and cross-origin URLs (live exchange APIs and `api.github.com`).
  - Uses **Network-First (`cache: "no-store"`)** with offline cache fallback for live data files (`metrics.json`, `data.md`, `pack.json`, `btc-ai-trading-navigator-v1.3.md`).
  - Uses **Network-First (`cache: "no-cache"`)** for HTML navigation and **Stale-While-Revalidate** for same-origin static shell files.
  - Registered with `{ updateViaCache: "none" }` and a guarded single-reload `controllerchange` listener (`hadController && !swReloading`) so returning users auto-upgrade cleanly with zero first-load reload loops.
- **Wake/Resume Sync (`syncOnWake` + `isSnapshotBehind`):** Re-syncs live Spot, overdue hourly snapshots, and `swReg.update()` on `visibilitychange` (`visible`), `pageshow` (`persisted`), `focus`, and `online`, while pausing timers when hidden.
- **Install UX:** `#btnInstallApp` shows automatically on Android/Desktop Chrome/Edge (`beforeinstallprompt`) or non-standalone iOS Safari (dismissible Share → Add to Home Screen hint).

---

## 6. Owner-Only Manual Rebuild (`Option 2A`)

- **Zero public exposure:** `#btnOwnerRebuild` (`↻ Rebuild Feed`) and `#btnOwnerConfig` (`⚙`) stay `hidden` unless a fine-grained GitHub PAT exists in `localStorage` (`btc_companion_owner_pat`).
- **Unlock:** 5 rapid taps on `#wsBrand` (within `2.5s`) or opening `/desk/?owner=1`.
- **Action:** `POST https://api.github.com/repos/aikeluargalee-tech/BTC-AI-Navigator/actions/workflows/build.yml/dispatches` (`{"ref":"main"}`), then polls `../metrics.json` every `15s` (up to `12` tries / `3m`) and reloads all tabs once `built_ts` advances.

---

## 7. File Inventory (`desk/`)

| File | Size (bytes) | Purpose |
|---|---:|---|
| `desk/index.html` | `5,458` | HTML shell, PWA meta tags, owner controls, 5-tab layout (`?v=26`) |
| `desk/style.css` | `11,599` | Retro IBM/Bloomberg CSS, `.bottom-card`, `.video-card`, mobile responsive grid (`min-width: 0`) |
| `desk/app.js` | `73,806` | All rendering logic, live 15s polling, Bottom Line state machine, PWA/SW lifecycle, Owner Mode |
| `desk/lang.js` | `112,790` | 7-language UI dictionary (`DICT` + `EXT` + `POLISH`) |
| `desk/traps_i18n.js` | `36,010` | 7-language translations for 5 pillars, 16+1 Spot Traps, and 7 Guardrails |
| `desk/sw.js` | `3,247` | Network-first data-safe Service Worker (`btc-companion-desk-v26`) |
| `desk/manifest.webmanifest` | `792` | Relative-path PWA manifest |
| `desk/data/spot_traps.json` | `256,927` | Canonical 16+1 Spot Trap Field Guide & Guardrails |
| `desk/assets/overview-video.mp4` | `10,202,745` | Tab 1 muted autoplay loop video |
| `desk/assets/structure-video.mp4` | `8,631,095` | Tab 2 muted autoplay loop video |
| `desk/assets/ai-video.mp4` | `13,219,357` | Tab 5 muted autoplay loop video |
| `desk/assets/icon-192.png` | `2,040` | `192×192` favicon, titlebar & PWA icon |
| `desk/assets/icon-512.png` | `5,452` | `512×512` PWA icon |
| `desk/assets/icon-maskable-512.png` | `1,745` | `512×512` adaptive maskable icon |
| `desk/assets/apple-touch-icon.png` | `1,942` | `180×180` iOS Home Screen icon |
| `desk/assets/flags/*.png` | `143–293` each | 7 language flag icons (`en`, `zh`, `id`, `ko`, `ja`, `es`, `fr`) |

---

## 8. Verification & Next Phase Roadmap

- **Automated Verification (`2026-12-30`):**
  - `node --check desk/lang.js`, `desk/app.js`, `desk/sw.js` — clean.
  - `python tests/test_rules.py` — **`57` tests, `0` failure(s)**.
  - `python tests/test_smi.py` — **`9/9` passed, `0` failure(s)**.
- **Next Phases (Planned Order):**
  1. **Custom Domain + VPS First:** Serve `/desk/` over auto-HTTPS (Caddy/Nginx + Let's Encrypt), run `python run.py` via native Linux `cron` (`11 * * * *`) to eliminate GitHub Actions cron lag, and optionally swap `OWNER_WORKFLOW_API` to a ~10–15s `/api/rebuild` VPS endpoint.
  2. **Phase 2 — Android App Packaging:** Add `/.well-known/assetlinks.json` on the permanent domain and wrap with Bubblewrap (TWA) or Capacitor into a signed `.apk` / `.aab`.
