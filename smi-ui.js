(() => {
  "use strict";

  const ROOT_ID = "smi-root";
  const FRESH_S = 900;      // 15m
  const STRUCT_S = 7200;    // 2.0h

  const CSS = `
.smi-wrap{margin:16px 0 18px;background:#14171c;border:1px solid #222830;border-radius:12px;padding:14px 16px;color:#e9e6e1;font-size:13.5px;line-height:1.45;overflow:hidden}
.smi-head{display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;margin-bottom:8px}
.smi-title{font-size:12.5px;letter-spacing:.12em;font-weight:700;color:#6ca8d6;text-transform:uppercase;margin:0}
.smi-badges{display:flex;gap:6px;flex-wrap:wrap;align-items:center}
.smi-pill{font-size:11px;font-weight:700;padding:2px 8px;border-radius:999px;border:1px solid #2d343e;white-space:nowrap}
.smi-pill.lock{color:#ff8f8a;border-color:#6b2d2a;background:#261313}
.smi-pill.clear{color:#4ec38a;border-color:#1e4a37;background:#10221a}
.smi-pill.fresh{color:#4ec38a;border-color:#1e4a37}
.smi-pill.struct{color:#d4a64a;border-color:#57441f}
.smi-pill.stale{color:#d9534f;border-color:#5e2624}
.smi-pill.neutral{color:#8a8f98;border-color:#2c323b}
.smi-meta{font-size:11.5px;color:#8a8f98;margin:0 0 10px;word-break:break-word}
.smi-banner{font-size:12px;padding:8px 10px;border-radius:8px;margin:0 0 10px;border:1px solid #57441f;background:#231c10;color:#e8c77b}
.smi-banner.err{border-color:#6b2d2a;background:#261313;color:#ff9b96}
.smi-oneliner{font-size:14px;font-weight:600;margin:0 0 10px;color:#f3f0eb}
.smi-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:8px;margin-bottom:10px}
.smi-box{background:#0f1216;border:1px solid #222830;border-radius:8px;padding:8px 10px}
.smi-box-lbl{font-size:11px;text-transform:uppercase;letter-spacing:.06em;color:#8a8f98;margin-bottom:2px}
.smi-box-val{font-size:13px;font-weight:600;color:#e9e6e1;word-break:break-word}
.smi-box-sub{font-size:11.5px;color:#9aa0a9;margin-top:2px}
.smi-actions{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0 8px}
.smi-btn{font:inherit;font-size:12.5px;padding:7px 12px;border-radius:8px;cursor:pointer;border:1px solid #2f4354;background:#162330;color:#e9e6e1}
.smi-btn.sec{background:#1b1f26;border-color:#323944}
.smi-btn[disabled]{opacity:.5;cursor:default}
.smi-status-msg{font-size:11.5px;color:#8a8f98;margin:0 0 6px}
.smi-readout{background:#0f1216;border:1px solid #222830;border-radius:8px;padding:8px 12px;margin:8px 0 10px}
.smi-readout p{margin:3px 0;font-size:12.5px}
.smi-det{border-top:1px solid #222830;padding-top:6px;margin-top:6px}
.smi-det summary{cursor:pointer;font-size:12.5px;font-weight:600;color:#c9d1d9;padding:4px 0;list-style:none}
.smi-det summary::-webkit-details-marker{display:none}
.smi-det summary::before{content:"▸ ";color:#6ca8d6}
.smi-det[open] summary::before{content:"▾ "}
.smi-det-body{padding:6px 0 4px;font-size:12px;color:#c8cdd5}
.smi-tbl-wrap{width:100%;overflow-x:auto;-webkit-overflow-scrolling:touch;margin:6px 0}
.smi-tbl{border-collapse:collapse;width:100%;min-width:460px;font-size:11.5px}
.smi-tbl th,.smi-tbl td{border:1px solid #222830;padding:5px 7px;text-align:left;vertical-align:top}
.smi-tbl th{background:#0f1216;color:#9aa0a9;font-weight:600}
.smi-kv{margin:3px 0}
.smi-kv b{color:#e9e6e1}
.smi-fallback{margin-top:8px;background:#0b0d10;border:1px solid #323944;border-radius:8px;padding:8px}
.smi-fallback textarea{width:100%;height:140px;background:#0b0d10;color:#e9e6e1;border:1px solid #222830;font:11.5px ui-monospace,Menlo,monospace}
@media (max-width:480px){.smi-wrap{padding:12px 10px}.smi-grid{grid-template-columns:1fr}}
`;

  function injectStyle() {
    if (document.getElementById("smi-style")) return;
    const st = document.createElement("style");
    st.id = "smi-style";
    st.textContent = CSS;
    document.head.appendChild(st);
  }

  function el(tag, cls, text) {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text != null) n.textContent = String(text);
    return n;
  }

  function clear(node) {
    while (node.firstChild) node.removeChild(node.firstChild);
  }

  function fmtNum(v, dp = 2) {
    if (typeof v !== "number" || !Number.isFinite(v)) return "UNAVAILABLE";
    return v.toLocaleString("en-US", { minimumFractionDigits: dp, maximumFractionDigits: dp });
  }

  function fmtUtcMyt(ts) {
    if (typeof ts !== "number" || !Number.isFinite(ts)) return "—";
    const f = d => d.toISOString().slice(0, 19).replace("T", " ");
    const d = new Date(ts * 1000);
    const m = new Date((ts + 8 * 3600) * 1000);
    return f(d) + " UTC / " + f(m) + " MYT (UTC+8)";
  }

  function fmtAge(sec) {
    if (typeof sec !== "number" || !Number.isFinite(sec)) return "—";
    const s = Math.max(0, Math.floor(sec));
    const h = Math.floor(s / 3600);
    const m = Math.floor((s % 3600) / 60);
    return h > 0 ? `${h}h ${m}m` : `${m}m`;
  }

  function displayState(cutoffTs) {
    if (typeof cutoffTs !== "number" || !Number.isFinite(cutoffTs)) return { state: "STALE", cls: "stale", ageS: null };
    const ageS = Math.max(0, Date.now() / 1000 - cutoffTs);
    if (ageS <= FRESH_S) return { state: "FRESH", cls: "fresh", ageS };
    if (ageS <= STRUCT_S) return { state: "STRUCTURE ONLY", cls: "struct", ageS };
    return { state: "STALE", cls: "stale", ageS };
  }

  async function sha256Hex(bytes) {
    if (!window.crypto || !window.crypto.subtle) return null;
    const digest = await window.crypto.subtle.digest("SHA-256", bytes);
    return Array.from(new Uint8Array(digest)).map(b => b.toString(16).padStart(2, "0")).join("");
  }

  function compactMetricsForLLM(metricsRaw) {
    try {
      const obj = JSON.parse(metricsRaw);
      const s = obj && typeof obj === "object" ? obj.structure : null;
      if (s && typeof s === "object") {
        if (s.sr_zones && typeof s.sr_zones === "object") {
          delete s.sr_zones.all_zones;
          for (const side of ["above", "below"]) {
            if (Array.isArray(s.sr_zones[side]) && s.sr_zones[side].length > 10) {
              s.sr_zones[side + "_omitted_far_count"] = s.sr_zones[side].length - 10;
              s.sr_zones[side] = s.sr_zones[side].slice(0, 10);
            }
          }
        }
        for (const vpKey of ["volume_profile", "volume_profile_7d", "volume_profile_24h"]) {
          if (s[vpKey] && typeof s[vpKey] === "object" && Array.isArray(s[vpKey].bins)) {
            s[vpKey].bins_omitted_count = s[vpKey].bins.length;
            delete s[vpKey].bins;
          }
        }
      }
      return { text: JSON.stringify(obj), compacted: true };
    } catch (_) {
      return { text: String(metricsRaw || "").trim(), compacted: false };
    }
  }

  function buildPromptCopy(promptRaw, metricsRaw, verdict) {
    const ident = verdict.identity || {};
    const cutoffDisp = ident.cutoff_display || fmtUtcMyt(ident.analysis_cutoff_ts);
    const packed = compactMetricsForLLM(metricsRaw);
    let out = promptRaw;
    out = out.replace(/- As-of time and timezone —[^\n]*/, `- As-of time and timezone — ${cutoffDisp}`);
    out = out.replace(/- Mode — AUTO/, "- Mode — PACKET ONLY");
    out = out.replace(/- Current holding — Unspecified/, "- Current holding — Unspecified");
    const headerLines = [
      `PACK #${ident.pack_no} · built ${fmtUtcMyt(ident.built_ts)}`,
      `Analysis cutoff: ${cutoffDisp}`,
      `metrics.json sha256: ${ident.input_sha256 || "unknown"}`,
    ];
    if (packed.compacted) {
      headerLines.push(
        `Compact LLM copy: minified JSON derived from canonical metrics.json (omitted duplicate sr_zones.all_zones, raw VP bins, and sr_zones beyond nearest 10 per side; all analytical fields, CCAM/EAC, crash bars, OI windows, and market_conditions preserved).`
      );
    }
    headerLines.push(
      `Note: Engine verdict intentionally excluded for independent analysis. Upstream P02 safety/source tags are preserved inside metrics.json.`,
      ""
    );
    const header = headerLines.join("\n");
    const openMarker = "[LIVE DATA CONTEXT]";
    const closeMarker = "[/LIVE DATA CONTEXT]";
    const oi = out.indexOf(openMarker);
    const ci = out.indexOf(closeMarker);
    if (oi === -1 || ci === -1 || ci <= oi || out.indexOf(openMarker, oi + 1) !== -1) {
      return null;
    }
    return (
      out.slice(0, oi + openMarker.length) +
      "\n" + header + packed.text + "\n" +
      out.slice(ci)
    );
  }

  function buildVerdictCopy(verdict) {
    const ident = verdict.identity || {};
    const safe = verdict.safety || {};
    const summ = verdict.summary || {};
    const pos = verdict.positions || {};
    const lines = [
      `# SMI v1.0 Engine Verdict — PACK #${ident.pack_no}`,
      `- Cutoff: ${ident.cutoff_display || "—"}`,
      `- Rule version: ${ident.rule_version} · Mode: ${ident.validation_mode}`,
      `- Input SHA-256: ${ident.input_sha256}`,
      `- Report state: ${verdict.report_state} · Safety gate: ${safe.gate}`,
      `- Safety reasons: ${(safe.reason_codes || []).join(", ") || "none"}`,
      `- Summary: ${summ.one_liner || ""}`,
      `- Immediate risk: ${summ.immediate_risk_level} — ${summ.immediate_risk_note || ""}`,
      `- Holding BTC: ${(pos.holding_btc || {}).display_state || "—"}`,
      `- Waiting in USDT: ${(pos.waiting_usdt || {}).display_state || "—"}`,
      `- Strongest counterpoint: ${summ.strongest_counterpoint || ""}`,
      `- Next check: ${summ.next_check || ""}`,
      "",
      "## 5-Line Readout",
      ...(verdict.readout || []),
      "",
      "## Follow-up Comparison Question",
      "Compare your assessment with this engine report for the same packet. Where do you disagree, which fields support each view, and what observation would settle the most important disagreement? Respect unresolved safety restrictions.",
    ];
    return lines.join("\n");
  }

  function downloadText(filename, text) {
    const blob = new Blob([text], { type: "text/markdown;charset=utf-8" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  }

  function makeTable(headers, rows) {
    const wrap = el("div", "smi-tbl-wrap");
    const tbl = el("table", "smi-tbl");
    const thead = document.createElement("thead");
    const hr = document.createElement("tr");
    headers.forEach(h => hr.appendChild(el("th", "", h)));
    thead.appendChild(hr);
    tbl.appendChild(thead);
    const tbody = document.createElement("tbody");
    rows.forEach(r => {
      const tr = document.createElement("tr");
      r.forEach(cell => tr.appendChild(el("td", "", cell == null ? "—" : String(cell))));
      tbody.appendChild(tr);
    });
    tbl.appendChild(tbody);
    wrap.appendChild(tbl);
    return wrap;
  }

  let GEN = 0;
  let CURRENT = null;    // { verdict, metricsRaw, promptRaw }
  let PINNED = null;     // frozen comparison snapshot on first copy
  let TIMER = null;
  let RETRIED = false;

  async function fetchAndVerify(root) {
    const myGen = ++GEN;
    try {
      const q = "?t=" + Date.now();
      const [vRes, mRes, pRes, prRes] = await Promise.all([
        fetch("smi-verdict.json" + q, { cache: "no-store" }),
        fetch("metrics.json" + q, { cache: "no-store" }),
        fetch("pack.json" + q, { cache: "no-store" }),
        fetch("prompts/btc-strategic-market-intelligence-v1.0.md" + q, { cache: "no-store" }),
      ]);
      if (myGen !== GEN) return;
      if (!vRes.ok || !mRes.ok || !pRes.ok || !prRes.ok) {
        renderError(root, `SMI artifact unavailable (verdict=${vRes.status}, metrics=${mRes.status}, prompt=${prRes.status}). Existing P02 packs remain usable.`);
        return;
      }
      const [verdict, metricsBuf, packMeta, promptBuf] = await Promise.all([
        vRes.json(),
        mRes.arrayBuffer(),
        pRes.json(),
        prRes.arrayBuffer(),
      ]);
      if (myGen !== GEN) return;

      const ident = verdict.identity || {};
      const packMatch = Number(ident.pack_no) === Number(packMeta.pack_no) && Number(ident.built_ts) === Number(packMeta.built_ts);
      const metricsSha = await sha256Hex(metricsBuf);
      const promptSha = await sha256Hex(promptBuf);
      if (myGen !== GEN) return;

      const mOk = !metricsSha || !ident.input_sha256 || metricsSha === ident.input_sha256;
      const pOk = !promptSha || !ident.prompt_sha256 || promptSha === ident.prompt_sha256;
      if (!packMatch || !mOk || !pOk) {
        CURRENT = null;
        if (!RETRIED) {
          RETRIED = true;
          return fetchAndVerify(root);
        }
        renderError(root, `Snapshot MISMATCH (packMatch=${packMatch}, metricsSha=${mOk}, promptSha=${pOk}). Active verdict cleared; press Re-read SMI to retry.`);
        return;
      }
      RETRIED = false;
      const dec = new TextDecoder("utf-8");
      CURRENT = {
        verdict,
        metricsRaw: dec.decode(metricsBuf),
        promptRaw: dec.decode(promptBuf),
      };
      renderCard(root, CURRENT);
    } catch (e) {
      if (myGen !== GEN) return;
      renderError(root, `Could not load SMI verdict (${e && e.message ? e.message : "network error"}). Existing P02 packs remain usable.`);
    }
  }

  function renderError(root, msg) {
    clear(root);
    const head = el("div", "smi-head");
    head.appendChild(el("h2", "smi-title", "BTC Strategic Market Intelligence v1.0"));
    const pills = el("div", "smi-badges");
    pills.appendChild(el("span", "smi-pill stale", "UNAVAILABLE / MISMATCH"));
    head.appendChild(pills);
    root.appendChild(head);
    root.appendChild(el("div", "smi-banner err", msg));
    const btn = el("button", "smi-btn sec", "Re-read SMI");
    btn.onclick = () => { RETRIED = false; fetchAndVerify(root); };
    root.appendChild(btn);
  }

  function renderCard(root, snap) {
    const v = snap.verdict;
    const ident = v.identity || {};
    const safe = v.safety || {};
    const summ = v.summary || {};
    const pos = v.positions || {};
    const secs = v.sections || {};
    const ds = displayState(ident.analysis_cutoff_ts);
    const isLocked = safe.gate === "OBSERVATORY_ONLY";
    const isStale = ds.state === "STALE";
    const isStruct = ds.state === "STRUCTURE ONLY";

    clear(root);

    // Header
    const head = el("div", "smi-head");
    head.appendChild(el("h2", "smi-title", "BTC Strategic Market Intelligence v1.0"));
    const badges = el("div", "smi-badges");
    badges.appendChild(el("span", `smi-pill ${isLocked ? "lock" : "clear"}`, isLocked ? "OBSERVATORY ONLY · NO TRADE" : "SAFETY GATE CLEAR"));
    badges.appendChild(el("span", `smi-pill ${ds.cls}`, `${ds.state} · ${fmtAge(ds.ageS)}`));
    badges.appendChild(el("span", "smi-pill neutral", `PACK #${ident.pack_no}`));
    head.appendChild(badges);
    root.appendChild(head);

    root.appendChild(el("p", "smi-meta",
      `Cutoff: ${ident.cutoff_display || "—"} · Rules v${ident.rule_version} · Mode: ${ident.validation_mode} · Hub: ${(v.quality || {}).upstream_hub_status || "—"}`
    ));

    if (isStale) {
      root.appendChild(el("div", "smi-banner err",
        "STALE (>2h old) — Historical assessment only. Current directional headline suppressed; click Refresh ⇢ rebuild for fresh evidence."
      ));
    } else if (isStruct) {
      root.appendChild(el("div", "smi-banner",
        "STRUCTURE ONLY (15m–2h old) — Regime, S/R, and scenarios remain visible. Quote & fast warnings expired (>15m); refresh before acting."
      ));
    }

    // 15-second executive summary
    if (!isStale) {
      root.appendChild(el("p", "smi-oneliner", summ.one_liner || ""));
    }

    const grid = el("div", "smi-grid");
    const addBox = (lbl, val, sub) => {
      const b = el("div", "smi-box");
      b.appendChild(el("div", "smi-box-lbl", lbl));
      b.appendChild(el("div", "smi-box-val", val));
      if (sub) b.appendChild(el("div", "smi-box-sub", sub));
      grid.appendChild(b);
    };
    addBox("Binance BTCUSDT Spot", `$${fmtNum(summ.spot_ref_usd)}`, `24H ${fmtNum(summ.rolling_24h_low)} – ${fmtNum(summ.rolling_24h_high)} · obs ${summ.spot_utc || "—"}`);
    addBox("Immediate Risk", summ.immediate_risk_level || "Unknown", isStale ? "Historical only" : (summ.immediate_risk_note || ""));
    const btcDisp = isStale ? "Historical — refresh required" : (isStruct && !isLocked ? "Withheld (quote >15m)" : ((pos.holding_btc || {}).display_state || "—"));
    const usdtDisp = isStale ? "Historical — refresh required" : (isStruct && !isLocked ? "Withheld (quote >15m)" : ((pos.waiting_usdt || {}).display_state || "—"));
    addBox("If Holding BTC", btcDisp, (pos.holding_btc || {}).next_observation || "");
    addBox("If Holding USDT", usdtDisp, (pos.waiting_usdt || {}).next_observation || "");
    root.appendChild(grid);

    // 5-line readout
    const ro = el("div", "smi-readout");
    (v.readout || []).forEach(ln => ro.appendChild(el("p", "", ln)));
    root.appendChild(ro);

    // Independent AI comparison controls
    const actions = el("div", "smi-actions");
    const copyPackBtn = el("button", "smi-btn", "Copy Strategic Intelligence Pack");
    const copyVerdictBtn = el("button", "smi-btn sec", "Copy Engine Verdict");
    const statusMsg = el("p", "smi-status-msg",
      PINNED ? `Pinned comparison: PACK #${PINNED.verdict.identity.pack_no} (${PINNED.verdict.identity.cutoff_display})` : "Stage 1 copies prompt + metrics.json WITHOUT engine verdict for independent AI review."
    );
    const fallbackBox = el("div", "smi-fallback");
    fallbackBox.style.display = "none";

    async function doCopy(label, filename, text) {
      fallbackBox.style.display = "none";
      clear(fallbackBox);
      if (!text) {
        statusMsg.textContent = `Could not compose ${label} — marker check failed.`;
        return;
      }
      const kb = (text.length / 1024).toFixed(1);
      try {
        await navigator.clipboard.writeText(text);
        statusMsg.textContent = `Copied ${label} (${text.length.toLocaleString()} chars / ${kb} KB)${PINNED ? ` · pinned PACK #${PINNED.verdict.identity.pack_no}` : ""}`;
      } catch (_) {
        const ta = document.createElement("textarea");
        ta.value = text;
        const dl = el("button", "smi-btn sec", `Download ${filename}`);
        dl.onclick = () => downloadText(filename, text);
        fallbackBox.appendChild(el("div", "smi-kv", `Clipboard blocked (${kb} KB). Select all below or download:`));
        fallbackBox.appendChild(ta);
        fallbackBox.appendChild(dl);
        fallbackBox.style.display = "block";
        ta.focus();
        ta.select();
        statusMsg.textContent = `Manual copy/download opened for ${label} (${kb} KB).`;
      }
    }

    copyPackBtn.onclick = () => {
      PINNED = snap;
      const payload = buildPromptCopy(PINNED.promptRaw, PINNED.metricsRaw, PINNED.verdict);
      doCopy("Strategic Intelligence Pack", `SMI-Pack-${PINNED.verdict.identity.pack_no}.md`, payload);
    };
    copyVerdictBtn.onclick = () => {
      const target = PINNED || snap;
      const payload = buildVerdictCopy(target.verdict);
      doCopy("Engine Verdict", `SMI-Verdict-${target.verdict.identity.pack_no}.md`, payload);
    };

    actions.appendChild(copyPackBtn);
    actions.appendChild(copyVerdictBtn);
    root.appendChild(actions);
    root.appendChild(statusMsg);
    root.appendChild(fallbackBox);

    // 5 expandable sections
    const addDet = (title, builder) => {
      const d = document.createElement("details");
      d.className = "smi-det";
      d.appendChild(el("summary", "", title));
      const body = el("div", "smi-det-body");
      builder(body);
      d.appendChild(body);
      root.appendChild(d);
    };

    const kv = (parent, k, val) => {
      const p = el("div", "smi-kv");
      p.appendChild(el("b", "", k + ": "));
      p.appendChild(document.createTextNode(val == null ? "—" : String(val)));
      parent.appendChild(p);
    };

    // ① Capital Flow Divergence
    addDet("① Capital Flow Divergence", b => {
      const cf = secs.capital_flow_divergence || {};
      const ke = cf.kote_7d_vs_etf_5d || {};
      const mc = cf.macro_context || {};
      kv(b, "Cohort vs ETF", `${cf.cohort_vs_etf_status || "UNAVAILABLE"} — ${cf.cohort_vs_etf_reason || ""}`);
      kv(b, "Kote 7D vs US Spot ETF 5D", `${ke.verdict || "—"} — ${ke.note || ""}`);
      kv(b, "ETF 1D / 5D / 20D", `${ke.etf_1d_usd != null ? (ke.etf_1d_usd/1e6).toFixed(1) + "M" : "—"} / ${ke.etf_5d_usd != null ? (ke.etf_5d_usd/1e6).toFixed(1) + "M" : "—"} / ${ke.etf_20d_usd != null ? (ke.etf_20d_usd/1e9).toFixed(2) + "B" : "—"} USD (excl. ${(ke.etf_excludes || []).join(",") || "none"})`);
      kv(b, "Macro", `RV30 ${mc.rv30_pct}% · DXY ${mc.dxy} · Real10Y ${mc.real10y_pct}% · Net Liq $${mc.net_liquidity_usd_b}B · Fed ${mc.fed_target} · CPI YoY ${mc.cpi_yoy_pct}% · Core PCE ${mc.pce_core_yoy_pct}% · F&G ${mc.fear_greed}`);
      if (mc.calendar_note) kv(b, "Calendar Note", mc.calendar_note);
    });

    // ② Liquidity & Derivatives
    addDet("② Liquidity & Derivatives Positioning", b => {
      const ld = secs.liquidity_and_derivatives || {};
      if ((ld.l2_displayed_depth || []).length) {
        b.appendChild(el("div", "smi-kv", "Displayed L2 Order Book (snapshot only — persistence unknown):"));
        b.appendChild(makeTable(
          ["Band", "Bid BTC", "Ask BTC", "Imb %", "Covered Venues"],
          ld.l2_displayed_depth.map(x => [x.band_pct, fmtNum(x.bid_btc), fmtNum(x.ask_btc), fmtNum(x.imbalance_pct) + "%", (x.covered_venues || []).join(", ")])
        ));
      }
      b.appendChild(el("div", "smi-kv", "Matched Positioning Table (misaligned windows excluded from joint attribution):"));
      b.appendChild(makeTable(
        ["Win", "Align", "Px %", "OI Δ BTC", "OI Δ %", "Spot CVD", "Perp CVD", "BTC Liqs"],
        (ld.matched_positioning || []).map(w => [
          w.window, w.alignment_status, w.price_chg_pct, w.oi_delta_btc, w.oi_delta_pct,
          w.spot_cvd_btc, w.perp_cvd_btc, w.liq_status === "OK" ? `$${fmtNum((w.btc_liq_longs_usd||0)+(w.btc_liq_shorts_usd||0), 0)}` : "UNAVAILABLE"
        ])
      ));
      const f = ld.funding || {};
      const o = ld.options || {};
      kv(b, "OKX Funding", `Forecast ${f.okx_forecast_8h_pct}% (ann ${f.okx_forecast_ann_pct}%) · Last settled ${f.okx_last_settled_8h_pct}% · 90D pctl ${f.okx_90d_pctl}`);
      kv(b, "Deribit Options", `DVOL ${o.dvol} · ${o.target_expiry} (${o.dte} DTE) ATM IV ${o.atm_iv}% · Skew ${o.wing_skew_vol_pts} (${o.skew_method}) · P/C ${o.put_call_oi_ratio} · Max Pain $${fmtNum(o.max_pain_usd, 0)}`);
    });

    // ③ Structure & Anomalies (CCAM/EAC)
    addDet("③ Structure, Valuation & CCAM/EAC Safeguards", b => {
      const sa = secs.structure_and_anomalies || {};
      kv(b, "Daily Bias", `${sa.daily_bias} — ${sa.daily_note}`);
      kv(b, "4H Structure", `${sa.h4_bias} — ${sa.h4_note}`);
      const vp = sa.volume_profiles || {};
      kv(b, "Volume Profiles", `24H POC ${vp["24h"]?.poc} · 7D POC ${vp["7d"]?.poc} · 30D POC ${vp["30d"]?.poc} (${vp.note || ""})`);
      const ccamRows = Object.entries(sa.ccam || {}).map(([tf, c]) => [tf, c.status, `${c.covered_minutes}/${c.window_minutes}m`, c.tail_return_pct, c.relative_volume, (c.anomalies || []).join(", ") || "—"]);
      b.appendChild(makeTable(["CCAM TF", "Status", "Cov", "Tail %", "Rel Vol", "Flags"], ccamRows));
      const eacAll = [...(sa.eac_pending || []), ...(sa.eac_resolved || [])];
      if (eacAll.length) {
        b.appendChild(makeTable(
          ["EAC TF", "State", "Outcome", "Cov", "Post %", "Post CVD", "Window End (MYT)"],
          eacAll.map(e => [e.timeframe, e.state, e.outcome, `${e.covered_minutes}/60m`, e.post_return_pct, e.post_cvd_btc, e.window_end_exclusive_myt])
        ));
      }
    });

    // ④ Forward Scenarios
    addDet("④ Forward Scenarios (1–4 Weeks & 1–3 Months)", b => {
      const fs = secs.forward_scenarios || {};
      b.appendChild(makeTable(
        ["Scenario", "Setup", "Trigger", "Flow Confirmation", "Invalidation", "Next Zone"],
        (fs.scenarios || []).map(s => [s.scenario, s.setup, s.trigger, s.flow_confirmation, s.invalidation, s.next_zone])
      ));
      kv(b, "Leading Case", fs.leading_case || "None");
    });

    // ⑤ Capital Protection & Risks
    addDet("⑤ Capital Protection & Risk Matrix", b => {
      const cp = secs.capital_protection || {};
      const rows = Object.entries(cp.risks || {}).map(([k, r]) => [k, r.level, r.support, r.counterpoint]);
      b.appendChild(makeTable(["Risk", "Level", "Support", "Counterpoint"], rows));
    });

    // Optional on-demand Recent Journal loader
    const jDet = document.createElement("details");
    jDet.className = "smi-det";
    jDet.appendChild(el("summary", "", "Recent Verdict Journal (loads on demand)"));
    const jBody = el("div", "smi-det-body", "Click to load this month's journal…");
    jDet.appendChild(jBody);
    let jLoaded = false;
    jDet.ontoggle = async () => {
      if (!jDet.open || jLoaded) return;
      jLoaded = true;
      const month = (ident.cutoff_utc || new Date().toISOString()).slice(0, 7);
      try {
        const jr = await fetch(`smi/journal-${month}.jsonl?t=${Date.now()}`, { cache: "no-store" });
        if (!jr.ok) { jBody.textContent = `No journal file for ${month} yet.`; return; }
        const lines = (await jr.text()).trim().split("\n").filter(Boolean).slice(-10).reverse();
        clear(jBody);
        const parsed = lines.map(l => { try { return JSON.parse(l); } catch (_) { return null; } }).filter(Boolean);
        if (!parsed.length) { jBody.textContent = "Journal is empty."; return; }
        jBody.appendChild(makeTable(
          ["Pack", "Cutoff (MYT)", "Spot", "Gate", "Risk", "BTC", "USDT"],
          parsed.map(r => [`#${r.pack_no}`, r.snapshot_built_myt || "—", r.spot_ref_usd, r.safety_gate, r.immediate_risk_level, r.holding_btc_state, r.waiting_usdt_state])
        ));
      } catch (_) {
        jBody.textContent = "Could not load journal.";
      }
    };
    root.appendChild(jDet);
  }

  window.smiReread = () => {
    const root = document.getElementById(ROOT_ID);
    if (root) {
      RETRIED = false;
      fetchAndVerify(root);
    }
  };

  function init() {
    const root = document.getElementById(ROOT_ID);
    if (!root) return;
    window.smiReread = () => {
      RETRIED = false;
      fetchAndVerify(root);
    };
    injectStyle();
    fetchAndVerify(root);
    if (!TIMER) {
      TIMER = setInterval(() => {
        if (CURRENT) renderCard(root, CURRENT);
      }, 30000);
    }
    window.addEventListener("focus", () => {
      if (CURRENT) renderCard(root, CURRENT);
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
