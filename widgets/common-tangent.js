// common-tangent.js
// AnyWidget: a two-phase intercalation electrode from a regular-solution
// free energy. Three linked panels: the mixing free energy with its common
// tangent and lever rule, the open-circuit voltage with its plateau, and the
// temperature-composition phase diagram (binodal and spinodal) with critical
// temperature T_c = Omega/(2R). Sliders: Li fraction x, temperature T, and
// the interaction parameter Omega. Click or drag on any panel to move the
// state. Static widget (redraws on input).
//
// Model, per mole of host sites with Li site fraction x:
//   G(x) = -F V0 x + RT [x ln x + (1-x) ln(1-x)] + Omega x (1-x)
//   mu_Li = dG/dx,  V = -mu_Li / F  (voltage against Li metal)
//
//   :::{anywidget} ../../widgets/common-tangent.js
//   :::

const R = 8.314462618, F = 96485.33212;
const V0 = 3.43;   // plateau voltage of LiFePO4 against Li metal, V

const xlnx = x => (x > 0 ? x * Math.log(x) : 0);
// mixing free energy, J per mole of sites
function dGmix(x, T, W) { return R * T * (xlnx(x) + xlnx(1 - x)) + W * x * (1 - x); }
// Li chemical potential relative to the -F V0 reference, J/mol
function muMix(x, T, W) { return R * T * Math.log(x / (1 - x)) + W * (1 - 2 * x); }
function voltage(x, T, W) { return V0 - muMix(x, T, W) / F; }

// spinodal: d2G/dx2 = 0, x(1-x) = RT/(2 Omega); null above T_c
function spinodal(T, W) {
  const d = 1 - 2 * R * T / W;
  if (!(W > 0) || d <= 0) return null;
  return [(1 - Math.sqrt(d)) / 2, (1 + Math.sqrt(d)) / 2];
}
// binodal of the symmetric model: equal chemical potentials at x and 1-x,
// which reduces to ln(x/(1-x)) = -(Omega/RT)(1-2x). Bisection in ln x so the
// tiny edge compositions at low temperature stay accurate. null above T_c.
function binodal(T, W) {
  const sp = spinodal(T, W);
  if (!sp) return null;
  const f = x => Math.log(x / (1 - x)) + W / (R * T) * (1 - 2 * x);
  let lo = -700, hi = Math.log(sp[0]);
  for (let i = 0; i < 200; i++) {
    const mid = 0.5 * (lo + hi);
    if (f(Math.exp(mid)) < 0) lo = mid; else hi = mid;
  }
  const xa = Math.exp(0.5 * (lo + hi));
  return [xa, 1 - xa];
}
const Tcrit = W => (W > 0 ? W / (2 * R) : 0);

// equilibrium state at overall composition x: one phase, or two phases with
// lever-rule fraction phi of the Li-rich phase
function equilibrium(x, T, W) {
  const b = binodal(T, W);
  if (b && x > b[0] && x < b[1]) {
    const phi = (x - b[0]) / (b[1] - b[0]);
    return { two: true, xa: b[0], xb: b[1], phi, V: voltage(b[0], T, W),
      G: dGmix(b[0], T, W) * (1 - phi) + dGmix(b[1], T, W) * phi };
  }
  return { two: false, V: voltage(x, T, W), G: dGmix(x, T, W) };
}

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

const PRESETS = [
  { name: "ideal, Ω = 0", W: 0, T: 298 },
  { name: "Ω = 6 kJ/mol", W: 6000, T: 298 },
  { name: "LiFePO_4-like, Ω = 11 kJ/mol", W: 11000, T: 298 },
];

