// Text and style rules shared by every widget (COURSE-PLAN section 11, Colin's
// second review): no Unicode subscript or superscript characters, chemical
// formulas with real subscripts, one copy of the formula helper, and flat
// graphics in the content widgets.
// Run: node --experimental-detect-module widgets/tests/text.test.mjs
import { readFileSync, readdirSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const here = dirname(fileURLToPath(import.meta.url)), repo = join(here, "..", "..");
let fails = 0;
const ok = (c, msg) => { if (!c) { fails++; console.log("FAIL", msg); } else console.log("ok  ", msg); };

const widgets = readdirSync(join(repo, "widgets")).filter(f => f.endsWith(".js")).map(f => ["widgets/" + f, readFileSync(join(repo, "widgets", f), "utf8")]);
const pages = readdirSync(repo).filter(f => /^test-.*\.html$/.test(f)).map(f => [f, readFileSync(join(repo, f), "utf8")]);
ok(widgets.length >= 9 && pages.length >= 9, `found ${widgets.length} widgets and ${pages.length} test pages`);

// 1. no Unicode subscripts or superscripts: ₀-₉ ₊ ₋, ⁰ ¹ ² ³ ⁴-⁹ ⁺ ⁻
const BAD = /[₀-₋⁰¹²³⁴-⁻]/g;
for (const [f, s] of [...widgets, ...pages]) {
  const m = s.match(BAD) || [];
  ok(m.length === 0, `${f}: no Unicode subscript or superscript characters${m.length ? " (found " + [...new Set(m)].join(" ") + ")" : ""}`);
}

// 2. no plain formulas (CO2, H2O, LiFePO4) in visible text: HTML templates,
// text set on elements, and literal canvas labels
const FORMULA = /(?<![A-Za-z0-9_\-#.$/{])(?:[A-Z][a-z]?\d*)*[A-Z][a-z]?\d+(?!\w)/g;
const VISIBLE = /(?:innerHTML|textContent)\s*=\s*(`[^`]*`|(?:"(?:[^"\\]|\\.)*"\s*\+?\s*)+)|fillText\(\s*("(?:[^"\\]|\\.)*")/g;
for (const [f, s] of widgets) {
  const hits = new Set();
  for (const m of s.matchAll(VISIBLE)) {
    const v = (m[1] || m[2]).replace(/<(sub|sup)>(.*?)<\/\1>/g, "_{$2}").replace(/<[^>]+>/g, "");
    for (const x of v.match(FORMULA) || []) hits.add(x);
  }
  ok(hits.size === 0, `${f}: formulas in visible text have real subscripts${hits.size ? " (plain: " + [...hits].join(", ") + ")" : ""}`);
}

// 3. the formula helper: one copy, the same in every widget that uses it
const START = "// Formulas and powers are written with _ for a subscript", END = "  return tw;\n}\n";
const copies = widgets.filter(([, s]) => s.includes(START)).map(([f, s]) => { const i = s.indexOf(START); return [f, s.slice(i, s.indexOf(END, i) + END.length)]; });
ok(copies.length >= 6, `${copies.length} widgets carry the formula helper`);
for (const [f, c] of copies) ok(c === copies[0][1], `${f}: helper matches ${copies[0][0]}`);
const { html, rich } = new Function(copies[0][1] + "\nreturn { html, rich };")();
ok(html("Cr_2O_3") === "Cr<sub>2</sub>O<sub>3</sub>", "html: Cr_2O_3");
ok(html("2H_2 + O_2 → 2H_2O(g)") === "2H<sub>2</sub> + O<sub>2</sub> → 2H<sub>2</sub>O(g)", "html: a reaction");
ok(html("4.2 × 10^{−16} bar") === "4.2 × 10<sup>−16</sup> bar", "html: a power of ten");
ok(html("ΔG_{mix}") === "ΔG<sub>mix</sub>" && html("kg/m^3") === "kg/m<sup>3</sup>", "html: group subscript and a unit");
ok(html("Q < K, 5 > 4 & so on") === "Q &lt; K, 5 &gt; 4 &amp; so on", "html: escapes text");
ok(html("lean stream") === "lean stream" && html("T_H") === "T_H", "html: leaves text without digits or braces alone");
{
  // canvas: the subscript is drawn smaller and lower, and alignment uses the full width
  const calls = [];
  const g = { font: "600 12px system-ui", textAlign: "center", measureText: t => ({ width: t.length * (/(\d+(?:\.\d+)?)px/.exec(g.font)[1] / 2) }),
    fillText: (t, x, y) => calls.push([t, x, y, g.font]) };
  const w = rich(g, "CO_2 in", 100, 50);
  ok(calls.length === 3 && calls[1][0] === "2" && calls[1][2] > 50 && /8\.\dpx/.test(calls[1][3]) && calls[2][2] === 50,
    "rich: subscript drawn smaller and lower, then back to the baseline");
  ok(Math.abs(calls[0][1] - (100 - w / 2)) < 1e-9 && g.textAlign === "center" && g.font === "600 12px system-ui", "rich: centered on the full width; font and alignment restored");
  calls.length = 0;
  rich(g, "10^{−4}", 0, 0);
  ok(calls[1][0] === "−4" && calls[1][2] < 0, "rich: superscript drawn higher");
  ok(rich(g, "x", 0, 0, true) > 0 && calls.length === 2, "rich: measuring draws nothing");
}

// 4. flat graphics: no gradients or drop shadows in the content widgets (the
// hero keeps the hue ramp of its painted hills; hero.test.mjs checks the rest)
for (const [f, s] of widgets) {
  if (f.endsWith("hero.js")) continue;
  ok(!/create(Linear|Radial|Conic)Gradient|shadowBlur|shadowColor|linear-gradient|radial-gradient|box-shadow:\s*\d/.test(s), `${f}: flat fills, no gradients or shadows`);
}

console.log(fails ? `\n${fails} FAILED` : "\nall passed");
process.exit(fails ? 1 : 0);
