// carnot-cycle.js
// AnyWidget: one mole of ideal gas runs the Carnot cycle. A piston animation
// is linked to the P-V and T-S diagrams: the dot on each diagram follows the
// gas through isothermal expansion at the hot temperature, adiabatic
// expansion, isothermal compression at the cold temperature, and adiabatic
// compression. A "temperature drop" slider makes the gas exchange heat across
// a finite temperature difference with each reservoir (an endoreversible
// engine), which generates entropy and lowers the second-law efficiency.
// Sign convention, as on the reader's Carnot cycle page: Q_H and Q_C are the
// magnitudes of the heat absorbed at T_H and rejected at T_C per cycle, both
// positive, and W = Q_H - Q_C is the net work done by the gas.
// Animated; pauses off-screen.
//
//   :::{anywidget} ../../widgets/carnot-cycle.js
//   :::

const R = 8.314462618;   // J/(mol K)
const GASES = [
  { key: "mono", name: "monatomic", gamma: 5 / 3 },
  { key: "di", name: "diatomic", gamma: 7 / 5 },
];

// The cycle for reservoirs at TH and TC (K), isothermal expansion ratio
// r = V2/V1, heat-capacity ratio gamma, and a temperature drop dT between
// each reservoir and the gas. V in L, P in bar, energies in J per mol of gas.
function cycle({ TH, TC, r, gamma, dT = 0, V1 = 10 }) {
  const Th = TH - dT, Tc = TC + dT;         // gas temperatures on the isotherms
  if (!(Th > Tc) || !(r > 1)) return null;
  const k = Math.pow(Th / Tc, 1 / (gamma - 1)); // adiabatic volume ratio
  const V = [V1, r * V1, r * V1 * k, V1 * k];
  const T = [Th, Th, Tc, Tc];
  const P = V.map((v, i) => R * T[i] / (v * 1e-3) / 1e5);
  const Cv = R / (gamma - 1);
  const QH = R * Th * Math.log(r);           // heat absorbed on the hot isotherm
  const QC = R * Tc * Math.log(r);           // heat rejected on the cold isotherm
  const W = QH - QC;                         // first law over a cycle, dU = 0
  const eta = W / QH;
  const etaC = 1 - TC / TH;                  // Carnot limit between the reservoirs
  // entropy generated in the two finite-dT heat transfers, per cycle
  const Sgen = QH * (1 / Th - 1 / TH) + QC * (1 / TC - 1 / Tc);
  return { TH, TC, Th, Tc, V, T, P, Cv, gamma, QH, QC, W, eta, etaC,
    etaII: eta / etaC, Sgen, lost: TC * Sgen, dS: R * Math.log(r) };
}

// State of the gas at cycle position s in [0, 4): step i = floor(s), fraction u.
// S is the entropy relative to state 1, S = Cv ln(T/Th) + R ln(V/V1).
function pathPoint(c, s) {
  const i = Math.floor(s) % 4, u = s - Math.floor(s);
  const Va = c.V[i], Vb = c.V[(i + 1) % 4];
  const V = Va * Math.pow(Vb / Va, u);
  const T = i === 0 ? c.Th : i === 2 ? c.Tc : c.T[i] * Math.pow(Va / V, c.gamma - 1);
  const P = R * T / (V * 1e-3) / 1e5;
  const S = c.Cv * Math.log(T / c.Th) + R * Math.log(V / c.V[0]);
  return { V, T, P, S, step: i };
}

// smallest "nice" axis limit above v
function niceMax(v) {
  const e = Math.pow(10, Math.floor(Math.log10(v)));
  for (const m of [1, 1.2, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10]) if (m * e >= v) return m * e;
  return 10 * e;
}

const STEP_NAMES = ["isothermal expansion", "adiabatic expansion",
  "isothermal compression", "adiabatic compression"];

