// nernst.js
// AnyWidget: the open-circuit voltage of a fuel cell against temperature,
// fuel, and gas composition. The main panel plots the thermoneutral voltage
// -dH/(n_e F), the standard voltage -dG(T)/(n_e F), the Nernst voltage at
// the chosen gas composition, and the voltage equivalent of a Carnot engine
// that turns the heat of combustion into work between T and 298 K. The
// right axis gives each as a fraction of -dH, the efficiency limit. The bars
// split the enthalpy of reaction into electrical work and heat for a
// reversible fuel cell and for a Carnot engine at the chosen temperature.
// Static widget (redraws on input). Drag the temperature on the plot.
//
// Model: constant reaction enthalpy and entropy from 298.15 K data (the same
// values as scripts/figures/thermo_data.py), ideal gases at 1 bar total,
//   V = V0(T) - RT/(n_e F) ln Q,   V0(T) = -(dH - T dS)/(n_e F).
// The anode gas holds the fuel at mole fraction x and the gaseous products
// in their stoichiometric ratio; the cathode gas is air or pure O2.
//
//   :::{anywidget} ../../widgets/nernst.js
//   :::

const R = 8.314462618, F = 96485.33212, T0 = 298.15;
// formation enthalpy (kJ/mol) and entropy (J/(mol K)) at 298.15 K
const D = {
  H2: [0, 130.680], O2: [0, 205.152], "H2O(g)": [-241.826, 188.835], "H2O(l)": [-285.830, 69.95],
  CO: [-110.53, 197.660], CO2: [-393.51, 213.785], CH4: [-74.87, 186.25],
};
// per mole of fuel; prod lists the gaseous products and their coefficients
const FUELS = {
  h2g: { name: "H_2 → H_2O(g)", rxn: "H_2 + ½O_2 → H_2O(g)", fuel: "H_2", ne: 2, nu: { H2: -1, O2: -0.5, "H2O(g)": 1 }, prod: { "H_2O": 1 }, nO2: 0.5 },
  h2l: { name: "H_2 → H_2O(l)", rxn: "H_2 + ½O_2 → H_2O(l)", fuel: "H_2", ne: 2, nu: { H2: -1, O2: -0.5, "H2O(l)": 1 }, prod: {}, nO2: 0.5, tmax: 373.15 },
  co: { name: "CO → CO_2", rxn: "CO + ½O_2 → CO_2", fuel: "CO", ne: 2, nu: { CO: -1, O2: -0.5, CO2: 1 }, prod: { "CO_2": 1 }, nO2: 0.5 },
  ch4: { name: "CH_4 → CO_2 + 2H_2O(g)", rxn: "CH_4 + 2O_2 → CO_2 + 2H_2O(g)", fuel: "CH_4", ne: 8, nu: { CH4: -1, O2: -2, CO2: 1, "H2O(g)": 2 }, prod: { "CO_2": 1, "H_2O": 2 }, nO2: 2 },
};
for (const f of Object.values(FUELS)) {
  f.dH = 0; f.dS = 0;
  for (const [k, n] of Object.entries(f.nu)) { f.dH += n * D[k][0]; f.dS += n * D[k][1]; }
  f.np = Object.values(f.prod).reduce((a, b) => a + b, 0);   // gas moles of product per fuel
}
const TLO = 298.15, THI = 1300;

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

// gas partial pressures (bar) at fuel mole fraction x on the anode
function anode(f, x) {
  const p = { fuel: x };
  const rest = 1 - x;
  for (const [k, n] of Object.entries(f.prod)) p[k] = rest * n / f.np;
  return p;
}
// reaction quotient per mole of fuel
function quotient(f, x, pO2) {
  const p = anode(f, x);
  let q = 1 / (p.fuel * Math.pow(pO2, f.nO2));
  for (const [k, n] of Object.entries(f.prod)) q *= Math.pow(p[k], n);
  return q;
}
const V0 = (f, T) => -(f.dH * 1000 - T * f.dS) / (f.ne * F);
const Vtn = f => -f.dH * 1000 / (f.ne * F);
const nernst = (f, T, x, pO2) => V0(f, T) - R * T / (f.ne * F) * Math.log(quotient(f, x, pO2));
const carnotV = (f, T) => (1 - T0 / T) * Vtn(f);
const dVdT = f => f.dS / (f.ne * F);
// fuel utilization that brings an inlet of fuel fraction x0 down to x
// (products enter and form in the stoichiometric ratio)
const utilization = (f, x0, x) => (x0 - x) / (x0 * (1 + x * (f.np - 1)));
// temperature where the standard fuel cell limit meets the Carnot limit
const crossing = f => Math.sqrt(T0 * f.dH * 1000 / f.dS);

