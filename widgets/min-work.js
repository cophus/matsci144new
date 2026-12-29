// min-work.js
// AnyWidget: minimum work to capture CO2 from a gas mixture. Ideal-gas
// mixing entropy of three streams (source, CO2 product, lean exhaust) at
// constant temperature and total pressure. Sliders: CO2 fraction of the
// source (log scale), capture fraction, product purity, and temperature.
// Sign convention, as on the reader's conventions page: the minimum work
// W_min = Delta G of a separation is quoted as a work input, W_in = -W with W
// the work done by the gas, so W_min > 0. The real process takes
// W_in = W_min / eta_II.
// Static widget (redraws on input). Drag along the plot to move the source.
//
//   :::{anywidget} ../../widgets/min-work.js
//   :::

const R = 8.314462618;     // J/(mol K)
const M_CO2 = 44.009e-3;   // kg/mol

// g(x) = x ln x + (1 - x) ln(1 - x), so the mixing entropy of n moles of a
// binary ideal-gas mixture is -n R g(x). g(0) = g(1) = 0.
function g(x) {
  let s = 0;
  if (x > 0) s += x * Math.log(x);
  if (x < 1) s += (1 - x) * Math.log(1 - x);
  return s;
}

// One mole of source gas with CO2 mole fraction xF is split into a product
// holding a fraction f of the CO2 at purity yP, and a lean stream holding
// the rest. Returns flows per mole of source, and the minimum work input
//   W_min = Delta G = -T Delta S = R T [ nP g(yP) + nD g(xD) - g(xF) ]
// in J per mole of source, which is positive. perCO2 is W_min per mole of
// CO2 captured. Returns null when yP < xF (the product would be leaner than
// the source).
function separation(xF, f, yP, T) {
  if (!(xF > 0 && xF < 1) || !(f > 0 && f <= 1) || !(yP > 0 && yP <= 1)) return null;
  if (yP < xF) return null;
  const nCO2 = f * xF;               // mol CO2 captured
  const nP = nCO2 / yP;              // mol product
  const nD = 1 - nP;                 // mol lean stream
  const xD = nD > 0 ? (1 - f) * xF / nD : 0;
  const Wmin = R * T * (nP * g(yP) + nD * g(xD) - g(xF));
  return { nCO2, nP, nD, xD, Wmin, perCO2: Wmin / nCO2 };
}

// CO2 mole fractions of each source, from the table on the reader's CO2
// problem page (IPCC special report on carbon capture): air about 420 ppm,
// natural gas combined cycle flue gas 3 to 4%, coal flue gas 12 to 15%.
// The presets are the values used in the reader's worked examples.
const SOURCES = [
  { key: "air", name: "air", btn: "air, 420 ppm", lo: 4.2e-4, hi: 4.2e-4, x: 4.2e-4 },
  { key: "gas", name: "natural gas", btn: "natural gas flue gas, 4%", lo: 0.03, hi: 0.04, x: 0.04 },
  { key: "coal", name: "coal", btn: "coal flue gas, 13%", lo: 0.12, hi: 0.15, x: 0.13 },
];
// work axis tops, stepped so the axis does not move while dragging
const YTOPS = [35, 50, 70, 100, 150, 200, 300, 500, 700];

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

function fmtFrac(x) {
  if (x <= 0) return "0 ppm";
  if (x < 0.01) return (x * 1e6).toPrecision(x * 1e6 < 10 ? 2 : 3).replace(/\.0+$/, "") + " ppm";
  const p = x * 100;
  return (p < 10 ? p.toFixed(2) : p.toFixed(1)) + "%";
}
function fmtMol(n) {
  if (n >= 100) return Math.round(n).toLocaleString("en-US");
  return n.toPrecision(3);
}

