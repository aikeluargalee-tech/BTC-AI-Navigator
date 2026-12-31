"use strict";

(function () {
  const esc = (s) =>
    String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  const fmtRich = (s) =>
    esc(s)
      .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")
      .replace(/(^|[^*])\*([^*]+?)\*(?!\*)/g, "$1<em>$2</em>")
      .replace(/`([^`]+?)`/g, "<code>$1</code>");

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

  function formatBuildAge(builtTsSec) {
    if (!builtTsSec) return tr("age_unknown", "Build age: unknown");
    const ageSec = Math.max(0, Math.floor(Date.now() / 1000 - Number(builtTsSec)));
    const hrs = Math.floor(ageSec / 3600);
    const mins = Math.floor((ageSec % 3600) / 60);
    if (hrs > 0) {
      return ageSec > 7200
        ? `Last build: ${hrs}h ${mins}m ago · Overdue (>2h)`
        : `Last build: ${hrs}h ${mins}m ago`;
    }
    return `Last build: ${mins}m ago`;
  }

  const liveSpotPrice = (m) =>
    STATE.liveSpot?.binance ||
    STATE.liveSpot?.coinbase ||
    STATE.liveSpot?.okx ||
    STATE.liveSpot?.kraken ||
    m?.spot_flow?.live_spot_ref ||
    m?.structure?.h1?.close ||
    null;

  function calNextHigh(cal) {
    if (!cal || cal.status === "UNAVAILABLE") return { title: null, minutes: null };
    const nowSec = Date.now() / 1000;
    if (cal.next_high_ts != null && Number(cal.next_high_ts) > nowSec) {
      return {
        title: cal.next_high_title || null,
        minutes: Math.max(0, (Number(cal.next_high_ts) - nowSec) / 60),
      };
    }
    const upcoming = (cal.events || [])
      .filter((e) => e.impact === "High" && e.ts != null && Number(e.ts) > nowSec)
      .sort((a, b) => Number(a.ts) - Number(b.ts))[0];
    if (upcoming) {
      return {
        title: upcoming.title || null,
        minutes: Math.max(0, (Number(upcoming.ts) - nowSec) / 60),
      };
    }
    if (cal.next_high_ts == null && cal.next_high_minutes != null && Number(cal.next_high_minutes) > 0) {
      return { title: cal.next_high_title || null, minutes: Number(cal.next_high_minutes) };
    }
    return { title: null, minutes: null };
  }

  function nextTier1Catalyst(catSched) {
    if (!catSched || catSched.status === "UNAVAILABLE") {
      return { shockActive: false, shockHeadline: "", name: null, hours: null };
    }
    const shockActive = !!catSched.shock_flag?.active;
    const shockHeadline = String(catSched.shock_flag?.headline || "").trim();
    const nowSec = Date.now() / 1000;
    const upcoming = (catSched.upcoming || [])
      .filter((e) => Number(e.tier) === 1 && e.ts != null && Number(e.ts) > nowSec)
      .sort((a, b) => Number(a.ts) - Number(b.ts))[0];
    if (upcoming) {
      return {
        shockActive,
        shockHeadline,
        name: upcoming.name || null,
        hours: Math.max(0, (Number(upcoming.ts) - nowSec) / 3600),
      };
    }
    return { shockActive, shockHeadline, name: null, hours: null };
  }

  const emptyCardHtml = () =>
    STATE.error
      ? `<div class="card"><span class="badge dn">${esc(tr("badge_err", "ERROR"))}</span> <span>${esc(STATE.error)}</span> <button type="button" class="btn" data-retry-load="1" style="margin-left:8px;">${esc(tr("retry_btn", "Retry"))}</button></div>`
      : `<div class="card">${esc(tr("loading", "Loading..."))}</div>`;

  function renderMetaStrip() {
    const el = document.getElementById("metaStrip");
    if (!el) return;
    if (STATE.error && !STATE.metrics) {
      el.innerHTML = `${navigator.onLine === false ? `<span class="badge warn">${esc(tr("offline_badge", "OFFLINE"))}</span> ` : ""}<span class="badge dn">${esc(tr("badge_err", "ERROR"))}</span> <span>${esc(STATE.error)}</span>`;
      return;
    }
    const m = STATE.metrics;
    if (!m) return;
    const spotRef = liveSpotPrice(m);
    const parts = String(m.built || "").split(" / ");
    const utcStr = parts[0] || m.built || "unstamped";
    const sgtStr = parts[1] || "";
    const builtMs = Number(m.built_ts || 0) * 1000;
    const isStalePack = !builtMs || (Date.now() - builtMs) > 2 * 3600 * 1000;
    el.innerHTML = `
      ${navigator.onLine === false ? `<div><span class="badge warn">${esc(tr("offline_badge", "OFFLINE"))}</span></div>` : ""}
      ${!m.complete ? `<div><span class="badge warn">${esc(tr("badge_partial", "PARTIAL"))}</span></div>` : ""}
      ${isStalePack ? `<div><span class="badge warn">STALE (&gt;2h)</span></div>` : ""}
      <div><b>${esc(tr("meta_updated", "Updated:"))}</b></div>
      <div>${esc(utcStr)}</div>
      ${sgtStr ? `<div>${esc(sgtStr)}</div>` : ""}
      <div id="nextUpdateText">${esc(formatBuildAge(m.built_ts))}</div>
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
    const spot = liveSpotPrice(m) || d1.close;
    const calNext = calNextHigh(cal);
    const calUnavail = !cal || cal.status === "UNAVAILABLE";
    const isUsdSoon = !calUnavail && calNext.minutes != null && calNext.minutes <= 1440;
    const catT1 = nextTier1Catalyst(m.macro?.catalyst_schedule);
    const isCatSoon = catT1.shockActive || (catT1.hours != null && catT1.hours <= 24);
    const calSoon = isUsdSoon || isCatSoon;

    const invPx = g?.anchors?.invalidation?.price;
    const trimTriggered = !!(
      g?.verdict === "PROTECTIVE_TRIM" ||
      g?.layer_a?.protective_trim_triggered ||
      (invPx != null && d1.close != null && d1.close < invPx)
    );

    let postureCls = "warn";
    let postureKey = "posture_mixed";
    if (trimTriggered) {
      postureCls = "dn";
      postureKey = "posture_trim";
    } else if ((dist != null && dist < 0 && etf5 != null && etf5 < 0) || calSoon) {
      postureCls = "dn";
      postureKey = "posture_wait";
    } else if (dist != null && dist > 0 && (etf5 == null || etf5 >= 0) && !calSoon && !calUnavail) {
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
    const moneyTxt = `${etfTxt} ${soprTxt}`.trim() || tr("unavailable", "UNAVAILABLE");
    const riskTxt = catT1.shockActive
      ? `SHOCK FLAG ACTIVE${catT1.shockHeadline ? ` (${catT1.shockHeadline})` : ""} — 0.5x tranche cap / WAIT gate active.`
      : isUsdSoon
        ? tpl("t_cal_soon", "", { title: calNext.title || tr("usd_data_fallback", "USD Data"), hrs: (calNext.minutes / 60).toFixed(1) })
        : (catT1.hours != null && catT1.hours <= 24)
          ? tpl("t_cal_soon", "", { title: catT1.name || "Tier-1 Catalyst", hrs: catT1.hours.toFixed(1) })
          : calUnavail
            ? tr("t_cal_unavail", "USD macro calendar UNAVAILABLE — verify upcoming US releases manually before trading.")
            : tr("t_cal_ok", "No urgent High-impact US macro release inside 24h.");

    const hasGateSupport = g?.anchors?.support?.price != null;
    const ceilPx = g?.anchors?.resistance?.price || vp.vah;
    const fairPx = vp.poc;
    const floorPx = hasGateSupport ? g.anchors.support.price : vp.val;
    const cutPx = invPx;
    const low4h = h4.range_20?.low;
    const valBroken = !hasGateSupport && spot != null && vp.val != null && spot < vp.val;
    const low4hBroken = low4h != null && spot != null && spot < low4h;

    let floorCardPx = floorPx;
    let floorLbl = tr("lvl_floor", "Floor (Support)");
    let floorValCls = (spot != null && floorCardPx != null && spot < floorCardPx) ? "dn-txt" : "up-txt";
    let floorSub = "";

    if (!hasGateSupport) {
      if (valBroken && low4h != null) {
        floorCardPx = low4h;
        floorLbl = low4hBroken ? tr("lvl_floor_4h_broken", "4H Low · BROKEN") : tr("lvl_floor_4h", "4H Low (Active Floor)");
        floorValCls = low4hBroken ? "dn-txt" : "up-txt";
        floorSub = `${esc(tr("lvl_val_broken_sub", "30D VAL broken:"))} ${fmtUsd(vp.val, 0)}`;
      } else if (valBroken) {
        floorCardPx = vp.val;
        floorLbl = tr("lvl_floor_val_broken", "30D Value Floor · BROKEN");
        floorValCls = "dn-txt";
      } else {
        floorCardPx = vp.val;
        floorLbl = tr("lvl_floor_val", "30D Value Floor (VAL)");
        floorValCls = "up-txt";
        floorSub = low4h ? `${esc(tr("lvl_4h_low_sub", "4H low:"))} ${fmtUsd(low4h, 0)}` : "";
      }
    }

    const ceilAbove = spot != null && ceilPx != null && spot > ceilPx;
    const swingHighsAbove = (g?.anchors?.swing_highs || [])
      .map((h) => Number(h?.price))
      .filter((p) => Number.isFinite(p) && spot != null && p > spot)
      .sort((a, b) => a - b);
    const nextCeilPx = swingHighsAbove.length
      ? swingHighsAbove[0]
      : (vp.vah != null && spot != null && vp.vah > spot ? vp.vah : null);
    const ceilLbl = ceilAbove ? tr("lvl_ceil_probing", "Ceiling · PROBING ABOVE") : tr("lvl_ceil", "Ceiling");
    const ceilValCls = ceilAbove ? "warn-txt" : "dn-txt";
    const ceilSub = ceilAbove
      ? (nextCeilPx != null
          ? `${esc(tr("lvl_next_ceil_sub", "Next:"))} ${fmtUsd(nextCeilPx, 0)} · ${esc(tr("lvl_confirm_1d_sub", "Confirm on 1D close"))}`
          : esc(tr("lvl_confirm_1d_sub", "Confirm on 1D close")))
      : "";

    if (trimTriggered) {
      if (valBroken && low4h != null) {
        STATE.blOverview = tpl("bl_1_trim_below_val", "", {
          spot: fmtUsd(spot, 0),
          cut: fmtUsd(cutPx, 0),
          d1c: fmtUsd(d1.close, 0),
          val: fmtUsd(vp.val, 0),
          low4h: fmtUsd(low4h, 0),
          etf5: etf5 != null ? fmtSignedUsd(etf5, 1) : "N/A",
        });
      } else {
        STATE.blOverview = tpl("bl_1_trim", "", {
          spot: fmtUsd(spot, 0),
          cut: fmtUsd(cutPx, 0),
          d1c: fmtUsd(d1.close, 0),
          floor: fmtUsd(floorPx, 0),
          low4h: fmtUsd(low4h, 0),
          etf5: etf5 != null ? fmtSignedUsd(etf5, 1) : "N/A",
        });
      }
    } else {
      const eventLbl = catT1.shockActive
        ? (catT1.shockHeadline || tr("usd_data_fallback", "USD Data"))
        : isUsdSoon
          ? (calNext.title || tr("usd_data_fallback", "USD Data"))
          : (catT1.hours != null && catT1.hours <= 24)
            ? (catT1.name || tr("usd_data_fallback", "USD Data"))
            : tr("usd_data_fallback", "USD Data");
      let blKey = "bl_1_mixed";
      if (postureCls === "up") {
        blKey = "bl_1_up";
      } else if (postureCls === "dn") {
        if (etf5 != null && etf5 < 0) blKey = "bl_1_wait";
        else if (etf5 != null && etf5 >= 0) blKey = "bl_1_wait_event_in";
        else blKey = "bl_1_wait_event_na";
      } else if (ceilAbove) {
        blKey = nextCeilPx != null ? "bl_1_mixed_above_ceil_next" : "bl_1_mixed_above_ceil";
      } else if (spot != null && floorCardPx != null && spot < floorCardPx) {
        blKey = "bl_1_mixed_below_floor";
      }
      STATE.blOverview = tpl(blKey, "", {
        spot: fmtUsd(spot, 0),
        floor: fmtUsd(floorCardPx, 0),
        ceil: fmtUsd(ceilPx, 0),
        nextCeil: nextCeilPx != null ? fmtUsd(nextCeilPx, 0) : "",
        etf5: etf5 != null ? fmtSignedUsd(etf5, 1) : "N/A",
        event: eventLbl,
      });
    }

    const cutLbl = trimTriggered ? tr("lvl_cut_broken", "Invalidation · BROKEN") : tr("lvl_cut", "Line in the Sand (Invalidation)");

    return `
      <div class="plain-card">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:6px;">
          <b style="font-size:13px;">${esc(tr("plain_title", "Plain-English Market Read"))}</b>
          <span class="badge ${postureCls}" style="font-size:11px;padding:3px 8px;">${esc(tr(postureKey, "CAUTIOUS"))}</span>
        </div>
        <div class="plain-points">
          <div class="plain-point"><strong>${esc(tr("lbl_trend", "1. Trend & Momentum"))}</strong>${esc(trendTxt)}</div>
          <div class="plain-point"><strong>${esc(tr("lbl_money", "2. Big Money & Holders"))}</strong>${esc(moneyTxt)}</div>
          <div class="plain-point"><strong>${esc(tr("lbl_risk", "3. Next Major Catalyst"))}</strong>${esc(riskTxt)}</div>
        </div>
        <div style="font-size:10px;font-weight:700;text-transform:uppercase;color:var(--muted);margin:6px 0 4px;">${esc(tr("lbl_levels", "Key Price Levels to Watch"))}</div>
        <div class="grid-${cutPx ? "4" : "3"}">
          <div class="stat"><div class="k">${esc(ceilLbl)}</div><div class="v ${ceilValCls}">${fmtUsd(ceilPx, 0)}</div>${ceilSub ? `<div class="sub">${ceilSub}</div>` : ""}</div>
          <div class="stat"><div class="k">${esc(tr("lvl_fair", "High-Volume Magnet (POC)"))}</div><div class="v warn-txt">${fmtUsd(fairPx, 0)}</div></div>
          <div class="stat"><div class="k">${esc(floorLbl)}</div><div class="v ${floorValCls}">${fmtUsd(floorCardPx, 0)}</div>${floorSub ? `<div class="sub">${floorSub}</div>` : ""}</div>
          ${cutPx ? `<div class="stat"><div class="k">${esc(cutLbl)}</div><div class="v dn-txt">${fmtUsd(cutPx, 0)}</div>${trimTriggered ? `<div class="sub">${esc(tr("lvl_reclaim_sub", "Reclaim on 1D close"))}</div>` : ""}</div>` : ""}
        </div>
      </div>
    `;
  }

  function ensureVideoSlots(host, beforeId, afterId, videoSrc) {
    if (!host.querySelector(":scope > .video-card")) {
      host.innerHTML = `
        <div id="${beforeId}"></div>
        <div class="video-card">
          <video autoplay muted loop playsinline controls preload="metadata" src="${esc(videoSrc)}"></video>
        </div>
        ${afterId ? `<div id="${afterId}"></div>` : ""}
      `;
    }
    return {
      before: document.getElementById(beforeId),
      after: afterId ? document.getElementById(afterId) : null,
    };
  }

  function renderOverview() {
    const host = document.getElementById("tab-overview");
    const m = STATE.metrics;
    const { before, after } = ensureVideoSlots(host, "ovBefore", "ovAfter", "./assets/overview-video.mp4");
    if (!m) {
      before.innerHTML = emptyCardHtml();
      after.innerHTML = "";
      return;
    }
    const sf = m.spot_flow || {};
    const venues = Object.assign({}, sf.venues || {}, STATE.liveSpot || {});
    const vKeys = ["binance", "coinbase", "kraken", "okx"].filter((k) => venues[k] != null);
    const vals = vKeys.map((k) => venues[k]);
    const spread = vals.length >= 2 ? ((Math.max(...vals) - Math.min(...vals)) / Math.min(...vals)) * 100 : sf.venue_spread_pct;
    const agree = spread != null ? spread <= 0.15 : sf.venues_agree;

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
      const verdictCls =
        g.verdict === "PROTECTIVE_TRIM" || g.verdict === "ABORT" || g.layer_a?.protective_trim_triggered
          ? "dn"
          : g.verdict === "WAIT"
            ? "warn"
            : "up";
      const gCls = g.layer_g?.status === "CLEAR" ? "up" : "dn";
      const spot = liveSpotPrice(m) || g.live_price;
      const anchorDist = (px) => (spot && px ? fmtSigned(((px / spot) - 1) * 100, 2, "%") : "");
      const anchorSub = (a, emptyKey, emptyFb) =>
        a?.price != null
          ? `${esc(a.date || "")}${anchorDist(a.price) ? ` (${anchorDist(a.price)})` : ""}`
          : esc(tr(emptyKey, emptyFb));
      gateHtml = `
        <div class="actions" style="margin-bottom:8px;">
          <span class="badge ${verdictCls}">${esc(tr("gate_verdict", "VERDICT:"))} ${esc(g.verdict)}</span>
          <span class="badge ${gCls}">G: ${esc(g.layer_g?.status || "?")}</span>
          <span class="badge">A: ${esc(g.layer_a?.band_status || "?")}</span>
          <span class="badge">T: ${esc(g.layer_t?.state || "?")}</span>
          <span class="badge">E: ${esc(g.layer_e?.state || "?")}</span>
          <span class="mut">${esc(tr("gate_eval", "Eval:"))} ${esc(g.evaluated_utc)} (${esc(g.source)})</span>
        </div>
        <div style="margin-bottom:8px;"><b>${esc(tr("gate_reason", "Reason:"))}</b> ${esc(g.reason || "—")} · <b>${esc(tr("gate_layer_g", "Layer G:"))}</b> ${esc(g.layer_g?.reason || "—")}</div>
        <div class="grid-3">
          <div class="stat"><div class="k">${esc(tr("gate_res", "OBSERVED Resistance"))}</div><div class="v dn-txt">${fmtUsd(g.anchors?.resistance?.price, 1)}</div><div class="sub">${anchorSub(g.anchors?.resistance, "dash_none", "—")}</div></div>
          <div class="stat"><div class="k">${esc(tr("gate_sup", "OBSERVED Support"))}</div><div class="v up-txt">${fmtUsd(g.anchors?.support?.price, 1)}</div><div class="sub">${anchorSub(g.anchors?.support, "gate_no_sup", "No confirmed 1D low below close")}</div></div>
          <div class="stat"><div class="k">${esc(tr("gate_inv", "Invalidation Anchor"))}</div><div class="v warn-txt">${fmtUsd(g.anchors?.invalidation?.price, 1)}</div><div class="sub">${anchorSub(g.anchors?.invalidation, "dash_none", "—")}</div></div>
        </div>
      `;
    }

    const calNextOv = calNextHigh(cal);
    const calText = cal.status === "UNAVAILABLE"
      ? esc(tr("unavailable", "UNAVAILABLE"))
      : calNextOv.title
        ? `${esc(calNextOv.title)} (${(Number(calNextOv.minutes || 0) / 60).toFixed(1)}h)`
        : esc(tr("no_high_ev", "No High event pending"));

    const plainHtml = renderPlainRead(m, g);

    before.innerHTML = `
      ${banner(1, "hdr_1", "DECISION & SPOT TAPE", "hdr_1_sub", "Plain-English market health check first, followed by live prices and key levels.")}
      ${bottomCard(STATE.blOverview || "")}
    `;

    after.innerHTML = `
      ${plainHtml}

      <div class="card">
        <h3>
          <span>${esc(tr("venues_title", "Live Spot Venues & Coinbase Premium"))}</span>
          <span class="badge ${agree ? "up" : "warn"}">${esc(agree ? tr("venues_agree", "VENUES AGREE") : tr("venues_spread", "SPREAD ELEVATED"))} (${fmtNum(spread, 2, "%")})</span>
        </h3>
        <div class="grid-4" style="margin-bottom:8px;">
          ${vKeys.map((k) => `<div class="stat"><div class="k">${esc(k.toUpperCase())}</div><div class="v">${fmtUsd(venues[k], 2)}</div><div class="sub">${esc(STATE.liveSpot?.[k] ? tr("src_live", "Live tick") : tr("src_snap", "Snapshot"))}</div></div>`).join("")}
        </div>
        <div class="grid-3">
          <div class="stat"><div class="k">${esc(tr("lbl_cb_live", "Coinbase Premium (Live)"))}</div><div class="v ${Number(sf.coinbase_premium_bps) >= 0 ? "up-txt" : "dn-txt"}">${fmtSigned(sf.coinbase_premium_bps, 2, " bps")}</div><div class="sub">${fmtSignedUsd(sf.coinbase_premium_usd, 2)}</div></div>
          <div class="stat"><div class="k">${esc(tr("lbl_cb_24h", "Coinbase Premium (24H Avg)"))}</div><div class="v">${fmtSigned(sf.coinbase_premium_24h_avg_bps, 2, " bps")}</div><div class="sub">${esc(tr("lbl_7d_avg", "7D Avg:"))} ${fmtSigned(sf.coinbase_premium_7d_avg_bps, 2, " bps")}</div></div>
          <div class="stat"><div class="k">${esc(tr("lbl_taker_ratio", "Spot Taker Buy Ratio (1D)"))}</div><div class="v">${fmtNum(sf.last_1d_taker_buy_ratio_pct, 2, "%")}</div><div class="sub">${esc(tr("lbl_net_taker", "Net taker:"))} ${fmtSigned(sf.last_1d_net_taker_btc, 0, " BTC")}</div></div>
        </div>
      </div>

      ${g ? `<div class="card"><h3><span>${esc(tr("gate_title", "Spot Entry Filter (G → A → T → E)"))}</span></h3>${gateHtml}</div>` : ""}

      <div class="card">
        <h3><span>${esc(tr("pulse_title", "Key Market Signals Explained"))}</span></h3>
        <div class="grid-4">
          <div class="stat"><div class="k">${esc(tr("lbl_1d_closed", "1D Closed / ADX / RSI"))}</div><div class="v">${fmtUsd(d1.close, 0)}</div><div class="sub">ADX ${fmtNum(d1.adx14, 1)} · RSI ${fmtNum(d1.rsi14, 1)} · ${esc(tr("lbl_4h_pos", "4H Pos"))} ${fmtNum(h4.range_20?.close_pos_pct, 0, "%")}</div></div>
          <div class="stat"><div class="k">${esc(tr("lbl_etf_1d5d", "US Spot ETF (1D / 5D)"))}</div><div class="v ${Number(fl.us_spot_etf_netflow_usd?.["5d"]) >= 0 ? "up-txt" : "dn-txt"}">${fmtSignedUsd(fl.us_spot_etf_netflow_usd?.["1d"], 1)}</div><div class="sub">5D: ${fmtSignedUsd(fl.us_spot_etf_netflow_usd?.["5d"], 1)} · 20D: ${fmtSignedUsd(fl.us_spot_etf_netflow_usd?.["20d"], 1)}</div></div>
          <div class="stat"><div class="k">${esc(tr("lbl_cvd_pair", "Spot CVD 24H / Perp CVD 7D"))}</div><div class="v">${fmtSigned(sf.spot_cvd_btc?.["24h"], 0, " BTC")}</div><div class="sub">${esc(tr("lbl_okx_perp_7d", "OKX Perp 7D:"))} ${fmtSigned(der.perp_cvd_btc?.["7d"], 0, " BTC")}</div></div>
          <div class="stat"><div class="k">${esc(tr("lbl_mvrv_sopr", "MVRV / Algoros SOPR"))}</div><div class="v">${fmtNum(oc.mvrv, 3)} / ${fmtNum(oc.sopr, 3)}</div><div class="sub">${esc(tr("lbl_next_usd_high", "Next USD High:"))} ${calText}</div></div>
        </div>
      </div>
      ${(m.sections || []).some((s) => s.status !== "OK")
        ? `<div class="card">
            <h3><span>${esc(tr("degraded_feeds", "Degraded Feeds"))}</span></h3>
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
    if (!bins.length) return `<div class="mut">${esc(tr("no_bins", "No histogram bins in feed yet (waiting for next hourly build)."))}</div>`;
    const maxV = Math.max(...bins.map((b) => b.v), 1);
    const rows = bins.slice().reverse();
    const noneLbl = esc(tr("none_lbl", "none"));
    return `
      <div class="grid-4" style="margin-bottom:8px;">
        <div class="stat"><div class="k">POC (${vp.days}D)</div><div class="v">${fmtUsd(vp.poc, 0)}</div><div class="sub">${esc(tpl("closed_1h_bars", "{bars} closed 1H bars", { bars: vp.bars }))}</div></div>
        <div class="stat"><div class="k">VAH</div><div class="v">${fmtUsd(vp.vah, 0)}</div><div class="sub">${esc(tr("va_high", "70% Value Area High"))}</div></div>
        <div class="stat"><div class="k">VAL</div><div class="v">${fmtUsd(vp.val, 0)}</div><div class="sub">${esc(tr("va_low", "70% Value Area Low"))}</div></div>
        <div class="stat"><div class="k">${esc(tr("hvn_lvn_title", "Interior HVN / LVN"))}</div><div class="v" style="font-size:11px;">HVN: ${(vp.hvns || []).map((x) => fmtUsd(x, 0)).join(", ") || noneLbl}</div><div class="sub">LVN: ${(vp.lvns || []).map((x) => fmtUsd(x, 0)).join(", ") || noneLbl}</div></div>
      </div>
      <div class="vp-hist">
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
    const { before, after } = ensureVideoSlots(host, "stBefore", "stAfter", "./assets/structure-video.mp4");
    if (!m) {
      before.innerHTML = emptyCardHtml();
      after.innerHTML = "";
      return;
    }
    const st = m.structure || {};
    const d1 = st.d1 || {};
    const h4 = st.h4 || {};
    const h1 = st.h1 || {};
    const spot = liveSpotPrice(m);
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

    before.innerHTML = `
      ${banner(2, "hdr_2", "STRUCTURE, VWAP & LIQUIDITY", "hdr_2_sub", "Closed UTC bars (1D/4H/1H), 30D & 7D Volume Profiles, L2 resting depth & modeled liquidations.")}
      ${bl2}
    `;

    after.innerHTML = `
      <div class="card">
        <h3><span>${esc(tr("mtf_title", "Multi-Timeframe Indicators"))} (${esc(tr("primary_lbl", "Primary:"))} ${esc(st.venue || "—")} ${esc(st.symbol || "")})</span></h3>
        ${hintBox("hint_adx", "Trend strength & oversold/overbought guide.")}
        <div class="tbl-wrap"><table>
          <thead><tr><th>${esc(tr("th_tf", "TF"))}</th><th class="num">${esc(tr("th_closed_close", "Closed Close"))}</th><th class="num">${esc(tr("th_atr14", "ATR14 (Wilder)"))}</th><th class="num">${esc(tr("th_adx14", "ADX14 (Wilder)"))}</th><th class="num">${esc(tr("th_rsi14", "RSI14 (Wilder)"))}</th><th>${esc(tr("th_context", "Context"))}</th></tr></thead>
          <tbody>
            <tr>
              <td><b>${esc(tr("tf_1d", "1D UTC"))}</b></td>
              <td class="num">${fmtUsd(d1.close, 2)}</td>
              <td class="num">${fmtUsd(d1.atr14, 2)} (${fmtNum(d1.atr14_pct, 2, "%")})</td>
              <td class="num">${fmtNum(d1.adx14, 1)}</td>
              <td class="num">${fmtNum(d1.rsi14, 1)}</td>
              <td>SMA50 ${fmtUsd(d1.sma50, 0)} · SMA200 ${fmtUsd(d1.sma200, 0)} (${fmtSigned(d1.dist_sma200_pct, 2, "%")}) · EMA21 ${fmtUsd(d1.ema21, 0)} (${fmtSigned(d1.dist_ema21_pct, 2, "%")})</td>
            </tr>
            <tr>
              <td><b>${esc(tr("tf_4h", "4H UTC"))}</b></td>
              <td class="num">${fmtUsd(h4.close, 2)}</td>
              <td class="num">${fmtUsd(h4.atr14, 2)}</td>
              <td class="num">${fmtNum(h4.adx14, 1)}</td>
              <td class="num">${fmtNum(h4.rsi14, 1)}</td>
              <td>${esc(tr("bar_20", "20-bar:"))} ${fmtUsd(h4.range_20?.low, 0)}–${fmtUsd(h4.range_20?.high, 0)} (${spot && h4.range_20?.low && spot < h4.range_20.low ? esc(tr("live_below_low", "live below low")) : `${esc(tr("live_lbl", "live"))} ${fmtNum(h4.range_20?.live_pos_pct, 0, "%")}`}) · ${esc(tr("bar_60", "60-bar:"))} ${fmtUsd(h4.range_60?.low, 0)}–${fmtUsd(h4.range_60?.high, 0)}</td>
            </tr>
            <tr>
              <td><b>${esc(tr("tf_1h", "1H UTC"))}</b></td>
              <td class="num">${fmtUsd(h1.close, 2)}</td>
              <td class="num">${fmtUsd(h1.atr14, 2)}</td>
              <td class="num">—</td>
              <td class="num">—</td>
              <td>7D VWAP ${fmtUsd(h1.rolling_vwap_7d, 2)} · 30D VWAP ${fmtUsd(h1.rolling_vwap_30d, 2)} · ${esc(tr("avwap_high", "AVWAP High"))} ${fmtUsd(h1.anchored_vwap_swing_high?.vwap, 2)} · ${esc(tr("avwap_low", "AVWAP Low"))} ${fmtUsd(h1.anchored_vwap_swing_low?.vwap, 2)}</td>
            </tr>
          </tbody>
        </table></div>
      </div>

      <div class="grid-2">
        <div class="card">
          <h3><span>${esc(tr("pivots_title", "Observed 1D Fractal Pivots (k=2)"))}</span></h3>
          <div class="tbl-wrap"><table>
            <thead><tr><th>${esc(tr("th_type", "Type"))}</th><th>${esc(tr("th_date_utc", "Date (UTC)"))}</th><th class="num">${esc(tr("th_price", "Price"))}</th><th class="num">${esc(tr("th_vs_spot", "vs Spot"))}</th></tr></thead>
            <tbody>
              ${(d1.pivots?.highs || []).slice().reverse().map((p) => `<tr><td class="dn-txt">${esc(tr("piv_high", "High"))}</td><td>${esc(p.date)}</td><td class="num">${fmtUsd(p.price, 2)}</td><td class="num">${fmtSigned(((p.price / spot) - 1) * 100, 2, "%")}</td></tr>`).join("")}
              ${(d1.pivots?.lows || []).slice().reverse().map((p) => `<tr><td class="up-txt">${esc(tr("piv_low", "Low"))}</td><td>${esc(p.date)}</td><td class="num">${fmtUsd(p.price, 2)}</td><td class="num">${fmtSigned(((p.price / spot) - 1) * 100, 2, "%")}</td></tr>`).join("")}
            </tbody>
          </table></div>
        </div>

        <div class="card">
          <h3><span>${esc(tr("book_title", "Visible L2 Order Book vs Estimated Liquidations"))}</span></h3>
          ${hintBox("hint_book", "L2 order book is real resting liquidity; liquidations are estimates.")}
          <div style="margin-bottom:8px;"><b>${esc(tr("resting_book_lbl", "Visible Resting Book"))}</b> (${esc((book.venues || []).join("+") || tr("unavailable", "UNAVAILABLE"))})</div>
          <div class="tbl-wrap"><table style="margin-bottom:10px;">
            <thead><tr><th>${esc(tr("th_band", "Band"))}</th><th class="num">${esc(tr("th_bid_btc", "Bid BTC"))}</th><th class="num">${esc(tr("th_ask_btc", "Ask BTC"))}</th><th class="num">${esc(tr("th_imbalance", "Imbalance"))}</th></tr></thead>
            <tbody>
              ${Object.keys(book.bands || {}).length
                ? Object.entries(book.bands).map(([k, v]) => `<tr><td>±${esc(k)}%</td><td class="num">${fmtNum(v.bid_btc, 1)}</td><td class="num">${fmtNum(v.ask_btc, 1)}</td><td class="num">${fmtSigned(v.imb_pct, 1, "%")}</td></tr>`).join("")
                : `<tr><td colspan="4" class="mut">${esc(tr("unavailable", "UNAVAILABLE"))}</td></tr>`}
            </tbody>
          </table></div>
          <div class="mut" style="margin-bottom:10px;">${esc(tr("top_walls_lbl", "Top resting walls:"))} ${esc(tr("bid_lbl", "Bid"))} ${fmtUsd(book.top_bid_wall?.price, 0)}${book.top_bid_wall ? ` (${fmtNum(book.top_bid_wall.btc, 1)} BTC ${esc(book.top_bid_wall.venue)})` : ""} · ${esc(tr("ask_lbl", "Ask"))} ${fmtUsd(book.top_ask_wall?.price, 0)}${book.top_ask_wall ? ` (${fmtNum(book.top_ask_wall.btc, 1)} BTC ${esc(book.top_ask_wall.venue)})` : ""}</div>
          <div><b>${esc(tr("cmc_liq_title", "CMC Estimated Liquidations"))}</b> <span class="badge warn">${esc(tr("badge_est", "ESTIMATED"))}</span></div>
          <div class="sub mut" style="margin-top:4px;">${esc(tr("h24_total", "24H Total"))} ${fmtUsd(liq.total_24h_usd, 1)} (${esc(tr("longs_lbl", "Longs"))} ${fmtUsd(liq.longs_24h_usd, 1)} / ${esc(tr("shorts_lbl", "Shorts"))} ${fmtUsd(liq.shorts_24h_usd, 1)}) · ${esc(tr("h24_shorts", "24H Shorts"))} ${liq.shorts_cluster_24h != null ? `~$${fmtNum(liq.shorts_cluster_24h, 0)}` : tr("unavailable", "UNAVAILABLE")} · ${esc(tr("longs_lbl", "Longs"))} ${liq.longs_cluster_24h != null ? `~$${fmtNum(liq.longs_cluster_24h, 0)}` : tr("unavailable", "UNAVAILABLE")} · ${esc(tr("top_magnet_7d", "7D Top Magnet"))} ${fmtUsd(liq.magnet_7d, 0)} · ${esc(tr("pool_skew", "Pool skew:"))} ${fmtNum(liq.above_share_pct, 1, "%")} ${esc(tr("above_spot", "above spot"))}</div>
        </div>
      </div>

      <div class="card">
        <h3>
          <span>${esc(tr("vp_title", "Volume Profile Histogram ($100 Bins, 70% VA)"))}</span>
          <span class="vp-controls">
            <button type="button" class="btn ${STATE.vpWindow === "30d" ? "active" : ""}" data-vp-win="30d">${esc(tr("vp_30d", "30D Profile"))}</button>
            <button type="button" class="btn ${STATE.vpWindow === "7d" ? "active" : ""}" data-vp-win="7d">${esc(tr("vp_7d", "7D Profile"))}</button>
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
    if (!m) {
      host.innerHTML = emptyCardHtml();
      return;
    }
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
      const blKey = etf5 == null ? "bl_3_na" : etf5 < 0 ? (sopr != null && sopr < 1 ? "bl_3_out_loss" : "bl_3_out_gain") : "bl_3_in";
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
          <h3><span>${esc(tr("perps_cvd_title", "Perpetuals & Executed CVD"))}</span></h3>
          ${hintBox("hint_funding", "Funding rate guide.")}
          ${hintBox("hint_cvd", "Spot vs Perp CVD guide.")}
          <div class="grid-2">
            <div class="stat"><div class="k">${esc(tr("lbl_funding", "OKX / Deribit 8h Funding"))}</div><div class="v">${fmtSigned(der.funding_8h_pct?.okx, 4, "%")}</div><div class="sub">Deribit ${fmtSigned(der.funding_8h_pct?.deribit, 4, "%")} · ${esc(tr("pct_90d", "90D Pct"))} ${fmtNum(der.okx_funding_percentile_90d, 1)}/100</div></div>
            <div class="stat"><div class="k">${esc(tr("lbl_oi", "Perp Open Interest"))}</div><div class="v">${fmtNum(oi.okx_btc, 0, " BTC")}</div><div class="sub">OKX ${fmtUsd(oi.okx_usd, 2)} (4H ${fmtSigned(oi.okx_4h_delta_pct, 2, "%")}, 24H ${fmtSigned(oi.okx_24h_delta_pct, 2, "%")}) · Deribit ${fmtNum(oi.deribit_btc, 0, " BTC")}</div></div>
            <div class="stat"><div class="k">${esc(tr("lbl_exec_scvd", "Executed Spot CVD (Binance)"))}</div><div class="v">${fmtSigned(sf.spot_cvd_btc?.["24h"], 0, " BTC")}</div><div class="sub">7D: ${fmtSigned(sf.spot_cvd_btc?.["7d"], 0)} · 30D: ${fmtSigned(sf.spot_cvd_btc?.["30d"], 0)}</div></div>
            <div class="stat"><div class="k">${esc(tr("lbl_pcvd_ls", "Perp CVD (OKX) & L/S"))}</div><div class="v">${fmtSigned(der.perp_cvd_btc?.["7d"], 0, " BTC")} (7D)</div><div class="sub">30D: ${fmtSigned(der.perp_cvd_btc?.["30d"], 0)} · L/S ${fmtNum(der.okx_top_trader?.ls_ratio, 2)} (${fmtNum(der.okx_top_trader?.long_pct, 1, "%")} ${esc(tr("long_lbl", "long"))})</div></div>
          </div>
        </div>

        <div class="card">
          <h3><span>${esc(tr("options_vol_title", "Deribit Options & Volatility"))}</span></h3>
          ${hintBox("hint_dvol", "DVOL options fear gauge.")}
          <div class="grid-2" style="margin-bottom:8px;">
            <div class="stat"><div class="k">${esc(tr("lbl_dvol_vp", "DVOL & Variance Premium"))}</div><div class="v">${fmtNum(opt.dvol, 2, "%")}</div><div class="sub">${opt.dvol_percentile != null ? `${fmtNum(opt.dvol_percentile, 1)}/100${opt.dvol_window_days != null ? ` (${opt.dvol_window_days}d)` : ""}` : tr("unavailable", "UNAVAILABLE")} · DVOL−RV30 ${fmtSigned(opt.variance_premium, 2, " pts")}</div></div>
            <div class="stat"><div class="k">${esc(tr("lbl_target_exp", "Target Expiry"))} (${esc(opt.target_expiry || "—")})</div><div class="v">${esc(tr("lbl_atm_iv", "ATM IV"))} ${fmtNum(opt.atm_iv, 1, "%")}</div><div class="sub">${esc(tr("lbl_wing_skew", "Wing Skew"))} ${fmtSigned(opt.wing_skew, 1, " pts")} · ${esc(tr("lbl_total_oi", "Total OI"))} ${fmtNum(opt.total_oi_contracts, 0)}</div></div>
          </div>
          <div class="tbl-wrap"><table>
            <thead><tr><th>${esc(tr("th_expiry", "Expiry"))}</th><th class="num">${esc(tr("th_dte", "DTE"))}</th><th class="num">${esc(tr("th_oi_contracts", "OI Contracts"))}</th></tr></thead>
            <tbody>
              ${(opt.upcoming_expiries || []).map((e) => `<tr><td>${esc(e.expiry)}</td><td class="num">${fmtNum(e.dte, 1, "d")}</td><td class="num">${fmtNum(e.oi_contracts, 0)}</td></tr>`).join("")}
              ${opt.largest_expiry ? `<tr><td><b>${esc(opt.largest_expiry.expiry)} ${esc(tr("largest_lbl", "(Largest)"))}</b></td><td class="num">${fmtNum(opt.largest_expiry.dte, 1, "d")}</td><td class="num">${fmtNum(opt.largest_expiry.oi_contracts, 0)}</td></tr>` : (!opt.upcoming_expiries?.length ? `<tr><td colspan="3" class="mut">${esc(tr("unavailable", "UNAVAILABLE"))}</td></tr>` : "")}
            </tbody>
          </table></div>
        </div>
      </div>

      <div class="grid-2">
        <div class="card">
          <h3><span>${esc(tr("onchain_title", "On-Chain Valuation (CoinMetrics + Algoros + Kote)"))}</span></h3>
          ${hintBox("hint_sopr", "SOPR >1 profit / <1 loss.")}
          ${hintBox("hint_mvrv", "MVRV ratio vs cost basis.")}
          <div class="grid-2" style="margin-bottom:8px;">
            <div class="stat"><div class="k">${esc(tr("lbl_mvrv_real", "MVRV & Realised (Derived)"))}</div><div class="v">${fmtNum(oc.mvrv, 3)} (${fmtNum(oc.price_to_realised_ratio, 2)}x)</div><div class="sub">${esc(tr("realised_lbl", "Realised"))} ${fmtUsd(oc.realised_price_derived_usd, 0)}${oc.sth_realized_price_usd != null ? ` · STH ${fmtUsd(oc.sth_realized_price_usd, 0)}` : ""}${oc.mvrv_z_score != null ? ` · Z ${fmtSigned(oc.mvrv_z_score, 2)}` : ""}</div></div>
            <div class="stat"><div class="k">${esc(tr("lbl_sopr_card", "Algoros Single-Ledger SOPR"))}</div><div class="v">${fmtNum(oc.sopr, 3)} / aSOPR ${fmtNum(oc.asopr, 3)}</div><div class="sub">STH ${fmtNum(oc.sth_sopr, 3)} · LTH ${fmtNum(oc.lth_sopr, 3)} (${esc(fmtTsPair(oc.sopr_ts))})</div></div>
          </div>
          <div class="stat"><div class="k">${esc(tr("lbl_net_gap", "Network, Kote Flows & Holder Valuation"))}</div><div class="v" style="font-size:12px;">${esc(tr("active_addr_lbl", "Active Addr"))} ${fmtNum(oc.active_addresses, 0)} · ${esc(tr("miner_iss_lbl", "Miner Issuance"))} ${fmtUsd(oc.miner_issuance_usd, 1)}${oc.supply_in_profit_pct != null ? ` · Profit ${fmtNum(oc.supply_in_profit_pct, 1, "%")}` : ""}${oc.nupl != null ? ` · NUPL ${fmtSigned(oc.nupl, 3)}` : ""}</div><div class="sub">${esc(tr("exch_netflow_lbl", "Exchange Netflow:"))} <b>${oc.exchange_netflow != null ? `${fmtSigned(oc.exchange_netflow, 2, " BTC")} (Kote)` : esc(tr("unavailable", "UNAVAILABLE"))}</b>${oc.exchange_whale_ratio != null ? ` · Whale Ratio ${fmtNum(oc.exchange_whale_ratio, 3)}` : ""}</div></div>
        </div>

        <div class="card">
          <h3><span>${esc(tr("cap_macro_title", "Capital Flows & Macro"))}</span></h3>
          ${hintBox("hint_etf", "ETF inflow/outflow guide.")}
          ${hintBox("hint_macro", "Yields & DXY macro pressure.")}
          <div class="tbl-wrap"><table>
            <thead><tr><th>${esc(tr("th_series", "Series"))}</th><th class="num">${esc(tr("th_latest", "Latest"))}</th><th class="num">${esc(tr("th_delta", "Delta"))}</th><th>${esc(tr("th_source", "Source"))}</th></tr></thead>
            <tbody>
              <tr><td>${esc(tr("row_etf", "US Spot BTC ETF"))}</td><td class="num">${fmtSignedUsd(fl.us_spot_etf_netflow_usd?.["1d"], 1)}</td><td class="num">5D ${fmtSignedUsd(fl.us_spot_etf_netflow_usd?.["5d"], 1)} · 20D ${fmtSignedUsd(fl.us_spot_etf_netflow_usd?.["20d"], 1)}</td><td>CMC</td></tr>
              <tr><td>${esc(tr("row_stables", "Pegged Stablecoins"))}</td><td class="num">${fmtUsd(fl.stablecoin_pegged_usd?.supply_usd, 2)}</td><td class="num">7D ${fmtSigned(fl.stablecoin_pegged_usd?.change_7d_pct, 2, "%")} · 30D ${fmtSigned(fl.stablecoin_pegged_usd?.change_30d_pct, 2, "%")}</td><td>DefiLlama</td></tr>
              <tr><td>${esc(tr("row_us10y", "US 10Y / Real 10Y"))}</td><td class="num">${fmtNum(mac.us10y?.value, 2, "%")} / ${fmtNum(mac.real10y?.value, 2, "%")}</td><td class="num">5D ${fmtSigned(mac.us10y?.change_5d_pct, 2, "%")}</td><td>Yahoo / FRED</td></tr>
              <tr><td>${esc(tr("row_dxy_vix", "DXY / VIX"))}</td><td class="num">${fmtNum(mac.dxy?.value, 2)} / ${fmtNum(mac.vix?.value, 2)}</td><td class="num">DXY ${fmtSigned(mac.dxy?.change_5d_pct, 2, "%")} · VIX ${fmtSigned(mac.vix?.change_5d_pct, 2, "%")}</td><td>Yahoo</td></tr>
              <tr><td>${esc(tr("row_spx_corr", "S&P 500 (BTC Corr)"))}</td><td class="num">${fmtNum(mac.spx?.value, 2)}</td><td class="num">5D ${fmtSigned(mac.spx?.change_5d_pct, 2, "%")} (r=${fmtSigned(mac.btc_spx_corr?.value, 2)})</td><td>Yahoo / ${mac.btc_spx_corr?.window_days || 60}d</td></tr>
              <tr><td>Fear &amp; Greed / Cycle</td><td class="num">${mac.fear_greed?.value != null ? `${mac.fear_greed.value}/100` : esc(tr("unavailable", "UNAVAILABLE"))}</td><td class="num">PL ${fmtSigned(mac.power_law_gap_pct, 1, "%")} · Z52 ${fmtSigned(mac.btc_gold_z52, 2)}</td><td>Alt.me / Kote</td></tr>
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
    const spot = liveSpotPrice(m) || st.d1?.close || 0;

    const lights = [];
    const h4Adx = st.h4?.adx14;
    if (h4Adx != null && h4Adx < 18) {
      lights.push({
        id: "t1",
        level: "WATCH",
        name: tr("radar_t1_name", "4H Compression / Chop Regime"),
        detail: tpl("radar_t1_det", "4H ADX14 is {adx} (<18) — breakout fakeouts common without 4H/1D close confirmation.", { adx: h4Adx.toFixed(1) }),
      });
    }
    const distEma = st.d1?.dist_ema21_pct;
    if (distEma != null && Math.abs(distEma) >= 6) {
      lights.push({
        id: "t3",
        level: "WATCH",
        name: tr("radar_t3_name", "1D EMA21 Stretch"),
        detail: tpl("radar_t3_det", "1D close is {dist} vs EMA21 ({ema}) — avoid chasing away from mean.", {
          dist: fmtSigned(distEma, 2, "%"),
          ema: fmtUsd(st.d1?.ema21, 0),
        }),
      });
    }
    const mag = der.liquidations_estimated_cmc?.magnet_7d;
    if (mag && spot && Math.abs((mag / spot - 1) * 100) <= 7.5) {
      lights.push({
        id: "t4",
        level: "INFO",
        name: tr("radar_t4_name", "7D Est. Liquidation Magnet Near"),
        detail: tpl("radar_t4_det", "CMC 7D magnet ~${mag} ({dist} vs spot) — modeled estimate, wait for sweep/reclaim.", {
          mag: Number(mag).toLocaleString("en-US"),
          dist: fmtSigned((mag / spot - 1) * 100, 1, "%"),
        }),
      });
    }
    const lsLong = der.okx_top_trader?.long_pct;
    const f8 = der.funding_8h_pct?.okx;
    if (lsLong != null && lsLong >= 65) {
      lights.push({
        id: "t8",
        level: "WATCH",
        name: tr("radar_t8_name", "Crowded Long Account Skew"),
        detail: tpl("radar_t8_det", "OKX top traders {longpct}% long (L/S {ls}) while funding is {fund}.", {
          longpct: lsLong.toFixed(1),
          ls: fmtNum(der.okx_top_trader?.ls_ratio, 2),
          fund: fmtSigned(f8, 4, "%"),
        }),
      });
    }
    const sCvd7 = sf.spot_cvd_btc?.["7d"];
    const pCvd7 = der.perp_cvd_btc?.["7d"];
    if (sCvd7 != null && pCvd7 != null && sCvd7 * pCvd7 < 0) {
      lights.push({
        id: "t10",
        level: "INFO",
        name: tr("radar_t10_name", "7D Spot vs Perp CVD Divergence"),
        detail: tpl("radar_t10_det", "Binance Spot CVD 7D is {scvd} while OKX Perp CVD 7D is {pcvd}.", {
          scvd: fmtSigned(sCvd7, 0, " BTC"),
          pcvd: fmtSigned(pCvd7, 0, " BTC"),
        }),
      });
    }
    const etf5 = fl.us_spot_etf_netflow_usd?.["5d"];
    if (etf5 != null && etf5 < 0) {
      lights.push({
        id: "t12",
        level: Math.abs(etf5) >= 5e8 ? "ALERT" : "WATCH",
        name: tr("radar_t12_name", "US Spot ETF 5D Net Outflow"),
        detail: tpl("radar_t12_det", "5D ETF flow {etf5} (20D {etf20}) — treat intraday bounces with skepticism until inflows return.", {
          etf5: fmtSignedUsd(etf5, 1),
          etf20: fmtSignedUsd(fl.us_spot_etf_netflow_usd?.["20d"], 1),
        }),
      });
    }
    const calLive = calNextHigh(cal);
    const isCal24h = calLive.minutes != null && calLive.minutes <= 1440;
    const catLive = nextTier1Catalyst(m.macro?.catalyst_schedule);
    const isCat24h = catLive.hours != null && catLive.hours <= 24;
    const isGateG = !!(g && g.layer_g && g.layer_g.status !== "CLEAR");
    if (isCal24h || catLive.shockActive || isCat24h || isGateG) {
      let t13Detail = "";
      if (catLive.shockActive) {
        t13Detail = `SHOCK FLAG ACTIVE${catLive.shockHeadline ? `: ${catLive.shockHeadline}` : ""}`;
      } else if (isCal24h && calLive.title) {
        t13Detail = tpl("radar_t13_cal", "{title} in {hrs}h.", { title: calLive.title, hrs: (calLive.minutes / 60).toFixed(1) });
      } else if (isCat24h && catLive.name) {
        t13Detail = tpl("radar_t13_cal", "{title} in {hrs}h.", { title: catLive.name, hrs: catLive.hours.toFixed(1) });
      } else {
        t13Detail = g?.layer_g?.reason || tr("radar_t13_fallback", "Active macro event gate");
      }
      lights.push({
        id: "t13",
        level: "ALERT",
        name: tr("radar_t13_name", "Tier-1 USD Event / Layer G Proximity"),
        detail: t13Detail,
      });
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
    const ti = window.DeskTrapsI18n;
    const statusLbl = cal.status === "OK"
      ? tr("badge_ok", "OK")
      : cal.status === "CARRIED"
        ? tr("badge_carried", "CARRIED")
        : tr("unavailable", "UNAVAILABLE");
    const lvlText = (lvl) => (lvl === "ALERT" ? tr("lvl_alert", "ALERT") : lvl === "WATCH" ? tr("lvl_watch", "WATCH") : tr("lvl_info", "INFO"));

    host.innerHTML = `
      ${banner(4, "hdr_4", "USD MACRO CALENDAR & 16+1 TRAPS", "hdr_4_sub", "Live upcoming USD event countdown + Spot Trap radar auto-lit from Navigator metrics.")}

      <div class="card">
        <h3>
          <span>${esc(tr("cal_title", "Upcoming USD Macro Releases (ForexFactory)"))}</span>
          <span class="badge ${cal.status === "OK" ? "up" : cal.status === "CARRIED" ? "warn" : "dn"}">${esc(statusLbl)}</span>
        </h3>
        ${cal.events && cal.events.length
          ? `<div class="tbl-wrap"><table>
              <thead><tr><th>${esc(tr("th_utc_time", "UTC Time"))}</th><th>${esc(tr("th_impact", "Impact"))}</th><th>${esc(tr("th_event", "Event"))}</th><th>${esc(tr("th_forecast", "Forecast"))}</th><th>${esc(tr("th_previous", "Previous"))}</th></tr></thead>
              <tbody>
                ${cal.events.map((e) => `
                  <tr>
                    <td>${esc(e.utc)}</td>
                    <td><span class="badge ${e.impact === "High" ? "dn" : "warn"}">${esc(e.impact === "High" ? tr("st_impact_high", "High") : e.impact === "Medium" ? tr("st_impact_med", "Medium") : e.impact)}</span></td>
                    <td><b>${esc(e.title)}</b></td>
                    <td>${esc(e.forecast || "—")}</td>
                    <td>${esc(e.previous || "—")}</td>
                  </tr>
                `).join("")}
              </tbody>
            </table></div>`
          : `<div class="mut">${esc(cal.status === "OK" ? tr("cal_empty", "No upcoming High/Medium USD events or calendar unavailable.") : (cal.reason || tr("cal_empty", "No upcoming High/Medium USD events or calendar unavailable.")))}</div>`
        }
      </div>

      <div class="card">
        <h3><span>${esc(tr("radar_title", "Auto-Lit Spot Trap Radar"))}</span> <span class="badge acc">${lights.length} ${esc(tr("active_lights", "ACTIVE LIGHTS"))}</span></h3>
        ${lights.length
          ? `<div class="grid-2">${lights.map((l) => `
              <div class="stat">
                <div class="k"><span class="badge ${l.level === "ALERT" ? "dn" : l.level === "WATCH" ? "warn" : "acc"}">${esc(lvlText(l.level))}</span> ${esc(l.name)}</div>
                <div class="sub" style="margin-top:4px;color:var(--text);">${esc(l.detail)}</div>
              </div>
            `).join("")}</div>`
          : `<div class="mut">${esc(tr("radar_clear", "No automated trap lights elevated in current snapshot."))}</div>`
        }
      </div>

      <div class="card">
        <h3>
          <span>${esc(tr("guide_title", "16+1 Spot Trap Field Guide"))}</span>
          <span class="vp-controls">
            <button type="button" class="btn ${STATE.trapPillar === "ALL" ? "active" : ""}" data-pillar="ALL">${esc(tr("btn_all", "ALL"))} (${(tData.items || []).length})</button>
            ${pillars.map((p) => `<button type="button" class="btn ${STATE.trapPillar === p.key ? "active" : ""}" data-pillar="${esc(p.key)}">${esc(ti ? ti.pillar(p.key, p.short_label) : p.short_label)}</button>`).join("")}
          </span>
        </h3>
        ${items.map((it) => {
          const loc = ti ? ti.item(it) : { title: `${it.code} · ${it.title}`, mistake: it.core_mistake, defense: it.key_defense, localized: false };
          const pBadge = ti ? ti.pillar(it.pillar_key, it.pillar) : it.pillar;
          return `
            <details class="trap-item">
              <summary>
                <span>${esc(loc.title)}</span>
                <span class="badge">${esc(pBadge)}</span>
              </summary>
              <div style="margin-top:6px;">
                <p style="margin:0 0 4px;"><b>${esc(tr("trap_mistake", "Mistake:"))}</b> ${fmtRich(loc.mistake)}</p>
                <p style="margin:0 0 4px;" class="up-txt"><b>${esc(tr("trap_defense", "Defense:"))}</b> ${fmtRich(loc.defense)}</p>
                ${!loc.localized && (it.quick_steps || []).length ? `<ul class="flag-list">${it.quick_steps.map((s) => typeof s === "string" ? `<li>${fmtRich(s)}</li>` : `<li><b>${esc(s.num)}. ${fmtRich(s.title)}:</b> ${fmtRich(s.detail)}</li>`).join("")}</ul>` : ""}
              </div>
            </details>
          `;
        }).join("")}
      </div>

      <div class="card">
        <h3><span>${esc(tr("guardrails_title", "7 Core Spot Guardrails"))}</span></h3>
        <div class="grid-2">
          ${(tData.guardrails || []).map((g) => {
            const gl = ti ? ti.guardrail(g.num, g.title, g.text) : g;
            return `<div class="stat"><div class="k">#${g.num} · ${esc(gl.title)}</div><div class="sub" style="margin-top:3px;color:var(--text);">${fmtRich(gl.text)}</div></div>`;
          }).join("")}
        </div>
      </div>
    `;
  }

  function isPacketComplete() {
    return Boolean((STATE.dataMd || "").trim() && (STATE.promptDeep || "").trim());
  }

  function currentPacketText() {
    const raw = (STATE.dataMd || "").trim();
    const deep = (STATE.promptDeep || "").trim();
    if (!raw && !deep) return "Loading data.md + Deep Assessment (v1.3)...";
    if (!deep) return `${raw}\n\n[WARNING: Navigator v1.3 prompt failed to load — tap Retry before copying]`;
    if (!raw) return `[WARNING: data.md failed to load — tap Retry before copying]\n\n${deep}`;
    return `${raw}\n\n---\n\n${deep}`;
  }

  function renderAi() {
    const host = document.getElementById("tab-ai");
    const txt = currentPacketText();
    const ready = isPacketComplete();
    const { before } = ensureVideoSlots(host, "aiBefore", null, "./assets/ai-video.mp4");
    before.innerHTML = `
      ${banner(5, "hdr_5", "AI DEEP ANALYSIS PACKET", "hdr_5_sub", "One ready-to-paste bundle: today's live market snapshot (data.md) + Deep Assessment (v1.3).")}

      <div class="plain-card" style="margin-bottom:12px;">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:6px;">
          <b style="font-size:13px;">${esc(tr("ai_card_title", "Deep Assessment (v1.3 + data.md)"))}</b>
          <span class="badge ${ready ? "acc" : "dn"}">${ready ? `${txt.length.toLocaleString()} ${esc(tr("chars_lbl", "chars"))}` : "INCOMPLETE"}</span>
        </div>
        <ul class="flag-list" style="list-style:none;padding-left:0;margin-bottom:10px;">
          <li>${esc(tr("ai_how_1", "1. Includes all live closed-UTC prices, ETF flows, on-chain SOPR & macro data plus expert AI instructions."))}</li>
          <li>${esc(tr("ai_how_2", "2. Click [Copy Packet to AI] below to copy everything at once."))}</li>
          <li>${esc(tr("ai_how_3", "3. Paste straight into your AI chat (ChatGPT, Gemini, Claude, or Grok) — no extra prompt needed."))}</li>
        </ul>
        <div class="actions">
          <button type="button" class="btn btn-primary" id="btnCopyAi" ${ready ? "" : "disabled"}>${esc(tr("copy_btn", "[Copy Packet to AI]"))}</button>
          ${ready ? "" : `<button type="button" class="btn" data-retry-load="1">${esc(tr("retry_btn", "Retry"))}</button>`}
          <span class="mut" id="aiCopyMsg"></span>
        </div>
        <details class="trap-item" style="margin-bottom:0;">
          <summary>${esc(tr("preview_pkt", "Preview Packet"))} (${txt.length.toLocaleString()} ${esc(tr("chars_lbl", "chars"))})</summary>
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

  let lastSpotPollAt = 0;
  let lastHourlyPollAt = 0;
  let loadingInFlight = null;

  async function refreshLiveSpot() {
    if (navigator.onLine === false) return;
    lastSpotPollAt = Date.now();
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
      renderStructure();
      renderTraps();
    }
  }

  function loadAll() {
    if (loadingInFlight) return loadingInFlight;
    lastHourlyPollAt = Date.now();
    STATE.error = "";
    const qs = new URLSearchParams(location.search);
    const gateParam = qs.get("gate");
    const gateUrl = gateParam || (location.hostname.endsWith(".github.io") ? "/BTC-GATE-Protocol/pack.json" : null);

    loadingInFlight = (async () => {
      try {
        let [metrics, dataMd, traps, deepP, gate] = await Promise.all([
          fetchJson("../metrics.json"),
          fetchText("../data.md").catch(() => ""),
          fetchJson("./data/spot_traps.json").catch(() => null),
          fetchText("../prompts/btc-ai-trading-navigator-v1.3.md").catch(() => ""),
          gateUrl ? fetchJson(gateUrl).catch(() => null) : Promise.resolve(null),
        ]);
        if ((!dataMd || !deepP)) {
          const fullPack = await fetchText("../pack.md").catch(() => "");
          const sep = "\n\n---\n\n# BTC AI Trading Navigator";
          if (fullPack && fullPack.includes(sep)) {
            const idx = fullPack.indexOf(sep);
            if (!dataMd) dataMd = fullPack.slice(0, idx).trim();
            if (!deepP) deepP = fullPack.slice(idx + 7).trim();
          }
        }
        STATE.metrics = metrics;
        STATE.dataMd = dataMd;
        STATE.traps = traps;
        STATE.promptDeep = deepP;
        STATE.gate = gate;
      } catch (err) {
        STATE.error = err.message || String(err);
      } finally {
        loadingInFlight = null;
      }
      renderAll();
      refreshLiveSpot();
    })();
    return loadingInFlight;
  }

  document.addEventListener("click", (e) => {
    if (e.target.closest("[data-retry-load]")) {
      loadAll();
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
      const hint = document.getElementById("iosInstallHint");
      const hTxt = document.getElementById("iosInstallText");
      if (hint && !hint.hidden && hTxt) {
        hTxt.textContent = tr("install_ios", "To install on iPhone/iPad: tap Share (↑) in Safari, then tap 'Add to Home Screen'.");
      }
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
      if (!isPacketComplete()) return;
      const txt = currentPacketText();
      const showCopied = () => {
        const msg = document.getElementById("aiCopyMsg");
        if (msg) msg.textContent = tr("copied", "Copied! Paste into your AI chat for deep analysis.");
      };
      const fallbackCopy = () => {
        try {
          const ta = document.createElement("textarea");
          ta.value = txt;
          ta.style.position = "fixed";
          ta.style.opacity = "0";
          document.body.appendChild(ta);
          ta.focus();
          ta.select();
          const ok = document.execCommand("copy");
          ta.remove();
          if (ok) showCopied();
          else {
            const msg = document.getElementById("aiCopyMsg");
            if (msg) msg.textContent = "Copy failed — select manually";
          }
        } catch (_) {
          const msg = document.getElementById("aiCopyMsg");
          if (msg) msg.textContent = "Copy failed — select manually";
        }
      };
      if (navigator.clipboard?.writeText) {
        navigator.clipboard.writeText(txt).then(showCopied).catch(fallbackCopy);
      } else {
        fallbackCopy();
      }
      return;
    }
  });

  if (window.DeskI18n) {
    window.DeskI18n.setLang(window.DeskI18n.getLang());
  }

  let deferredPrompt = null;
  const installBtn = document.getElementById("btnInstallApp");
  const iosHint = document.getElementById("iosInstallHint");
  const iosText = document.getElementById("iosInstallText");
  const closeHintBtn = document.getElementById("btnCloseInstallHint");
  const isStandalone = () =>
    window.matchMedia?.("(display-mode: standalone)").matches || window.navigator.standalone === true;
  const isIos = () => /iphone|ipad|ipod/i.test(navigator.userAgent) && !window.MSStream;

  if (installBtn && !isStandalone() && isIos()) {
    installBtn.hidden = false;
  }
  window.addEventListener("beforeinstallprompt", (e) => {
    e.preventDefault();
    deferredPrompt = e;
    if (installBtn && !isStandalone()) installBtn.hidden = false;
  });
  window.addEventListener("appinstalled", () => {
    deferredPrompt = null;
    if (installBtn) installBtn.hidden = true;
    if (iosHint) iosHint.hidden = true;
  });
  if (installBtn) {
    installBtn.addEventListener("click", async () => {
      if (deferredPrompt) {
        deferredPrompt.prompt();
        try {
          const res = await deferredPrompt.userChoice;
          if (res?.outcome === "accepted") installBtn.hidden = true;
        } catch (_) {}
        deferredPrompt = null;
      } else if (isIos() && iosHint && iosText) {
        iosText.textContent = tr("install_ios", "To install on iPhone/iPad: tap Share (↑) in Safari, then tap 'Add to Home Screen'.");
        iosHint.hidden = !iosHint.hidden;
      }
    });
  }
  if (closeHintBtn && iosHint) {
    closeHintBtn.addEventListener("click", () => {
      iosHint.hidden = true;
    });
  }

  // Owner-only feed rebuild trigger (PAT stored strictly in local device localStorage)
  const OWNER_PAT_KEY = "btc_companion_owner_pat";
  const OWNER_WORKFLOW_API = "https://api.github.com/repos/aikeluargalee-tech/BTC-AI-Navigator/actions/workflows/build.yml/dispatches";
  const wsBrand = document.getElementById("wsBrand");
  const btnOwnerRebuild = document.getElementById("btnOwnerRebuild");
  const btnOwnerConfig = document.getElementById("btnOwnerConfig");
  const ownerPanel = document.getElementById("ownerPanel");
  const ownerPatInput = document.getElementById("ownerPatInput");
  const btnOwnerSave = document.getElementById("btnOwnerSave");
  const btnOwnerClear = document.getElementById("btnOwnerClear");
  const btnCloseOwnerPanel = document.getElementById("btnCloseOwnerPanel");
  const ownerStatus = document.getElementById("ownerStatus");
  const ownerStatusText = document.getElementById("ownerStatusText");
  const btnCloseOwnerStatus = document.getElementById("btnCloseOwnerStatus");
  let ownerPollTimer = null;

  const getOwnerPat = () => {
    try { return (localStorage.getItem(OWNER_PAT_KEY) || "").trim(); } catch (_) { return ""; }
  };
  const showOwnerStatus = (msg) => {
    if (!ownerStatus || !ownerStatusText) return;
    ownerStatusText.textContent = msg;
    ownerStatus.hidden = false;
  };
  const syncOwnerUi = () => {
    const hasPat = !!getOwnerPat();
    if (btnOwnerRebuild) btnOwnerRebuild.hidden = !hasPat;
    if (btnOwnerConfig) btnOwnerConfig.hidden = !hasPat;
  };
  const openOwnerPanel = () => {
    if (!ownerPanel) return;
    if (ownerPatInput) ownerPatInput.value = getOwnerPat();
    ownerPanel.hidden = false;
  };

  syncOwnerUi();
  if (new URLSearchParams(location.search).get("owner") === "1") {
    openOwnerPanel();
  }
  if (wsBrand) {
    let tapCount = 0;
    let tapTimer = null;
    wsBrand.addEventListener("click", () => {
      tapCount += 1;
      clearTimeout(tapTimer);
      if (tapCount >= 5) {
        tapCount = 0;
        openOwnerPanel();
      } else {
        tapTimer = setTimeout(() => { tapCount = 0; }, 2500);
      }
    });
  }
  if (btnOwnerConfig) btnOwnerConfig.addEventListener("click", () => {
    if (ownerPanel) ownerPanel.hidden ? openOwnerPanel() : (ownerPanel.hidden = true);
  });
  if (btnCloseOwnerPanel && ownerPanel) btnCloseOwnerPanel.addEventListener("click", () => { ownerPanel.hidden = true; });
  if (btnCloseOwnerStatus && ownerStatus) btnCloseOwnerStatus.addEventListener("click", () => { ownerStatus.hidden = true; });
  if (btnOwnerSave && ownerPatInput) {
    btnOwnerSave.addEventListener("click", () => {
      const val = ownerPatInput.value.trim();
      try {
        if (val) localStorage.setItem(OWNER_PAT_KEY, val);
        else localStorage.removeItem(OWNER_PAT_KEY);
      } catch (_) {}
      syncOwnerUi();
      if (ownerPanel) ownerPanel.hidden = true;
      showOwnerStatus(val ? tr("owner_saved", "Owner token saved on this device.") : tr("owner_cleared", "Owner token removed from this device."));
    });
  }
  if (btnOwnerClear) {
    btnOwnerClear.addEventListener("click", () => {
      try { localStorage.removeItem(OWNER_PAT_KEY); } catch (_) {}
      if (ownerPatInput) ownerPatInput.value = "";
      syncOwnerUi();
      if (ownerPanel) ownerPanel.hidden = true;
      showOwnerStatus(tr("owner_cleared", "Owner token removed from this device."));
    });
  }
  if (btnOwnerRebuild) {
    btnOwnerRebuild.addEventListener("click", async () => {
      const pat = getOwnerPat();
      if (!pat) {
        openOwnerPanel();
        return;
      }
      const prevBuiltTs = STATE.metrics?.built_ts || 0;
      btnOwnerRebuild.disabled = true;
      showOwnerStatus(tr("owner_triggering", "Triggering build.yml..."));
      try {
        const resp = await fetch(OWNER_WORKFLOW_API, {
          method: "POST",
          headers: {
            Authorization: `Bearer ${pat}`,
            Accept: "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "Content-Type": "application/json",
          },
          body: JSON.stringify({ ref: "main" }),
        });
        if (resp.status === 204 || resp.ok) {
          showOwnerStatus(tr("owner_triggered", "Build triggered! Waiting for new snapshot (~60–90s)..."));
          clearInterval(ownerPollTimer);
          let attempts = 0;
          ownerPollTimer = setInterval(async () => {
            attempts += 1;
            try {
              const fresh = await fetchJson("../metrics.json");
              if (fresh?.built_ts && fresh.built_ts > prevBuiltTs) {
                clearInterval(ownerPollTimer);
                ownerPollTimer = null;
                btnOwnerRebuild.disabled = false;
                await loadAll();
                showOwnerStatus(tr("owner_updated", "Updated! Fresh snapshot is now live."));
                return;
              }
            } catch (_) {}
            if (attempts >= 12) {
              clearInterval(ownerPollTimer);
              ownerPollTimer = null;
              btnOwnerRebuild.disabled = false;
              showOwnerStatus(tr("owner_timeout", "Build is still deploying — will auto-load once ready."));
            }
          }, 15000);
        } else {
          btnOwnerRebuild.disabled = false;
          showOwnerStatus(`${tr("owner_auth_err", "GitHub token rejected (check Actions: Write permission).")} (HTTP ${resp.status})`);
          openOwnerPanel();
        }
      } catch (err) {
        btnOwnerRebuild.disabled = false;
        showOwnerStatus(err.message || String(err));
      }
    });
  }
  let swReg = null;
  if ("serviceWorker" in navigator) {
    const hadController = !!navigator.serviceWorker.controller;
    let swReloading = false;
    navigator.serviceWorker.addEventListener("controllerchange", () => {
      if (!hadController || swReloading) return;
      swReloading = true;
      location.reload();
    });
    window.addEventListener("load", () => {
      navigator.serviceWorker
        .register("./sw.js", { updateViaCache: "none" })
        .then((reg) => {
          swReg = reg;
        })
        .catch(() => {});
    });
  }

  const initTab = new URLSearchParams(location.search).get("tab") || (() => {
    try { return localStorage.getItem("navigator_desk_tab"); } catch (_) { return null; }
  })() || "overview";
  setTab(initTab);
  loadAll();

  function isSnapshotBehind(builtTsSec, nowMs) {
    const d = new Date(nowMs);
    const cand = Date.UTC(d.getUTCFullYear(), d.getUTCMonth(), d.getUTCDate(), d.getUTCHours(), 11, 0, 0);
    const slot = nowMs >= cand ? cand : cand - 3600000;
    const builtMs = (builtTsSec || 0) * 1000;
    return !builtMs || (nowMs >= slot + 90000 && builtMs < slot - 60000);
  }

  function syncOnWake(forceAll = false) {
    const nowMs = Date.now();
    renderMetaStrip();
    if (navigator.onLine === false) return;
    swReg?.update?.().catch(() => {});
    if (forceAll || (isSnapshotBehind(STATE.metrics?.built_ts, nowMs) && nowMs - lastHourlyPollAt >= 45000)) {
      loadAll();
    } else if (nowMs - lastSpotPollAt >= 5000) {
      refreshLiveSpot();
    }
  }

  document.addEventListener("visibilitychange", () => {
    if (document.visibilityState === "visible") syncOnWake(false);
  });
  window.addEventListener("pageshow", (e) => {
    if (e.persisted) syncOnWake(false);
  });
  window.addEventListener("focus", () => syncOnWake(false));
  window.addEventListener("online", () => syncOnWake(true));
  window.addEventListener("offline", () => renderMetaStrip());

  setInterval(() => {
    if (document.visibilityState === "hidden") return;
    refreshLiveSpot();
  }, 15000);

  setInterval(() => {
    if (document.visibilityState === "hidden") return;
    const nxt = document.getElementById("nextUpdateText");
    if (nxt && STATE.metrics) {
      const nowMs = Date.now();
      nxt.textContent = formatBuildAge(STATE.metrics.built_ts);
      if (navigator.onLine !== false && isSnapshotBehind(STATE.metrics.built_ts, nowMs) && nowMs - lastHourlyPollAt >= 45000) {
        loadAll();
      }
    }
  }, 1000);
})();
