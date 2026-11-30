// Physics tests for heat-pump.js against the NIST tables in
// scripts/figures/nist/ and the worked example on the reader's heat pump
// page (modules/heat-engines/heat-pumps.md).
// Run: node --experimental-detect-module widgets/tests/heat-pump.test.mjs
import W from "../heat-pump.js";
import { readFileSync } from "node:fs";

let fails = 0;
const ok = (c, msg) => { if (!c) { fails++; console.log("FAIL", msg); } else console.log("ok  ", msg); };
const near = (a, b, tol, msg) => ok(Math.abs(a - b) <= tol, `${msg}: ${a} vs ${b}`);
const load = name => {
  const rows = readFileSync(new URL("../../scripts/figures/nist/" + name, import.meta.url), "utf8")
    .split("\n").filter(l => l && !l.startsWith("#"));
  const head = rows[0].split("\t");
  return rows.slice(1).map(r => Object.fromEntries(r.split("\t").map((v, j) => [head[j], head[j] === "phase" ? v : +v])));
};
const K = 273.15;

// saturation interpolation reproduces the NIST point tables (off-grid temperatures)
for (const [fl, file] of [["r134a", "r134a_sat_points.tsv"], ["r290", "r290_sat_points.tsv"]]) {
  let eh = 0, es = 0, ep = 0;
  for (const r of load(file)) {
    const s = W.satAt(W.FLUIDS[fl], r.T_K);
    eh = Math.max(eh, Math.abs(s.hl - r.h_l), Math.abs(s.hv - r.h_v));
    es = Math.max(es, Math.abs(s.sl - r.s_l), Math.abs(s.sv - r.s_v));
    ep = Math.max(ep, Math.abs(s.P / r.P_MPa - 1));
  }
  ok(eh < 0.02 && es < 1e-4 && ep < 2e-4, `${fl} saturation table: max dh ${eh.toFixed(4)}, ds ${es.toExponential(1)}, dP/P ${ep.toExponential(1)}`);
}

// superheated vapor model against the NIST isobars at 45 C condensing
for (const [fl, file] of [["r134a", "r134a_isobar_1p15992MPa.tsv"], ["r290", "r290_isobar_1p53431MPa.tsv"]]) {
  const V = W.vaporLine(W.FLUIDS[fl], 318.15);
  let eh = 0, es = 0;
  for (const r of load(file)) {
    if (r.phase !== "vapor" || r.T_K < 318.2 || r.T_K > 400) continue;
    const [h, s] = V.hs(r.T_K);
    eh = Math.max(eh, Math.abs(h - r.h)); es = Math.max(es, Math.abs(s - r.s));
  }
  ok(eh < 0.45 && es < 1.2e-3, `${fl} vapor on the NIST isobar: max dh ${eh.toFixed(3)} kJ/kg, ds ${es.toFixed(5)}`);
}

