// Physics tests for nernst.js against the reader's fuel cell voltage page
// (modules/fuel-cells/fuel-cell-voltage.md).
// Run: node --experimental-detect-module widgets/tests/nernst.test.mjs
import W from "../nernst.js";

let fails = 0;
const ok = (c, msg) => { if (!c) { fails++; console.log("FAIL", msg); } else console.log("ok  ", msg); };
const near = (a, b, tol, msg) => ok(Math.abs(a - b) <= tol, `${msg}: ${a} vs ${b}`);
const F = W.FUELS, R = 8.314462618, Fc = 96485.33212;

// table of reactions at 298.15 K
near(F.h2l.dH, -285.83, 0.005, "H2 -> H2O(l) dH");
near(F.h2l.dH - 298.15 * F.h2l.dS / 1000, -237.14, 0.01, "H2 -> H2O(l) dG");
near(W.V0(F.h2l, 298.15), 1.229, 0.0005, "V0 = 1.229 V, liquid water");
near(W.V0(F.h2g, 298.15), 1.185, 0.0005, "V0 = 1.185 V, water vapor");
near(F.h2g.dH - 298.15 * F.h2g.dS / 1000, -228.58, 0.01, "H2 -> H2O(g) dG");
near(F.co.dH, -282.98, 0.005, "CO dH");
near(W.V0(F.co, 298.15), 1.333, 0.0005, "CO V0 = 1.333 V");
near(F.ch4.dH, -802.29, 0.01, "CH4 dH");
near(F.ch4.dH - 298.15 * F.ch4.dS / 1000, -800.77, 0.01, "CH4 dG");
near(W.V0(F.ch4, 298.15), 1.037, 0.0005, "CH4 V0 = 1.037 V");
near(F.h2l.dS, -163.31, 0.01, "liquid water dS = -163.31");
near(F.h2g.dS, -44.42, 0.005, "vapor dS = -44.42");
near(1000 * W.dVdT(F.h2l), -0.846, 0.0005, "dV/dT = -0.846 mV/K");
near(1000 * W.dVdT(F.h2g), -0.230, 0.0005, "dV/dT = -0.230 mV/K");
near(W.V0(F.h2g, 673.15), 1.098, 0.0005, "V0 at 673 K = 1.098 V");
near(W.V0(F.h2g, 1073.15), 1.006, 0.0005, "V0 at 1073 K = 1.006 V");
near(W.Vtn(F.h2l), 1.481, 0.0005, "thermoneutral voltage 1.481 V");

// Nernst examples
near(W.nernst(F.h2l, 298.15, 1, 0.21), 1.219, 0.0005, "PEM on air at 298 K: 1.219 V");
near(W.nernst(F.h2g, 1073.15, 0.97, 0.21), 1.131, 0.0005, "SOFC inlet 97% H2: 1.131 V");
near(W.nernst(F.h2g, 1073.15, 0.485, 0.21), 0.967, 0.0005, "SOFC half utilization: 0.967 V");
near(W.nernst(F.h2g, 1073.15, 0.097, 0.21), 0.867, 0.0005, "SOFC 90% utilization: 0.867 V");
near(R * 298.15 / (2 * Fc) * 1000, 12.85, 0.005, "RT/2F = 12.85 mV at 298 K");
near(W.nernst(F.h2g, 1073.15, 0.5, 1), W.V0(F.h2g, 1073.15), 1e-12, "equal H2 and H2O with pure O2 gives V0");
// utilization
near(W.utilization(F.h2g, 0.97, 0.485), 0.5, 1e-12, "x = 0.485 is 50% utilization");
near(W.utilization(F.h2g, 0.97, 0.097), 0.9, 1e-12, "x = 0.097 is 90% utilization");
{
  // CH4 with mole change: build the gas at U = 0.6 and invert
  const x0 = 0.97, U = 0.6, np = 3;
  const x = x0 * (1 - U) / (1 + x0 * U * (np - 1));
  near(W.utilization(F.ch4, x0, x), U, 1e-12, "CH4 utilization inverts the mole balance");
}

// efficiency limits and the Carnot crossing
near(W.V0(F.h2l, 298.15) / W.Vtn(F.h2l), 0.830, 0.0005, "limit 83% with liquid water");
near(W.V0(F.h2g, 298.15) / W.Vtn(F.h2g), 0.945, 0.0005, "limit 94.5% with vapor");
near(W.V0(F.h2g, 373.15) / W.Vtn(F.h2g), 0.93, 0.005, "93% at 373 K");
near(W.V0(F.h2g, 1073.15) / W.Vtn(F.h2g), 0.80, 0.005, "80% at 1073 K");
near(W.crossing(F.h2g), 1274, 0.5, "fuel cell and Carnot limits cross at 1274 K");
near(W.carnotV(F.h2g, W.crossing(F.h2g)) / W.Vtn(F.h2g), 0.77, 0.005, "both 77% at the crossing");
near(W.carnotV(F.h2g, 373.15) / W.Vtn(F.h2g), 0.20, 0.005, "Carnot 20% at 373 K");
// steam electrolysis heat at 1073 K
near(-1073.15 * F.h2g.dS / 1000, 47.7, 0.05, "-T dS = 47.7 kJ/mol at 1073 K");

console.log(fails ? `\n${fails} FAILED` : "\nall passed");
process.exit(fails ? 1 : 0);