function render({ model, el }) {
  const prev = el._ctState;
  if (el._ctCleanup) el._ctCleanup();
  el.replaceChildren();
  const uid = "ct" + Math.random().toString(36).slice(2, 8);
  const style = document.createElement("style");
  style.textContent = `
.${uid} { --w-panel:#fff; --w-fg:#1a1a1a; --w-muted:#777; --w-border:#d8d5d0;
  --w-accent:rgb(204,0,0); font-family:system-ui,sans-serif; color:var(--w-fg);
  display:block; margin-bottom:30px; font-size:13px; }
.${uid}.w-dark { --w-panel:#221f1e; --w-fg:#eee; --w-muted:#999; --w-border:#3a3735;
  --w-accent:rgb(255,63,63); }
.${uid} .w-row { display:flex; gap:10px; flex-wrap:wrap; }
.${uid} .w-left { flex:1.2 1 300px; min-width:260px; display:flex; flex-direction:column; gap:10px; }
.${uid} .w-right { flex:1 1 240px; min-width:230px; }
.${uid} canvas { background:var(--w-panel); border:1px solid var(--w-border);
  border-radius:8px; display:block; width:100%; cursor:crosshair; touch-action:none; }
.${uid} .w-ctrl { display:grid; grid-template-columns:repeat(auto-fit, minmax(190px, 1fr));
  gap:6px 16px; margin-top:10px; color:var(--w-muted); }
.${uid} .w-ctrl label b { color:var(--w-fg); font-variant-numeric:tabular-nums; font-weight:600; }
.${uid} .w-btns { display:flex; gap:5px; flex-wrap:wrap; margin-top:10px; }
.${uid} button { font:inherit; font-size:12.5px; padding:3px 9px; border-radius:5px; cursor:pointer;
  background:var(--w-panel); color:var(--w-fg); border:1px solid var(--w-border); }
.${uid} button.on { border-color:var(--w-accent); color:var(--w-accent); }
.${uid} input[type=range] { width:100%; accent-color:var(--w-accent); margin:2px 0 0 0; }
.${uid} .w-box { background:var(--w-panel); border:1px solid var(--w-border); border-radius:6px;
  padding:7px 10px; margin-top:10px; line-height:1.7; color:var(--w-muted);
  display:grid; grid-template-columns:repeat(auto-fit, minmax(200px, 1fr)); gap:0 16px; }
.${uid} .w-box b { color:var(--w-fg); font-variant-numeric:tabular-nums; font-weight:600; white-space:nowrap; }
.${uid} .w-box .w-big { color:var(--w-accent); }
`;
  const root = document.createElement("div");
  root.className = uid;
  root.innerHTML = `
<div class="w-row">
  <div class="w-left">
    <canvas class="w-cg" height="200"></canvas>
    <canvas class="w-cv" height="190"></canvas>
  </div>
  <div class="w-right"><canvas class="w-ct" height="400"></canvas></div>
</div>
<div class="w-btns"></div>
<div class="w-ctrl">
  <label>Li fraction x <b class="w-xv"></b>
    <input class="w-x" type="range" min="0.002" max="0.998" step="0.002"></label>
  <label>temperature T <b class="w-tv"></b>
    <input class="w-t" type="range" min="200" max="1000" step="5"></label>
  <label>interaction Ω <b class="w-wv"></b>
    <input class="w-w" type="range" min="-5" max="16" step="0.25"></label>
</div>
<div class="w-box">
  <span>voltage against Li <b class="w-v w-big"></b></span>
  <span>state <b class="w-st"></b></span>
  <span>critical temperature Ω/(2R) <b class="w-tc"></b></span>
  <span>phase compositions <b class="w-xs"></b></span>
  <span>Li-rich fraction (lever rule) <b class="w-phi"></b></span>
</div>`;
  el.appendChild(style);
  el.appendChild(root);
  const cap = document.createElement("div");
  cap.style.cssText = "margin:10px 2px 0 2px; font-size:13.5px; line-height:1.5; color:var(--w-muted);";
  cap.innerHTML = "<b style='color:var(--w-fg)'>Common tangent and phase diagram.</b> Regular-solution model of Li on the sites of a host, with the voltage scale set so the plateau sits at 3.43 V (LiFePO<sub>4</sub>). " +
    "Gray: the single-phase free energy and voltage, and the spinodal (dashed). Red: the equilibrium state, the common tangent, the plateau, and the binodal that bounds the two-phase region. " +
    "Blue: the Li-poor phase; dark red: the Li-rich phase. Click or drag on any panel to move the state.";
  root.appendChild(cap);

  const cg = root.querySelector(".w-cg"), cvv = root.querySelector(".w-cv"), ctx = root.querySelector(".w-ct");
  const inX = root.querySelector(".w-x"), inT = root.querySelector(".w-t"), inW = root.querySelector(".w-w");
  const btnBox = root.querySelector(".w-btns");
  const st = prev || { x: 0.4, T: 298, W: 6000 };
  el._ctState = st;
  const syncInputs = () => { inX.value = st.x; inT.value = st.T; inW.value = st.W / 1000; };
  syncInputs();
  const btns = PRESETS.map(p => {
    const b = document.createElement("button");
    b.innerHTML = html(p.name);
    b.onclick = () => { st.W = p.W; st.T = p.T; syncInputs(); draw(); };
    btnBox.appendChild(b);
    return [p, b];
  });

  const dark = () => document.documentElement.classList.contains("dark");
  let isD = dark();
  const obs = new MutationObserver(() => { isD = dark(); draw(); });
  obs.observe(document.documentElement, { attributes: true, attributeFilter: ["class"] });

  function colors() {
    return {
      acc: isD ? "rgb(255,63,63)" : "rgb(204,0,0)",
      rich: isD ? "rgb(190,40,40)" : "rgb(140,0,0)",
      blue: isD ? "rgb(90,160,255)" : "rgb(40,110,200)",
      gray: isD ? "#888" : "#999",
      fg: isD ? "#ddd" : "#333", mut: isD ? "#999" : "#777",
      grid: isD ? "#333" : "#eee", panel: isD ? "#221f1e" : "#fff",
      fill: isD ? "rgba(255,63,63,0.10)" : "rgba(204,0,0,0.07)",
    };
  }
  function setup(cv, h) {
    const dpr = window.devicePixelRatio || 1;
    const w = cv.clientWidth || 300;
    cv.width = Math.round(w * dpr); cv.height = Math.round(h * dpr);
    const g = cv.getContext("2d");
    g.setTransform(dpr, 0, 0, dpr, 0, 0);
    g.clearRect(0, 0, w, h);
    g.font = "12px system-ui";
    return [g, w];
  }
  function axes(g, w, h, m, X, Y, xt, yt, yfmt, xlab, ylab, k) {
    g.strokeStyle = k.grid; g.lineWidth = 1;
    for (const t of xt) { g.beginPath(); g.moveTo(X(t), m.t); g.lineTo(X(t), h - m.b); g.stroke(); }
    for (const t of yt) { g.beginPath(); g.moveTo(m.l, Y(t)); g.lineTo(w - m.r, Y(t)); g.stroke(); }
    g.fillStyle = k.mut; g.textAlign = "center";
    for (const t of xt) g.fillText(String(t), X(t), h - m.b + 14);
    if (xlab) rich(g, xlab, m.l + (w - m.l - m.r) / 2, h - 4);
    g.textAlign = "right";
    for (const t of yt) g.fillText(yfmt(t), m.l - 5, Y(t) + 4);
    g.save(); g.translate(11, m.t + (h - m.t - m.b) / 2); g.rotate(-Math.PI / 2);
    g.textAlign = "center"; rich(g, ylab, 0, 0); g.restore();
    g.textAlign = "left";
  }
  const curve = (g, f, X, Y, x0, x1, n) => {
    g.beginPath();
    for (let i = 0; i <= n; i++) {
      const x = x0 + (x1 - x0) * i / n, y = f(x);
      i ? g.lineTo(X(x), Y(y)) : g.moveTo(X(x), Y(y));
    }
    g.stroke();
  };
  const xTicks = [0, 0.2, 0.4, 0.6, 0.8, 1];
  const M1 = { l: 48, r: 10, t: 12, b: 34 };
  const geo = {};   // per-canvas inverse maps for pointer input

  function draw() {
    root.classList.toggle("w-dark", isD);
    const k = colors();
    const { x, T, W } = st;
    const eq = equilibrium(x, T, W);
    const b = binodal(T, W), sp = spinodal(T, W);
    const vdash = (g, X, xx, h, m, col) => {
      g.strokeStyle = col; g.lineWidth = 1; g.setLineDash([3, 3]);
      g.beginPath(); g.moveTo(X(xx), m.t); g.lineTo(X(xx), h - m.b); g.stroke(); g.setLineDash([]);
    };

    // ---------- mixing free energy ----------
    {
      const h = 200, [g, w] = setup(cg, h), m = { ...M1, b: 22 };
      let lo = Infinity, hi = -Infinity;
      for (let i = 1; i < 400; i++) {
        const v = dGmix(i / 400, T, W) / 1000;
        lo = Math.min(lo, v); hi = Math.max(hi, v);
      }
      hi = Math.max(hi, 0);
      const pad = Math.max(0.05, 0.15 * (hi - lo));
      lo -= pad; hi += pad;
      const X = v => m.l + v * (w - m.l - m.r);
      const Y = v => m.t + (hi - v) / (hi - lo) * (h - m.t - m.b);
      geo.g = { X, m, w, h };
      const span = hi - lo, e = Math.pow(10, Math.floor(Math.log10(span / 4)));
      const step = [1, 2, 2.5, 5, 10].map(s => s * e).find(s => s >= span / 4);
      const yt = [];
      for (let t = Math.ceil(lo / step) * step; t <= hi; t += step) yt.push(+t.toFixed(6));
      axes(g, w, h, m, X, Y, xTicks, yt, t => String(+t.toFixed(3)), "", "ΔG_{mix} (kJ/mol)", k);
      g.strokeStyle = k.gray; g.lineWidth = 1.8;
      curve(g, xx => dGmix(xx, T, W) / 1000, X, Y, 0, 1, 400);
      if (b) {
        // common tangent, extended across the panel
        const ga = dGmix(b[0], T, W) / 1000, gb = dGmix(b[1], T, W) / 1000;
        const s = (gb - ga) / (b[1] - b[0]);
        g.strokeStyle = k.acc; g.lineWidth = 1.2; g.setLineDash([5, 4]);
        g.beginPath(); g.moveTo(X(0), Y(ga - s * b[0])); g.lineTo(X(1), Y(ga + s * (1 - b[0]))); g.stroke();
        g.setLineDash([]);
        g.lineWidth = 2.4;
        g.beginPath(); g.moveTo(X(b[0]), Y(ga)); g.lineTo(X(b[1]), Y(gb)); g.stroke();
        g.fillStyle = k.blue; g.beginPath(); g.arc(X(b[0]), Y(ga), 4.5, 0, 6.283); g.fill();
        g.fillStyle = k.rich; g.beginPath(); g.arc(X(b[1]), Y(gb), 4.5, 0, 6.283); g.fill();
      }
      g.fillStyle = k.acc;
      g.beginPath(); g.arc(X(x), Y(eq.G / 1000), 5.5, 0, 6.283); g.fill();
      g.strokeStyle = k.panel; g.lineWidth = 1.5; g.stroke();
      // lever-rule bar under the curve
      if (eq.two) {
        const bx = X(b[0]), bw = X(b[1]) - X(b[0]), by = h - m.b - 9;
        g.fillStyle = k.blue; g.fillRect(bx, by, bw * (1 - eq.phi), 6);
        g.fillStyle = k.rich; g.fillRect(bx + bw * (1 - eq.phi), by, bw * eq.phi, 6);
      }
    }

    // ---------- voltage ----------
    {
      const h = 190, [g, w] = setup(cvv, h), m = M1;
      const vlo = V0 - 0.45, vhi = V0 + 0.45;
      const X = v => m.l + v * (w - m.l - m.r);
      const Y = v => m.t + (vhi - Math.max(vlo - 0.05, Math.min(vhi + 0.05, v))) / (vhi - vlo) * (h - m.t - m.b);
      geo.v = { X, m, w, h };
      axes(g, w, h, m, X, Y, xTicks, [3.0, 3.2, 3.4, 3.6, 3.8], t => t.toFixed(1),
        "Li fraction x", "voltage vs Li (V)", k);
      g.save(); g.beginPath(); g.rect(m.l, m.t, w - m.l - m.r, h - m.t - m.b); g.clip();
      g.strokeStyle = k.gray; g.lineWidth = 1.5; g.setLineDash([4, 3]);
      curve(g, xx => voltage(xx, T, W), X, Y, 0.0005, 0.9995, 500);
      g.setLineDash([]);
      g.strokeStyle = k.acc; g.lineWidth = 2.2;
      curve(g, xx => equilibrium(xx, T, W).V, X, Y, 0.0005, 0.9995, 500);
      g.restore();
      if (b) { vdash(g, X, b[0], h, m, k.blue); vdash(g, X, b[1], h, m, k.rich); }
      g.fillStyle = k.acc;
      g.beginPath(); g.arc(X(x), Y(eq.V), 5.5, 0, 6.283); g.fill();
      g.strokeStyle = k.panel; g.lineWidth = 1.5; g.stroke();
    }

    // ---------- phase diagram ----------
    {
      const h = 400, [g, w] = setup(ctx, h), m = M1;
      const TMAX = 1000;
      const X = v => m.l + v * (w - m.l - m.r);
      const Y = v => m.t + (1 - v / TMAX) * (h - m.t - m.b);
      geo.t = { X, Y, m, w, h, TMAX };
      axes(g, w, h, m, X, Y, xTicks, [0, 200, 400, 600, 800, 1000], t => String(t),
        "Li fraction x", "temperature T (K)", k);
      const Tc = Tcrit(W);
      if (W > 0) {
        // binodal from 5 K up to T_c, filled, and the spinodal dashed
        const pts = [];
        const n = 160;
        for (let i = 0; i <= n; i++) {
          const TT = Math.min(Tc * (1 - 1e-9), 5 + (Tc - 5) * Math.sin(i / n * Math.PI / 2));
          const bb = binodal(TT, W);
          if (bb) pts.push([bb[0], bb[1], TT]);
        }
        pts.push([0.5, 0.5, Tc]);
        g.fillStyle = k.fill;
        g.beginPath();
        pts.forEach((p, i) => (i ? g.lineTo(X(p[0]), Y(p[2])) : g.moveTo(X(p[0]), Y(p[2]))));
        for (let i = pts.length - 1; i >= 0; i--) g.lineTo(X(pts[i][1]), Y(pts[i][2]));
        g.fill();
        g.strokeStyle = k.acc; g.lineWidth = 2;
        g.beginPath();
        pts.forEach((p, i) => (i ? g.lineTo(X(p[0]), Y(p[2])) : g.moveTo(X(p[0]), Y(p[2]))));
        for (let i = pts.length - 1; i >= 0; i--) g.lineTo(X(pts[i][1]), Y(pts[i][2]));
        g.stroke();
        g.strokeStyle = k.gray; g.lineWidth = 1.4; g.setLineDash([4, 3]);
        g.beginPath();
        for (let i = 0; i <= 100; i++) {
          const xx = 0.5 * (1 - Math.cos(i / 100 * Math.PI));
          const TT = 2 * W * xx * (1 - xx) / R;
          i ? g.lineTo(X(xx), Y(TT)) : g.moveTo(X(xx), Y(TT));
        }
        g.stroke(); g.setLineDash([]);
        if (Tc < TMAX) {
          g.fillStyle = k.acc; g.beginPath(); g.arc(X(0.5), Y(Tc), 3.5, 0, 6.283); g.fill();
          g.textAlign = "left"; rich(g, "T_{c} = " + Tc.toFixed(0) + " K", X(0.5) + 7, Y(Tc) - 6);
        }
        g.fillStyle = k.mut;
        if (Tc > 300) {
          // keep the label clear of the current-temperature tie line
          let TL = Math.min(Tc, TMAX) * 0.45;
          if (Math.abs(TL - T) < 50) TL = T + (T + 80 < Tc ? 60 : -60);
          g.textAlign = "center"; g.fillText("two phases", X(0.5), Y(TL) + 4);
          g.textAlign = "left";
        }
        g.textAlign = "right"; g.fillText("one phase", w - m.r - 6, m.t + 14); g.textAlign = "left";
      } else {
        g.fillStyle = k.mut; g.textAlign = "center";
        g.fillText("no miscibility gap for Ω ≤ 0", X(0.5), m.t + 40); g.textAlign = "left";
      }
      // current temperature: tie line inside the gap
      g.strokeStyle = k.mut; g.lineWidth = 1; g.setLineDash([2, 3]);
      g.beginPath(); g.moveTo(m.l, Y(T)); g.lineTo(w - m.r, Y(T)); g.stroke(); g.setLineDash([]);
      if (b) {
        g.strokeStyle = k.acc; g.lineWidth = 2;
        g.beginPath(); g.moveTo(X(b[0]), Y(T)); g.lineTo(X(b[1]), Y(T)); g.stroke();
        g.fillStyle = k.blue; g.beginPath(); g.arc(X(b[0]), Y(T), 4.5, 0, 6.283); g.fill();
        g.fillStyle = k.rich; g.beginPath(); g.arc(X(b[1]), Y(T), 4.5, 0, 6.283); g.fill();
      }
      g.fillStyle = k.acc;
      g.beginPath(); g.arc(X(x), Y(T), 5.5, 0, 6.283); g.fill();
      g.strokeStyle = k.panel; g.lineWidth = 1.5; g.stroke();
    }

    // ---------- readouts ----------
    const set = (q, t) => { root.querySelector(q).innerHTML = html(t); };
    set(".w-xv", x.toFixed(3)); set(".w-tv", T + " K");
    set(".w-wv", (W / 1000).toFixed(2) + " kJ/mol");
    set(".w-v", eq.V.toFixed(3) + " V");
    set(".w-tc", W > 0 ? Tcrit(W).toFixed(0) + " K" : "none (Ω ≤ 0)");
    set(".w-st", eq.two ? "two phases" : "one phase");
    set(".w-xs", eq.two ? "x = " + fmtX(eq.xa) + " and " + fmtX(eq.xb) : "x = " + x.toFixed(3));
    set(".w-phi", eq.two ? (100 * eq.phi).toFixed(0) + "%" : "–");
    for (const [p, bt] of btns) bt.classList.toggle("on", p.W === W && p.T === T);
  }
  // a phase boundary near 0 or 1 in powers of ten: 3.2 × 10^-5, or 1 − 3.2 × 10^-5
  const small = v => {
    let e = Math.floor(Math.log10(v));
    if (+(v / 10 ** e).toFixed(1) >= 10) e += 1;
    return (v / 10 ** e).toFixed(1) + " × 10^{" + String(e).replace("-", "−") + "}";
  };
  const fmtX = v => (v < 0.001 ? small(v) : v > 0.999 ? "1 − " + small(1 - v) : v.toFixed(3));

  inX.addEventListener("input", () => { st.x = +inX.value; draw(); });
  inT.addEventListener("input", () => { st.T = +inT.value; draw(); });
  inW.addEventListener("input", () => { st.W = +inW.value * 1000; draw(); });

  // pointer input: x from any panel, T as well from the phase diagram
  const clampX = v => Math.min(+inX.max, Math.max(+inX.min, Math.round(v / 0.002) * 0.002));
  const hook = (cv, key) => {
    let down = false;
    const go = e => {
      const r = cv.getBoundingClientRect(), G = geo[key];
      if (!G) return;
      st.x = clampX((e.clientX - r.left - G.m.l) / (G.w - G.m.l - G.m.r));
      if (key === "t") {
        const TT = G.TMAX * (1 - (e.clientY - r.top - G.m.t) / (G.h - G.m.t - G.m.b));
        st.T = Math.min(+inT.max, Math.max(+inT.min, Math.round(TT / 5) * 5));
      }
      syncInputs(); draw();
    };
    cv.addEventListener("pointerdown", e => { down = true; cv.setPointerCapture(e.pointerId); go(e); });
    cv.addEventListener("pointermove", e => { if (down) go(e); });
    cv.addEventListener("pointerup", () => { down = false; });
  };
  hook(cg, "g"); hook(cvv, "v"); hook(ctx, "t");

  const ro = new ResizeObserver(() => draw());
  ro.observe(cg);
  draw();
  const cleanup = () => { obs.disconnect(); ro.disconnect(); };
  el._ctCleanup = cleanup;
  return cleanup;
}

export default { render, dGmix, muMix, voltage, binodal, spinodal, equilibrium, Tcrit, V0 };
