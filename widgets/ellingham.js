// ellingham.js
// AnyWidget: an Ellingham diagram with a chosen gas atmosphere. The main
// panel plots the standard Gibbs energy of oxidation per mole of O2 against
// temperature for metal oxides, hydrogen, and carbon, with dotted lines of
// constant oxygen pressure. The user picks an oxide, a temperature, and a gas
// (O2 at a set pressure, an H2-H2O mixture, or a CO-CO2 mixture). The gas
// fixes an oxygen pressure, drawn as a dashed line: oxides whose lines lie
// above it are reduced to metal, and metals whose lines lie below it oxidize.
// The lower panel shows the minimum H2 and CO fractions that reduce the
// selected oxide at each temperature. Static widget (redraws on input).
//
// Model: constant reaction enthalpy and entropy from 298.15 K data,
//   dG(T) = dH - T dS  (per mole of O2),  p_O2,eq = exp(dG / RT) bar.
// A gas with ratio r = p_H2/p_H2O sets RT ln p_O2 = dG_H2O(T) - 2RT ln r,
// and likewise for CO/CO2 with 2CO + O2 -> 2CO2.
// Data: the same values as scripts/figures/thermo_data.py (CODATA key values
// and the CRC Handbook), so the widget matches the reader's figure.
//
//   :::{anywidget} ../../widgets/ellingham.js
//   :::

const R = 8.314462618;

// standard enthalpy of formation (kJ/mol) and entropy (J/(mol K)) at 298.15 K
const DATA = {
  O2: [0, 205.152], H2: [0, 130.680], C: [0, 5.740],
  Mg: [0, 32.67], Al: [0, 28.30], Si: [0, 18.81], Ca: [0, 41.59], Ti: [0, 30.72],
  Cr: [0, 23.77], Fe: [0, 27.28], Ni: [0, 29.87], Cu: [0, 33.15], Ag: [0, 42.55],
  "H2O(g)": [-241.826, 188.835], CO: [-110.53, 197.660], CO2: [-393.51, 213.785],
  MgO: [-601.6, 26.95], Al2O3: [-1675.7, 50.92], SiO2: [-910.7, 41.46],
  CaO: [-634.92, 38.1], TiO2: [-944.0, 50.62], Cr2O3: [-1139.7, 81.2],
  FeO: [-272.0, 60.75], NiO: [-239.7, 37.99], Cu2O: [-168.6, 93.14], Ag2O: [-31.1, 121.3],
};

// every reaction is written per mole of O2; tmax is where the line stops
// (magnesium boils at 1363 K)
const LINES = [
  { id: "Ag2O", lab: "Ag_2O", rxn: "4Ag + O_2 → 2Ag_2O", metal: "Ag", nu: { Ag: -4, O2: -1, Ag2O: 2 }, kind: "ox" },
  { id: "Cu2O", lab: "Cu_2O", rxn: "4Cu + O_2 → 2Cu_2O", metal: "Cu", nu: { Cu: -4, O2: -1, Cu2O: 2 }, kind: "ox" },
  { id: "NiO", lab: "NiO", rxn: "2Ni + O_2 → 2NiO", metal: "Ni", nu: { Ni: -2, O2: -1, NiO: 2 }, kind: "ox" },
  { id: "FeO", lab: "FeO", rxn: "2Fe + O_2 → 2FeO", metal: "Fe", nu: { Fe: -2, O2: -1, FeO: 2 }, kind: "fe" },
  { id: "Cr2O3", lab: "Cr_2O_3", rxn: "4/3 Cr + O_2 → 2/3 Cr_2O_3", metal: "Cr", nu: { Cr: -4 / 3, O2: -1, Cr2O3: 2 / 3 }, kind: "ox" },
  { id: "SiO2", lab: "SiO_2", rxn: "Si + O_2 → SiO_2", metal: "Si", nu: { Si: -1, O2: -1, SiO2: 1 }, kind: "ox" },
  { id: "TiO2", lab: "TiO_2", rxn: "Ti + O_2 → TiO_2", metal: "Ti", nu: { Ti: -1, O2: -1, TiO2: 1 }, kind: "ox" },
  { id: "Al2O3", lab: "Al_2O_3", rxn: "4/3 Al + O_2 → 2/3 Al_2O_3", metal: "Al", nu: { Al: -4 / 3, O2: -1, Al2O3: 2 / 3 }, kind: "ox" },
  { id: "MgO", lab: "MgO", rxn: "2Mg + O_2 → 2MgO", metal: "Mg", nu: { Mg: -2, O2: -1, MgO: 2 }, kind: "ox", tmax: 1363 },
  { id: "CaO", lab: "CaO", rxn: "2Ca + O_2 → 2CaO", metal: "Ca", nu: { Ca: -2, O2: -1, CaO: 2 }, kind: "ox" },
  { id: "H2O", lab: "H_2O", rxn: "2H_2 + O_2 → 2H_2O", nu: { H2: -2, O2: -1, "H2O(g)": 2 }, kind: "h" },
  { id: "CO2", lab: "CO_2", rxn: "C + O_2 → CO_2", nu: { C: -1, O2: -1, CO2: 1 }, kind: "c" },
  { id: "CO", lab: "CO", rxn: "2C + O_2 → 2CO", nu: { C: -2, O2: -1, CO: 2 }, kind: "c" },
];
// the CO-CO2 buffer, used for the CO atmosphere (not drawn as its own line)
const COCO2 = { nu: { CO: -2, O2: -1, CO2: 2 } };
const BYID = Object.fromEntries(LINES.map(L => [L.id, L]));
const T_LO = 298.15, T_HI = 1700;

