// reaction-gibbs.js
// AnyWidget: Gibbs free energy of a reacting ideal-gas mixture against the
// extent of reaction, for steam methane reforming, the water-gas shift, and
// ammonia synthesis. The left panel splits G(xi) into the pure-species line
// (slope dG0 plus the pressure term) and the mixing term, marks the
// equilibrium minimum, and draws the tangent at a draggable extent, whose
// slope is the reaction Gibbs energy dG0 + RT ln Q. The right panel gives
// the equilibrium extent against temperature at the chosen pressure and at
// 1 bar. Static widget (redraws on input).
//
// Model: constant reaction enthalpy and entropy from 298.15 K data (the same
// values as scripts/figures/thermo_data.py), ideal gases,
//   G(xi) = sum n_i [mu_i0 + RT ln(x_i P/P0)],  K = exp(-dG0/RT).
//
//   :::{anywidget} ../../widgets/reaction-gibbs.js
//   :::

const R = 8.314462618;
const D = {
  CH4: [-74.87, 186.25], "H2O": [-241.826, 188.835], CO: [-110.53, 197.660], H2: [0, 130.680],
  CO2: [-393.51, 213.785], N2: [0, 191.609], NH3: [-45.94, 192.77],
};
const RXNS = {
  smr: { name: "steam methane reforming", rxn: "CH_4 + H_2O ⇌ CO + 3H_2", nu: { CH4: -1, H2O: -1, CO: 1, H2: 3 },
    n0: { CH4: 1, H2O: 1, CO: 0, H2: 0 }, feed: "1 mol CH_4 + 1 mol H_2O" },
  wgs: { name: "water-gas shift", rxn: "CO + H_2O ⇌ CO_2 + H_2", nu: { CO: -1, H2O: -1, CO2: 1, H2: 1 },
    n0: { CO: 1, H2O: 1, CO2: 0, H2: 0 }, feed: "1 mol CO + 1 mol H_2O" },
  nh3: { name: "ammonia synthesis", rxn: "N_2 + 3H_2 ⇌ 2NH_3", nu: { N2: -1, H2: -3, NH3: 2 },
    n0: { N2: 1, H2: 3, NH3: 0 }, feed: "1 mol N_2 + 3 mol H_2" },
};
const LABEL = { CH4: "CH_4", H2O: "H_2O", CO: "CO", H2: "H_2", CO2: "CO_2", N2: "N_2", NH3: "NH_3" };
for (const r of Object.values(RXNS)) {
  r.dH = 0; r.dS = 0; r.dn = 0;
  for (const [k, n] of Object.entries(r.nu)) { r.dH += n * D[k][0]; r.dS += n * D[k][1]; r.dn += n; }
  // the largest extent before a reactant runs out
  r.xmax = Math.min(...Object.entries(r.nu).filter(([, n]) => n < 0).map(([k, n]) => r.n0[k] / -n));
}

const dG0 = (r, T) => r.dH * 1000 - T * r.dS;             // J/mol
const Kc = (r, T) => Math.exp(-dG0(r, T) / (R * T));
function moles(r, xi) {
  const n = {};
  for (const k of Object.keys(r.nu)) n[k] = r.n0[k] + r.nu[k] * xi;
  return n;
}
const total = n => Object.values(n).reduce((a, b) => a + b, 0);
const xlnx = v => (v > 0 ? v * Math.log(v) : 0);
// the three parts of G(xi) - G(0) in J: pure species at P, mixing, and their sum
function gibbs(r, T, P, xi) {
  const n = moles(r, xi), n0 = moles(r, 0), N = total(n), N0 = total(n0);
  const pure = xi * dG0(r, T) + R * T * (N - N0) * Math.log(P);
  let mix = 0, mix0 = 0;
  for (const k of Object.keys(n)) { mix += n[k] > 0 ? n[k] * Math.log(n[k] / N) : 0; mix0 += n0[k] > 0 ? n0[k] * Math.log(n0[k] / N0) : 0; }
  mix = R * T * (mix - mix0);
  return { pure, mix, G: pure + mix };
}
// reaction quotient with partial pressures in bar
function quotient(r, P, xi) {
  const n = moles(r, xi), N = total(n);
  let lq = 0;
  for (const [k, nu] of Object.entries(r.nu)) lq += nu * Math.log(n[k] / N * P);
  return Math.exp(lq);
}
const dGr = (r, T, P, xi) => dG0(r, T) + R * T * Math.log(quotient(r, P, xi));   // J/mol
// equilibrium extent: dGr rises monotonically from -inf to +inf across (0, xmax)
function equilibrium(r, T, P) {
  let lo = 1e-12, hi = r.xmax * (1 - 1e-12);
  for (let i = 0; i < 200; i++) { const m = 0.5 * (lo + hi); if (dGr(r, T, P, m) < 0) lo = m; else hi = m; }
  return 0.5 * (lo + hi);
}
const fractions = (r, xi) => { const n = moles(r, xi), N = total(n); return Object.fromEntries(Object.entries(n).map(([k, v]) => [k, v / N])); };

