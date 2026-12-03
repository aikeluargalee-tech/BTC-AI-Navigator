"use strict";

(function () {
  const esc = (s) =>
    String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  const tr = (k, fb) => (window.DeskI18n ? window.DeskI18n.t(k, fb) : fb) || fb;

  const fmtUsd = (v, dp = 2) => {
    if (v === null || v === undefined || Number.isNaN(Number(v))) return esc(tr("unavailable", "UNAVAILABLE"));
    const n = Number(v);
    const sign = n < 0 ? "-" : "";
    const a = Math.abs(n);
    if (a >= 1e9) return `${sign}$${(a / 1e9).toFixed(dp)}B`;
    if (a >= 1e6) return `${sign}$${(a / 1e6).toFixed(dp)}M`;
    return `${sign}$${a.toLocaleString("en-US", { minimumFractionDigits: dp, maximumFractionDigits: dp })}`;
  };

  const fmtSignedUsd = (v, dp = 1) => {
    if (v === null || v === undefined || Number.isNaN(Number(v))) return esc(tr("unavailable", "UNAVAILABLE"));
    const n = Number(v);
    const sign = n > 0 ? "+" : n < 0 ? "-" : "";
    const a = Math.abs(n);
    if (a >= 1e9) return `${sign}$${(a / 1e9).toFixed(dp)}B`;
    if (a >= 1e6) return `${sign}$${(a / 1e6).toFixed(dp)}M`;
    return `${sign}$${a.toLocaleString("en-US", { minimumFractionDigits: dp, maximumFractionDigits: dp })}`;
  };

  const fmtNum = (v, dp = 2, suffix = "") => {
    if (v === null || v === undefined || Number.isNaN(Number(v))) return esc(tr("unavailable", "UNAVAILABLE"));
    return `${Number(v).toLocaleString("en-US", { minimumFractionDigits: dp, maximumFractionDigits: dp })}${suffix}`;
  };

  const fmtSigned = (v, dp = 2, suffix = "") => {
    if (v === null || v === undefined || Number.isNaN(Number(v))) return esc(tr("unavailable", "UNAVAILABLE"));
    const n = Number(v);
    const sign = n > 0 ? "+" : "";
    return `${sign}${n.toLocaleString("en-US", { minimumFractionDigits: dp, maximumFractionDigits: dp })}${suffix}`;
  };

  const fmtTsPair = (tsSec) => {
    if (!tsSec) return "unstamped";
    const ms = Number(tsSec) * 1000;
    const u = new Date(ms);
    const s = new Date(ms + 8 * 3600 * 1000);
    const p2 = (n) => String(n).padStart(2, "0");
    const fmt = (d) => `${d.getUTCFullYear()}-${p2(d.getUTCMonth() + 1)}-${p2(d.getUTCDate())} ${p2(d.getUTCHours())}:${p2(d.getUTCMinutes())}`;
    return `${fmt(u)} UTC / ${fmt(s)} SGT`;
  };

  const STATE = {
    metrics: null,
    dataMd: "",
    gate: null,
    traps: null,
    promptDeep: "",
    liveSpot: null,
    uiMode: "simple",
    activeTab: "overview",
    vpWindow: "30d",
    trapPillar: "ALL",
    error: "",
  };

  const hintBox = (key, fb) => `<div class="hint-line">${esc(tr(key, fb))}</div>`;

  const bottomCard = (sentence) =>
    `<div class="bottom-card"><b>${esc(tr("bl_lbl", "Bottom Line:"))}</b>${esc(sentence)}</div>`;

  const tpl = (key, fb, vars) => {
    let s = tr(key, fb);
    for (const [k, v] of Object.entries(vars || {})) {
      s = s.replaceAll(`{${k}}`, String(v));
    }
    return s;
  };

  function banner(num, titleKey, titleFb, subKey, subFb) {
    return `
      <div class="mod-banner">
        <div class="wm">0${num}</div>
        <h2>${esc(tr(titleKey, titleFb))}</h2>
        <p>${esc(tr(subKey, subFb))}</p>
      </div>
    `;
  }

  function formatNextUpdate(builtTsSec) {
    const nowMs = Date.now();
    const d = new Date(nowMs);
    const cand = Date.UTC(d.getUTCFullYear(), d.getUTCMonth(), d.getUTCDate(), d.getUTCHours(), 11, 0, 0);
    const builtMs = (builtTsSec || 0) * 1000;
    if (nowMs >= cand && nowMs < cand + 180000 && builtMs < cand - 60000) {
      return tr("meta_due", "Updating (~1–3m)...");
    }
    const target = nowMs < cand ? cand : cand + 3600000;
    const rem = Math.max(0, Math.floor((target - nowMs) / 1000));
    const mins = Math.floor(rem / 60);
    const secs = rem % 60;
    return `${tr("meta_next", "Next Update in")} ${String(mins).padStart(2, "0")}m ${String(secs).padStart(2, "0")}s`;
  }

  function renderMetaStrip() {
    const el = document.getElementById("metaStrip");
    if (!el) return;
    if (STATE.error && !STATE.metrics) {
      el.innerHTML = `<span class="badge dn">ERROR</span> <span>${esc(STATE.error)}</span>`;
      return;
    }
    const m = STATE.metrics;
    if (!m) return;
    const spotRef = STATE.liveSpot?.binance || m.spot_flow?.live_spot_ref;
    const parts = String(m.built || "").split(" / ");
    const utcStr = parts[0] || m.built || "unstamped";
    const sgtStr = parts[1] || "";
    el.innerHTML = `
      ${!m.complete ? `<div><span class="badge warn">PARTIAL</span></div>` : ""}
      <div><b>${esc(tr("meta_updated", "Updated:"))}</b></div>
      <div>${esc(utcStr)}</div>
      ${sgtStr ? `<div>${esc(sgtStr)}</div>` : ""}
      <div id="nextUpdateText">${esc(formatNextUpdate(m.built_ts))}</div>
      ${spotRef ? `<div>${esc(tr("meta_spot", "Spot:"))} <b>${fmtUsd(spotRef, 2)}</b></div>` : ""}
    `;
  }

  function renderPlainRead(m, g) {
    const d1 = m.structure?.d1 || {};
    const h4 = m.structure?.h4 || {};
    const vp = m.structure?.volume_profile || {};
    const fl = m.flows || {};
    const oc = m.onchain || {};
    const cal = m.macro?.usd_calendar || {};

    const dist = d1.dist_sma200_pct;
    const h4Adx = h4.adx14;
    const etf5 = fl.us_spot_etf_netflow_usd?.["5d"];
    const sopr = oc.sopr;
    const calSoon = cal.next_high_minutes != null && cal.next_high_minutes <= 1440;

    let postureCls = "warn";
    let postureKey = "posture_mixed";
    if ((dist != null && dist < 0 && etf5 != null && etf5 < 0) || calSoon) {
      postureCls = "dn";
      postureKey = "posture_wait";
    } else if (dist != null && dist > 0 && (etf5 == null || etf5 >= 0) && !calSoon) {
      postureCls = "up";
      postureKey = "posture_up";
    }

    const h4s = h4Adx != null && h4Adx < 18 ? tr("h4_chop", "moving sideways") : tr("h4_trend", "trending cleanly");
    const trendTxt = tpl(dist != null && dist < 0 ? "t_trend_dn" : "t_trend_up", "", {
      dist: dist != null ? fmtSigned(dist, 1, "%") : "N/A",
      h4s,
    });
    const etfTxt = etf5 != null
      ? tpl(etf5 < 0 ? "t_etf_out" : "t_etf_in", "", { etf5: fmtSignedUsd(etf5, 1) })
      : "";
    const soprTxt = sopr != null
      ? tpl(sopr < 1 ? "t_sopr_loss" : "t_sopr_gain", "", { sopr: fmtNum(sopr, 3) })
      : "";
    const riskTxt = calSoon
      ? tpl("t_cal_soon", "", { title: cal.next_high_title || "USD Data", hrs: (cal.next_high_minutes / 60).toFixed(1) })
      : tr("t_cal_ok", "No urgent High-impact US macro release inside 24h.");

    const ceilPx = g?.anchors?.resistance?.price || vp.vah;
    const fairPx = vp.poc;
    const floorPx = g?.anchors?.support?.price || vp.val;
    const cutPx = g?.anchors?.invalidation?.price;

    const blKey = postureCls === "dn" ? "bl_1_wait" : postureCls === "up" ? "bl_1_up" : "bl_1_mixed";
    STATE.blOverview = tpl(blKey, "", {
      floor: fmtUsd(floorPx, 0),
      ceil: fmtUsd(ceilPx, 0),
      etf5: etf5 != null ? fmtSignedUsd(etf5, 1) : "N/A",
    });

    return `
      <div class="plain-card">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:6px;">
          <b style="font-size:13px;">${esc(tr("plain_title", "Plain-English Market Read"))}</b>
          <span class="badge ${postureCls}" style="font-size:11px;padding:3px 8px;">${esc(tr(postureKey, "CAUTIOUS"))}</span>
        </div>
        <div class="plain-points">
          <div class="plain-point"><strong>${esc(tr("lbl_trend", "1. Trend & Momentum"))}</strong>${esc(trendTxt)}</div>
          <div class="plain-point"><strong>${esc(tr("lbl_money", "2. Big Money & Holders"))}</strong>${esc(`${etfTxt} ${soprTxt}`.trim())}</div>
          <div class="plain-point"><strong>${esc(tr("lbl_risk", "3. Next Major Catalyst"))}</strong>${esc(riskTxt)}</div>
        </div>
        <div style="font-size:10px;font-weight:700;text-transform:uppercase;color:var(--muted);margin:6px 0 4px;">${esc(tr("lbl_levels", "Key Price Levels to Watch"))}</div>
        <div class="grid-${cutPx ? "4" : "3"}">
          <div class="stat"><div class="k">${esc(tr("lvl_ceil", "Ceiling"))}</div><div class="v dn-txt">${fmtUsd(ceilPx, 0)}</div></div>
          <div class="stat"><div class="k">${esc(tr("lvl_fair", "High-Volume Magnet (POC)"))}</div><div class="v warn-txt">${fmtUsd(fairPx, 0)}</div></div>
          <div class="stat"><div class="k">${esc(tr("lvl_floor", "Floor (Support)"))}</div><div class="v up-txt">${fmtUsd(floorPx, 0)}</div></div>
          ${cutPx ? `<div class="stat"><div class="k">${esc(tr("lvl_cut", "Invalidation"))}</div><div class="v dn-txt">${fmtUsd(cutPx, 0)}</div></div>` : ""}
        </div>
      </div>
    `;
  }

  function renderOverview() {
    const host = document.getElementById("tab-overview");
    const m = STATE.metrics;
    if (!m) {
      host.innerHTML = `<div class="card">${esc(tr("loading", "Loading..."))}</div>`;
      return;
    }
    const sf = m.spot_flow || {};
    const venues = Object.assign({}, sf.venues || {}, STATE.liveSpot || {});
    const vKeys = ["binance", "coinbase", "kraken", "okx"].filter((k) => venues[k] != null);
    const vals = vKeys.map((k) => venues[k]);
    const spread = vals.length >= 2 ? ((Math.max(...vals) - Math.min(...vals)) / Math.min(...vals)) * 100 : sf.venue_spread_pct;
    const agree = spread != null ? spread <= 0.25 : sf.venues_agree;

    const g = STATE.gate;
    const d1 = m.structure?.d1 || {};
    const h4 = m.structure?.h4 || {};
    const der = m.derivs || {};
    const fl = m.flows || {};
    const oc = m.onchain || {};
    const cal = m.macro?.usd_calendar || {};

    let gateHtml = `
      <div class="stat">
        <div class="k">BTC-GATE-Protocol</div>
        <div class="v">${esc(tr("unavailable", "UNAVAILABLE"))}</div>
      </div>
    `;
    if (g) {
      const verdictCls = g.verdict === "WAIT" ? "warn" : "up";
      const gCls = g.layer_g?.status === "CLEAR" ? "up" : "dn";
      const spot = sf.live_spot_ref || g.live_price;
      const anchorDist = (px) => (spot && px ? fmtSigned(((px / spot) - 1) * 100, 2, "%") : "");
      gateHtml = `
        <div class="actions" style="margin-bottom:8px;">
          <span class="badge ${verdictCls}">VERDICT: ${esc(g.verdict)}</span>
          <span class="badge ${gCls}">G: ${esc(g.layer_g?.status || "?")}</span>
          <span class="badge">A: ${esc(g.layer_a?.band_status || "?")}</span>
          <span class="badge">T: ${esc(g.layer_t?.state || "?")}</span>
          <span class="badge">E: ${esc(g.layer_e?.state || "?")}</span>
          <span class="mut">Eval: ${esc(g.evaluated_utc)} (${esc(g.source)})</span>
        </div>
        <div style="margin-bottom:8px;"><b>Reason:</b> ${esc(g.reason || "—")} · <b>Layer G:</b> ${esc(g.layer_g?.reason || "—")}</div>
        <div class="grid-3">
          <div class="stat"><div class="k">OBSERVED Resistance</div><div class="v dn-txt">${fmtUsd(g.anchors?.resistance?.price, 1)}</div><div class="sub">${esc(g.anchors?.resistance?.date)} (${anchorDist(g.anchors?.resistance?.price)})</div></div>
          <div class="stat"><div class="k">OBSERVED Support</div><div class="v up-txt">${fmtUsd(g.anchors?.support?.price, 1)}</div><div class="sub">${esc(g.anchors?.support?.date)} (${anchorDist(g.anchors?.support?.price)})</div></div>
          <div class="stat"><div class="k">Invalidation Anchor</div><div class="v warn-txt">${fmtUsd(g.anchors?.invalidation?.price, 1)}</div><div class="sub">${esc(g.anchors?.invalidation?.date)} (${anchorDist(g.anchors?.invalidation?.price)})</div></div>
        </div>
      `;
    }

    const calText = cal.status === "UNAVAILABLE"
      ? esc(tr("unavailable", "UNAVAILABLE"))
      : cal.next_high_title
        ? `${esc(cal.next_high_title)} (${(Number(cal.next_high_minutes || 0) / 60).toFixed(1)}h)`
        : "No High event pending";

    const plainHtml = renderPlainRead(m, g);

    host.innerHTML = `
      ${banner(1, "hdr_1", "DECISION & SPOT TAPE", "hdr_1_sub", "Plain-English market health check first, followed by live prices and key levels.")}
      ${bottomCard(STATE.blOverview || "")}
      ${plainHtml}

      <div class="card">
        <h3>
          <span>${esc(tr("venues_title", "Live Spot Venues & Coinbase Premium"))}</span>
          <span class="badge ${agree ? "up" : "warn"}">${agree ? "VENUES AGREE" : "SPREAD ELEVATED"} (${fmtNum(spread, 2, "%")})</span>
        </h3>
        <div class="grid-4" style="margin-bottom:8px;">
          ${vKeys.map((k) => `<div class="stat"><div class="k">${esc(k.toUpperCase())}</div><div class="v">${fmtUsd(venues[k], 2)}</div><div class="sub">${STATE.liveSpot?.[k] ? "Live tick" : "Snapshot"}</div></div>`).join("")}
        </div>
        <div class="grid-3 pro-only">
          <div class="stat"><div class="k">Coinbase Premium (Live)</div><div class="v ${Number(sf.coinbase_premium_bps) >= 0 ? "up-txt" : "dn-txt"}">${fmtSigned(sf.coinbase_premium_bps, 2, " bps")}</div><div class="sub">${fmtSignedUsd(sf.coinbase_premium_usd, 2)}</div></div>
          <div class="stat"><div class="k">Coinbase Premium (24H Avg)</div><div class="v">${fmtSigned(sf.coinbase_premium_24h_avg_bps, 2, " bps")}</div><div class="sub">7D Avg: ${fmtSigned(sf.coinbase_premium_7d_avg_bps, 2, " bps")}</div></div>
          <div class="stat"><div class="k">Spot Taker Buy Ratio (1D)</div><div class="v">${fmtNum(sf.last_1d_taker_buy_ratio_pct, 2, "%")}</div><div class="sub">Net taker: ${fmtSigned(sf.last_1d_net_taker_btc, 0, " BTC")}</div></div>
        </div>
      </div>

      ${g ? `<div class="card pro-only"><h3><span>${esc(tr("gate_title", "Spot Entry Filter (G → A → T → E)"))}</span></h3>${gateHtml}</div>` : ""}

      <div class="card pro-only">
        <h3><span>${esc(tr("pulse_title", "Key Market Signals Explained"))}</span></h3>
        <div class="grid-4">
          <div class="stat"><div class="k">1D Closed / ADX / RSI</div><div class="v">${fmtUsd(d1.close, 0)}</div><div class="sub">ADX ${fmtNum(d1.adx14, 1)} · RSI ${fmtNum(d1.rsi14, 1)} · 4H Pos ${fmtNum(h4.range_20?.close_pos_pct, 0, "%")}</div></div>
          <div class="stat"><div class="k">US Spot ETF (1D / 5D)</div><div class="v ${Number(fl.us_spot_etf_netflow_usd?.["5d"]) >= 0 ? "up-txt" : "dn-txt"}">${fmtSignedUsd(fl.us_spot_etf_netflow_usd?.["1d"], 1)}</div><div class="sub">5D: ${fmtSignedUsd(fl.us_spot_etf_netflow_usd?.["5d"], 1)} · 20D: ${fmtSignedUsd(fl.us_spot_etf_netflow_usd?.["20d"], 1)}</div></div>
          <div class="stat"><div class="k">Spot CVD 24H / Perp CVD 7D</div><div class="v">${fmtSigned(sf.spot_cvd_btc?.["24h"], 0, " BTC")}</div><div class="sub">OKX Perp 7D: ${fmtSigned(der.perp_cvd_btc?.["7d"], 0, " BTC")}</div></div>
          <div class="stat"><div class="k">MVRV / Algoros SOPR</div><div class="v">${fmtNum(oc.mvrv, 3)} / ${fmtNum(oc.sopr, 3)}</div><div class="sub">Next USD High: ${calText}</div></div>
        </div>
      </div>
      <div class="simple-note mut" style="margin-bottom:8px;">${esc(tr("pro_note", "Switch to Pro Terminal above to inspect full quant tables."))}</div>
      ${(m.sections || []).some((s) => s.status !== "OK")
        ? `<div class="card">
            <h3><span>Degraded Feeds</span></h3>
            <ul class="flag-list">
              ${(m.sections || []).filter((s) => s.status !== "OK").map((s) => `<li><b>${esc(s.title)}:</b> ${esc(s.status)} (${fmtNum(s.age_h, 1, "h")})</li>`).join("")}
            </ul>
          </div>`
        : ""}
    `;
  }

  function renderHistogram(vp, spot) {
    if (!vp) return `<div class="mut">${esc(tr("unavailable", "UNAVAILABLE"))}</div>`;
    const bins = vp.bins || [];
    if (!bins.length) return `<div class="mut">No histogram bins in feed yet (waiting for next hourly build).</div>`;
    const maxV = Math.max(...bins.map((b) => b.v), 1);
    const rows = bins.slice().reverse();
    return `
      <div class="grid-4" style="margin-bottom:8px;">
        <div class="stat"><div class="k">POC (${vp.days}D)</div><div class="v">${fmtUsd(vp.poc, 0)}</div><div class="sub">${vp.bars} closed 1H bars</div></div>
        <div class="stat"><div class="k">VAH</div><div class="v">${fmtUsd(vp.vah, 0)}</div><div class="sub">70% Value Area High</div></div>
        <div class="stat"><div class="k">VAL</div><div class="v">${fmtUsd(vp.val, 0)}</div><div class="sub">70% Value Area Low</div></div>
        <div class="stat"><div class="k">Interior HVN / LVN</div><div class="v" style="font-size:11px;">HVN: ${(vp.hvns || []).map((x) => fmtUsd(x, 0)).join(", ") || "none"}</div><div class="sub">LVN: ${(vp.lvns || []).map((x) => fmtUsd(x, 0)).join(", ") || "none"}</div></div>
      </div>
      <div class="vp-hist pro-only">
        ${rows
          .map((b) => {
            const w = Math.max(1, (b.v / maxV) * 100);
            const inVa = b.p >= vp.val && b.p <= vp.vah;
            const isPoc = Math.abs(b.p - vp.poc) < 51;
            const isSpot = spot && Math.abs(b.p - spot) < 51;
            const cls = [inVa ? "in-va" : "", isPoc ? "is-poc" : "", isSpot ? "is-spot" : ""].filter(Boolean).join(" ");
            const tag = isPoc ? "POC" : isSpot ? "SPOT" : "";
            return `
              <div class="vp-row ${cls}">
                <span>$${b.p.toLocaleString("en-US", { maximumFractionDigits: 0 })}</span>
                <div class="vp-bar-wrap"><div class="vp-bar" style="width:${w.toFixed(1)}%"></div></div>
                <span class="num">${tag || `${b.v.toFixed(0)}`}</span>
              </div>
            `;
          })
          .join("")}
      </div>
    `;
  }

  function renderStructure() {
    const host = document.getElementById("tab-structure");
    const m = STATE.metrics;
    if (!m) return;
    const st = m.structure || {};
    const d1 = st.d1 || {};
    const h4 = st.h4 || {};
    const h1 = st.h1 || {};
    const spot = m.spot_flow?.live_spot_ref || h1.close;
    const vp = STATE.vpWindow === "7d" ? st.volume_profile_7d : st.volume_profile;
    const book = m.spot_flow?.l2_order_book || {};
    const liq = m.derivs?.liquidations_estimated_cmc || {};

    const bl2 = (() => {
      const vp30 = st.volume_profile || {};
      if (!vp30.val || !vp30.vah || !spot) return "";
      const blKey = spot < vp30.val ? "bl_2_below" : spot > vp30.vah ? "bl_2_above" : "bl_2_in";
      return bottomCard(tpl(blKey, "", {
        spot: fmtUsd(spot, 0),
        val: fmtUsd(vp30.val, 0),
        vah: fmtUsd(vp30.vah, 0),
        poc: fmtUsd(vp30.poc, 0),
      }));
    })();

    host.innerHTML = `
      ${banner(2, "hdr_2", "STRUCTURE, VWAP & LIQUIDITY", "hdr_2_sub", "Closed UTC bars (1D/4H/1H), 30D & 7D Volume Profiles, L2 resting depth & modeled liquidations.")}
      ${bl2}

      <div class="card">
        <h3><span>Multi-Timeframe Indicators (Primary: ${esc(st.venue || "—")} ${esc(st.symbol || "")})</span></h3>
        ${hintBox("hint_adx", "Trend strength & oversold/overbought guide.")}
        <div class="tbl-wrap"><table>
          <thead><tr><th>TF</th><th class="num">Closed Close</th><th class="num">ATR14 (Wilder)</th><th class="num">ADX14 (Wilder)</th><th class="num">RSI14 (Wilder)</th><th>Context</th></tr></thead>
          <tbody>
            <tr>
              <td><b>1D UTC</b></td>
              <td class="num">${fmtUsd(d1.close, 2)}</td>
              <td class="num">${fmtUsd(d1.atr14, 2)} (${fmtNum(d1.atr14_pct, 2, "%")})</td>
              <td class="num">${fmtNum(d1.adx14, 1)}</td>
              <td class="num">${fmtNum(d1.rsi14, 1)}</td>
              <td>SMA50 ${fmtUsd(d1.sma50, 0)} · SMA200 ${fmtUsd(d1.sma200, 0)} (${fmtSigned(d1.dist_sma200_pct, 2, "%")}) · EMA21 ${fmtUsd(d1.ema21, 0)} (${fmtSigned(d1.dist_ema21_pct, 2, "%")})</td>
            </tr>
            <tr>
              <td><b>4H UTC</b></td>
              <td class="num">${fmtUsd(h4.close, 2)}</td>
              <td class="num">${fmtUsd(h4.atr14, 2)}</td>
              <td class="num">${fmtNum(h4.adx14, 1)}</td>
              <td class="num">${fmtNum(h4.rsi14, 1)}</td>
              <td>20-bar: ${fmtUsd(h4.range_20?.low, 0)}–${fmtUsd(h4.range_20?.high, 0)} (${spot && h4.range_20?.low && spot < h4.range_20.low ? "live below low" : `live ${fmtNum(h4.range_20?.live_pos_pct, 0, "%")}`}) · 60-bar: ${fmtUsd(h4.range_60?.low, 0)}–${fmtUsd(h4.range_60?.high, 0)}</td>
            </tr>
            <tr>
              <td><b>1H UTC</b></td>
              <td class="num">${fmtUsd(h1.close, 2)}</td>
              <td class="num">${fmtUsd(h1.atr14, 2)}</td>
              <td class="num">—</td>
              <td class="num">—</td>
              <td>7D VWAP ${fmtUsd(h1.rolling_vwap_7d, 2)} · 30D VWAP ${fmtUsd(h1.rolling_vwap_30d, 2)} · AVWAP High ${fmtUsd(h1.anchored_vwap_swing_high?.vwap, 2)} · AVWAP Low ${fmtUsd(h1.anchored_vwap_swing_low?.vwap, 2)}</td>
            </tr>
          </tbody>
        </table></div>
      </div>

      <div class="grid-2">
        <div class="card pro-only">
          <h3><span>Observed 1D Fractal Pivots (k=2)</span></h3>
          <div class="tbl-wrap"><table>
            <thead><tr><th>Type</th><th>Date (UTC)</th><th class="num">Price</th><th class="num">vs Spot</th></tr></thead>
            <tbody>
              ${(d1.pivots?.highs || []).slice().reverse().map((p) => `<tr><td class="dn-txt">High</td><td>${esc(p.date)}</td><td class="num">${fmtUsd(p.price, 2)}</td><td class="num">${fmtSigned(((p.price / spot) - 1) * 100, 2, "%")}</td></tr>`).join("")}
              ${(d1.pivots?.lows || []).slice().reverse().map((p) => `<tr><td class="up-txt">Low</td><td>${esc(p.date)}</td><td class="num">${fmtUsd(p.price, 2)}</td><td class="num">${fmtSigned(((p.price / spot) - 1) * 100, 2, "%")}</td></tr>`).join("")}
            </tbody>
          </table></div>
        </div>

        <div class="card">
          <h3><span>${esc(tr("book_title", "Visible L2 Order Book vs Estimated Liquidations"))}</span></h3>
          ${hintBox("hint_book", "L2 order book is real resting liquidity; liquidations are estimates.")}
          <div style="margin-bottom:8px;"><b>Visible Resting Book</b> (${esc((book.venues || []).join("+") || tr("unavailable", "UNAVAILABLE"))})</div>
          <div class="tbl-wrap"><table style="margin-bottom:10px;">
            <thead><tr><th>Band</th><th class="num">Bid BTC</th><th class="num">Ask BTC</th><th class="num">Imbalance</th></tr></thead>
            <tbody>
              ${Object.keys(book.bands || {}).length
                ? Object.entries(book.bands).map(([k, v]) => `<tr><td>±${esc(k)}%</td><td class="num">${fmtNum(v.bid_btc, 1)}</td><td class="num">${fmtNum(v.ask_btc, 1)}</td><td class="num">${fmtSigned(v.imb_pct, 1, "%")}</td></tr>`).join("")
                : `<tr><td colspan="4" class="mut">${esc(tr("unavailable", "UNAVAILABLE"))}</td></tr>`}
            </tbody>
          </table></div>
          <div class="mut" style="margin-bottom:10px;">Top resting walls: Bid ${fmtUsd(book.top_bid_wall?.price, 0)}${book.top_bid_wall ? ` (${fmtNum(book.top_bid_wall.btc, 1)} BTC ${esc(book.top_bid_wall.venue)})` : ""} · Ask ${fmtUsd(book.top_ask_wall?.price, 0)}${book.top_ask_wall ? ` (${fmtNum(book.top_ask_wall.btc, 1)} BTC ${esc(book.top_ask_wall.venue)})` : ""}</div>
          <div><b>CMC Estimated Liquidations</b> <span class="badge warn">ESTIMATED</span></div>
          <div class="sub mut" style="margin-top:4px;">24H Total ${fmtUsd(liq.total_24h_usd, 1)} (Longs ${fmtUsd(liq.longs_24h_usd, 1)} / Shorts ${fmtUsd(liq.shorts_24h_usd, 1)}) · 24H Shorts ${liq.shorts_cluster_24h != null ? `~$${fmtNum(liq.shorts_cluster_24h, 0)}` : tr("unavailable", "UNAVAILABLE")} · Longs ${liq.longs_cluster_24h != null ? `~$${fmtNum(liq.longs_cluster_24h, 0)}` : tr("unavailable", "UNAVAILABLE")} · 7D Top Magnet ${fmtUsd(liq.magnet_7d, 0)} · Pool skew: ${fmtNum(liq.above_share_pct, 1, "%")} above spot</div>
        </div>
      </div>

      <div class="card">
        <h3>
          <span>${esc(tr("vp_title", "Volume Profile Histogram ($100 Bins, 70% VA)"))}</span>
          <span class="vp-controls">
            <button type="button" class="btn ${STATE.vpWindow === "30d" ? "active" : ""}" data-vp-win="30d">30D Profile</button>
            <button type="button" class="btn ${STATE.vpWindow === "7d" ? "active" : ""}" data-vp-win="7d">7D Profile</button>
          </span>
        </h3>
        ${hintBox("hint_vp", "POC attracts price; VAH/VAL bound the 70% value area.")}
        ${renderHistogram(vp, spot)}
      </div>
    `;
  }

  function renderFlows() {
    const host = document.getElementById("tab-flows");
    const m = STATE.metrics;
    if (!m) return;
    const der = m.derivs || {};
    const oi = der.open_interest || {};
    const opt = der.options || {};
    const sf = m.spot_flow || {};
    const oc = m.onchain || {};
    const fl = m.flows || {};
    const mac = m.macro || {};

    const bl3 = (() => {
      const etf5 = fl.us_spot_etf_netflow_usd?.["5d"];
      const sopr = oc.sopr;
      const scvd7 = sf.spot_cvd_btc?.["7d"];
      const longpct = der.okx_top_trader?.long_pct;
      const blKey = etf5 != null && etf5 < 0 ? (sopr != null && sopr < 1 ? "bl_3_out_loss" : "bl_3_out_gain") : "bl_3_in";
      return bottomCard(tpl(blKey, "", {
        etf5: etf5 != null ? fmtSignedUsd(etf5, 1) : "N/A",
        scvd7: scvd7 != null ? fmtSigned(scvd7, 0, " BTC") : "N/A",
        sopr: sopr != null ? fmtNum(sopr, 3) : "N/A",
        longpct: longpct != null ? `${Number(longpct).toFixed(0)}%` : "N/A",
      }));
    })();

    host.innerHTML = `
      ${banner(3, "hdr_3", "DERIVATIVES, ON-CHAIN & MACRO", "hdr_3_sub", "OKX + Deribit positioning, CoinMetrics MVRV, Algoros single-ledger SOPR, ETF & Stablecoin flows.")}
      ${bl3}

      <div class="grid-2">
        <div class="card">
          <h3><span>Perpetuals & Executed CVD</span></h3>
          ${hintBox("hint_funding", "Funding rate guide.")}
          ${hintBox("hint_cvd", "Spot vs Perp CVD guide.")}
          <div class="grid-2">
            <div class="stat"><div class="k">OKX / Deribit 8h Funding</div><div class="v">${fmtSigned(der.funding_8h_pct?.okx, 4, "%")}</div><div class="sub">Deribit ${fmtSigned(der.funding_8h_pct?.deribit, 4, "%")} · 90D Pct ${fmtNum(der.okx_funding_percentile_90d, 1)}/100</div></div>
            <div class="stat"><div class="k">Perp Open Interest</div><div class="v">${fmtNum(oi.okx_btc, 0, " BTC")}</div><div class="sub">OKX ${fmtUsd(oi.okx_usd, 2)} (4H ${fmtSigned(oi.okx_4h_delta_pct, 2, "%")}, 24H ${fmtSigned(oi.okx_24h_delta_pct, 2, "%")}) · Deribit ${fmtNum(oi.deribit_btc, 0, " BTC")}</div></div>
            <div class="stat"><div class="k">Executed Spot CVD (Binance)</div><div class="v">${fmtSigned(sf.spot_cvd_btc?.["24h"], 0, " BTC")}</div><div class="sub">7D: ${fmtSigned(sf.spot_cvd_btc?.["7d"], 0)} · 30D: ${fmtSigned(sf.spot_cvd_btc?.["30d"], 0)}</div></div>
            <div class="stat"><div class="k">Perp CVD (OKX) & L/S</div><div class="v">${fmtSigned(der.perp_cvd_btc?.["7d"], 0, " BTC")} (7D)</div><div class="sub">30D: ${fmtSigned(der.perp_cvd_btc?.["30d"], 0)} · Top L/S ${fmtNum(der.okx_top_trader?.ls_ratio, 2)} (${fmtNum(der.okx_top_trader?.long_pct, 1, "%")} long)</div></div>
          </div>
        </div>

        <div class="card">
          <h3><span>Deribit Options & Volatility</span></h3>
          ${hintBox("hint_dvol", "DVOL options fear gauge.")}
          <div class="grid-2" style="margin-bottom:8px;">
            <div class="stat"><div class="k">DVOL & Variance Premium</div><div class="v">${fmtNum(opt.dvol, 2, "%")}</div><div class="sub">${opt.dvol_percentile != null ? `${fmtNum(opt.dvol_percentile, 1)}/100${opt.dvol_window_days != null ? ` (${opt.dvol_window_days}d)` : ""}` : tr("unavailable", "UNAVAILABLE")} · DVOL−RV30 ${fmtSigned(opt.variance_premium, 2, " pts")}</div></div>
            <div class="stat"><div class="k">Target Expiry (${esc(opt.target_expiry || "—")})</div><div class="v">ATM IV ${fmtNum(opt.atm_iv, 1, "%")}</div><div class="sub">Wing Skew ${fmtSigned(opt.wing_skew, 1, " pts")} · Total OI ${fmtNum(opt.total_oi_contracts, 0)}</div></div>
          </div>
          <div class="tbl-wrap pro-only"><table>
            <thead><tr><th>Expiry</th><th class="num">DTE</th><th class="num">OI Contracts</th></tr></thead>
            <tbody>
              ${(opt.upcoming_expiries || []).map((e) => `<tr><td>${esc(e.expiry)}</td><td class="num">${fmtNum(e.dte, 1, "d")}</td><td class="num">${fmtNum(e.oi_contracts, 0)}</td></tr>`).join("")}
              ${opt.largest_expiry ? `<tr><td><b>${esc(opt.largest_expiry.expiry)} (Largest)</b></td><td class="num">${fmtNum(opt.largest_expiry.dte, 1, "d")}</td><td class="num">${fmtNum(opt.largest_expiry.oi_contracts, 0)}</td></tr>` : (!opt.upcoming_expiries?.length ? `<tr><td colspan="3" class="mut">${esc(tr("unavailable", "UNAVAILABLE"))}</td></tr>` : "")}
            </tbody>
          </table></div>
        </div>
      </div>

      <div class="grid-2">
        <div class="card">
          <h3><span>On-Chain Valuation (CoinMetrics + Algoros)</span></h3>
          ${hintBox("hint_sopr", "SOPR >1 profit / <1 loss.")}
          ${hintBox("hint_mvrv", "MVRV ratio vs cost basis.")}
          <div class="grid-2" style="margin-bottom:8px;">
            <div class="stat"><div class="k">MVRV & Realised (Derived)</div><div class="v">${fmtNum(oc.mvrv, 3)} (${fmtNum(oc.price_to_realised_ratio, 2)}x)</div><div class="sub">Realised ${fmtUsd(oc.realised_price_derived_usd, 2)} · CM 30D ${fmtSigned(oc.mvrv_30d_pct, 1, "%")}</div></div>
            <div class="stat"><div class="k">Algoros Single-Ledger SOPR</div><div class="v">${fmtNum(oc.sopr, 3)} / aSOPR ${fmtNum(oc.asopr, 3)}</div><div class="sub">STH ${fmtNum(oc.sth_sopr, 3)} · LTH ${fmtNum(oc.lth_sopr, 3)} (${esc(fmtTsPair(oc.sopr_ts))})</div></div>
          </div>
          <div class="stat"><div class="k">Network & Declared Gap</div><div class="v" style="font-size:12px;">Active Addr ${fmtNum(oc.active_addresses, 0)} · Miner Issuance ${fmtUsd(oc.miner_issuance_usd, 1)}</div><div class="sub">Exchange Netflow: <b>${esc(oc.exchange_netflow ?? "UNAVAILABLE — paid on-chain tier only")}</b></div></div>
        </div>

        <div class="card">
          <h3><span>Capital Flows & Macro</span></h3>
          ${hintBox("hint_etf", "ETF inflow/outflow guide.")}
          ${hintBox("hint_macro", "Yields & DXY macro pressure.")}
          <div class="tbl-wrap"><table>
            <thead><tr><th>Series</th><th class="num">Latest</th><th class="num">Delta</th><th>Source</th></tr></thead>
            <tbody>
              <tr><td>US Spot BTC ETF</td><td class="num">${fmtSignedUsd(fl.us_spot_etf_netflow_usd?.["1d"], 1)}</td><td class="num">5D ${fmtSignedUsd(fl.us_spot_etf_netflow_usd?.["5d"], 1)} · 20D ${fmtSignedUsd(fl.us_spot_etf_netflow_usd?.["20d"], 1)}</td><td>CMC</td></tr>
              <tr><td>Pegged Stablecoins</td><td class="num">${fmtUsd(fl.stablecoin_pegged_usd?.supply_usd, 2)}</td><td class="num">7D ${fmtSigned(fl.stablecoin_pegged_usd?.change_7d_pct, 2, "%")} · 30D ${fmtSigned(fl.stablecoin_pegged_usd?.change_30d_pct, 2, "%")}</td><td>DefiLlama</td></tr>
              <tr><td>US 10Y / Real 10Y</td><td class="num">${fmtNum(mac.us10y?.value, 2, "%")} / ${fmtNum(mac.real10y?.value, 2, "%")}</td><td class="num">5D ${fmtSigned(mac.us10y?.change_5d_pct, 2, "%")}</td><td>Yahoo / FRED</td></tr>
              <tr><td>DXY / VIX</td><td class="num">${fmtNum(mac.dxy?.value, 2)} / ${fmtNum(mac.vix?.value, 2)}</td><td class="num">DXY ${fmtSigned(mac.dxy?.change_5d_pct, 2, "%")} · VIX ${fmtSigned(mac.vix?.change_5d_pct, 2, "%")}</td><td>Yahoo</td></tr>
              <tr><td>S&amp;P 500 (BTC Corr)</td><td class="num">${fmtNum(mac.spx?.value, 2)}</td><td class="num">5D ${fmtSigned(mac.spx?.change_5d_pct, 2, "%")} (r=${fmtSigned(mac.btc_spx_corr?.value, 2)})</td><td>Yahoo / ${mac.btc_spx_corr?.window_days || 60}d</td></tr>
            </tbody>
          </table></div>
        </div>
      </div>
    `;
  }

  function evaluateTrapLights(m, g) {
    if (!m) return [];
    const st = m.structure || {};
    const sf = m.spot_flow || {};
    const der = m.derivs || {};
    const fl = m.flows || {};
    const cal = m.macro?.usd_calendar || {};
    const spot = sf.live_spot_ref || st.d1?.close || 0;

    const lights = [];
    const h4Adx = st.h4?.adx14;
    if (h4Adx != null && h4Adx < 18) {
      lights.push({ id: "t1", level: "WATCH", name: "4H Compression / Chop Regime", detail: `4H ADX14 is ${h4Adx.toFixed(1)} (<18) — breakout fakeouts common without 4H/1D close confirmation.` });
    }
    const distEma = st.d1?.dist_ema21_pct;
    if (distEma != null && Math.abs(distEma) >= 6) {
      lights.push({ id: "t3", level: "WATCH", name: "1D EMA21 Stretch", detail: `1D close is ${fmtSigned(distEma, 2, "%")} vs EMA21 (${fmtUsd(st.d1?.ema21, 0)}) — avoid chasing away from mean.` });
    }
    const mag = der.liquidations_estimated_cmc?.magnet_7d;
    if (mag && spot && Math.abs((mag / spot - 1) * 100) <= 7.5) {
      lights.push({ id: "t4", level: "INFO", name: "7D Est. Liquidation Magnet Near", detail: `CMC 7D magnet ~$${Number(mag).toLocaleString()} (${fmtSigned((mag / spot - 1) * 100, 1, "%")} vs spot) — modeled estimate, wait for sweep/reclaim.` });
    }
    const lsLong = der.okx_top_trader?.long_pct;
    const f8 = der.funding_8h_pct?.okx;
    if (lsLong != null && lsLong >= 65) {
      lights.push({ id: "t8", level: "WATCH", name: "Crowded Long Account Skew", detail: `OKX top traders ${lsLong.toFixed(1)}% long (L/S ${fmtNum(der.okx_top_trader?.ls_ratio, 2)}) while funding is ${fmtSigned(f8, 4, "%")}.` });
    }
    const sCvd7 = sf.spot_cvd_btc?.["7d"];
    const pCvd7 = der.perp_cvd_btc?.["7d"];
    if (sCvd7 != null && pCvd7 != null && sCvd7 * pCvd7 < 0) {
      lights.push({ id: "t10", level: "INFO", name: "7D Spot vs Perp CVD Divergence", detail: `Binance Spot CVD 7D is ${fmtSigned(sCvd7, 0, " BTC")} while OKX Perp CVD 7D is ${fmtSigned(pCvd7, 0, " BTC")}.` });
    }
    const etf5 = fl.us_spot_etf_netflow_usd?.["5d"];
    if (etf5 != null && etf5 < 0) {
      lights.push({ id: "t12", level: Math.abs(etf5) >= 5e8 ? "ALERT" : "WATCH", name: "US Spot ETF 5D Net Outflow", detail: `5D ETF flow ${fmtSignedUsd(etf5, 1)} (20D ${fmtSignedUsd(fl.us_spot_etf_netflow_usd?.["20d"], 1)}) — treat intraday bounces with skepticism until inflows return.` });
    }
    if ((cal.next_high_minutes != null && cal.next_high_minutes <= 1440) || (g && g.layer_g?.status !== "CLEAR")) {
      lights.push({ id: "t13", level: "ALERT", name: "Tier-1 USD Event / Layer G Proximity", detail: cal.next_high_title ? `${cal.next_high_title} in ${(cal.next_high_minutes / 60).toFixed(1)}h.` : esc(g?.layer_g?.reason || "Active macro event gate") });
    }
    return lights;
  }

  function renderTraps() {
    const host = document.getElementById("tab-traps");
    const m = STATE.metrics;
    const cal = m?.macro?.usd_calendar || {};
    const lights = evaluateTrapLights(m, STATE.gate);
    const tData = STATE.traps || {};
    const pillars = tData.pillars || [];
    const items = (tData.items || []).filter((it) => STATE.trapPillar === "ALL" || it.pillar_key === STATE.trapPillar);

    host.innerHTML = `
      ${banner(4, "hdr_4", "USD MACRO CALENDAR & 16+1 TRAPS", "hdr_4_sub", "Live upcoming USD event countdown + Spot Trap radar auto-lit from Navigator metrics.")}

      <div class="card">
        <h3>
          <span>${esc(tr("cal_title", "Upcoming USD Macro Releases (ForexFactory)"))}</span>
          <span class="badge ${cal.status === "OK" ? "up" : cal.status === "CARRIED" ? "warn" : "dn"}">${esc(cal.status || "UNAVAILABLE")}</span>
        </h3>
        ${cal.events && cal.events.length
          ? `<div class="tbl-wrap"><table>
              <thead><tr><th>UTC Time</th><th>Impact</th><th>Event</th><th>Forecast</th><th>Previous</th></tr></thead>
              <tbody>
                ${cal.events.map((e) => `
                  <tr>
                    <td>${esc(e.utc)}</td>
                    <td><span class="badge ${e.impact === "High" ? "dn" : "warn"}">${esc(e.impact)}</span></td>
                    <td><b>${esc(e.title)}</b></td>
                    <td>${esc(e.forecast || "—")}</td>
                    <td>${esc(e.previous || "—")}</td>
                  </tr>
                `).join("")}
              </tbody>
            </table></div>`
          : `<div class="mut">${esc(cal.reason || "No upcoming High/Medium USD events or calendar unavailable.")}</div>`
        }
      </div>

      <div class="card">
        <h3><span>${esc(tr("radar_title", "Auto-Lit Spot Trap Radar"))}</span> <span class="badge acc">${lights.length} ACTIVE LIGHTS</span></h3>
        ${lights.length
          ? `<div class="grid-2">${lights.map((l) => `
              <div class="stat">
                <div class="k"><span class="badge ${l.level === "ALERT" ? "dn" : l.level === "WATCH" ? "warn" : "acc"}">${esc(l.level)}</span> ${esc(l.name)}</div>
                <div class="sub" style="margin-top:4px;color:var(--text);">${esc(l.detail)}</div>
              </div>
            `).join("")}</div>`
          : `<div class="mut">No automated trap lights elevated in current snapshot.</div>`
        }
      </div>

      <div class="card">
        <h3>
          <span>${esc(tr("guide_title", "16+1 Spot Trap Field Guide"))}</span>
          <span class="vp-controls">
            <button type="button" class="btn ${STATE.trapPillar === "ALL" ? "active" : ""}" data-pillar="ALL">ALL (${(tData.items || []).length})</button>
            ${pillars.map((p) => `<button type="button" class="btn ${STATE.trapPillar === p.key ? "active" : ""}" data-pillar="${esc(p.key)}">${esc(p.short_label)}</button>`).join("")}
          </span>
        </h3>
        ${items.map((it) => `
          <details class="trap-item">
            <summary>
              <span>${esc(it.code)} · ${esc(it.title)}</span>
              <span class="badge">${esc(it.pillar)}</span>
            </summary>
            <div style="margin-top:6px;">
              <p style="margin:0 0 4px;"><b>Mistake:</b> ${esc(it.core_mistake)}</p>
              <p style="margin:0 0 4px;" class="up-txt"><b>Defense:</b> ${esc(it.key_defense)}</p>
              ${(it.quick_steps || []).length ? `<ul class="flag-list">${it.quick_steps.map((s) => `<li>${esc(s)}</li>`).join("")}</ul>` : ""}
            </div>
          </details>
        `).join("")}
      </div>

      <div class="card">
        <h3><span>${esc(tr("guardrails_title", "7 Core Spot Guardrails"))}</span></h3>
        <div class="grid-2">
          ${(tData.guardrails || []).map((g) => `<div class="stat"><div class="k">#${g.num} · ${esc(g.title)}</div><div class="sub" style="margin-top:3px;color:var(--text);">${esc(g.text)}</div></div>`).join("")}
        </div>
      </div>
    `;
  }

  function currentPacketText() {
    const raw = (STATE.dataMd || "").trim();
    const deep = (STATE.promptDeep || "").trim();
    if (!raw && !deep) return "Loading data.md + Deep Assessment (v1.1)...";
    return raw && deep ? `${raw}\n\n---\n\n${deep}` : (raw || deep);
  }

  function renderAi() {
    const host = document.getElementById("tab-ai");
    const txt = currentPacketText();
    host.innerHTML = `
      ${banner(5, "hdr_5", "AI DEEP ANALYSIS PACKET", "hdr_5_sub", "One ready-to-paste bundle: today's live market snapshot (data.md) + Deep Assessment (v1.1).")}

      <div class="plain-card" style="margin-bottom:12px;">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:6px;">
          <b style="font-size:13px;">${esc(tr("ai_card_title", "Deep Assessment (v1.1 + data.md)"))}</b>
          <span class="badge acc">${txt.length.toLocaleString()} chars</span>
        </div>
        <ul class="flag-list" style="list-style:none;padding-left:0;margin-bottom:10px;">
          <li>${esc(tr("ai_how_1", "1. Includes all live closed-UTC prices, ETF flows, on-chain SOPR & macro data plus expert AI instructions."))}</li>
          <li>${esc(tr("ai_how_2", "2. Click [Copy Packet to AI] below to copy everything at once."))}</li>
          <li>${esc(tr("ai_how_3", "3. Paste straight into your AI chat (ChatGPT, Gemini, Claude, or Grok) — no extra prompt needed."))}</li>
        </ul>
        <div class="actions">
          <button type="button" class="btn btn-primary" id="btnCopyAi">${esc(tr("copy_btn", "[Copy Packet to AI]"))}</button>
          <span class="mut" id="aiCopyMsg"></span>
        </div>
        <details class="trap-item pro-only" style="margin-bottom:0;">
          <summary>Preview Packet (${txt.length.toLocaleString()} chars)</summary>
          <pre class="pre-box" style="margin-top:8px;">${esc(txt)}</pre>
        </details>
      </div>
    `;
  }

  function renderAll() {
    renderMetaStrip();
    renderOverview();
    renderStructure();
    renderFlows();
    renderTraps();
    renderAi();
  }

  function setTab(tabId) {
    const valid = ["overview", "structure", "flows", "traps", "ai"];
    if (!valid.includes(tabId)) tabId = "overview";
    STATE.activeTab = tabId;
    try {
      localStorage.setItem("navigator_desk_tab", tabId);
    } catch (_) {}
    document.querySelectorAll(".tab-btn").forEach((b) => {
      const on = b.dataset.tab === tabId;
      b.classList.toggle("active", on);
      b.setAttribute("aria-selected", on ? "true" : "false");
    });
    document.querySelectorAll(".tab-panel").forEach((p) => {
      p.classList.toggle("active", p.id === `tab-${tabId}`);
    });
  }

  async function fetchJson(url) {
    const r = await fetch(url, { cache: "no-store" });
    if (!r.ok) throw new Error(`HTTP ${r.status} fetching ${url}`);
    return r.json();
  }

  async function fetchText(url) {
    const r = await fetch(url, { cache: "no-store" });
    if (!r.ok) throw new Error(`HTTP ${r.status} fetching ${url}`);
    return r.text();
  }

  async function refreshLiveSpot() {
    const endpoints = [
      ["binance", "https://data-api.binance.vision/api/v3/ticker/price?symbol=BTCUSDT", (d) => parseFloat(d.price)],
      ["coinbase", "https://api.exchange.coinbase.com/products/BTC-USD/ticker", (d) => parseFloat(d.price)],
      ["kraken", "https://api.kraken.com/0/public/Ticker?pair=XBTUSD", (d) => parseFloat(Object.values(d.result || {})[0]?.c?.[0])],
      ["okx", "https://www.okx.com/api/v5/market/ticker?instId=BTC-USDT", (d) => parseFloat(d.data?.[0]?.last)],
    ];
    const out = {};
    await Promise.all(
      endpoints.map(async ([k, u, parse]) => {
        try {
          const j = await fetchJson(u);
          const v = parse(j);
          if (Number.isFinite(v) && v > 0) out[k] = v;
        } catch (_) {}
      })
    );
    if (Object.keys(out).length) {
      STATE.liveSpot = out;
      renderMetaStrip();
      renderOverview();
    }
  }

  async function loadAll() {
    STATE.error = "";
    const qs = new URLSearchParams(location.search);
    const gateParam = qs.get("gate");
    const gateUrl = gateParam || (location.hostname.endsWith(".github.io") ? "/BTC-GATE-Protocol/pack.json" : null);

    try {
      const [metrics, dataMd, traps, deepP, gate] = await Promise.all([
        fetchJson("../metrics.json"),
        fetchText("../data.md").catch(() => ""),
        fetchJson("./data/spot_traps.json").catch(() => null),
        fetchText("../prompts/btc-ai-trading-navigator-v1.1.md").catch(() => ""),
        gateUrl ? fetchJson(gateUrl).catch(() => null) : Promise.resolve(null),
      ]);
      STATE.metrics = metrics;
      STATE.dataMd = dataMd;
      STATE.traps = traps;
      STATE.promptDeep = deepP;
      STATE.gate = gate;
    } catch (err) {
      STATE.error = err.message || String(err);
    }
    renderAll();
    refreshLiveSpot();
  }

  function setUiMode(mode) {
    STATE.uiMode = mode === "pro" ? "pro" : "simple";
    document.body.classList.toggle("mode-simple", STATE.uiMode === "simple");
    document.body.classList.toggle("mode-pro", STATE.uiMode === "pro");
    document.querySelectorAll(".mode-btn[data-ui-mode]").forEach((b) => {
      b.classList.toggle("active", b.dataset.uiMode === STATE.uiMode);
    });
    try {
      localStorage.setItem("navigator_desk_uimode", STATE.uiMode);
    } catch (_) {}
  }

  document.addEventListener("click", (e) => {
    const mBtn = e.target.closest(".mode-btn[data-ui-mode]");
    if (mBtn) {
      setUiMode(mBtn.dataset.uiMode);
      return;
    }
    const tBtn = e.target.closest(".tab-btn[data-tab]");
    if (tBtn) {
      setTab(tBtn.dataset.tab);
      return;
    }
    const lBtn = e.target.closest(".lang-btn[data-lang]");
    if (lBtn && window.DeskI18n) {
      window.DeskI18n.setLang(lBtn.dataset.lang);
      renderAll();
      return;
    }
    const vpBtn = e.target.closest("button[data-vp-win]");
    if (vpBtn) {
      STATE.vpWindow = vpBtn.dataset.vpWin;
      renderStructure();
      return;
    }
    const pBtn = e.target.closest("button[data-pillar]");
    if (pBtn) {
      STATE.trapPillar = pBtn.dataset.pillar;
      renderTraps();
      return;
    }
    if (e.target.id === "btnCopyAi") {
      const txt = currentPacketText();
      const showCopied = () => {
        const msg = document.getElementById("aiCopyMsg");
        if (msg) msg.textContent = tr("copied", "Copied! Paste into your AI chat for deep analysis.");
      };
      if (navigator.clipboard?.writeText) {
        navigator.clipboard.writeText(txt).then(showCopied).catch(() => {});
      } else {
        const ta = document.createElement("textarea");
        ta.value = txt;
        document.body.appendChild(ta);
        ta.select();
        document.execCommand("copy");
        ta.remove();
        showCopied();
      }
      return;
    }
  });

  if (window.DeskI18n) {
    window.DeskI18n.setLang(window.DeskI18n.getLang());
  }
  const initUiMode = (() => {
    try { return localStorage.getItem("navigator_desk_uimode"); } catch (_) { return null; }
  })() || "simple";
  setUiMode(initUiMode);
  const initTab = new URLSearchParams(location.search).get("tab") || (() => {
    try { return localStorage.getItem("navigator_desk_tab"); } catch (_) { return null; }
  })() || "overview";
  setTab(initTab);
  loadAll();
  setInterval(refreshLiveSpot, 15000);
  let lastHourlyPollAt = 0;
  setInterval(() => {
    const nxt = document.getElementById("nextUpdateText");
    if (nxt && STATE.metrics) {
      nxt.textContent = formatNextUpdate(STATE.metrics.built_ts);
      const nowMs = Date.now();
      const d = new Date(nowMs);
      const cand = Date.UTC(d.getUTCFullYear(), d.getUTCMonth(), d.getUTCDate(), d.getUTCHours(), 11, 0, 0);
      const builtMs = (STATE.metrics.built_ts || 0) * 1000;
      if (nowMs >= cand + 60000 && nowMs < cand + 240000 && builtMs < cand - 60000 && nowMs - lastHourlyPollAt >= 45000) {
        lastHourlyPollAt = nowMs;
        loadAll();
      }
    }
  }, 1000);
})();
