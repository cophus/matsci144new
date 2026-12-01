// hero.js
// AnyWidget: landing-page hero for MATSCI 144. Four rolling hills in the
// palette of the splash painting, one per module, each carrying that module's
// technology: a direct air capture unit that sends CO2 to a storage tank, a
// fuel cell stack lighting a lamp, a geothermal cooling tower and turbine,
// and a lithium-ion battery cell. Each hill and its title link to the first
// page of the module. Below 540 px the strip splits into two rows of two.
// Animated; pauses off-screen, and holds the first frame as a still when the
// reader prefers reduced motion.
//
//   :::{anywidget} ./widgets/hero.js
//   :::
//
// Links are relative to the landing page. Another site can embed the hero by
// passing the course URL as "base" in the widget's JSON config.

const MODS = [
  { n: 1, title: "CO₂ and entropy", href: "modules/entropy/co2-problem" },
  { n: 2, title: "Fuel cells and chemical equilibria", href: "modules/fuel-cells/fuel-cells" },
  { n: 3, title: "Geothermal energy and heat engines", href: "modules/heat-engines/carnot-cycle" },
  { n: 4, title: "Batteries and solid phase transformations", href: "modules/batteries/energy-storage" },
];

// colors sampled from the splash painting (assets/images/plant01.jpg)
const PALETTE = {
  light: { lav: "#b7a3d8", rose: "#e79fb3", peach: "#f0bf98", gold: "#efd093", orange: "#d98a58",
    cream: "#f8ece2", plum: "#6b5677", lake: "#98a1d3", label: "#6b5677" },
  dark: { lav: "#b9a3e6", rose: "#f0a0b8", peach: "#f5c39c", gold: "#f3d595", orange: "#e8945f",
    cream: "#f3e6dc", plum: "#e6d8f0", lake: "#9ea6e0", label: "#d9cbe8" },
};
const INK = "#6b5677";   // strokes on the cream machines, the same in both themes

const HD = 216;          // design height of a strip, px at scale 1
const SW = 180;          // design width of one hill, px at scale 1
const T_STILL = 0.65;    // s; the first frame, chosen to work as a still
const MOBILE = 540;      // px; below this width the strip splits into two rows

// hills per row, and the drawing scale for a hill sw px wide on screen
const cols = w => (w < MOBILE ? 2 : 4);
const scale = sw => Math.min(1.1, Math.max(0.62, sw / SW));

// Top edge of the foreground hills at x, for a row wd design px wide with n
// hills. Flat-topped bumps (exp(-d^4)) give each machine a level seat; xo
// shifts the ripple so the second row on a phone is not a copy of the first.
function hillY(x, wd, n, xo = 0) {
  const sw = wd / n;
  let y = HD - 18;
  for (let i = 0; i < n; i++) {
    const d = (x - (i + 0.5) * sw) / (sw * 0.472);
    y = Math.min(y, HD - 18 - 84 * Math.exp(-d * d * d * d));
  }
  return y + 3 * Math.sin((x + xo) / 17);
}
// where a machine sits: its hill's crest, sunk 9 px into the foliage
const seat = (j, wd, n, xo = 0) => hillY((j + 0.5) * wd / n, wd, n, xo) + 9;

function rgb(h) { const v = parseInt(h.slice(1), 16); return [v >> 16, (v >> 8) & 255, v & 255]; }
function hexA(h, a) { const [r, g, b] = rgb(h); return `rgba(${r},${g},${b},${a})`; }
function mix(h1, h2, f) {
  const a = rgb(h1), b = rgb(h2);
  return "#" + a.map((v, i) => Math.round(v + (b[i] - v) * f).toString(16).padStart(2, "0")).join("");
}
// lavender to rose to peach to orange, left to right, like the splash sky
function ramp(p, f) {
  const s = [p.lav, p.rose, p.peach, p.orange], x = Math.min(2.9999, Math.max(0, f * 3)), i = Math.floor(x);
  return mix(s[i], s[i + 1], x - i);
}