// Formulas and powers are written with _ for a subscript and ^ for a
// superscript, each taking a run of digits, one sign, or a {group}:
// "Cr_2O_3", "10^{−20}". html() escapes the text and turns them into <sub>
// and <sup>; rich() draws them on a canvas with a smaller, shifted glyph.
const TOK = /([_^])(\{[^}]*\}|[0-9]+|[+\-−])/g;
const html = s => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(TOK, (_, k, t) => {
  const tag = k === "_" ? "sub" : "sup";
  return `<${tag}>${t.replace(/^\{|\}$/g, "")}</${tag}>`;
});
function rich(g, s, x, y, measureOnly = false) {
  s = String(s);
  const font = g.font, fm = /([\d.]+)px/.exec(font), px = fm ? +fm[1] : 12;
  const small = font.replace(/[\d.]+px/, (px * 0.74).toFixed(1) + "px");
  const segs = [];
  let i = 0;
  s.replace(TOK, (all, k, t, at) => {
    if (at > i) segs.push([s.slice(i, at), 0]);
    segs.push([t.replace(/^\{|\}$/g, ""), k === "_" ? 0.3 * px : -0.4 * px]);
    i = at + all.length;
    return all;
  });
  if (i < s.length) segs.push([s.slice(i), 0]);
  let tw = 0;
  for (const [t, dy] of segs) { g.font = dy ? small : font; tw += g.measureText(t).width; }
  g.font = font;
  if (measureOnly) return tw;
  const al = g.textAlign;
  let tx = al === "center" ? x - tw / 2 : al === "right" || al === "end" ? x - tw : x;
  g.textAlign = "left";
  for (const [t, dy] of segs) { g.font = dy ? small : font; g.fillText(t, tx, y + dy); tx += g.measureText(t).width; }
  g.font = font; g.textAlign = al;
  return tw;
}
function sci(v) {
  if (v >= 0.01 && v < 1e4) return v.toPrecision(3);
  let e = Math.floor(Math.log10(v));
  if (+(v / 10 ** e).toFixed(2) >= 10) e += 1;   // 9.999 shows as 1.00 × 10^(e+1)
  return (v / 10 ** e).toFixed(2) + " × 10^{" + String(e).replace("-", "−") + "}";
}
const kJ = v => (v / 1000).toFixed(2).replace("-", "−");