function render({ model, el }) {
  const prev = el._nsState;
  if (el._nsCleanup) el._nsCleanup();
  el.replaceChildren();
  const uid = "ns" + Math.random().toString(36).slice(2, 8);
  const style = document.createElement("style");
  style.textContent = `
.${uid} { --w-panel:#fff; --w-fg:#1a1a1a; --w-muted:#777; --w-border:#d8d5d0;
  --w-accent:rgb(204,0,0); font-family:system-ui,sans-serif; color:var(--w-fg);
  display:block; margin-bottom:30px; font-size:13px; }
.${uid}.w-dark { --w-panel:#221f1e; --w-fg:#eee; --w-muted:#999; --w-border:#3a3735;
  --w-accent:rgb(255,63,63); }
.${uid} canvas { background:var(--w-panel); border:1px solid var(--w-border);
  border-radius:8px; display:block; width:100%; touch-action:none; }
.${uid} .w-row { display:flex; gap:12px; flex-wrap:wrap; }
.${uid} .w-left { flex:1.4 1 320px; min-width:280px; }
.${uid} .w-right { flex:1 1 250px; min-width:240px; color:var(--w-muted); }
.${uid} .w-btns { display:flex; gap:5px; flex-wrap:wrap; margin-bottom:6px; }
.${uid} button { font:inherit; font-size:12.5px; padding:3px 9px; border-radius:5px; cursor:pointer;
  background:var(--w-panel); color:var(--w-fg); border:1px solid var(--w-border); }
.${uid} button.on { border-color:var(--w-accent); color:var(--w-accent); }
.${uid} label { display:block; margin-top:6px; }
.${uid} label b { color:var(--w-fg); font-variant-numeric:tabular-nums; font-weight:600; }
.${uid} input[type=range] { width:100%; accent-color:var(--w-accent); margin:2px 0 0 0; }
.${uid} .w-box { background:var(--w-panel); border:1px solid var(--w-border); border-radius:6px;
  padding:6px 10px; margin-top:8px; line-height:1.6; }
.${uid} .w-box div { display:flex; justify-content:space-between; gap:0 10px; flex-wrap:wrap; }
.${uid} .w-box b { color:var(--w-fg); font-variant-numeric:tabular-nums; font-weight:600; white-space:nowrap; }
.${uid} .w-box .w-big { color:var(--w-accent); }
`;
  const root = document.createElement("div");
  root.className = uid;
  root.innerHTML = `
<div class="w-row">
  <div class="w-left"><canvas class="w-cv" height="360" style="cursor:ew-resize"></canvas></div>
  <div class="w-right">
    <div class="w-btns w-bf"></div>
    <div class="w-btns w-bo"></div>
    <label>temperature T <b class="w-tv"></b><input class="w-t" type="range" min="298" max="1300" step="1"></label>
    <label><span class="w-xl"></span> <b class="w-xv"></b><input class="w-x" type="range" min="0.01" max="0.99" step="0.005"></label>
    <div class="w-box">
      <div><span>reaction</span><b class="w-rx"></b></div>
      <div><span>Nernst voltage V</span><b class="w-v w-big"></b></div>
      <div><span>standard voltage V°</span><b class="w-v0"></b></div>
      <div><span>thermoneutral voltage</span><b class="w-vt"></b></div>
      <div><span>dV°/dT = ΔS°/(n<sub>e</sub>F)</span><b class="w-dv"></b></div>
      <div><span>limit ΔG°/ΔH°, Carnot limit</span><b class="w-ef"></b></div>
      <div class="w-urow"><span>fuel utilization from 97% fuel</span><b class="w-u"></b></div>
    </div>
  </div>
</div>
<canvas class="w-bar" height="104" style="margin-top:10px"></canvas>`;
  el.appendChild(style);
  el.appendChild(root);
  const cap = document.createElement("div");
  cap.style.cssText = "margin:10px 2px 0 2px; font-size:13.5px; line-height:1.5; color:var(--w-muted);";
  cap.innerHTML = "<b style='color:var(--w-fg)'>Fuel cell voltage against temperature.</b> Constant ΔH° and ΔS° from 298 K data, ideal gases at 1 bar. " +
    "Dashed gray: the thermoneutral voltage −ΔH°/(n<sub>e</sub>F). Gray: the standard voltage V°. Red: the Nernst voltage at the chosen gas composition. Blue: the voltage a Carnot engine running between T and 298 K would deliver from the same enthalpy. Gold: where the standard and Carnot limits cross. " +
    "The right axis gives each voltage as a fraction of −ΔH°. The bars split the enthalpy per mole of fuel into work (red, blue) and heat (gray). Drag across the plot to set T.";
  root.appendChild(cap);

  const cv = root.querySelector(".w-cv"), cb = root.querySelector(".w-bar");
  const inT = root.querySelector(".w-t"), inX = root.querySelector(".w-x");
  const st = prev || { fuel: "h2g", T: 1073, x: 0.97, pO2: 0.21 };
  el._nsState = st;
  const clampT = () => { const f = FUELS[st.fuel]; st.T = Math.min(f.tmax || THI, Math.max(TLO, st.T)); };
  const sync = () => { clampT(); inT.value = st.T; inX.value = st.x; inT.max = FUELS[st.fuel].tmax ? 373 : 1300; };
  sync();
  const mk = (box, label, on) => {
    const b = document.createElement("button"); b.innerHTML = html(label);
    b.onclick = () => { on(); sync(); draw(); };
    root.querySelector(box).appendChild(b); return b;
  };
  const fB = Object.entries(FUELS).map(([key, f]) => [key, mk(".w-bf", f.name, () => { st.fuel = key; })]);
  const oB = [["air, 0.21 bar O_2", 0.21], ["pure O_2", 1]].map(([n, p]) => [p, mk(".w-bo", n, () => { st.pO2 = p; })]);

  const dark = () => document.documentElement.classList.contains("dark");
  let isD = dark();
  const obs = new MutationObserver(() => { isD = dark(); draw(); });
  obs.observe(document.documentElement, { attributes: true, attributeFilter: ["class"] });
  function colors() {
    return {
      acc: isD ? "rgb(255,63,63)" : "rgb(204,0,0)",
      blue: isD ? "rgb(90,160,255)" : "rgb(40,110,200)",
      gold: isD ? "rgb(232,180,50)" : "rgb(196,140,0)",
      gray: isD ? "#8a8a8a" : "#999", heat: isD ? "#4a4643" : "#d9d6d2",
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
  const geo = {};

  function draw() {
    root.classList.toggle("w-dark", isD);
    const k = colors();
    const f = FUELS[st.fuel], T = st.T, x = st.x, pO2 = st.pO2;
    const t1 = f.tmax || THI;
    const hasGas = f.np > 0;

    // ---------- voltage against temperature ----------
    {
      const h = 360, [g, w] = setup(cv, h), m = { l: 46, r: 46, t: 14, b: 36 };
      const VMAX = 1.6;
      const TR = t1;   // the liquid-water reaction gets its own range, 298 to 373 K
      const X = v => m.l + (v - TLO) / (TR - TLO) * (w - m.l - m.r);
      const Y = v => m.t + (VMAX - v) / VMAX * (h - m.t - m.b);
      geo.v = { m, w, TR };
      g.strokeStyle = k.grid; g.lineWidth = 1;
      const xt = f.tmax ? ((w - m.l - m.r) < 360 ? [300, 320, 340, 360] : [300, 310, 320, 330, 340, 350, 360, 370])
        : (w - m.l - m.r) < 360 ? [300, 600, 900, 1200] : [300, 400, 500, 600, 700, 800, 900, 1000, 1100, 1200, 1300];
      for (const t of xt) { g.beginPath(); g.moveTo(X(t), m.t); g.lineTo(X(t), h - m.b); g.stroke(); }
      for (let v = 0; v <= VMAX + 1e-9; v += 0.2) { g.beginPath(); g.moveTo(m.l, Y(v)); g.lineTo(w - m.r, Y(v)); g.stroke(); }
      g.fillStyle = k.mut; g.textAlign = "center";
      for (const t of xt) g.fillText(String(t), X(t), h - m.b + 14);
      g.fillText("temperature T (K)", m.l + (w - m.l - m.r) / 2, h - 5);
      g.textAlign = "right";
      for (let v = 0; v <= VMAX + 1e-9; v += 0.2) g.fillText(v.toFixed(1), m.l - 5, Y(v) + 4);
      g.save(); g.translate(12, m.t + (h - m.t - m.b) / 2); g.rotate(-Math.PI / 2);
      g.textAlign = "center"; g.fillText("voltage (V)", 0, 0); g.restore();
      // right axis: fraction of -dH
      const vt = Vtn(f);
      g.textAlign = "left";
      for (let e = 0; e <= 1.0001; e += 0.2) {
        if (vt * e > VMAX) continue;
        g.fillText((100 * e).toFixed(0) + "%", w - m.r + 5, Y(vt * e) + 4);
      }
      g.save(); g.translate(w - 8, m.t + (h - m.t - m.b) / 2); g.rotate(Math.PI / 2);
      g.textAlign = "center"; g.fillText("fraction of −ΔH°", 0, 0); g.restore();
      g.save(); g.beginPath(); g.rect(m.l, m.t, w - m.l - m.r, h - m.t - m.b); g.clip();
      const line = (fn, col, lw, dash, ta, tb) => {
        g.strokeStyle = col; g.lineWidth = lw; g.setLineDash(dash || []);
        g.beginPath();
        for (let i = 0; i <= 200; i++) { const t = ta + (tb - ta) * i / 200; i ? g.lineTo(X(t), Y(fn(t))) : g.moveTo(X(t), Y(fn(t))); }
        g.stroke(); g.setLineDash([]);
      };
      line(() => vt, k.gray, 1.5, [6, 4], TLO, t1);
      line(t => carnotV(f, t), k.blue, 2.2, null, TLO, TR);
      line(t => V0(f, t), k.gray, 1.8, null, TLO, t1);
      line(t => nernst(f, t, x, pO2), k.acc, 2.6, null, TLO, t1);
      g.restore();
      // labels at the right end of each line
      g.font = "11px system-ui"; g.textAlign = "right";
      const lab = (txt, v, col, dy) => { g.fillStyle = col; g.fillText(txt, X(t1) - 4, Y(v) + dy); };
      lab("thermoneutral", vt, k.mut, -5);
      const tl = Math.min(t1, THI) - 30;
      const vn = nernst(f, tl, x, pO2), vs = V0(f, tl);
      lab("Nernst V", vn, k.acc, vn >= vs ? -6 : 14);
      lab("V°", vs, k.mut, vn >= vs ? 14 : -6);
      g.textAlign = "left";
      const tc = TLO + 0.26 * (TR - TLO);
      g.fillStyle = k.blue; g.fillText("Carnot to 298 K", X(tc), Y(carnotV(f, tc)) + 14);
      g.font = "12px system-ui";
      const Tx = crossing(f);
      if (Tx > TLO && Tx < t1) {
        g.fillStyle = k.gold; g.beginPath(); g.arc(X(Tx), Y(V0(f, Tx)), 4.5, 0, 6.283); g.fill();
        g.font = "11px system-ui"; g.textAlign = "right";
        g.fillText(Tx.toFixed(0) + " K", X(Tx) - 6, Y(V0(f, Tx)) + 15); g.font = "12px system-ui"; g.textAlign = "left";
      }
      // cursor
      g.strokeStyle = k.mut; g.lineWidth = 1; g.setLineDash([3, 3]);
      g.beginPath(); g.moveTo(X(T), m.t); g.lineTo(X(T), h - m.b); g.stroke(); g.setLineDash([]);
      for (const [v, col, r] of [[carnotV(f, T), k.blue, 4], [V0(f, T), k.gray, 4], [nernst(f, T, x, pO2), k.acc, 5.5]]) {
        g.fillStyle = col; g.beginPath(); g.arc(X(T), Y(v), r, 0, 6.283); g.fill();
        g.strokeStyle = k.panel; g.lineWidth = 1.5; g.stroke();
      }
    }

    // ---------- energy split at T ----------
    {
      const h = 104, [g, w] = setup(cb, h), m = { l: 12, r: 12 };
      const dH = -f.dH;   // kJ released per mole of fuel
      const wFC = f.ne * F * nernst(f, T, x, pO2) / 1000, wC = dH * (1 - T0 / T);
      const lw = Math.min(150, w * 0.3);
      const top = Math.max(dH, wFC, wC);
      const X = v => m.l + lw + v / top * (w - m.l - m.r - lw);
      const bar = (y, title, work, col) => {
        g.fillStyle = k.fg; g.textAlign = "left"; g.fillText(title, m.l, y + 15);
        g.fillStyle = col; g.fillRect(X(0), y, X(work) - X(0), 22);
        if (work < dH) { g.fillStyle = k.heat; g.fillRect(X(work), y, X(dH) - X(work), 22); }
        else { g.strokeStyle = k.fg; g.lineWidth = 1.5; g.beginPath(); g.moveTo(X(dH), y - 3); g.lineTo(X(dH), y + 25); g.stroke(); }
        g.font = "600 12px system-ui";
        const wt = "work " + work.toFixed(0), ht = work < dH ? "heat out " + (dH - work).toFixed(0) : "heat in " + (work - dH).toFixed(0);
        g.fillStyle = "#fff";
        if (g.measureText(wt).width + 10 < X(Math.min(work, dH)) - X(0)) g.fillText(wt, X(0) + 6, y + 15);
        g.fillStyle = k.fg; g.textAlign = "right";
        if (work < dH && g.measureText(ht).width + 10 < X(dH) - X(work)) g.fillText(ht, X(dH) - 6, y + 15);
        if (work >= dH) { g.textAlign = "left"; g.fillStyle = k.mut; g.font = "11px system-ui"; g.fillText(ht, X(dH) + 4, y - 2); }
        g.font = "12px system-ui"; g.textAlign = "left";
      };
      bar(10, "reversible fuel cell", wFC, k.acc);
      bar(42, "Carnot engine", wC, k.blue);
      g.fillStyle = k.mut; g.textAlign = "left";
      rich(g, "kJ per mol " + f.fuel + " at " + T.toFixed(0) + " K; the full bar is −ΔH° = " + dH.toFixed(1) + " kJ/mol", m.l, h - 12);
    }

    // ---------- readouts ----------
    const set = (q, t) => { root.querySelector(q).innerHTML = html(t); };
    set(".w-tv", T.toFixed(0) + " K");
    root.querySelector(".w-xl").innerHTML = html(hasGas ? f.fuel + " fraction of the anode gas" : "H_2 pressure (bar)");
    const pr = anode(f, x);
    set(".w-xv", hasGas ? (100 * x).toFixed(1) + "% " + f.fuel + ", " + Object.keys(f.prod).map(kk => (100 * pr[kk]).toFixed(1) + "% " + kk).join(", ") : x.toFixed(3) + " bar");
    set(".w-rx", f.rxn);
    set(".w-v", nernst(f, T, x, pO2).toFixed(3) + " V");
    set(".w-v0", V0(f, T).toFixed(3) + " V");
    set(".w-vt", Vtn(f).toFixed(3) + " V");
    set(".w-dv", (1000 * dVdT(f)).toFixed(3).replace("-", "−") + " mV/K");
    set(".w-ef", (100 * V0(f, T) / Vtn(f)).toFixed(1) + "%, " + (100 * (1 - T0 / T)).toFixed(1) + "%");
    root.querySelector(".w-urow").style.display = hasGas ? "" : "none";
    if (hasGas) { const U = utilization(f, 0.97, x); set(".w-u", U >= 0 ? (100 * U).toFixed(1) + "%" : "–"); }
    for (const [key, b] of fB) b.classList.toggle("on", key === st.fuel);
    for (const [p, b] of oB) b.classList.toggle("on", p === st.pO2);
  }

  inT.addEventListener("input", () => { st.T = +inT.value; draw(); });
  inX.addEventListener("input", () => { st.x = +inX.value; draw(); });
  {
    let down = false;
    const go = e => {
      const G = geo.v, r = cv.getBoundingClientRect();
      st.T = Math.round(TLO + (e.clientX - r.left - G.m.l) / (G.w - G.m.l - G.m.r) * (G.TR - TLO));
      sync(); draw();
    };
    cv.addEventListener("pointerdown", e => { down = true; cv.setPointerCapture(e.pointerId); go(e); });
    cv.addEventListener("pointermove", e => { if (down) go(e); });
    cv.addEventListener("pointerup", () => { down = false; });
  }

  const ro = new ResizeObserver(() => draw());
  ro.observe(cv);
  draw();
  const cleanup = () => { obs.disconnect(); ro.disconnect(); };
  el._nsCleanup = cleanup;
  return cleanup;
}

export default { render, FUELS, V0, Vtn, nernst, carnotV, dVdT, quotient, anode, utilization, crossing };
