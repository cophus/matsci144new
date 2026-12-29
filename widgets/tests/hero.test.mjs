// Tests for hero.js: module links, layout at phone and desktop widths, hill
// geometry, and that every machine stays inside its own hill and the canvas.
// Run: node --experimental-detect-module widgets/tests/hero.test.mjs
import H from "../hero.js";
import { readFileSync, existsSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const here = dirname(fileURLToPath(import.meta.url)), repo = join(here, "..", "..");
let fails = 0;
const ok = (c, msg) => { if (!c) { fails++; console.log("FAIL", msg); } else console.log("ok  ", msg); };
const { MODS, PALETTE, HD, SW, T_STILL } = H;

// links: each module page exists and the landing page lists it under the same title
const index = readFileSync(join(repo, "index.md"), "utf8");
const plainIndex = index.replace(/\{(?:chem|sub)\}`([^`]*)`/g, "$1");
ok(MODS.length === 4 && MODS.map(m => m.n).join() === "1,2,3,4", "four modules, numbered 1 to 4");
for (const m of MODS) {
  ok(existsSync(join(repo, m.href + ".md")), `${m.href}.md exists`);
  // the landing page may write CO2 with a MyST role ({chem}`CO2`, CO{sub}`2`) or plainly
  const title = m.title.replace(/<sub>(.*?)<\/sub>/g, "$1");
  ok(plainIndex.includes(`${m.n}. [${title}](${m.href}.md)`), `index.md lists module ${m.n} as "${title}" at ${m.href}.md`);
}
const src = readFileSync(join(here, "..", "hero.js"), "utf8");
ok(!/localhost|127\.0\.0\.1/.test(src), "no localhost URL in hero.js");
ok(!src.includes("—"), "no em dash in hero.js");
ok(!/createRadialGradient/.test(src), "no radial glows or glossy highlights in hero.js");
ok(!/shade/.test(src), "no shading bands on the machines");

// link resolution
const R = H.resolveHref;
ok(R("modules/entropy/co2-problem", "https://x.io/c") === "https://x.io/c/modules/entropy/co2-problem", "base without a slash");
ok(R("modules/entropy/co2-problem", "https://x.io/c/") === "https://x.io/c/modules/entropy/co2-problem", "base with a slash");
ok(R("modules/entropy/co2-problem", "", null) === "modules/entropy/co2-problem", "no document: path relative to the landing page");
const fakeDoc = list => ({ querySelectorAll: () => list.map(([attr, href]) => ({ getAttribute: () => attr, href })) });
const site = "https://u.github.io/matsci144new/modules/entropy/co2-problem";
ok(R("modules/entropy/co2-problem", "", fakeDoc([["/matsci144new/outline", "x"], ["/matsci144new/modules/entropy/co2-problem", site]])) === site,
  "reuses the landing page's own link, with the deployment base path");
ok(R("modules/entropy/co2-problem", "", fakeDoc([["modules/entropy/co2-problem.md", site + ".md"]])) === site, "strips .md from a source link");
ok(R("modules/entropy/co2-problem", "", fakeDoc([["/matsci144new/modules/entropy/co2-problem-extra", "x"]])) === "modules/entropy/co2-problem",
  "ignores a link that only shares a prefix");

// layout: two rows of two on a phone, one row of four from 540 px
ok(H.cols(320) === 2 && H.cols(375) === 2 && H.cols(539) === 2, "phones get two hills per row");
ok(H.cols(540) === 4 && H.cols(720) === 4 && H.cols(1000) === 4, "wider screens get four hills in one row");
let minDesign = Infinity, minLabel = Infinity;
for (let w = 280; w <= 1100; w += 1) {
  const n = H.cols(w), sw = w / n;
  minDesign = Math.min(minDesign, sw / H.scale(sw));
  minLabel = Math.min(minLabel, sw);
}
ok(minDesign >= SW - 1e-9, `every hill is at least ${SW} design px wide (min ${minDesign.toFixed(1)})`);
ok(minLabel >= 135, `every title column is at least 135 px wide on screen (min ${minLabel.toFixed(0)})`);
{ let hmax = 0; for (let w = 280; w <= 1400; w++) hmax = Math.max(hmax, Math.round(HD * H.scale(w / H.cols(w))));
  ok(hmax <= 240, `strip is at most 240 px tall at any width (max ${hmax})`); }

// hill geometry
for (const [wd, n] of [[720, 4], [360, 2], [508, 2], [818, 4]]) {
  const sw = wd / n;
  for (let j = 0; j < n; j++) {
    const c = (j + 0.5) * sw, crest = H.hillY(c, wd, n);
    ok(Math.abs(crest - (HD - 102)) <= 3.01, `n=${n} wd=${wd}: hill ${j + 1} crest at ${crest.toFixed(1)} px`);
    ok(Math.abs(H.hillY(c - 0.2 * SW, wd, n) - crest) < 8 && Math.abs(H.hillY(c + 0.2 * SW, wd, n) - crest) < 8,
      `n=${n} wd=${wd}: hill ${j + 1} is level under its machine`);
    if (j < n - 1) ok(H.hillY((j + 1) * sw, wd, n) - crest > 40, `n=${n} wd=${wd}: valley after hill ${j + 1}`);
  }
}

// a 2D context that records the bounding box and opacity of every mark
function mockCtx() {
  const marks = []; let pts = [];
  const alphaOf = s => { const m = /rgba\([^)]*,\s*([\d.e-]+)\)/.exec(s); return typeof s === "string" ? (m ? +m[1] : 1) : 1; };
  const grad = () => ({ addColorStop: (o, c) => { if (!(o >= 0 && o <= 1) || typeof c !== "string") throw new Error("bad stop " + o + c); } });
  const put = (...xy) => { for (let i = 0; i < xy.length; i += 2) pts.push([xy[i], xy[i + 1]]); };
  const flush = (kind, style, extra = 0) => {
    const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
    if (pts.some(p => !Number.isFinite(p[0]) || !Number.isFinite(p[1]))) throw new Error("non-finite coordinate");
    marks.push({ kind, a: alphaOf(style) * g.globalAlpha, x0: Math.min(...xs) - extra, x1: Math.max(...xs) + extra,
      y0: Math.min(...ys) - extra, y1: Math.max(...ys) + extra });
  };
  const g = {
    marks, fillStyle: "#000", strokeStyle: "#000", lineWidth: 1, lineJoin: "miter", globalAlpha: 1,
    beginPath() { pts = []; }, closePath() {}, moveTo: put, lineTo: put,
    quadraticCurveTo(cx, cy, x, y) { put(cx, cy, x, y); },
    arc(x, y, r) { if (!(r > 0)) throw new Error("bad radius"); put(x - r, y - r, x + r, y + r); },
    rect(x, y, w, h) { put(x, y, x + w, y + h); }, roundRect(x, y, w, h) { put(x, y, x + w, y + h); },
    fillRect(x, y, w, h) { pts = []; put(x, y, x + w, y + h); flush("fill", g.fillStyle); },
    fill() { flush("fill", g.fillStyle); }, stroke() { flush("stroke", g.strokeStyle, g.lineWidth / 2); },
    clearRect() {}, setTransform() {}, createLinearGradient: grad, createRadialGradient: grad,
  };
  return g;
}

// every machine stays inside its own hill (180 design px) and inside the strip
const wd = 720, n = 4;
for (let i = 0; i < 4; i++) {
  const cx = SW / 2, y0 = Math.max(...[0, 1, 2, 3].map(j => H.seat(j, wd, n))) + 3;
  let x0 = Infinity, x1 = -Infinity, y1 = -Infinity, top = Infinity;
  for (let t = 0; t < 30; t += 0.173) {
    for (const p of [PALETTE.light, PALETTE.dark]) {
      const g = mockCtx();
      H.drawScene(g, i, cx, y0 - 6, t, p, x => y0 - 6 + 0.12 * Math.abs(x - cx));
      for (const m of g.marks) if (m.a > 0.05) {
        x0 = Math.min(x0, m.x0); x1 = Math.max(x1, m.x1); y1 = Math.max(y1, m.y1); top = Math.min(top, m.y0);
      }
    }
  }
  ok(x0 >= 0 && x1 <= SW, `machine ${i + 1} stays inside its hill: x from ${x0.toFixed(1)} to ${x1.toFixed(1)} of ${SW}`);
  ok(top >= 0, `machine ${i + 1} stays below the top of the strip (top ${top.toFixed(1)})`);
  ok(y1 <= HD, `machine ${i + 1} stays above the bottom of the strip`);
}

// whole rows draw without errors in both themes and both layouts
for (const [w, nn] of [[720, 4], [360, 2]]) for (const p of [PALETTE.light, PALETTE.dark]) {
  let err = null, count = 0;
  for (let r = 0; r < 4 / nn; r++) {
    const ids = Array.from({ length: nn }, (_, j) => r * nn + j);
    try { const g = mockCtx(); H.drawRow(g, w, nn, r, ids, T_STILL, p, p === PALETTE.dark, [0, 1, 0.5, 0]); count += g.marks.length; }
    catch (e) { err = e; }
  }
  ok(!err && count > 400, `${nn} hills per row, ${p === PALETTE.dark ? "dark" : "light"}: draws ${count} marks${err ? " " + err.message : ""}`);
}

// palette: valid colors, readable titles, and the ramp runs lavender to orange
const hex = /^#[0-9a-f]{6}$/;
for (const [name, p] of Object.entries(PALETTE)) for (const [k, v] of Object.entries(p)) ok(hex.test(v), `${name}.${k} = ${v}`);
const lum = h => { const c = [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16) / 255).map(v => v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4);
  return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]; };
const contrast = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((u, v) => v - u); return (x + 0.05) / (y + 0.05); };
ok(contrast(PALETTE.light.label, "#ffffff") >= 4.5, `light titles: contrast ${contrast(PALETTE.light.label, "#ffffff").toFixed(1)} on white`);
ok(contrast(PALETTE.dark.label, "#1c1917") >= 4.5, `dark titles: contrast ${contrast(PALETTE.dark.label, "#1c1917").toFixed(1)} on the dark page`);
ok(H.ramp(PALETTE.light, 0) === PALETTE.light.lav && H.ramp(PALETTE.light, 1) === PALETTE.light.orange, "hill colors run from lavender to orange");
ok(H.mix("#000000", "#ffffff", 0.5) === "#808080", "color mix");

// the still frame: lamp near full glow, battery part charged
ok(0.65 + 0.35 * Math.sin(T_STILL * 2.4) > 0.98, "first frame catches the lamp at full glow");
const fill = 0.5 + 0.42 * Math.sin(T_STILL * 0.55);
ok(fill > 0.3 && fill < 0.8, `first frame shows the battery part charged (${(100 * fill).toFixed(0)}% of Li in the left electrode)`);

console.log(fails ? `\n${fails} FAILED` : "\nall passed");
process.exit(fails ? 1 : 0);