function render({ model, el }) {
  // render() may run again on the same el (theme toggles); keep the inputs
  const prev = el._mwState;
  if (el._mwCleanup) el._mwCleanup();
  el.replaceChildren();
  const uid = "mw" + Math.random().toString(36).slice(2, 8);
  const style = document.createElement("style");
  style.textContent = `
.${uid} { --w-panel:#fff; --w-fg:#1a1a1a; --w-muted:#777; --w-border:#d8d5d0;
  --w-accent:rgb(204,0,0); font-family:system-ui,sans-serif; color:var(--w-fg);
  display:block; margin-bottom:30px; font-size:13px; }
.${uid}.w-dark { --w-panel:#221f1e; --w-fg:#eee; --w-muted:#999; --w-border:#3a3735;
  --w-accent:rgb(255,63,63); }
.${uid} .w-wrap { display:flex; gap:12px; flex-wrap:wrap; }
.${uid} canvas { background:var(--w-panel); border:1px solid var(--w-border);
  border-radius:8px; display:block; width:100%; }
.${uid} .w-plot { flex:1.5 1 320px; min-width:280px; }
.${uid} .w-plot canvas { cursor:ew-resize; touch-action:none; }
.${uid} .w-side { flex:1 1 220px; min-width:210px; display:flex; flex-direction:column;
  gap:7px; color:var(--w-muted); }
.${uid} .w-side label { display:block; }
.${uid} .w-side label b { color:var(--w-fg); font-variant-numeric:tabular-nums; font-weight:600; }
.${uid} .w-btns { display:flex; gap:5px; flex-wrap:wrap; }
.${uid} button { font:inherit; font-size:12.5px; padding:3px 9px; border-radius:5px; cursor:pointer;
  background:var(--w-panel); color:var(--w-fg); border:1px solid var(--w-border); }
.${uid} button.on { border-color:var(--w-accent); color:var(--w-accent); }
.${uid} .w-box { background:var(--w-panel); border:1px solid var(--w-border); border-radius:6px;
  padding:7px 10px; line-height:1.65; }
.${uid} .w-box b { color:var(--w-fg); font-variant-numeric:tabular-nums; font-weight:600; }
.${uid} .w-big { font-size:17px; color:var(--w-accent) !important; }
.${uid} .w-note { font-size:12px; line-height:1.45; }
.${uid} input[type=range] { width:100%; accent-color:var(--w-accent); margin:2px 0 0 0; }
.${uid} .w-flow { margin-top:12px; }
`;
  const root = document.createElement("div");
  root.className = uid;
  root.innerHTML = `
<div class="w-wrap">
  <div class="w-plot"><canvas class="w-cv" height="330"></canvas></div>
  <div class="w-side">
    <div class="w-btns"></div>
    <label>CO<sub>2</sub> in the source <b class="w-xv"></b>
      <input class="w-x" type="range" min="-4" max="-0.005" step="0.005"></label>
    <label>capture fraction <b class="w-fv"></b>
      <input class="w-f" type="range" min="0.05" max="1" step="0.01"></label>
    <label>product purity <b class="w-yv"></b>
      <input class="w-y" type="range" min="0.5" max="1" step="0.005"></label>
    <label>temperature <b class="w-tv"></b>
      <input class="w-t" type="range" min="250" max="400" step="1"></label>
    <label>second-law efficiency of the process η<sub>II</sub> <b class="w-ev"></b>
      <input class="w-e" type="range" min="0.05" max="1" step="0.01"></label>
    <div class="w-box">
      minimum work W<sub>min</sub> <b class="w-w w-big"></b><br>
      per tonne of CO<sub>2</sub> <b class="w-wk"></b><br>
      work input W<sub>in</sub> = W<sub>min</sub>/η<sub>II</sub> <b class="w-wa"></b><br>
      CO<sub>2</sub> left in the lean stream <b class="w-xd"></b>
    </div>
    <div class="w-note">W<sub>min</sub> = ΔG is quoted as a work input, so it is positive.</div>
  </div>
</div>
<canvas class="w-flow" height="112"></canvas>`;
  el.appendChild(style);
  el.appendChild(root);
  const cap = document.createElement("div");
  cap.style.cssText = "margin:10px 2px 0 2px; font-size:13.5px; line-height:1.5; color:var(--w-muted);";
  cap.innerHTML = "<b style='color:var(--w-fg)'>Minimum work to capture CO<sub>2</sub>.</b> " +
    "Reversible work per mole of captured CO<sub>2</sub> for ideal gases at constant temperature and 1 atm. " +
    "Dashed gray: full separation into pure CO<sub>2</sub>. Red: the chosen capture fraction and purity. Dotted red: the work of a real process with second-law efficiency η<sub>II</sub>. " +
    "Blue: CO<sub>2</sub> fractions of air, natural gas flue gas, and coal flue gas. The flow diagram counts moles per mole of CO<sub>2</sub> captured.";
  root.appendChild(cap);

  const cv = root.querySelector(".w-cv");
  const flow = root.querySelector(".w-flow");
  const inX = root.querySelector(".w-x"), inF = root.querySelector(".w-f");
  const inY = root.querySelector(".w-y"), inT = root.querySelector(".w-t"), inE = root.querySelector(".w-e");
  const btnBox = root.querySelector(".w-btns");

  const st = prev || { lx: Math.log10(4.2e-4), f: 1, y: 1, T: 298.15, eta: 1 };
  el._mwState = st;
  inX.value = st.lx; inF.value = st.f; inY.value = st.y; inT.value = st.T; inE.value = st.eta;

  const btns = SOURCES.map(s => {
    const b = document.createElement("button");
    b.textContent = s.btn;
    b.onclick = () => { st.lx = Math.log10(s.x); inX.value = st.lx; draw(); };
    btnBox.appendChild(b);
    return [s, b];
  });

  const dark = () => document.documentElement.classList.contains("dark");
  function syncTheme() { root.classList.toggle("w-dark", dark()); draw(); }
  const obs = new MutationObserver(syncTheme);
  obs.observe(document.documentElement, { attributes: true, attributeFilter: ["class"] });

  // plot geometry, shared by draw() and the pointer handler
  const LX0 = -4, LX1 = 0;
  let YMAX = 35;
  const geo = { mL: 52, mR: 14, mT: 30, mB: 42, w: 400, h: 330 };
  const X = lx => geo.mL + (lx - LX0) / (LX1 - LX0) * (geo.w - geo.mL - geo.mR);
  const Y = v => geo.mT + (1 - v / YMAX) * (geo.h - geo.mT - geo.mB);

  function draw() {
    const xF = Math.pow(10, st.lx), f = st.f, yP = st.y, T = st.T, eta = st.eta;
    YMAX = YTOPS.find(t => t >= 33 / eta) || YTOPS[YTOPS.length - 1];
    const yStep = YMAX <= 50 ? 5 : YMAX <= 100 ? 10 : YMAX <= 200 ? 25 : 100;
    const isD = dark();
    const acc = isD ? "rgb(255,63,63)" : "rgb(204,0,0)";
    const fg = isD ? "#ddd" : "#333", mut = isD ? "#999" : "#777";
    const grid = isD ? "#333" : "#eee", panel = isD ? "#221f1e" : "#fff";
    const blue = isD ? "rgba(90,160,255," : "rgba(40,110,200,";
    const dpr = window.devicePixelRatio || 1;

    // ---------- main plot ----------
    const w = cv.clientWidth || 400, h = 330;
    geo.w = w; geo.h = h;
    cv.width = w * dpr; cv.height = h * dpr;
    const q = cv.getContext("2d");
    q.setTransform(dpr, 0, 0, dpr, 0, 0);
    q.clearRect(0, 0, w, h);
    const { mL, mR, mT, mB } = geo;
    // source bands
    for (const s of SOURCES) {
      q.fillStyle = blue + (isD ? "0.22)" : "0.14)");
      const a = X(Math.log10(s.lo)), b = X(Math.log10(s.hi));
      q.fillRect(a, mT, Math.max(2, b - a), h - mT - mB);
    }
    // grid
    q.strokeStyle = grid; q.lineWidth = 1;
    for (let e = -4; e <= 0; e++) {
      q.beginPath(); q.moveTo(X(e), mT); q.lineTo(X(e), h - mB); q.stroke();
    }
    for (let v = 0; v <= YMAX; v += yStep) {
      q.beginPath(); q.moveTo(mL, Y(v)); q.lineTo(w - mR, Y(v)); q.stroke();
    }
    // full separation reference (dashed gray)
    q.strokeStyle = isD ? "#888" : "#999"; q.lineWidth = 1.6; q.setLineDash([5, 4]);
    q.beginPath();
    let first = true;
    for (let lx = LX0; lx <= -0.0005; lx += 0.01) {
      const r = separation(Math.pow(10, lx), 1, 1, T);
      const yy = Y(Math.min(YMAX, r.perCO2 / 1000));
      first ? q.moveTo(X(lx), yy) : q.lineTo(X(lx), yy); first = false;
    }
    q.lineTo(X(0), Y(0));
    q.stroke(); q.setLineDash([]);
    // chosen capture fraction and purity (red), defined for xF <= yP
    const lyP = Math.log10(yP);
    q.strokeStyle = acc; q.lineWidth = 2.2;
    q.beginPath(); first = true;
    for (let lx = LX0; lx < lyP; lx += 0.01) {
      const r = separation(Math.pow(10, lx), f, yP, T);
      if (!r) break;
      const yy = Y(Math.min(YMAX, r.perCO2 / 1000));
      first ? q.moveTo(X(lx), yy) : q.lineTo(X(lx), yy); first = false;
    }
    if (!first) q.lineTo(X(lyP), Y(0));
    q.stroke();
    // a real process at second-law efficiency eta (dotted red)
    if (eta < 1) {
      q.lineWidth = 2; q.setLineDash([2, 3]);
      q.beginPath(); first = true;
      for (let lx = LX0; lx < lyP; lx += 0.01) {
        const r = separation(Math.pow(10, lx), f, yP, T);
        if (!r) break;
        const yy = Y(Math.min(YMAX, r.perCO2 / 1000 / eta));
        first ? q.moveTo(X(lx), yy) : q.lineTo(X(lx), yy); first = false;
      }
      if (!first) q.lineTo(X(lyP), Y(0));
      q.stroke(); q.setLineDash([]);
    }
    // labels on panel-coloured pads
    q.font = "12px system-ui";
    const pad = (txt, x, y, col) => {
      const tw = q.measureText(txt).width;
      q.fillStyle = panel; q.fillRect(x - 2, y - 10, tw + 4, 13);
      q.fillStyle = col; q.fillText(txt, x, y);
    };
    // source labels above the bands, staggered so neighbours do not collide
    SOURCES.forEach((s, i) => {
      const xc = X(Math.log10(Math.sqrt(s.lo * s.hi)));
      const tw = q.measureText(s.name).width;
      const tx = Math.min(w - mR - tw - 2, Math.max(mL + 2, xc - tw / 2));
      pad(s.name, tx, i % 2 ? mT - 4 : mT - 16, blue + "1)");
    });
    q.fillStyle = mut;
    const tick = ["0.01%", "0.1%", "1%", "10%", "100%"];
    q.textAlign = "center";
    for (let e = -4; e <= 0; e++) {
      const tx = Math.min(w - mR - 16, Math.max(mL + 20, X(e)));
      q.fillText(tick[e + 4], tx, h - mB + 15);
    }
    rich(q, "CO_2 mole fraction in the source", mL + (w - mL - mR) / 2, h - 7);
    q.textAlign = "right";
    for (let v = 0; v <= YMAX; v += yStep) q.fillText(String(v), mL - 6, Y(v) + 4);
    // rotated y label
    q.save();
    q.translate(13, mT + (h - mT - mB) / 2); q.rotate(-Math.PI / 2);
    q.textAlign = "center";
    rich(q, "work input (kJ per mol CO_2)", 0, 0);
    q.restore();
    q.font = "12px system-ui";
    q.textAlign = "left";

    // marker and readouts
    const r = separation(xF, f, yP, T);
    if (r) {
      const v = r.perCO2 / 1000;
      q.fillStyle = acc;
      if (eta < 1) {
        q.strokeStyle = acc; q.lineWidth = 2;
        q.beginPath(); q.arc(X(st.lx), Y(Math.min(YMAX, v / eta)), 5, 0, 6.3); q.stroke();
      }
      q.beginPath(); q.arc(X(st.lx), Y(Math.min(YMAX, v)), 6, 0, 6.3); q.fill();
      root.querySelector(".w-w").innerHTML = (r.perCO2 / 1000).toFixed(1) + " kJ/mol CO<sub>2</sub>";
      root.querySelector(".w-wk").textContent = (r.perCO2 / M_CO2 / 1e6).toFixed(3) + " GJ";
      root.querySelector(".w-wa").textContent = (r.perCO2 / 1000 / eta).toFixed(1) + " kJ/mol, " + (r.perCO2 / M_CO2 / 1e6 / eta).toFixed(2) + " GJ/t";
      root.querySelector(".w-xd").textContent = fmtFrac(r.xD);
    } else {
      root.querySelector(".w-w").textContent = "no separation";
      root.querySelector(".w-wk").textContent = "–";
      root.querySelector(".w-wa").textContent = "–";
      root.querySelector(".w-xd").textContent = "–";
      pad("purity must exceed the source fraction", mL + 10, mT + 18, acc);
    }
    root.querySelector(".w-xv").textContent = fmtFrac(xF);
    root.querySelector(".w-fv").textContent = Math.round(f * 100) + "%";
    root.querySelector(".w-yv").textContent = (yP * 100).toFixed(1) + "%";
    root.querySelector(".w-tv").textContent = (Number.isInteger(T) ? T : T.toFixed(2)) + " K";
    root.querySelector(".w-ev").textContent = eta.toFixed(2);
    for (const [s, b] of btns) b.classList.toggle("on", Math.abs(st.lx - Math.log10(s.x)) < 1e-6);

    // ---------- flow diagram, per mole of CO2 captured ----------
    const fw = flow.clientWidth || 600, fh = 112;
    flow.width = fw * dpr; flow.height = fh * dpr;
    const p = flow.getContext("2d");
    p.setTransform(dpr, 0, 0, dpr, 0, 0);
    p.clearRect(0, 0, fw, fh);
    // layout scales down for narrow screens: source | separator | outputs
    const sepW = Math.max(70, Math.min(120, fw * 0.18));
    const gap = Math.max(22, Math.min(60, fw * 0.08));
    const bw = Math.max(96, Math.min(190, (fw - sepW - 2 * gap - 8) / 2)), bh = 40;
    const fitFont = (txt, room) => {
      p.font = "12px system-ui";
      const fs = Math.max(9, Math.min(12, 12 * room / rich(p, txt, 0, 0, true)));
      p.font = fs.toFixed(1) + "px system-ui";
    };
    const box = (x, y, title, frac, line2) => {
      p.strokeStyle = isD ? "#555" : "#ccc"; p.lineWidth = 1;
      p.strokeRect(x, y, bw, bh);
      // composition bar: red share is the CO2 mole fraction
      p.fillStyle = isD ? "#3a3735" : "#eee"; p.fillRect(x + 6, y + bh - 10, bw - 12, 5);
      if (frac > 0) {
        p.fillStyle = acc; p.fillRect(x + 6, y + bh - 10, Math.max(1, (bw - 12) * frac), 5);
      }
      fitFont(title, bw - 12);
      p.fillStyle = fg; rich(p, title, x + 6, y + 14);
      fitFont(line2, bw - 12);
      p.fillStyle = mut; rich(p, line2, x + 6, y + 27);
      p.font = "12px system-ui";
    };
    const arrow = (x0, y0, x1, y1) => {
      p.strokeStyle = mut; p.fillStyle = mut; p.lineWidth = 1.3;
      p.beginPath(); p.moveTo(x0, y0); p.lineTo(x1, y1); p.stroke();
      const a = Math.atan2(y1 - y0, x1 - x0);
      p.beginPath(); p.moveTo(x1, y1);
      p.lineTo(x1 - 7 * Math.cos(a - 0.4), y1 - 7 * Math.sin(a - 0.4));
      p.lineTo(x1 - 7 * Math.cos(a + 0.4), y1 - 7 * Math.sin(a + 0.4));
      p.fill();
    };
    const sx = 4, ox = fw - bw - 4, sepY = 30, sepH = 52;
    const sepX = (sx + bw + ox) / 2 - sepW / 2;
    if (r) {
      const per = 1 / r.nCO2;   // scale per mole of CO2 captured
      box(sx, sepY + sepH / 2 - bh / 2, "source " + fmtMol(per) + " mol", xF,
        fmtFrac(xF) + " CO_2");
      box(ox, 6, "product " + fmtMol(r.nP * per) + " mol", yP, (yP * 100).toFixed(1) + "% CO_2");
      box(ox, fh - bh - 6, "lean " + fmtMol(r.nD * per) + " mol", r.xD, fmtFrac(r.xD) + " CO_2");
    } else {
      box(sx, sepY + sepH / 2 - bh / 2, "source", xF, fmtFrac(xF) + " CO_2");
    }
    // separator
    p.strokeStyle = acc; p.lineWidth = 1.5;
    p.strokeRect(sepX, sepY, sepW, sepH);
    p.fillStyle = fg; p.textAlign = "center";
    p.fillText("separator", sepX + sepW / 2, sepY + 21);
    p.fillStyle = acc;
    p.fillText(r ? (r.perCO2 / 1000 / eta).toFixed(1) + " kJ in" : "–", sepX + sepW / 2, sepY + 38);
    p.textAlign = "left";
    arrow(sx + bw, sepY + sepH / 2, sepX - 2, sepY + sepH / 2);
    if (r) {
      arrow(sepX + sepW, sepY + 14, ox - 2, 6 + bh / 2);
      arrow(sepX + sepW, sepY + sepH - 14, ox - 2, fh - 6 - bh / 2);
    }
  }

  inX.addEventListener("input", () => { st.lx = +inX.value; draw(); });
  inF.addEventListener("input", () => { st.f = +inF.value; draw(); });
  inY.addEventListener("input", () => { st.y = +inY.value; draw(); });
  inT.addEventListener("input", () => { st.T = +inT.value; draw(); });
  inE.addEventListener("input", () => { st.eta = +inE.value; draw(); });

  // drag along the plot to move the source composition
  let dragging = false;
  const setFromPointer = e => {
    const rect = cv.getBoundingClientRect();
    const px = e.clientX - rect.left;
    const lx = LX0 + (px - geo.mL) / (geo.w - geo.mL - geo.mR) * (LX1 - LX0);
    st.lx = Math.min(+inX.max, Math.max(+inX.min, Math.round(lx / 0.005) * 0.005));
    inX.value = st.lx; draw();
  };
  cv.addEventListener("pointerdown", e => { dragging = true; cv.setPointerCapture(e.pointerId); setFromPointer(e); });
  cv.addEventListener("pointermove", e => { if (dragging) setFromPointer(e); });
  cv.addEventListener("pointerup", () => { dragging = false; });

  const ro = new ResizeObserver(() => draw());
  ro.observe(cv);
  syncTheme();
  const cleanup = () => { obs.disconnect(); ro.disconnect(); };
  el._mwCleanup = cleanup;
  return cleanup;
}

export default { render, separation, g };