// fixed-seed foliage speckle, so every render and every reload match
const SPECK = (() => {
  let s = 7;
  const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647;
  return Array.from({ length: 420 }, () => [rnd(), rnd(), rnd()]);
})();

function rr(g, x, y, w, h, r) {
  g.beginPath();
  if (g.roundRect) g.roundRect(x, y, w, h, r); else g.rect(x, y, w, h);
  g.fill();
}
function dot(g, x, y, r) { g.beginPath(); g.arc(x, y, r, 0, 6.2832); g.fill(); }

// One machine, centered at cx with its base at y0, at time t (s). ground(x)
// is the seat height at x, for the parts that stand apart on the slope.
function drawScene(g, i, cx, y0, t, p, ground = () => y0) {
  const cream = p.cream, shade = hexA(INK, 0.18);
  if (i === 0) {
    // direct air capture: air (blue) with CO2 (rose) drawn in by two fans;
    // the CO2 is piped to a storage tank
    const bx = cx - 40, by = y0 - 54, px = cx + 47, yt = Math.max(y0, ground(px));
    for (let k = 0; k < 14; k++) {
      const u = (t * 0.18 + k / 14) % 1, co2 = k % 4 === 0;
      g.fillStyle = hexA(co2 ? p.rose : p.lake, Math.min(1, (1 - u) * 3));
      dot(g, bx - 46 + u * 46, by + 6 + ((k * 23) % 40), co2 ? 3.6 : 2.8);
    }
    g.fillStyle = cream; rr(g, bx, by, 62, 50, 4);
    g.fillStyle = shade; rr(g, bx, by + 40, 62, 10, 3);
    for (let j = 0; j < 2; j++) {
      const fx = bx + 17 + j * 28, fy = by + 20;
      g.fillStyle = hexA(p.lake, 0.45); dot(g, fx, fy, 11);
      g.strokeStyle = hexA(INK, 0.6); g.lineWidth = 2;
      for (let b = 0; b < 3; b++) {
        const a = t * 3 + b * 2.0944;
        g.beginPath(); g.moveTo(fx, fy); g.lineTo(fx + 9 * Math.cos(a), fy + 9 * Math.sin(a)); g.stroke();
      }
    }
    g.strokeStyle = cream; g.lineWidth = 4; g.lineJoin = "round";
    g.beginPath(); g.moveTo(bx + 62, by + 10); g.lineTo(px, by + 10); g.lineTo(px, yt - 40); g.stroke();
    g.fillStyle = cream; rr(g, px - 13, yt - 40, 26, 36, 9);
    g.fillStyle = shade; rr(g, px - 13, yt - 12, 26, 8, 3);
    const run = px - bx - 62, drop = yt - 40 - by - 10;
    for (let k = 0; k < 3; k++) {
      const d = ((t * 0.35 + k / 3) % 1) * (run + drop);
      g.fillStyle = p.rose;
      dot(g, d < run ? bx + 62 + d : px, d < run ? by + 10 : by + 10 + d - run, 3.2);
    }
  } else if (i === 1) {
    // fuel cell: fuel (blue) enters the anode, oxygen (rose) the cathode;
    // electrons run through the wire from anode to cathode and light the lamp
    const x0 = cx - 30, h = 50, yb = y0 - h - 4, ly = yb - 26;
    for (let k = 0; k < 6; k++) {
      const u = (t * 0.3 + k / 6) % 1, yy = yb + 8 + (k % 3) * 15;
      g.fillStyle = hexA(p.lake, 0.95 * (1 - u)); dot(g, x0 - 26 + u * 24, yy, 3.4);
      g.fillStyle = hexA(p.rose, 0.95 * (1 - u)); dot(g, x0 + 86 - u * 24, yy, 3.4);
    }
    [p.lake, cream, p.rose].forEach((c, j) => { g.fillStyle = c; rr(g, x0 + j * 20, yb, 18, h, 3); });
    g.fillStyle = shade; rr(g, x0 - 4, y0 - 8, 68, 6, 3);
    g.strokeStyle = hexA(p.plum, 0.6); g.lineWidth = 1.6; g.lineJoin = "round";
    g.beginPath(); g.moveTo(x0 + 9, yb); g.lineTo(x0 + 9, ly); g.lineTo(x0 + 49, ly); g.lineTo(x0 + 49, yb); g.stroke();
    const glow = 0.65 + 0.35 * Math.sin(t * 2.4);
    const lg = g.createRadialGradient(cx - 1, ly, 2, cx - 1, ly, 22);
    lg.addColorStop(0, hexA(p.gold, 0.8 * glow)); lg.addColorStop(1, hexA(p.gold, 0));
    g.fillStyle = lg; dot(g, cx - 1, ly, 22);
    g.fillStyle = p.gold; dot(g, cx - 1, ly, 5.5);
    g.fillStyle = hexA(p.plum, 0.8);
    for (let k = 0; k < 4; k++) {
      const d = ((t * 0.45 + k / 4) % 1) * 92;
      dot(g, d < 26 ? x0 + 9 : d < 66 ? x0 + 9 + d - 26 : x0 + 49, d < 26 ? yb - d : d < 66 ? ly : ly + d - 66, 2);
    }
  } else if (i === 2) {
    // geothermal plant: a cooling tower with its plume, and a turbine
    const tx = cx - 26, tb = y0 - 4, tt = y0 - 62, tm = (tb + tt) / 2;
    // oldest puffs first, so the fresh opaque ones sit in front; on the dark
    // page a slow fade turns the plume gray, like smoke, so the puffs there
    // stay opaque longer and fade over the top 45% of the rise
    const puffs = Array.from({ length: 8 }, (_, k) => [(t * 0.1 + k / 8) % 1, k]).sort((a, b) => b[0] - a[0]);
    for (const [u, k] of puffs) {
      g.fillStyle = hexA(cream, p === PALETTE.dark ? 0.92 * Math.min(1, (1 - u) / 0.45) : 0.9 * (1 - u));
      dot(g, tx + 3 * Math.sin(k) + 14 * u, tt - 4 - u * 37, 7 + 12 * u);
    }
    g.fillStyle = cream; g.beginPath();
    g.moveTo(tx - 20, tb); g.quadraticCurveTo(tx - 9, tm, tx - 13, tt);
    g.lineTo(tx + 13, tt); g.quadraticCurveTo(tx + 9, tm, tx + 20, tb); g.fill();
    g.fillStyle = shade; g.beginPath();
    g.moveTo(tx + 4, tb); g.quadraticCurveTo(tx + 10, tm, tx + 7, tt);
    g.lineTo(tx + 13, tt); g.quadraticCurveTo(tx + 9, tm, tx + 20, tb); g.fill();
    const wx = cx + 28, wy = Math.max(y0, ground(wx)) - 30;
    g.fillStyle = cream; rr(g, wx - 22, wy, 44, 26, 4);
    g.fillStyle = hexA(p.orange, 0.4); dot(g, wx, wy, 17);
    g.strokeStyle = hexA(INK, 0.65); g.lineWidth = 2.2;
    for (let b = 0; b < 6; b++) {
      const a = t * 2.2 + b * 1.0472;
      g.beginPath(); g.moveTo(wx, wy); g.lineTo(wx + 14 * Math.cos(a), wy + 14 * Math.sin(a)); g.stroke();
    }
    g.fillStyle = hexA(INK, 0.65); dot(g, wx, wy, 3);
  } else {
    // lithium-ion cell: lithium (gold) shuttles between the layered
    // electrodes as the cell charges and discharges
    const bw = 96, bh = 52, bx = cx - bw / 2 - 3, by = y0 - bh - 6;
    g.fillStyle = cream; rr(g, bx, by, bw, bh, 8); rr(g, bx + bw, by + 18, 6, 16, 2);
    g.fillStyle = shade; rr(g, bx, by + bh - 9, bw, 9, 4);
    const fill = 0.5 + 0.42 * Math.sin(t * 0.55), toLeft = Math.cos(t * 0.55) > 0;
    for (let r = 0; r < 4; r++) {
      const yy = by + 9 + r * 9;
      g.fillStyle = hexA(INK, 0.35); g.fillRect(bx + 8, yy, 30, 2); g.fillRect(bx + 58, yy, 30, 2);
      g.fillStyle = p.gold;
      for (let c = 0; c < 6; c++) dot(g, ((c + r * 0.5) / 6 < fill ? bx + 11 : bx + 61) + c * 5, yy + 5, 2.1);
    }
    g.fillStyle = hexA(p.gold, 0.9);
    for (let k = 0; k < 2; k++) {
      const u = (t * 0.6 + k / 2) % 1;
      dot(g, toLeft ? bx + 54 - u * 12 : bx + 42 + u * 12, by + 15 + k * 18, 2.3);
    }
  }
}

