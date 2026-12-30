# P02.1 · BTC Companion 2027+ — Important Points, Notes & Reminders

- **Updated:** `2026-12-30 12:55 UTC` / `2026-12-30 20:55 SGT`
- **Active Version:** `v26` (`btc-companion-desk-v26`)
- **Live Pack Snapshot:** `PACK 144` (`2026-12-30 12:48:35 UTC` / `2026-12-30 20:48:35 SGT`, commit `17aa173ca25b3c8efd253e9b57532b0fd2c329af`)

---

## 1. Active vs Archived URLs & Repo Boundaries

- **ACTIVE (`P02` engine):** `C:\Users\aikel\.gemini\antigravity\scratch\BTC-AI-Navigator` → `https://github.com/aikeluargalee-tech/BTC-AI-Navigator`
- **ACTIVE (`P02.1` dashboard/PWA):** `https://aikeluargalee-tech.github.io/BTC-AI-Navigator/desk/`
- **ARCHIVED (DO NOT EDIT / DO NOT CALL `P02.1`):** `https://aikeluargalee-tech.github.io/btc-spot-desk/` (`btc-futures-protocol`, legacy *BTC Desk v4*)
- **Sibling live overlay:** Tab 1's `Spot Entry Filter (G → A → T → E)` reads `/BTC-GATE-Protocol/pack.json` on GitHub Pages (its own separate repo & schedule — NOT triggered by `P02`'s `↻ Rebuild Feed`).
- **Standalone / unrelated hubs:** `BTC-AI-Navigator` and `/desk/` do **not** read from `M1`, `M2`, `M3`, `M4`, `P16`, or `Q01`.
  - *Legacy docstring reminder:* `M1-btc-master-data-packet-hub/src/btc_packet_hub/__init__.py` still contains an old `"P02.1 BTC Data Packet Hub"` comment from before it was renamed to `M1`. Keep in mind when searching for `P02.1`.

---

## 2. Timezone Display Rule (Mandatory)

- Always display and report times using **`UTC`** and **`SGT` (`UTC+8`)** (or `MYT` / `UTC+8` in Malaysian context).
- Never use generic `"local"` time labels or other timezones (`EST`, `PST`, `GMT`, `JST`, etc.).

---

## 3. Data Cadence & Staleness Reminders

- **Live Spot & Bottom Line (`15s`):** Browser polls Binance, Coinbase, Kraken, and OKX public APIs directly every 15 seconds while the tab is visible (`document.visibilityState !== "hidden"`), updating `#metaStrip`, Tab 1/Tab 2 Bottom Line cards, and Tab 4 magnet distances.
- **Hourly Backend Pack (`build.yml`):** Scheduled `cron: "11 * * * *"`. GitHub Actions' free-tier scheduler can occasionally delay or skip runs — when `metrics.json` is >2 hours old, `#metaStrip` automatically shows **`STALE (>2h)`**.
- **Daily US Spot ETF Flows:** Settle once per US trading day (not hourly). Check `window_20d_end` / `ts` before assuming ETF numbers failed to refresh.
- **Tab 1 ETF Wording (`v26`):** `bl_1_wait` (*outflows easing*) only fires when `etf5 < 0`; positive `etf5 >= 0` ahead of a macro catalyst uses `bl_1_wait_event_in` (*despite `+{etf5}` 5D ETF inflows*); missing `etf5` uses `bl_1_wait_event_na` (and Tab 3 uses `bl_3_na`).
- **Tab 1 Floor Promotion (`v21`):** When GATE `anchors.support` is `null` and `spot < vp.val`, Tab 1 promotes `4H Low (Active Floor)` (or `4H Low · BROKEN`) with subtitle `30D VAL broken: $XX,XXX`.
- **Tab 5 Packet Safety:** `[Copy Packet to AI]` bundles `../data.md` + `../prompts/btc-ai-trading-navigator-v1.3.md` (with `../pack.md` split fallback) and disables copying if either half is missing (`INCOMPLETE`).

---

## 4. Owner-Only `↻ Rebuild Feed` (`Option 2A`) Checklist & Security

- **Never commit tokens or `.env` files** to GitHub or include them in recovery backups.
- **Fine-grained GitHub PAT settings** (`https://github.com/settings/personal-access-tokens/new`):
  - **Repository access:** *Only select repositories* → **`BTC-AI-Navigator`**
  - **Repository permissions:** **`Actions`** → **Read and write** *(leave everything else No access; `Metadata: Read-only` is auto-required)*