function render({ model, el }) {
  const prev = el._ccState;
  if (el._ccCleanup) el._ccCleanup();
  el.replaceChildren();
  const uid = "cc" + Math.random().toString(36).slice(2, 8);
  const style = document.createElement("style");
  style.textContent = `
.${uid} { --w-panel:#fff; --w-fg:#1a1a1a; --w-muted:#777; --w-border:#d8d5d0;
  --w-accent:rgb(204,0,0); font-family:system-ui,sans-serif; color:var(--w-fg);
  display:block; margin-bottom:30px; font-size:13px; }
.${uid}.w-dark { --w-panel:#221f1e; --w-fg:#eee; --w-muted:#999; --w-border:#3a3735;
  --w-accent:rgb(255,63,63); }
.${uid} .w-row { display:flex; gap:10px; flex-wrap:wrap; }
.${uid} canvas { background:var(--w-panel); border:1px solid var(--w-border);
  border-radius:8px; display:block; width:100%; }
.${uid} .w-cyl { flex:0 0 150px; }
.${uid} .w-dia { flex:1 1 220px; min-width:200px; }
.${uid} .w-ctrl { display:grid; grid-template-columns:repeat(auto-fit, minmax(190px, 1fr));
  gap:6px 16px; margin-top:10px; color:var(--w-muted); }
.${uid} .w-ctrl label b { color:var(--w-fg); font-variant-numeric:tabular-nums; font-weight:600; }
.${uid} .w-btns { display:flex; gap:5px; flex-wrap:wrap; align-items:center; }
.${uid} button { font:inherit; font-size:12.5px; padding:3px 9px; border-radius:5px; cursor:pointer;
  background:var(--w-panel); color:var(--w-fg); border:1px solid var(--w-border); }
.${uid} button.on { border-color:var(--w-accent); color:var(--w-accent); }
.${uid} input[type=range] { width:100%; accent-color:var(--w-accent); margin:2px 0 0 0; }
.${uid} .w-box { background:var(--w-panel); border:1px solid var(--w-border); border-radius:6px;
  padding:7px 10px; margin-top:10px; line-height:1.7; color:var(--w-muted);
  display:grid; grid-template-columns:repeat(auto-fit, minmax(215px, 1fr)); gap:0 16px; }
.${uid} .w-box b { color:var(--w-fg); font-variant-numeric:tabular-nums; font-weight:600; white-space:nowrap; }
.${uid} .w-box .w-big { color:var(--w-accent); }
`;
  const root = document.createElement("div");
  root.className = uid;
  root.innerHTML = `
<div class="w-row">
  <div class="w-cyl"><canvas class="w-c0" height="270"></canvas></div>
  <div class="w-dia"><canvas class="w-c1" height="270"></canvas></div>
  <div class="w-dia"><canvas class="w-c2" height="270"></canvas></div>
</div>
<div class="w-ctrl">
  <label>hot reservoir T<sub>H</sub> <b class="w-thv"></b>
    <input class="w-th" type="range" min="350" max="900" step="5"></label>
  <label>cold reservoir T<sub>C</sub> <b class="w-tcv"></b>
    <input class="w-tc" type="range" min="250" max="400" step="5"></label>
  <label>expansion ratio V<sub>2</sub>/V<sub>1</sub> <b class="w-rv"></b>
    <input class="w-r" type="range" min="1.2" max="4" step="0.05"></label>
  <label>temperature drop ΔT <b class="w-dtv"></b>
    <input class="w-dt" type="range" min="0" max="120" step="5"></label>
  <div class="w-btns"><span>gas</span></div>
  <div class="w-btns"><button class="w-play"></button><span class="w-step"></span></div>
</div>
<div class="w-box">
  <span>Q<sub>H</sub>, heat absorbed at T<sub>H</sub> <b class="w-qh"></b></span>
  <span>Q<sub>C</sub>, heat rejected at T<sub>C</sub> <b class="w-qc"></b></span>
  <span>net work W = Q<sub>H</sub> − Q<sub>C</sub> <b class="w-w w-big"></b></span>
  <span>η = W/Q<sub>H</sub> <b class="w-eta w-big"></b></span>
  <span>η<sub>Carnot</sub> = 1 − T<sub>C</sub>/T<sub>H</sub> <b class="w-etac"></b></span>
  <span>η<sub>II</sub> = η/η<sub>Carnot</sub> <b class="w-eta2"></b></span>
  <span>S<sub>gen</sub> per cycle <b class="w-sg"></b></span>
  <span>lost work T<sub>C</sub>S<sub>gen</sub> <b class="w-lw"></b></span>
</div>`;
  el.appendChild(style);
  el.appendChild(root);
  const cap = document.createElement("div");
  cap.style.cssText = "margin:10px 2px 0 2px; font-size:13.5px; line-height:1.5; color:var(--w-muted);";
  cap.innerHTML = "<b style='color:var(--w-fg)'>Carnot cycle.</b> One mole of ideal gas runs the four steps while the dot follows it on the P-V and T-S diagrams. " +
    "Red: isothermal expansion in contact with the hot reservoir. Blue: isothermal compression in contact with the cold reservoir. " +
    "Gray: adiabatic steps. Dashed lines: reservoir temperatures, which sit ΔT above and below the gas isotherms when heat flows across a finite temperature drop.";
  root.appendChild(cap);

  const cv0 = root.querySelector(".w-c0"), cv1 = root.querySelector(".w-c1"), cv2 = root.querySelector(".w-c2");
  const inTH = root.querySelector(".w-th"), inTC = root.querySelector(".w-tc");
  const inR = root.querySelector(".w-r"), inDT = root.querySelector(".w-dt");
  const playBtn = root.querySelector(".w-play"), stepLab = root.querySelector(".w-step");
  const gasBox = root.querySelectorAll(".w-btns")[0];

  const st = prev || { TH: 600, TC: 300, r: 2.5, dT: 0, gas: "mono", s: 0.35, playing: true };
  el._ccState = st;
  inTH.value = st.TH; inTC.value = st.TC; inR.value = st.r; inDT.value = st.dT;
  const gasBtns = GASES.map(gs => {
    const b = document.createElement("button");
    b.textContent = gs.name;
    b.title = "heat-capacity ratio γ = " + (gs.key === "mono" ? "5/3" : "7/5");
    b.onclick = () => { st.gas = gs.key; update(); };
    gasBox.appendChild(b);
    return [gs, b];
  });

  // gas particles for the piston animation, fixed seed so every render matches
  let seed = 11;
  const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const dots = Array.from({ length: 36 }, () => ({ x: rnd(), y: rnd(), a: 6.283 * rnd() }));

  const dark = () => document.documentElement.classList.contains("dark");
  let isD = dark();
  const obs = new MutationObserver(() => { isD = dark(); root.classList.toggle("w-dark", isD); draw(); });
  obs.observe(document.documentElement, { attributes: true, attributeFilter: ["class"] });
  root.classList.toggle("w-dark", isD);

  let c = null, view = null;
  function update() {
    st.TH = +inTH.value; st.TC = +inTC.value; st.r = +inR.value; st.dT = +inDT.value;
    const gas = GASES.find(gs => gs.key === st.gas);
    c = cycle({ TH: st.TH, TC: st.TC, r: st.r, gamma: gas.gamma, dT: st.dT });
    if (c) {
      // fixed-step axis limits for the P-V diagram, from this cycle's extremes
      view = { Vmax: niceMax(c.V[2] * 1.05), Pmax: niceMax(c.P[0] * 1.08) };
    }
    const kJ = v => (v / 1000).toFixed(2) + " kJ/mol";
    root.querySelector(".w-thv").textContent = st.TH + " K";
    root.querySelector(".w-tcv").textContent = st.TC + " K";
    root.querySelector(".w-rv").textContent = st.r.toFixed(2);
    root.querySelector(".w-dtv").textContent = st.dT + " K";
    for (const [gs, b] of gasBtns) b.classList.toggle("on", gs.key === st.gas);
    const set = (q, t) => { root.querySelector(q).textContent = t; };
    if (c) {
      set(".w-qh", kJ(c.QH)); set(".w-qc", kJ(c.QC)); set(".w-w", kJ(c.W));
      set(".w-eta", (100 * c.eta).toFixed(1) + "%");
      set(".w-etac", (100 * c.etaC).toFixed(1) + "%");
      set(".w-eta2", (100 * c.etaII).toFixed(1) + "%");
      set(".w-sg", c.Sgen.toFixed(2) + " J/(mol K)");
      set(".w-lw", kJ(c.lost));
    } else {
      for (const q of [".w-qh", ".w-qc", ".w-w", ".w-eta", ".w-eta2", ".w-sg", ".w-lw"]) set(q, "–");
      set(".w-etac", (100 * (1 - st.TC / st.TH)).toFixed(1) + "%");
    }
    draw();
  }

  function colors() {
    return {
      acc: isD ? "rgb(255,63,63)" : "rgb(204,0,0)",
      blue: isD ? "rgb(90,160,255)" : "rgb(40,110,200)",
      gray: isD ? "#888" : "#999",
      fg: isD ? "#ddd" : "#333", mut: isD ? "#999" : "#777",
      grid: isD ? "#333" : "#eee", panel: isD ? "#221f1e" : "#fff",
    };
  }
  const stepColor = (i, k) => i === 0 ? k.acc : i === 2 ? k.blue : k.gray;

  function setup(cv, h) {
    const dpr = window.devicePixelRatio || 1;
    const w = cv.clientWidth || 220;
    if (cv.width !== Math.round(w * dpr) || cv.height !== Math.round(h * dpr)) {
      cv.width = Math.round(w * dpr); cv.height = Math.round(h * dpr);
    }
    const g = cv.getContext("2d");
    g.setTransform(dpr, 0, 0, dpr, 0, 0);
    g.clearRect(0, 0, w, h);
    g.font = "12px system-ui";
    return [g, w];
  }

  // canvas text with subscripts written as _{...}
  function parts(g, txt, x, y, align) {
    g.textAlign = "left";
    const segs = [];
    txt.split(/(_\{[^}]*\})/).forEach(t => {
      if (!t) return;
      if (t.startsWith("_{")) segs.push([t.slice(2, -1), 9, 3]); else segs.push([t, 12, 0]);
    });
    let tw = 0;
    for (const [t, fs] of segs) { g.font = fs + "px system-ui"; tw += g.measureText(t).width; }
    let tx = align === "center" ? x - tw / 2 : align === "right" ? x - tw : x;
    for (const [t, fs, dy] of segs) {
      g.font = fs + "px system-ui"; g.fillText(t, tx, y + dy); tx += g.measureText(t).width;
    }
    g.font = "12px system-ui";
  }

  // generic diagram: axes, the four steps, and the moving dot
  function diagram(cv, xs, ys, xmin, xmax, ymax, xlab, ylab, xticks, yticks, extra) {
    const h = 270, k = colors();
    const [g, w] = setup(cv, h);
    const mL = 44, mR = 10, mT = 14, mB = 36;
    const X = v => mL + (v - xmin) / (xmax - xmin) * (w - mL - mR);
    const Y = v => mT + (1 - v / ymax) * (h - mT - mB);
    g.strokeStyle = k.grid; g.lineWidth = 1;
    for (const t of xticks) { g.beginPath(); g.moveTo(X(t), mT); g.lineTo(X(t), h - mB); g.stroke(); }
    for (const t of yticks) { g.beginPath(); g.moveTo(mL, Y(t)); g.lineTo(w - mR, Y(t)); g.stroke(); }
    if (extra) extra(g, X, Y, w, k, mL, mR);
    if (c) {
      // shade the enclosed area (the net work on P-V, the net heat on T-S)
      g.fillStyle = isD ? "rgba(255,63,63,0.10)" : "rgba(204,0,0,0.07)";
      g.beginPath();
      for (let j = 0; j <= 400; j++) {
        const p = pathPoint(c, j / 100 % 4);
        j ? g.lineTo(X(xs(p)), Y(ys(p))) : g.moveTo(X(xs(p)), Y(ys(p)));
      }
      g.fill();
      for (let i = 0; i < 4; i++) {
        g.strokeStyle = stepColor(i, k); g.lineWidth = 2.2;
        g.beginPath();
        for (let j = 0; j <= 60; j++) {
          const p = pathPoint(c, i + j / 60 * 0.99999);
          j ? g.lineTo(X(xs(p)), Y(ys(p))) : g.moveTo(X(xs(p)), Y(ys(p)));
        }
        g.stroke();
      }
      // state numbers
      for (let i = 0; i < 4; i++) {
        const p = pathPoint(c, i);
        const tx = X(xs(p)) + (i === 0 || i === 3 ? -12 : 5), ty = Y(ys(p)) + (i < 2 ? -5 : 13);
        // the pads of states 1 and 4 run back to the axis, so a dashed
        // reservoir line behind them cannot read as a minus sign
        const x0 = i === 0 || i === 3 ? Math.min(tx - 1, mL - 1) : tx - 1;
        g.fillStyle = k.panel; g.fillRect(x0, ty - 10, tx + 8 - x0, 12);
        g.fillStyle = k.mut; g.fillText(String(i + 1), tx, ty);
      }
      const p = pathPoint(c, st.s);
      g.fillStyle = stepColor(p.step, k);
      g.beginPath(); g.arc(X(xs(p)), Y(ys(p)), 5.5, 0, 6.283); g.fill();
      g.strokeStyle = k.panel; g.lineWidth = 1.5; g.stroke();
    }
    g.fillStyle = k.mut; g.textAlign = "center";
    for (const t of xticks) g.fillText(String(t), X(t), h - mB + 15);
    g.textAlign = "left";
    parts(g, xlab, mL + (w - mL - mR) / 2, h - 5, "center");
    g.textAlign = "right";
    for (const t of yticks) g.fillText(String(t), mL - 5, Y(t) + 4);
    g.save(); g.translate(11, mT + (h - mT - mB) / 2); g.rotate(-Math.PI / 2);
    g.textAlign = "left"; parts(g, ylab, 0, 0, "center"); g.restore();
    g.textAlign = "left";
  }

  const ticks = (max, n) => {
    const raw = max / n, e = Math.pow(10, Math.floor(Math.log10(raw)));
    const step = [1, 2, 2.5, 5, 10].map(m => m * e).find(s => s >= raw);
    const out = [];
    for (let t = 0; t <= max + 1e-9; t += step) out.push(+t.toFixed(10));
    return out;
  };

  function drawPV() {
    const Vmax = view ? view.Vmax : 100, Pmax = view ? view.Pmax : 10;
    diagram(cv1, p => p.V, p => p.P, 0, Vmax, Pmax, "volume V (L)", "pressure P (bar)",
      ticks(Vmax, 5), ticks(Pmax, 5));
  }
  function drawTS() {
    // fixed axes so the rectangle visibly changes with every slider
    const Tmax = 1000;
    diagram(cv2, p => p.S, p => p.T, -1, 13, Tmax, "entropy S − S_{1} (J/(mol K))",
      "temperature T (K)", [0, 2, 4, 6, 8, 10, 12], [0, 200, 400, 600, 800, 1000],
      (g, X, Y, w, k, mL, mR) => {
        // reservoir temperatures, dashed
        g.setLineDash([5, 4]); g.lineWidth = 1.3;
        g.strokeStyle = k.acc; g.beginPath(); g.moveTo(mL, Y(st.TH)); g.lineTo(w - mR, Y(st.TH)); g.stroke();
        g.strokeStyle = k.blue; g.beginPath(); g.moveTo(mL, Y(st.TC)); g.lineTo(w - mR, Y(st.TC)); g.stroke();
        g.setLineDash([]);
        g.fillStyle = k.acc; parts(g, "T_{H} reservoir", w - mR - 3, Y(st.TH) - 5, "right");
        g.fillStyle = k.blue; parts(g, "T_{C} reservoir", w - mR - 3, Y(st.TC) + 15, "right");
        g.textAlign = "left";
      });
  }

  function drawCylinder() {
    const h = 270, k = colors();
    const [g, w] = setup(cv0, h);
    if (!c) {
      g.fillStyle = k.mut; g.textAlign = "center";
      g.fillText("the gas isotherms", w / 2, h / 2 - 8);
      g.fillText("cross: lower the drop", w / 2, h / 2 + 8);
      g.textAlign = "left";
      return;
    }
    const p = pathPoint(c, st.s);
    const cx0 = 28, cx1 = w - 28, top = 22, bot = h - 62;
    const frac = p.V / (view ? view.Vmax : c.V[2]);
    const py = bot - frac * (bot - top);           // piston face
    // gas, tinted from blue (cold) to red (hot)
    const f = (p.T - c.Tc) / (c.Th - c.Tc);
    const mix = (a, b) => Math.round(a + (b - a) * f);
    const cold = isD ? [90, 160, 255] : [40, 110, 200], hot = isD ? [255, 63, 63] : [204, 0, 0];
    const rgb = `${mix(cold[0], hot[0])},${mix(cold[1], hot[1])},${mix(cold[2], hot[2])}`;
    g.fillStyle = `rgba(${rgb},${isD ? 0.22 : 0.14})`;
    g.fillRect(cx0, py, cx1 - cx0, bot - py);
    g.fillStyle = `rgba(${rgb},0.9)`;
    for (const d of dots) {
      g.beginPath(); g.arc(cx0 + 4 + d.x * (cx1 - cx0 - 8), py + 4 + d.y * (bot - py - 8), 2, 0, 6.283); g.fill();
    }
    // cylinder walls
    g.strokeStyle = k.fg; g.lineWidth = 2;
    g.beginPath(); g.moveTo(cx0, top - 6); g.lineTo(cx0, bot); g.lineTo(cx1, bot); g.lineTo(cx1, top - 6); g.stroke();
    // piston and rod
    g.fillStyle = isD ? "#666" : "#aaa";
    g.fillRect(cx0 + 2, py - 9, cx1 - cx0 - 4, 9);
    g.fillRect((cx0 + cx1) / 2 - 3, 0, 6, py - 9);
    // base: hot reservoir, insulation, or cold reservoir
    const by = bot + 4, bh = 26;
    if (p.step === 0 || p.step === 2) {
      g.fillStyle = p.step === 0 ? k.acc : k.blue;
      g.fillRect(cx0 - 10, by, cx1 - cx0 + 20, bh);
      g.fillStyle = "#fff"; g.textAlign = "center";
      g.fillText((p.step === 0 ? "hot " : "cold ") + (p.step === 0 ? st.TH : st.TC) + " K", w / 2, by + 17);
      // heat arrow
      g.strokeStyle = p.step === 0 ? k.acc : k.blue; g.fillStyle = g.strokeStyle; g.lineWidth = 2;
      const ax = cx1 + 14, up = p.step === 0;
      const y0 = up ? by + 6 : bot - 34, y1 = up ? bot - 34 : by + 6;
      g.beginPath(); g.moveTo(ax, y0); g.lineTo(ax, y1); g.stroke();
      g.beginPath(); g.moveTo(ax, y1); g.lineTo(ax - 5, y1 + (up ? 8 : -8)); g.lineTo(ax + 5, y1 + (up ? 8 : -8)); g.fill();
    } else {
      g.strokeStyle = k.mut; g.lineWidth = 1;
      g.strokeRect(cx0 - 10, by, cx1 - cx0 + 20, bh);
      for (let x = cx0 - 10; x < cx1 + 10; x += 8) {
        g.beginPath(); g.moveTo(x, by + bh); g.lineTo(Math.min(x + 8, cx1 + 10), by); g.stroke();
      }
      g.fillStyle = k.panel; g.fillRect(w / 2 - 34, by + 6, 68, 14);
      g.fillStyle = k.mut; g.textAlign = "center"; g.fillText("insulated", w / 2, by + 17);
    }
    g.textAlign = "center"; g.fillStyle = k.fg;
    g.fillText(p.T.toFixed(0) + " K, " + p.P.toFixed(2) + " bar", w / 2, h - 18);
    g.fillStyle = k.mut; g.fillText(p.V.toFixed(1) + " L", w / 2, h - 4);
    g.textAlign = "left";
    stepLab.innerHTML = "step " + (p.step + 1) + ": " + STEP_NAMES[p.step];
  }

  function draw() {
    root.classList.toggle("w-dark", isD);
    drawCylinder(); drawPV(); drawTS();
  }

  // animation: 2.5 s per step; particle speed scales with sqrt(T)
  let raf = 0, visible = true, last = 0;
  function tick(now) {
    const dt = last ? Math.min(0.05, (now - last) / 1000) : 0;
    last = now;
    if (visible && st.playing && c) {
      st.s = (st.s + dt / 2.5) % 4;
      const sp = 0.25 * Math.sqrt(pathPoint(c, st.s).T / 300);
      for (const d of dots) {
        d.a += (rnd() - 0.5) * 0.6;
        d.x += sp * dt * Math.cos(d.a); d.y += sp * dt * Math.sin(d.a);
        if (d.x < 0 || d.x > 1) { d.x = Math.min(1, Math.max(0, d.x)); d.a = Math.PI - d.a; }
        if (d.y < 0 || d.y > 1) { d.y = Math.min(1, Math.max(0, d.y)); d.a = -d.a; }
      }
      draw();
    }
    raf = requestAnimationFrame(tick);
  }
  const io = new IntersectionObserver(es => { visible = es[es.length - 1].isIntersecting; },
    { rootMargin: "60px" });
  io.observe(root);

  const setPlay = () => { playBtn.innerHTML = st.playing ? "&#10074;&#10074; Pause" : "&#9654; Play"; };
  playBtn.onclick = () => { st.playing = !st.playing; setPlay(); };
  for (const inp of [inTH, inTC, inR, inDT]) inp.addEventListener("input", update);
  const ro = new ResizeObserver(() => draw());
  ro.observe(cv1);
  setPlay();
  update();
  raf = requestAnimationFrame(tick);
  const cleanup = () => { cancelAnimationFrame(raf); io.disconnect(); obs.disconnect(); ro.disconnect(); };
  el._ccCleanup = cleanup;
  return cleanup;
}

export default { render, cycle, pathPoint };