// One strip: n hills across wd design px, holding modules ids, for row r.
function drawRow(g, wd, n, r, ids, t, p, isDark, hov = []) {
  const xo = r * wd, a = r * n / 4, b = (r + 1) * n / 4;
  // far ridge
  g.fillStyle = hexA(p.lake, isDark ? 0.25 : 0.32);
  g.beginPath(); g.moveTo(0, HD);
  for (let x = 0; x <= wd + 3; x += 3) {
    const X = x + xo;
    g.lineTo(x, 84 - 30 * Math.abs(Math.sin(X / 150 + 0.4)) - 8 * Math.sin(X / 41));
  }
  g.lineTo(wd, HD); g.closePath(); g.fill();
  // middle ridge
  const gm = g.createLinearGradient(0, 0, wd, 0);
  gm.addColorStop(0, hexA(mix(p.rose, p.peach, a), 0.45)); gm.addColorStop(1, hexA(mix(p.rose, p.peach, b), 0.5));
  g.fillStyle = gm; g.beginPath(); g.moveTo(0, HD);
  for (let x = 0; x <= wd + 3; x += 3) {
    const X = x + xo;
    g.lineTo(x, 142 - 12 * Math.sin(X / 95 + 2) - 5 * Math.sin(X / 33));
  }
  g.lineTo(wd, HD); g.closePath(); g.fill();
  // foreground hills
  const gf = g.createLinearGradient(0, 0, wd, 0);
  for (let s = 0; s <= 4; s++) gf.addColorStop(s / 4, ramp(p, a + (b - a) * s / 4));
  g.fillStyle = gf; g.beginPath(); g.moveTo(0, HD);
  for (let x = 0; x <= wd + 2; x += 2) g.lineTo(x, hillY(x, wd, n, xo));
  g.lineTo(wd, HD); g.closePath(); g.fill();
  // foliage speckle
  const per = 105 * n;
  for (let k = r * per; k < (r + 1) * per; k++) {
    const [u, v, s] = SPECK[k % SPECK.length], x = u * wd, top = hillY(x, wd, n, xo);
    g.fillStyle = s < 0.5 ? hexA(p.orange, 0.22) : hexA(p.cream, 0.28);
    dot(g, x, top + 4 + v * (HD - top - 4), 1 + 2.2 * s);
  }
  // machines, with a soft glow behind the one under the pointer
  const sw = wd / n;
  ids.forEach((i, j) => {
    const cx = (j + 0.5) * sw, y0 = seat(j, wd, n, xo), h = hov[i] || 0;
    if (h > 0.005) {
      const hg = g.createRadialGradient(cx, y0 - 30, 4, cx, y0 - 30, 88);
      hg.addColorStop(0, hexA(isDark ? p.gold : p.cream, (isDark ? 0.3 : 0.75) * h));
      hg.addColorStop(1, hexA(isDark ? p.gold : p.cream, 0));
      g.fillStyle = hg; dot(g, cx, y0 - 30, 88);
    }
    drawScene(g, i, cx, y0, t, p, x => hillY(x, wd, n, xo) + 9);
  });
}