- **How to unlock on each device:** Tap **`BTC Companion 2027+`** **5 times rapidly** (within `2.5s`) OR visit `/desk/?owner=1`, paste `github_pat_...`, tap **Save**.
- **Per-device storage:** Saved strictly in `localStorage` (`btc_companion_owner_pat`).
  - Public visitors never see `↻ Rebuild Feed` or `⚙`.
  - Paste once on laptop and once on phone (same token can be reused).
  - **iPhone / iPad (iOS Safari):** Safari tabs and Home Screen PWAs keep **separate storage** — unlock & paste inside the Home Screen app icon if `↻ Rebuild Feed` isn't shown there yet.
- **Turnaround time:** Clicking `↻ Rebuild Feed` dispatches `build.yml` (`main`) → ~20–30s build + ~45–50s Pages deploy = **~65–90s** total, auto-polling `metrics.json` every 15s (up to 3 min). It updates `metrics.json`, `data.md`, `pack.md`, `pack-quick.md`, `pack-2027.md`, `pack.json`, `history_1m.json`, `navigator.db`, and `smi-verdict.json` together.

---

## 5. PWA & Code Maintenance Gotchas

- **Keep `?v=N` in lockstep:** Whenever modifying `desk/style.css`, `desk/lang.js`, `desk/traps_i18n.js`, or `desk/app.js`, bump the `?v=N` query string in **both** [index.html](file:///C:/Users/aikel/.gemini/antigravity/scratch/BTC-AI-Navigator/desk/index.html) AND [sw.js](file:///C:/Users/aikel/.gemini/antigravity/scratch/BTC-AI-Navigator/desk/sw.js) (`CACHE_NAME` + `SHELL_ASSETS`).
- **Keep relative paths (`./`, `../`):** Never hardcode `github.io` URLs in `.py`, `.yml`, `.yaml`, or `.html` files — both for zero-rewrite VPS migration and to pass `tests/test_rules.py::test_no_circular_own_artifacts`.
- **Never precache `.mp4` videos or intercept `Range` headers in `sw.js`:** The 3 videos total ~`30.6 MB`; bypassing `.mp4` and `Range` keeps HTTP `206 Partial Content` streaming smooth on Chrome & iOS Safari.
- **Keep `min-width: 0` on `.card`:** Prevents wide data tables inside `.grid-2` from clipping card borders at mobile `390×844`.
- **Keep `fmtRich()` XSS-safe:** Always run `esc(s)` *before* replacing `**bold**`, `*italic*`, and `` `code` ``.
- **Hard refresh tip:** If a browser tab holds an older JS version briefly after a push, press `Ctrl+Shift+R` once; installed PWAs auto-upgrade on the next wake via `updateViaCache: "none"` + `controllerchange`.
- **iOS installation reminder:** On iPhone/iPad, always open the link in **Safari** (not WeChat/Telegram in-app browsers) → tap **Share (`↑`)** → **Add to Home Screen**.

---

## 6. Required GitHub Actions Secrets (Not Stored in Backups)

Re-add manually under `Settings → Secrets and variables → Actions` if restoring to a fresh repo:
- `FRED_API_KEY` — Official FRED macro liquidity & credit series.
- `KOTE_API_KEY` — Kote Charts paid/keyed on-chain series.
- *(Optional, device-local only)* Owner fine-grained PAT (`btc_companion_owner_pat`) for `↻ Rebuild Feed`.

---

## 7. Next-Phase Roadmap Order Reminder

1. **Custom Domain + VPS FIRST:**
   - Buy domain + small Ubuntu VPS, serve `/desk/` over auto-HTTPS (Caddy / Nginx + Let's Encrypt).
   - Move `python run.py` to native Linux `cron` (`11 * * * *`) for exact on-the-minute hourly builds (no GitHub Actions cron jitter).
   - Optional: replace `OWNER_WORKFLOW_API` in `desk/app.js` with a rate-limited `/api/rebuild` endpoint (~10–15s rebuilds).
2. **Phase 2 — Android App Packaging SECOND:**
   - Add `/.well-known/assetlinks.json` on the permanent domain, then package with **Bubblewrap (TWA)** or **Capacitor** so Play Store verification is done once with zero rework.

---

## 8. Mandatory GitHub Sync & Recovery Backup Checklist

Before creating any recovery backup ZIP or bundle:
1. Commit all approved changes cleanly to `main`.
2. Run `git pull --rebase origin main` and `git push origin main`.
3. Run `git status -sb` and verify **`## main...origin/main`** with **zero `[ahead]` / `[behind]` drift**.
4. Record the verified branch name (`main`), full commit SHA, and UTC/SGT timestamp inside `RECOVERY_GUIDE.md` and `MANIFEST_SHA256.txt`.