function render({ model, el }) {
  const prev = el._rgState;
  if (el._rgCleanup) el._rgCleanup();
  el.replaceChildren();
  const uid = "rg" + Math.random().toString(36).slice(2, 8);
  const style = document.createElement("style");
  style.textContent = `
.${uid} { --w-panel:#fff; --w-fg:#1a1a1a; --w-muted:#777; --w-border:#d8d5d0;
  --w-accent:rgb(204,0,0); font-family:system-ui,sans-serif; color:var(--w-fg);
  display:block; margin-bottom:30px; font-size:13px; }
.${uid}.w-dark { --w-panel:#221f1e; --w-fg:#eee; --w-muted:#999; --w-border:#3a3735;
  --w-accent:rgb(255,63,63); }
.${uid} canvas { background:var(--w-panel); border:1px solid var(--w-border);
  border-radius:8px; display:block; width:100%; touch-action:none; cursor:ew-resize; }
.${uid} .w-row { display:flex; gap:10px; flex-wrap:wrap; }
.${uid} .w-a { flex:1.25 1 320px; min-width:270px; }
.${uid} .w-b { flex:1 1 260px; min-width:240px; }
.${uid} .w-btns { display:flex; gap:5px; flex-wrap:wrap; margin-top:10px; }
.${uid} button { font:inherit; font-size:12.5px; padding:3px 9px; border-radius:5px; cursor:pointer;
  background:var(--w-panel); color:var(--w-fg); border:1px solid var(--w-border); }
.${uid} button.on { border-color:var(--w-accent); color:var(--w-accent); }
.${uid} .w-ctrl { display:grid; grid-template-columns:repeat(auto-fit, minmax(200px, 1fr));
  gap:6px 16px; margin-top:10px; color:var(--w-muted); }
.${uid} .w-ctrl label b { color:var(--w-fg); font-variant-numeric:tabular-nums; font-weight:600; }
.${uid} input[type=range] { width:100%; accent-color:var(--w-accent); margin:2px 0 0 0; }
.${uid} .w-box { background:var(--w-panel); border:1px solid var(--w-border); border-radius:6px;
  padding:7px 10px; margin-top:10px; line-height:1.7; color:var(--w-muted);
  display:grid; grid-template-columns:repeat(auto-fit, minmax(250px, 1fr)); gap:0 16px; }
.${uid} .w-box b { color:var(--w-fg); font-variant-numeric:tabular-nums; font-weight:600; }
.${uid} .w-box .w-big { color:var(--w-accent); }
`;
  const root = document.createElement("div");
  root.className = uid;
  root.innerHTML = `
<div class="w-row">
  <div class="w-a"><canvas class="w-cg" height="320"></canvas></div>
  <div class="w-b"><canvas class="w-ck" height="320"></canvas></div>
</div>
<div class="w-btns"></div>
<div class="w-ctrl">
  <label>temperature T <b class="w-tv"></b><input class="w-t" type="range" min="300" max="1500" step="5"></label>
  <label>total pressure P <b class="w-pv"></b><input class="w-p" type="range" min="-1" max="2.5" step="0.01"></label>
  <label>extent of reaction ξ <b class="w-xv"></b><input class="w-x" type="range" min="0.001" max="0.999" step="0.001"></label>
</div>
<div class="w-box">
  <span>reaction <b class="w-rx"></b></span>
  <span>ΔH°, ΔS° <b class="w-hs"></b></span>
  <span>ΔG° = ΔH° − TΔS° <b class="w-g0"></b></span>
  <span>K = exp(−ΔG°/RT) <b class="w-k"></b></span>
  <span>at ξ: Δ<sub>r</sub>G = ΔG° + RT ln Q <b class="w-dg w-big"></b></span>
  <span>direction at ξ <b class="w-dir"></b></span>
  <span>equilibrium extent ξ<sub>eq</sub> <b class="w-xe"></b></span>
  <span>equilibrium gas <b class="w-comp"></b></span>
</div>`;
  el.appendChild(style);
  el.appendChild(root);
  const cap = document.createElement("div");
  cap.style.cssText = "margin:10px 2px 0 2px; font-size:13.5px; line-height:1.5; color:var(--w-muted);";
  cap.innerHTML = "<b style='color:var(--w-fg)'>Gibbs free energy against extent of reaction.</b> Ideal gases with constant ΔH° and ΔS° from 298 K data, starting from the feed shown. " +
    "Left: the pure species at pressure P (gray dashed), the mixing term (blue), and their sum G (red), relative to the feed; the gold dot is the minimum, the equilibrium. The black line is the tangent at the chosen extent, whose slope is Δ<sub>r</sub>G. " +
    "Right: the equilibrium extent against temperature at pressure P (red) and at 1 bar (gray dashed). Drag across either panel.";
  root.appendChild(cap);

  const cG = root.querySelector(".w-cg"), cK = root.querySelector(".w-ck");
  const inT = root.querySelector(".w-t"), inP = root.querySelector(".w-p"), inX = root.querySelector(".w-x");
  const st = prev || { rx: "smr", T: 900, lp: 0, f: 0.15 };   // f = xi / xmax
  el._rgState = st;
  const sync = () => { inT.value = st.T; inP.value = st.lp; inX.value = st.f; };
  sync();
  const bR = Object.entries(RXNS).map(([key, r]) => {
    const b = document.createElement("button"); b.textContent = r.name;
    b.onclick = () => { st.rx = key; sync(); draw(); };
    root.querySelector(".w-btns").appendChild(b); return [key, b];
  });

  const dark = () => document.documentElement.classList.contains("dark");
  let isD = dark();
  const obs = new MutationObserver(() => { isD = dark(); draw(); });
  obs.observe(document.documentElement, { attributes: true, attributeFilter: ["class"] });
  function colors() {
    return {
      acc: isD ? "rgb(255,63,63)" : "rgb(204,0,0)",
      blue: isD ? "rgb(90,160,255)" : "rgb(40,110,200)",
      gold: isD ? "rgb(232,180,50)" : "rgb(196,140,0)",
      gray: isD ? "#888" : "#999",
      fg: isD ? "#ddd" : "#333", mut: isD ? "#999" : "#777",
      grid: isD ? "#333" : "#eee", panel: isD ? "#221f1e" : "#fff",
    };
  }
  function setup(c, h) {
    const dpr = window.devicePixelRatio || 1;
    const w = c.clientWidth || 300;
    c.width = Math.round(w * dpr); c.height = Math.round(h * dpr);
    const g = c.getContext("2d");
    g.setTransform(dpr, 0, 0, dpr, 0, 0);
    g.clearRect(0, 0, w, h);
    g.font = "12px system-ui";
    return [g, w];
  }
  function axes(g, w, h, m, X, Y, xt, yt, xfmt, yfmt, xlab, ylab, k) {
    g.strokeStyle = k.grid; g.lineWidth = 1;
    for (const t of xt) { g.beginPath(); g.moveTo(X(t), m.t); g.lineTo(X(t), h - m.b); g.stroke(); }
    for (const t of yt) { g.beginPath(); g.moveTo(m.l, Y(t)); g.lineTo(w - m.r, Y(t)); g.stroke(); }
    g.fillStyle = k.mut; g.textAlign = "center";
    for (const t of xt) g.fillText(xfmt(t), X(t), h - m.b + 14);
    g.fillText(xlab, m.l + (w - m.l - m.r) / 2, h - 5);
    g.textAlign = "right";
    for (const t of yt) g.fillText(yfmt(t), m.l - 5, Y(t) + 4);
    g.save(); g.translate(12, m.t + (h - m.t - m.b) / 2); g.rotate(-Math.PI / 2);
    g.textAlign = "center"; g.fillText(ylab, 0, 0); g.restore();
    g.textAlign = "left";
  }
  // stepped axis limits, so the axis moves only in steps
  function niceRange(lo, hi) {
    const span = Math.max(hi - lo, 1e-9), e = Math.pow(10, Math.floor(Math.log10(span / 4)));
    const step = [1, 2, 2.5, 5, 10].map(s => s * e).find(s => s >= span / 5);
    return [Math.floor(lo / step) * step, Math.ceil(hi / step) * step, step];
  }
  const geo = {};

  function draw() {
    root.classList.toggle("w-dark", isD);
    const k = colors();
    const r = RXNS[st.rx], T = st.T, P = Math.pow(10, st.lp);
    const xi = st.f * r.xmax;
    const xe = equilibrium(r, T, P);

    // ---------- G against extent ----------
    {
      const h = 320, [g, w] = setup(cG, h), m = { l: 52, r: 12, t: 14, b: 36 };
      const N = 300, pts = [];
      let lo = 0, hi = 0;
      for (let i = 0; i <= N; i++) {
        const z = r.xmax * Math.min(1 - 1e-9, Math.max(1e-9, i / N)), v = gibbs(r, T, P, z);
        pts.push([z, v]);
        lo = Math.min(lo, v.pure, v.mix, v.G); hi = Math.max(hi, v.pure, v.mix, v.G);
      }
      const [y0, y1, ys] = niceRange(lo / 1000, hi / 1000);
      const X = v => m.l + v / r.xmax * (w - m.l - m.r);
      const Yk = v => m.t + (y1 - v) / (y1 - y0) * (h - m.t - m.b);   // v in kJ
      const Y = v => Yk(v / 1000);                                      // v in J
      geo.g = { m, w };
      const yt = [];
      for (let v = y0; v <= y1 + 1e-9; v += ys) yt.push(+v.toFixed(6));
      const xt = [0, 0.25, 0.5, 0.75, 1].map(v => v * r.xmax);
      axes(g, w, h, m, X, Yk, xt, yt, v => String(+v.toFixed(2)), v => String(v).replace("-", "−"),
        "extent of reaction ξ (mol)", "G − G(ξ = 0) (kJ)", k);
      g.strokeStyle = k.mut; g.lineWidth = 1;
      g.beginPath(); g.moveTo(m.l, Y(0)); g.lineTo(w - m.r, Y(0)); g.stroke();
      g.save(); g.beginPath(); g.rect(m.l, m.t, w - m.l - m.r, h - m.t - m.b); g.clip();
      const curve = (key, col, lw, dash) => {
        g.strokeStyle = col; g.lineWidth = lw; g.setLineDash(dash || []);
        g.beginPath(); pts.forEach(([z, v], i) => (i ? g.lineTo(X(z), Y(v[key])) : g.moveTo(X(z), Y(v[key])))); g.stroke();
        g.setLineDash([]);
      };
      curve("pure", k.gray, 1.6, [6, 4]);
      curve("mix", k.blue, 2);
      curve("G", k.acc, 2.6);
      // tangent at the chosen extent
      const Gx = gibbs(r, T, P, xi).G, s = dGr(r, T, P, xi);
      const span = 0.22 * r.xmax;
      g.strokeStyle = k.fg; g.lineWidth = 1.4;
      g.beginPath(); g.moveTo(X(xi - span), Y(Gx - s * span)); g.lineTo(X(xi + span), Y(Gx + s * span)); g.stroke();
      g.restore();
      const ge = gibbs(r, T, P, xe).G;
      g.fillStyle = k.gold; g.beginPath(); g.arc(X(xe), Y(ge), 5.5, 0, 6.283); g.fill();
      g.strokeStyle = k.panel; g.lineWidth = 1.5; g.stroke();
      g.fillStyle = k.fg; g.beginPath(); g.arc(X(xi), Y(Gx), 5, 0, 6.283); g.fill();
      g.strokeStyle = k.panel; g.stroke();
      g.font = "11px system-ui"; g.fillStyle = k.gold; g.textAlign = "center";
      g.fillText("equilibrium ξ = " + xe.toFixed(3), X(xe), Math.min(h - m.b - 6, Y(ge) + 18));
      g.textAlign = "left"; g.font = "12px system-ui";
    }

    // ---------- equilibrium extent against temperature ----------
    {
      const h = 320, [g, w] = setup(cK, h), m = { l: 48, r: 12, t: 14, b: 36 };
      const TL = 300, TH = 1500;
      const X = v => m.l + (v - TL) / (TH - TL) * (w - m.l - m.r);
      const Y = v => m.t + (1 - v / r.xmax) * (h - m.t - m.b);
      geo.k = { m, w, TL, TH };
      const xt = (w - m.l - m.r) < 300 ? [300, 700, 1100, 1500] : [300, 500, 700, 900, 1100, 1300, 1500];
      axes(g, w, h, m, X, Y, xt, [0, 0.25, 0.5, 0.75, 1].map(v => v * r.xmax), v => String(v), v => String(+v.toFixed(2)),
        "temperature T (K)", "equilibrium extent (mol)", k);
      // dG0 = 0
      const T0 = r.dH * 1000 / r.dS;
      if (T0 > TL && T0 < TH) {
        g.strokeStyle = k.gray; g.lineWidth = 1; g.setLineDash([1.5, 3]);
        g.beginPath(); g.moveTo(X(T0), m.t); g.lineTo(X(T0), h - m.b); g.stroke(); g.setLineDash([]);
        g.fillStyle = k.mut; g.font = "11px system-ui";
        g.fillText("ΔG° = 0 at " + T0.toFixed(0) + " K", X(T0) + 4, m.t + 12); g.font = "12px system-ui";
      }
      const line = (PP, col, lw, dash) => {
        g.strokeStyle = col; g.lineWidth = lw; g.setLineDash(dash || []);
        g.beginPath();
        for (let i = 0; i <= 120; i++) { const t = TL + (TH - TL) * i / 120, v = equilibrium(r, t, PP); i ? g.lineTo(X(t), Y(v)) : g.moveTo(X(t), Y(v)); }
        g.stroke(); g.setLineDash([]);
      };
      if (Math.abs(st.lp) > 1e-6) line(1, k.gray, 1.6, [6, 4]);
      line(P, k.acc, 2.4);
      g.strokeStyle = k.mut; g.lineWidth = 1; g.setLineDash([3, 3]);
      g.beginPath(); g.moveTo(X(T), m.t); g.lineTo(X(T), h - m.b); g.stroke(); g.setLineDash([]);
      g.fillStyle = k.gold; g.beginPath(); g.arc(X(T), Y(xe), 5.5, 0, 6.283); g.fill();
      g.strokeStyle = k.panel; g.lineWidth = 1.5; g.stroke();
    }

    // ---------- readouts ----------
    const set = (q, t) => { root.querySelector(q).innerHTML = html(t); };
    set(".w-tv", T + " K");
    set(".w-pv", (P >= 10 ? P.toFixed(0) : P >= 1 ? P.toFixed(2) : P.toFixed(3)) + " bar");
    set(".w-xv", xi.toFixed(3) + " mol");
    set(".w-rx", r.rxn + ", feed " + r.feed);
    set(".w-hs", r.dH.toFixed(2).replace("-", "−") + " kJ/mol, " + r.dS.toFixed(2).replace("-", "−") + " J/(mol K)");
    set(".w-g0", kJ(dG0(r, T)) + " kJ/mol");
    set(".w-k", sci(Kc(r, T)));
    const dg = dGr(r, T, P, xi);
    set(".w-dg", kJ(dg) + " kJ/mol");
    set(".w-dir", Math.abs(xi - xe) < 0.002 * r.xmax ? "at equilibrium" : dg < 0 ? "forward, Q < K" : "backward, Q > K");
    set(".w-xe", xe.toFixed(3) + " mol");
    const fr = fractions(r, xe);
    set(".w-comp", Object.entries(fr).map(([kk, v]) => (100 * v).toFixed(1) + "% " + LABEL[kk]).join(", "));
    for (const [key, b] of bR) b.classList.toggle("on", key === st.rx);
  }

  inT.addEventListener("input", () => { st.T = +inT.value; draw(); });
  inP.addEventListener("input", () => { st.lp = +inP.value; draw(); });
  inX.addEventListener("input", () => { st.f = +inX.value; draw(); });
  const drag = (c, on) => {
    let down = false;
    c.addEventListener("pointerdown", e => { down = true; c.setPointerCapture(e.pointerId); on(e); });
    c.addEventListener("pointermove", e => { if (down) on(e); });
    c.addEventListener("pointerup", () => { down = false; });
  };
  drag(cG, e => {
    const G = geo.g, rc = cG.getBoundingClientRect();
    st.f = Math.min(0.999, Math.max(0.001, Math.round((e.clientX - rc.left - G.m.l) / (G.w - G.m.l - G.m.r) * 1000) / 1000));
    sync(); draw();
  });
  drag(cK, e => {
    const G = geo.k, rc = cK.getBoundingClientRect();
    st.T = Math.min(1500, Math.max(300, Math.round((G.TL + (e.clientX - rc.left - G.m.l) / (G.w - G.m.l - G.m.r) * (G.TH - G.TL)) / 5) * 5));
    sync(); draw();
  });

  const ro = new ResizeObserver(() => draw());
  ro.observe(cG);
  draw();
  const cleanup = () => { obs.disconnect(); ro.disconnect(); };
  el._rgCleanup = cleanup;
  return cleanup;
}

export default { render, RXNS, dG0, Kc, gibbs, quotient, dGr, equilibrium, fractions, moles };