// An href for module path. On the course site the landing page lists every
// module, so the link it already renders (with the deployment's base path)
// is reused; otherwise the path is taken relative to the page, after base.
function resolveHref(path, base = "", doc = typeof document !== "undefined" ? document : null) {
  if (base) return base.replace(/\/?$/, "/") + path;
  if (doc) {
    for (const a of doc.querySelectorAll("a[href]")) {
      const h = a.getAttribute("href").replace(/\.md$/, "").replace(/[?#].*$/, "").replace(/\/$/, "");
      if (h === path || h.endsWith("/" + path)) return a.href.replace(/\.md$/, "");
    }
  }
  return path;
}

function render({ model, el }) {
  const prev = el._heroState;
  if (el._heroCleanup) el._heroCleanup();
  el.replaceChildren();
  const st = prev || { t: T_STILL };
  el._heroState = st;

  const uid = "hero" + Math.random().toString(36).slice(2, 8);
  const style = document.createElement("style");
  style.textContent = `
.${uid} { display:block; margin:8px 0 30px 0; font-family:system-ui,sans-serif;
  --h-label:${PALETTE.light.label}; --h-acc:rgb(204,0,0); }
.${uid}.h-dark { --h-label:${PALETTE.dark.label}; --h-acc:rgb(255,63,63); }
.${uid} .h-row { position:relative; }
.${uid} .h-row + .h-row { margin-top:16px; }
.${uid} canvas { position:absolute; left:0; top:0; width:100%; display:block;
  border-radius:0 0 10px 10px; pointer-events:none; }
.${uid} .h-grid { position:relative; display:grid; }
.${uid} a { display:block; text-decoration:none; color:var(--h-label); border-radius:10px;
  outline:none; -webkit-tap-highlight-color:transparent; }
.${uid} a:focus-visible { box-shadow:0 0 0 2px var(--h-acc); }
.${uid} .h-sp { display:block; }
.${uid} .h-lab { display:block; text-align:center; padding:7px 6px 2px 6px;
  font-size:13.5px; font-weight:600; line-height:1.3; }
.${uid} .h-num { display:block; font-size:11.5px; font-weight:700; letter-spacing:0.08em;
  text-transform:uppercase; opacity:0.7; }
.${uid} a:hover .h-t, .${uid} a:focus-visible .h-t { color:var(--h-acc);
  text-decoration:underline; text-underline-offset:3px; }
`;
  const root = document.createElement("div");
  root.className = uid;
  root.setAttribute("role", "navigation");
  root.setAttribute("aria-label", "Course modules");
  el.appendChild(style);
  el.appendChild(root);

  const base = (model && typeof model.get === "function" && model.get("base")) || "";
  const hrefs = MODS.map(m => resolveHref(m.href, base));

  const dark = () => document.documentElement.classList.contains("dark");
  let isD = dark();
  const still = typeof matchMedia === "function" ? matchMedia("(prefers-reduced-motion: reduce)") : { matches: false };
  const hov = [0, 0, 0, 0], hovT = [0, 0, 0, 0];

  let n = 0, rows = [];
  function build() {
    const w = root.clientWidth || el.clientWidth || 720;
    const nn = cols(w);
    if (nn === n && rows.length) return;
    n = nn; rows = [];
    root.replaceChildren();
    for (let r = 0; r < 4 / n; r++) {
      const row = document.createElement("div"); row.className = "h-row";
      const cv = document.createElement("canvas"); cv.setAttribute("aria-hidden", "true");
      const grid = document.createElement("div"); grid.className = "h-grid";
      grid.style.gridTemplateColumns = `repeat(${n}, minmax(0, 1fr))`;
      const ids = [], sps = [];
      for (let j = 0; j < n; j++) {
        const i = r * n + j, m = MODS[i];
        ids.push(i);
        const a = document.createElement("a");
        a.href = hrefs[i];
        a.setAttribute("aria-label", `Module ${m.n}: ${m.title}`);
        a.innerHTML = `<span class="h-sp"></span><span class="h-lab"><span class="h-num">Module ${m.n}</span>` +
          `<span class="h-t">${m.title}</span></span>`;
        const on = v => () => { hovT[i] = v; if (still.matches) { hov[i] = v; draw(); } };
        a.addEventListener("pointerenter", on(1)); a.addEventListener("pointerleave", on(0));
        a.addEventListener("focus", on(1)); a.addEventListener("blur", on(0));
        sps.push(a.firstChild);
        grid.appendChild(a);
      }
      row.append(cv, grid);
      root.appendChild(row);
      rows.push({ cv, grid, ids, sps, r, w: 0, k: 1, Hc: HD });
    }
  }
  function layout() {
    build();
    for (const row of rows) {
      const w = row.grid.clientWidth || root.clientWidth || 720;
      const k = scale(w / n), Hc = Math.round(HD * k), dpr = window.devicePixelRatio || 1;
      Object.assign(row, { w, k, Hc });
      row.cv.width = Math.round(w * dpr); row.cv.height = Math.round(Hc * dpr);
      row.cv.style.height = Hc + "px";
      for (const s of row.sps) s.style.height = Hc + "px";
    }
    draw();
  }
  function draw() {
    root.classList.toggle("h-dark", isD);
    const p = isD ? PALETTE.dark : PALETTE.light, dpr = window.devicePixelRatio || 1;
    for (const row of rows) {
      const g = row.cv.getContext("2d");
      g.setTransform(dpr * row.k, 0, 0, dpr * row.k, 0, 0);
      g.clearRect(0, 0, row.w / row.k, HD);
      drawRow(g, row.w / row.k, n, row.r, row.ids, st.t, p, isD, hov);
    }
  }

  const obs = new MutationObserver(() => { isD = dark(); draw(); });
  obs.observe(document.documentElement, { attributes: true, attributeFilter: ["class"] });
  const ro = new ResizeObserver(() => layout());
  ro.observe(root);
  let visible = true;
  const io = new IntersectionObserver(es => { visible = es[es.length - 1].isIntersecting; }, { rootMargin: "40px" });
  io.observe(root);

  let raf = 0, last = 0;
  function tick(now) {
    const dt = last ? Math.min(0.05, (now - last) / 1000) : 0;
    last = now;
    // the observer can miss a theme switch, so the loop checks it too
    let moved = dark() !== isD;
    if (moved) isD = !isD;
    for (let i = 0; i < 4; i++) {
      if (hov[i] === hovT[i]) continue;
      const d = hovT[i] - hov[i];
      hov[i] = Math.abs(d) < 0.02 ? hovT[i] : hov[i] + d * Math.min(1, dt * 9);
      moved = true;
    }
    if (visible && !still.matches) { st.t += dt; draw(); }
    else if (moved) draw();
    raf = requestAnimationFrame(tick);
  }
  layout();
  raf = requestAnimationFrame(tick);

  const cleanup = () => { cancelAnimationFrame(raf); io.disconnect(); obs.disconnect(); ro.disconnect(); };
  el._heroCleanup = cleanup;
  return cleanup;
}

export default { render, MODS, PALETTE, HD, SW, T_STILL, MOBILE, cols, scale, hillY, seat,
  drawScene, drawRow, resolveHref, mix, ramp };