// worked example: R-134a, air at 0 C, water at 35 C, 10 K differences, eta_s = 0.75
const c = W.cycle({ fluid: "r134a", Tsrc: 0 + K, Tsnk: 35 + K, dT: 10, eta: 0.75 });
near(c.P1 * 10, 2.006, 0.001, "P1 = 2.006 bar");
near(c.P2 * 10, 11.60, 0.005, "P2 = 11.60 bar");
near(c.h1, 392.67, 0.01, "h1");
near(c.s1, 1.7334, 0.0001, "s1");
near(c.h2s, 429.27, 0.1, "h2s");
near(c.T2s - K, 51.7, 0.3, "T2s = 51.7 C");
near(c.h2, 441.47, 0.15, "h2");
near(c.T2 - K, 62.7, 0.3, "T2 = 62.7 C");
near(c.s2, 1.7703, 0.0003, "s2");
near(c.h3, 263.94, 0.01, "h3");
near(c.x4, 0.375, 0.0005, "x4 = 0.375");
near(c.s4, 1.2442, 0.0002, "s4");
near(c.qC, 128.73, 0.02, "qC");
near(c.wIn, 48.80, 0.12, "w_in");
near(c.qH, 177.53, 0.15, "qH");
near(c.COP, 3.64, 0.005, "COP = 3.64");
near(c.COPc, 8.80, 0.005, "Carnot COP source to sink = 8.80");
near(c.etaII, 0.41, 0.005, "eta_II = 0.41");
near(c.COPs, 4.52, 0.01, "isentropic-compressor COP = 4.52");
near(c.COPref, 5.78, 0.005, "Carnot COP between refrigerant temperatures = 5.78");
// lost work table
near(c.lost.comp, 10.09, 0.1, "compressor lost work");
near(c.lost.valve, 8.26, 0.05, "valve lost work");
near(c.lost.cond, 5.40, 0.1, "condenser lost work");
near(c.lost.evap, 4.89, 0.05, "evaporator lost work");
near(c.wMin, 20.16, 0.05, "minimum work");
near(c.wMin + c.lost.comp + c.lost.valve + c.lost.cond + c.lost.evap, c.wIn, 1e-9, "minimum plus lost work = work input");
near(c.qH, c.qC + c.wIn, 1e-9, "first law qH = qC + w");

// other cases on the page
near(W.cycle({ fluid: "r134a", Tsrc: 10 + K, Tsnk: 35 + K }).COP, 4.53, 0.005, "ground at 10 C: COP 4.53");
near(W.cycle({ fluid: "r134a", Tsrc: -10 + K, Tsnk: 35 + K }).COP, 3.03, 0.005, "air at -10 C: COP 3.03");
{
  const g = W.cycle({ fluid: "r134a", Tsrc: 10 + K, Tsnk: 35 + K });
  near(g.P2 / g.P1, 3.96, 0.01, "ground pressure ratio 3.96");
  const a = W.cycle({ fluid: "r134a", Tsrc: -10 + K, Tsnk: 35 + K });
  near(a.P2 / a.P1, 8.74, 0.02, "cold-air pressure ratio 8.74");
}
near(W.cycle({ fluid: "r290", Tsrc: 0 + K, Tsnk: 35 + K }).COP, 3.59, 0.005, "propane COP 3.59");

// limits and trends
for (const fl of ["r134a", "r290"]) {
  for (const [src, snk] of [[-20, 25], [-20, 65], [20, 25], [20, 65], [0, 45]]) {
    for (const dT of [0, 10, 20]) for (const eta of [0.5, 0.75, 1]) {
      const r = W.cycle({ fluid: fl, Tsrc: src + K, Tsnk: snk + K, dT, eta });
      const sg = [r.lost.comp, r.lost.valve, r.lost.cond, r.lost.evap];
      if (!(r.COP > 1 && r.COP < r.COPc && sg.every(v => v >= -0.005) && r.x4 > 0 && r.x4 < 1 && r.T2 >= r.Tk)) {
        ok(false, `${fl} ${src}/${snk} dT ${dT} eta ${eta}: COP ${r.COP}, lost ${sg}`);
      }
    }
  }
}
ok(true, "1 < COP < Carnot COP and every device generates entropy (to 0.005 kJ/kg, the interpolation level) over the slider ranges");
{
  const a = W.cycle({ fluid: "r134a", Tsrc: K, Tsnk: 35 + K, dT: 0, eta: 1 });
  ok(Math.abs(a.lost.comp) < 0.005 && a.lost.cond > 0.01 && Math.abs(a.lost.evap) < 0.005, "eta_s = 1 and dT = 0: no compressor or evaporator loss, condenser still loses on desuperheating");
  const b = W.cycle({ fluid: "r134a", Tsrc: K, Tsnk: 35 + K, dT: 10, eta: 0.6 });
  ok(b.COP < c.COP && b.T2 > c.T2, "worse compressor: lower COP and hotter outlet");
}

console.log(fails ? `\n${fails} FAILED` : "\nall passed");
process.exit(fails ? 1 : 0);