// reaction enthalpy (kJ) and entropy (J/K) per mole of O2
function thermo(L) {
  let dH = 0, dS = 0;
  for (const [k, n] of Object.entries(L.nu)) { dH += n * DATA[k][0]; dS += n * DATA[k][1]; }
  return { dH, dS };
}
for (const L of LINES) Object.assign(L, thermo(L));
Object.assign(COCO2, thermo(COCO2));

const line = id => (id === "COCO2" ? COCO2 : BYID[id]);
// standard Gibbs energy of the oxidation, kJ per mole of O2
const dG = (id, T) => { const L = line(id); return L.dH - T * L.dS / 1000; };
// equilibrium oxygen pressure of the metal and oxide, bar
const pO2eq = (id, T) => Math.exp(dG(id, T) * 1000 / (R * T));
// oxygen potential RT ln p_O2 (kJ/mol) set by a gas; lr = log10 of p_O2 (bar)
// for "O2", of p_H2/p_H2O for "H2", of p_CO/p_CO2 for "CO"
function gasPotential(mode, lr, T) {
  const ln = lr * Math.LN10;
  if (mode === "O2") return R * T * ln / 1000;
  const ref = mode === "H2" ? "H2O" : "COCO2";
  return dG(ref, T) - 2 * R * T * ln / 1000;
}
const gasPO2 = (mode, lr, T) => Math.exp(gasPotential(mode, lr, T) * 1000 / (R * T));
// minimum reducing ratio p_H2/p_H2O (gas "H2") or p_CO/p_CO2 (gas "CO")
function minRatio(id, gas, T) {
  const ref = gas === "H2" ? "H2O" : "COCO2";
  return Math.exp((dG(ref, T) - dG(id, T)) * 1000 / (2 * R * T));
}
const minFraction = (id, gas, T) => { const r = minRatio(id, gas, T); return r / (1 + r); };
// oxide reduced when the gas oxygen pressure lies below the equilibrium value
const reduced = (id, mode, lr, T) => gasPotential(mode, lr, T) < dG(id, T);
// temperature at which two lines cross (constant dH and dS), K
function crossing(a, b) {
  const A = line(a), B = line(b);
  return (A.dH - B.dH) * 1000 / (A.dS - B.dS);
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
function sci(v, d = 2) {
  if (!(v > 0)) return "0";
  const e = Math.floor(Math.log10(v));
  if (e >= -2 && e <= 3) return v.toPrecision(d + 1).replace(/\.?0+$/, m => (m.startsWith(".") ? "" : m));
  let m = v / Math.pow(10, e), ee = e;
  if (+m.toFixed(d - 1) >= 10) { m /= 10; ee += 1; }   // 9.99 rounds up to 1.0 × 10^(e+1), not 10.0 × 10^e
  return m.toFixed(d - 1) + " × 10^{" + String(ee).replace("-", "−") + "}";
}
function pct(f) {
  const p = 100 * f;
  if (p > 99.99) return "> 99.99%";
  if (p > 99) return p.toFixed(2) + "%";
  if (p < 0.01) return "< 0.01%";
  if (p < 1) return p.toPrecision(2) + "%";
  return p.toFixed(0) + "%";
}
const ratioFmt = r => (r >= 1e4 || r < 1e-2 ? sci(r, 2) : r.toPrecision(3));

const GASES = {
  O2: { name: "O_2 gas", lo: -40, hi: 0, step: 0.5, def: -20 },
  H2: { name: "H_2 + H_2O", lo: -3, hi: 7, step: 0.05, def: Math.log10(3) },
  CO: { name: "CO + CO_2", lo: -3, hi: 7, step: 0.05, def: Math.log10(3) },
};

function render({ model, el }) {
  const prev = el._elState;
  if (el._elCleanup) el._elCleanup();
  el.replaceChildren();
  const uid = "el" + Math.random().toString(36).slice(2, 8);
  const style = document.createElement("style");
  style.textContent = `
.${uid} { --w-panel:#fff; --w-fg:#1a1a1a; --w-muted:#777; --w-border:#d8d5d0;
  --w-accent:rgb(204,0,0); font-family:system-ui,sans-serif; color:var(--w-fg);
  display:block; margin-bottom:30px; font-size:13px; }
.${uid}.w-dark { --w-panel:#221f1e; --w-fg:#eee; --w-muted:#999; --w-border:#3a3735;
  --w-accent:rgb(255,63,63); }
.${uid} canvas { background:var(--w-panel); border:1px solid var(--w-border);
  border-radius:8px; display:block; width:100%; cursor:crosshair; touch-action:none; }
.${uid} .w-row { display:flex; gap:12px; flex-wrap:wrap; margin-top:10px; }
.${uid} .w-left { flex:1 1 300px; min-width:260px; }
.${uid} .w-right { flex:1 1 280px; min-width:250px; color:var(--w-muted); }
.${uid} .w-btns { display:flex; gap:5px; flex-wrap:wrap; margin-top:8px; align-items:center; }
.${uid} .w-btns span { color:var(--w-muted); margin-right:3px; }
.${uid} button { font:inherit; font-size:12.5px; padding:3px 9px; border-radius:5px; cursor:pointer;
  background:var(--w-panel); color:var(--w-fg); border:1px solid var(--w-border); }
.${uid} button.on { border-color:var(--w-accent); color:var(--w-accent); }
.${uid} label { display:block; margin-top:8px; }
.${uid} label b { color:var(--w-fg); font-variant-numeric:tabular-nums; font-weight:600; }
.${uid} input[type=range] { width:100%; accent-color:var(--w-accent); margin:2px 0 0 0; }
.${uid} .w-box { background:var(--w-panel); border:1px solid var(--w-border); border-radius:6px;
  padding:6px 10px; margin-top:10px; line-height:1.65; }
.${uid} .w-box div { display:flex; justify-content:space-between; gap:10px; }
.${uid} .w-box b { color:var(--w-fg); font-variant-numeric:tabular-nums; font-weight:600; white-space:nowrap; }
.${uid} .w-box .w-verdict { display:block; color:var(--w-accent); font-weight:600; font-size:14px; margin-top:3px; }
`;
  const root = document.createElement("div");
  root.className = uid;
  root.innerHTML = `
<canvas class="w-cm" height="440"></canvas>
<div class="w-btns w-ox"><span>oxide</span></div>
<div class="w-row">
  <div class="w-left"><canvas class="w-cf" height="262"></canvas></div>
  <div class="w-right">
    <div class="w-btns w-gas" style="margin-top:0"><span>gas</span></div>
    <label><span class="w-gl"></span> <b class="w-gv"></b>
      <input class="w-g" type="range"></label>
    <label>temperature T <b class="w-tv"></b>
      <input class="w-t" type="range" min="300" max="1700" step="5"></label>
    <div class="w-box">
      <div><span>reaction</span><b class="w-rx"></b></div>
      <div><span>ΔG° = ΔH° − TΔS°</span><b class="w-dg"></b></div>
      <div><span>equilibrium p<sub>O<sub>2</sub></sub></span><b class="w-pe"></b></div>
      <div><span>gas p<sub>O<sub>2</sub></sub></span><b class="w-pg"></b></div>
      <div><span>minimum H<sub>2</sub> in H<sub>2</sub>-H<sub>2</sub>O</span><b class="w-fh"></b></div>
      <div><span>minimum CO in CO-CO<sub>2</sub></span><b class="w-fc"></b></div>
      <div class="w-verdict"></div>
    </div>
  </div>
</div>`;
  el.appendChild(style);
  el.appendChild(root);
  const cap = document.createElement("div");
  cap.style.cssText = "margin:10px 2px 0 2px; font-size:13.5px; line-height:1.5; color:var(--w-muted);";
  cap.innerHTML = "<b style='color:var(--w-fg)'>Ellingham diagram with a reducing gas.</b> Standard Gibbs energy of oxidation per mole of O<sub>2</sub> from 298 K data with constant ΔH° and ΔS°. " +
    "Gray: metal oxides, with the selected oxide drawn thick. Gold: iron to wüstite. Blue: hydrogen to water vapor. Red: carbon to CO<sub>2</sub> and to CO. Dotted: constant oxygen pressure. " +
    "Dashed: the oxygen pressure set by the chosen gas; oxides in the tinted region above it are reduced, metals below it oxidize. " +
    "Lower panel: the minimum H<sub>2</sub> fraction (blue) and CO fraction (red) that reduce the selected oxide. Click a line or drag across either panel.";
  root.appendChild(cap);

  const cm = root.querySelector(".w-cm"), cf = root.querySelector(".w-cf");
  const inG = root.querySelector(".w-g"), inT = root.querySelector(".w-t");
  const st = prev || { sel: "FeO", T: 1000, mode: "H2", lr: { O2: GASES.O2.def, H2: GASES.H2.def, CO: GASES.CO.def } };
  el._elState = st;

  const oxBtns = LINES.filter(L => L.metal).map(L => {
    const b = document.createElement("button");
    b.innerHTML = html(L.lab);
    b.onclick = () => { st.sel = L.id; draw(); };
    root.querySelector(".w-ox").appendChild(b);
    return [L.id, b];
  });
  const gasBtns = Object.entries(GASES).map(([key, G]) => {
    const b = document.createElement("button");
    b.innerHTML = html(G.name);
    b.onclick = () => { st.mode = key; syncInputs(); draw(); };
    root.querySelector(".w-gas").appendChild(b);
    return [key, b];
  });
  function syncInputs() {
    const G = GASES[st.mode];
    inG.min = G.lo; inG.max = G.hi; inG.step = G.step; inG.value = st.lr[st.mode];
    inT.value = st.T;
  }
  syncInputs();

  const dark = () => document.documentElement.classList.contains("dark");
  let isD = dark();
  const obs = new MutationObserver(() => { isD = dark(); draw(); });
  obs.observe(document.documentElement, { attributes: true, attributeFilter: ["class"] });

  function colors() {
    return {
      acc: isD ? "rgb(255,63,63)" : "rgb(204,0,0)",
      blue: isD ? "rgb(90,160,255)" : "rgb(40,110,200)",
      gold: isD ? "rgb(232,180,50)" : "rgb(196,140,0)",
      gray: isD ? "#7c7c7c" : "#a3a3a3",
      fg: isD ? "#ddd" : "#333", mut: isD ? "#999" : "#777",
      grid: isD ? "#333" : "#eee", panel: isD ? "#221f1e" : "#fff",
    };
  }
  const tint = (c, a) => c.replace("rgb(", "rgba(").replace(")", "," + a + ")");
  const lineColor = (L, k) => ({ ox: k.gray, fe: k.gold, h: k.blue, c: k.acc })[L.kind];
  const gasColor = k => ({ O2: k.fg, H2: k.blue, CO: k.acc })[st.mode];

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
    if (xlab) rich(g, xlab, m.l + (w - m.l - m.r) / 2, h - 5);
    g.textAlign = "right";
    for (const t of yt) g.fillText(yfmt(t), m.l - 5, Y(t) + 4);
    g.save(); g.translate(12, m.t + (h - m.t - m.b) / 2); g.rotate(-Math.PI / 2);
    g.textAlign = "center"; rich(g, ylab, 0, 0); g.restore();
    g.textAlign = "left";
  }
  const geo = {};

  function draw() {
    root.classList.toggle("w-dark", isD);
    const k = colors();
    const { sel, T, mode } = st;
    const lr = st.lr[mode];
    const S = BYID[sel];
    const gasCol = gasColor(k);
    const red = reduced(sel, mode, lr, T);

    // ---------- Ellingham diagram ----------
    {
      const h = 440, [g, w] = setup(cm, h), m = { l: 56, r: 60, t: 14, b: 36 };
      const TMAX = T_HI, YLO = -1250, YHI = 200;
      const X = v => m.l + v / TMAX * (w - m.l - m.r);
      const Y = v => m.t + (YHI - v) / (YHI - YLO) * (h - m.t - m.b);
      geo.m = { X, Y, m, w, h, TMAX, YLO, YHI };
      const pw = w - m.l - m.r;
      const xt = [];
      for (let t = 0; t <= TMAX; t += pw < 420 ? 400 : 200) xt.push(t);
      axes(g, w, h, m, X, Y, xt, [-1200, -1000, -800, -600, -400, -200, 0, 200], t => String(t),
        "temperature T (K)", "ΔG° (kJ per mol O_2)", k);
      g.save(); g.beginPath(); g.rect(m.l, m.t, pw, h - m.t - m.b); g.clip();
      // region above the gas line: oxides there are reduced
      const gy = TT => gasPotential(mode, lr, TT);
      g.fillStyle = tint(mode === "O2" ? (isD ? "rgb(220,220,220)" : "rgb(60,60,60)") : gasCol, isD ? 0.075 : 0.07);
      g.beginPath(); g.moveTo(X(0), Y(gy(0)));
      for (let i = 1; i <= 60; i++) { const TT = TMAX * i / 60; g.lineTo(X(TT), Y(gy(TT))); }
      g.lineTo(X(TMAX), Y(YHI + 50)); g.lineTo(X(0), Y(YHI + 50)); g.closePath(); g.fill();
      // zero line
      g.strokeStyle = k.mut; g.lineWidth = 1;
      g.beginPath(); g.moveTo(X(0), Y(0)); g.lineTo(X(TMAX), Y(0)); g.stroke();
      // constant oxygen pressure lines through the origin
      g.strokeStyle = k.gray; g.lineWidth = 1; g.setLineDash([1.5, 3]);
      const isoLab = [];
      for (const e of [-10, -20, -30, -40]) {
        const s = R * e * Math.LN10 / 1000;   // kJ/K
        g.beginPath(); g.moveTo(X(0), Y(0)); g.lineTo(X(TMAX), Y(s * TMAX)); g.stroke();
        // label where the line leaves the plot (right edge or bottom)
        const Tx = Math.min(TMAX, (YLO + 30) / s);
        isoLab.push([Tx, s * Tx, e, Tx < TMAX]);
      }
      g.setLineDash([]);
      // the chosen gas
      g.strokeStyle = gasCol; g.lineWidth = 2; g.setLineDash([7, 4]);
      g.beginPath(); g.moveTo(X(0), Y(gy(0))); g.lineTo(X(TMAX), Y(gy(TMAX))); g.stroke();
      g.setLineDash([]);
      // reaction lines, the selected one last
      const ends = [];
      const order = LINES.filter(L => L.id !== sel).concat([S]);
      for (const L of order) {
        const t1 = L.tmax || T_HI;
        const isSel = L.id === sel;
        g.strokeStyle = isSel && L.kind === "ox" ? k.fg : lineColor(L, k);
        g.lineWidth = isSel ? 3.2 : L.kind === "ox" ? 1.6 : 2.2;
        g.beginPath(); g.moveTo(X(T_LO), Y(dG(L.id, T_LO))); g.lineTo(X(t1), Y(dG(L.id, t1))); g.stroke();
        if (L.tmax) {
          g.fillStyle = lineColor(L, k);
          g.beginPath(); g.arc(X(t1), Y(dG(L.id, t1)), 2.5, 0, 6.283); g.fill();
        }
      }
      g.restore();
      for (const L of LINES) { const t1 = L.tmax || T_HI; ends.push({ L, t1, y: Y(dG(L.id, t1)) }); }
      // oxygen pressure labels, placed along each dotted line where it is
      // farthest from the reaction lines and the gas line
      g.font = "11px system-ui"; g.textAlign = "center";
      for (const [Tx, , e] of isoLab) {
        const s = R * e * Math.LN10 / 1000;
        let best = null, bg = -1;
        for (let TT = 450; TT <= Math.min(Tx, TMAX - 120); TT += 10) {
          const yp = Y(s * TT);
          if (yp > h - m.b - 22 || yp < m.t + 24) continue;
          let gap = Math.abs(Y(gy(TT)) - yp);
          for (const L of LINES) if (TT >= T_LO && TT <= (L.tmax || T_HI)) gap = Math.min(gap, Math.abs(Y(dG(L.id, TT)) - yp));
          if (gap > bg) { bg = gap; best = TT; }
        }
        if (best === null) continue;
        const txt = "10^{−" + -e + "} bar", tw = rich(g, txt, 0, 0, true);
        const lx = X(best), ly = Y(s * best);
        g.fillStyle = k.panel; g.fillRect(lx - tw / 2 - 2, ly - 9, tw + 4, 15);
        g.fillStyle = k.mut; rich(g, txt, lx, ly + 4);
      }
      g.font = "12px system-ui"; g.textAlign = "left";
      // right-hand labels, spread so they do not overlap
      ends.sort((a, b) => a.y - b.y);
      const ys = ends.map(e => e.y);
      for (let i = 1; i < ys.length; i++) ys[i] = Math.max(ys[i], ys[i - 1] + 13.5);
      const over = ys[ys.length - 1] - (h - m.b);
      if (over > 0) for (let i = 0; i < ys.length; i++) ys[i] -= over * (i + 1) / ys.length;
      geo.labels = [];
      ends.forEach((e, i) => {
        const c = e.L.id === sel ? (e.L.kind === "ox" ? k.fg : lineColor(e.L, k)) : e.L.kind === "ox" ? k.mut : lineColor(e.L, k);
        g.strokeStyle = lineColor(e.L, k); g.lineWidth = 0.6; g.globalAlpha = 0.6;
        g.beginPath(); g.moveTo(X(e.t1), e.y); g.lineTo(w - m.r + 4, ys[i]); g.stroke(); g.globalAlpha = 1;
        g.fillStyle = c;
        g.font = (e.L.id === sel ? "600 " : "") + "12px system-ui";
        rich(g, e.L.lab, w - m.r + 7, ys[i] + 4);
        geo.labels.push([e.L.id, ys[i]]);
      });
      g.font = "12px system-ui";
      // reference points at T = 0 for the gas lines
      g.fillStyle = gasCol;
      const pY = gy(0);
      g.beginPath(); g.arc(X(0), Y(pY), 3.5, 0, 6.283); g.fill();
      g.fillText(mode === "O2" ? "O" : mode === "H2" ? "H" : "C", X(0) + 6, Y(pY) - 6);
      // region labels
      g.fillStyle = k.mut;
      const top = "above the dashed line: oxide reduced to metal";
      g.fillText(g.measureText(top).width < pw - 70 ? top : "above: oxide reduced", m.l + 8, m.t + 14);
      g.fillText("below: metal oxidizes", m.l + 8, h - m.b - 8);
      // temperature cursor
      g.strokeStyle = k.mut; g.lineWidth = 1; g.setLineDash([3, 3]);
      g.beginPath(); g.moveTo(X(T), m.t); g.lineTo(X(T), h - m.b); g.stroke(); g.setLineDash([]);
      const yS = dG(sel, T), yG = gy(T);
      if (T <= (S.tmax || T_HI)) {
        g.strokeStyle = k.fg; g.lineWidth = 1.5;
        g.beginPath(); g.moveTo(X(T) + 8, Y(yS)); g.lineTo(X(T) + 8, Y(Math.max(YLO, Math.min(YHI, yG)))); g.stroke();
        g.fillStyle = gasCol;
        g.beginPath(); g.arc(X(T), Y(yG), 4.5, 0, 6.283); g.fill();
        g.strokeStyle = k.panel; g.lineWidth = 1.5; g.stroke();
        g.fillStyle = S.kind === "ox" ? k.fg : lineColor(S, k);
        g.beginPath(); g.arc(X(T), Y(yS), 5.5, 0, 6.283); g.fill();
        g.strokeStyle = k.panel; g.lineWidth = 1.5; g.stroke();
      }
    }

    // ---------- minimum reducing gas fraction ----------
    {
      const h = 262, [g, w] = setup(cf, h);
      g.font = "12px system-ui";
      const title = "gas needed to reduce " + S.lab, legH = "H_2 in H_2-H_2O", legC = "CO in CO-CO_2";
      const wide = rich(g, title + legH + legC, 0, 0, true) + 80 < w;
      const m = { l: 48, r: 12, t: wide ? 26 : 42, b: 36 };
      const X = v => m.l + (v - 300) / (T_HI - 300) * (w - m.l - m.r);
      const Y = v => m.t + (1 - v) * (h - m.t - m.b);
      geo.f = { X, m, w, h };
      const pw = w - m.l - m.r;
      const xt = pw < 300 ? [300, 700, 1100, 1500] : [300, 500, 700, 900, 1100, 1300, 1500, 1700];
      axes(g, w, h, m, X, Y, xt, [0, 0.25, 0.5, 0.75, 1], t => (100 * t).toFixed(0) + "%",
        "temperature T (K)", "reducing gas fraction", k);
      g.fillStyle = k.fg; g.textAlign = "left";
      rich(g, title, m.l, 15);
      const t1 = S.tmax || T_HI;
      const n = 200;
      for (const [gas, col] of [["H2", k.blue], ["CO", k.acc]]) {
        g.strokeStyle = col; g.lineWidth = 2.2;
        g.beginPath();
        for (let i = 0; i <= n; i++) {
          const TT = 300 + (t1 - 300) * i / n, f = minFraction(sel, gas, TT);
          i ? g.lineTo(X(TT), Y(f)) : g.moveTo(X(TT), Y(f));
        }
        g.stroke();
      }
      // legend
      g.font = "12px system-ui";
      const lgx = w - m.r - 6;
      g.textAlign = "right";
      const ly = wide ? 15 : 31;
      g.fillStyle = k.acc; const wCO = rich(g, legC, lgx, ly);
      g.fillStyle = k.blue; rich(g, legH, lgx - wCO - 14, ly);
      g.textAlign = "left";
      // cursor and the current gas
      g.strokeStyle = k.mut; g.lineWidth = 1; g.setLineDash([3, 3]);
      g.beginPath(); g.moveTo(X(T), m.t); g.lineTo(X(T), h - m.b); g.stroke(); g.setLineDash([]);
      if (mode !== "O2") {
        const r = Math.pow(10, lr), f = r / (1 + r);
        g.strokeStyle = gasCol; g.lineWidth = 1.3; g.setLineDash([7, 4]);
        g.beginPath(); g.moveTo(m.l, Y(f)); g.lineTo(w - m.r, Y(f)); g.stroke(); g.setLineDash([]);
        g.fillStyle = gasCol;
        g.beginPath(); g.arc(X(T), Y(f), 5, 0, 6.283); g.fill();
        g.strokeStyle = k.panel; g.lineWidth = 1.5; g.stroke();
      }
      for (const [gas, col] of [["H2", k.blue], ["CO", k.acc]]) {
        if (T > t1) continue;
        g.fillStyle = col;
        g.beginPath(); g.arc(X(T), Y(minFraction(sel, gas, T)), 3.5, 0, 6.283); g.fill();
      }
    }

    // ---------- readouts ----------
    const set = (q, t) => { root.querySelector(q).innerHTML = html(t); };
    root.querySelector(".w-gl").innerHTML = mode === "O2" ? "oxygen pressure p<sub>O<sub>2</sub></sub>"
      : mode === "H2" ? "ratio p<sub>H<sub>2</sub></sub>/p<sub>H<sub>2</sub>O</sub>" : "ratio p<sub>CO</sub>/p<sub>CO<sub>2</sub></sub>";
    const r = Math.pow(10, lr);
    const ex = Math.round(lr * 2) / 2 === Math.round(lr) ? String(Math.round(lr)) : lr.toFixed(1);
    set(".w-gv", mode === "O2" ? "10^{" + ex.replace("-", "−") + "} bar"
      : ratioFmt(r) + " (" + pct(r / (1 + r)) + (mode === "H2" ? " H_2)" : " CO)"));
    set(".w-tv", T + " K");
    set(".w-rx", S.rxn);
    const past = T > (S.tmax || T_HI);
    set(".w-dg", past ? "Mg boils at 1363 K" : dG(sel, T).toFixed(1).replace("-", "−") + " kJ/mol");
    set(".w-pe", past ? "–" : sci(pO2eq(sel, T)) + " bar");
    set(".w-pg", sci(gasPO2(mode, lr, T)) + " bar");
    const fh = minFraction(sel, "H2", T), fc = minFraction(sel, "CO", T);
    set(".w-fh", past ? "–" : pct(fh) + " (ratio " + ratioFmt(minRatio(sel, "H2", T)) + ")");
    set(".w-fc", past ? "–" : pct(fc) + " (ratio " + ratioFmt(minRatio(sel, "CO", T)) + ")");
    const ox = S.lab, met = S.metal;
    set(".w-verdict", past ? "Above 1363 K the line needs Mg vapor data." :
      red ? (mode === "O2" ? `${ox} decomposes to ${met} and O_2.` : `${ox} is reduced to ${met}.`)
        : `${met} oxidizes to ${ox}.`);
    for (const [id, b] of oxBtns) b.classList.toggle("on", id === sel);
    for (const [key, b] of gasBtns) b.classList.toggle("on", key === mode);
  }

  inG.addEventListener("input", () => { st.lr[st.mode] = +inG.value; draw(); });
  inT.addEventListener("input", () => { st.T = +inT.value; draw(); });

  const setT = v => { st.T = Math.min(+inT.max, Math.max(+inT.min, Math.round(v / 5) * 5)); inT.value = st.T; };
  // main panel: a click near a metal line or its label selects it; dragging sets T
  {
    let down = false;
    cm.addEventListener("pointerdown", e => {
      const G = geo.m, r = cm.getBoundingClientRect();
      const px = e.clientX - r.left, py = e.clientY - r.top;
      if (px > G.w - G.m.r) {
        let best = null, bd = 9;
        for (const [id, y] of geo.labels) if (BYID[id].metal && Math.abs(y - py) < bd) { bd = Math.abs(y - py); best = id; }
        if (best) { st.sel = best; draw(); }
        return;
      }
      const TT = (px - G.m.l) / (G.w - G.m.l - G.m.r) * G.TMAX;
      let best = null, bd = 9;
      for (const L of LINES) {
        if (!L.metal || TT < T_LO || TT > (L.tmax || T_HI)) continue;
        const d = Math.abs(G.Y(dG(L.id, TT)) - py);
        if (d < bd) { bd = d; best = L.id; }
      }
      if (best) st.sel = best;
      down = true; cm.setPointerCapture(e.pointerId);
      setT(TT); draw();
    });
    cm.addEventListener("pointermove", e => {
      if (!down) return;
      const G = geo.m, r = cm.getBoundingClientRect();
      setT((e.clientX - r.left - G.m.l) / (G.w - G.m.l - G.m.r) * G.TMAX); draw();
    });
    cm.addEventListener("pointerup", () => { down = false; });
  }
  {
    let down = false;
    const go = e => {
      const G = geo.f, r = cf.getBoundingClientRect();
      setT(300 + (e.clientX - r.left - G.m.l) / (G.w - G.m.l - G.m.r) * (T_HI - 300)); draw();
    };
    cf.addEventListener("pointerdown", e => { down = true; cf.setPointerCapture(e.pointerId); go(e); });
    cf.addEventListener("pointermove", e => { if (down) go(e); });
    cf.addEventListener("pointerup", () => { down = false; });
  }

  const ro = new ResizeObserver(() => draw());
  ro.observe(cm); ro.observe(cf);
  draw();
  const cleanup = () => { obs.disconnect(); ro.disconnect(); };
  el._elCleanup = cleanup;
  return cleanup;
}

export default { render, LINES, DATA, dG, pO2eq, gasPotential, gasPO2, minRatio, minFraction, reduced, crossing, thermo };
