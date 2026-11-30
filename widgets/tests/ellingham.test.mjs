// Physics tests for ellingham.js against the worked numbers on the reader's
// Ellingham page (modules/fuel-cells/ellingham.md).
// Run: node --experimental-detect-module widgets/tests/ellingham.test.mjs
import W from "../ellingham.js";

let fails = 0;
const ok = (c, msg) => { if (!c) { fails++; console.log("FAIL", msg); } else console.log("ok  ", msg); };
const near = (a, b, tol, msg) => ok(Math.abs(a - b) <= tol, `${msg}: ${a} vs ${b}`);
const rel = (a, b, tol, msg) => ok(Math.abs(a / b - 1) <= tol, `${msg}: ${a} vs ${b}`);
const L = Object.fromEntries(W.LINES.map(l => [l.id, l]));
const R = 8.314462618;

// reaction data per mole of O2
near(L.NiO.dH, -479.4, 0.01, "NiO dH");
near(L.NiO.dS, -188.91, 0.01, "NiO dS");
near(L.Ag2O.dH, -62.2, 0.01, "Ag2O dH");
near(L.Ag2O.dS, -132.75, 0.01, "Ag2O dS");
near(L.CO2.dS, 2.893, 0.001, "C + O2 -> CO2 dS = +2.9");
near(L.CO.dS, 178.688, 0.001, "2C + O2 -> 2CO dS = +178.7");
// slopes quoted on the page, kJ/(mol K)
near(-L.MgO.dS / 1000, 0.217, 0.0005, "MgO slope");
near(-L.Al2O3.dS / 1000, 0.209, 0.0005, "Al2O3 slope");
near(-L.NiO.dS / 1000, 0.189, 0.0005, "NiO slope");
near(-L.Cu2O.dS / 1000, 0.151, 0.0005, "Cu2O slope");

// Gibbs energies and oxygen pressures at 1000 K
near(W.dG("NiO", 1000), -290.5, 0.05, "NiO dG at 1000 K");
rel(W.pO2eq("NiO", 1000), 6.7e-16, 0.01, "NiO pO2 at 1000 K");
rel(W.pO2eq("FeO", 1000), 6.4e-22, 0.02, "FeO pO2 at 1000 K");
near(W.dG("H2O", 1000), -394.8, 0.05, "H2 line at 1000 K");
near(W.dG("FeO", 1000), -405.8, 0.05, "FeO line at 1000 K");
// equilibrium constants for reduction by hydrogen
rel(1 / W.minRatio("NiO", "H2", 1000), 530, 0.01, "NiO: pH2O/pH2 = 530");
near(1 / W.minRatio("FeO", "H2", 1000), 0.52, 0.005, "FeO: pH2O/pH2 = 0.52");
near(W.minFraction("FeO", "H2", 1000), 0.66, 0.005, "FeO needs 66% H2 at 1000 K");
// minimum H2 and CO fractions for FeO quoted on the page
near(W.minFraction("FeO", "H2", 873), 0.77, 0.005, "77% H2 at 873 K");
near(W.minFraction("FeO", "H2", 1073), 0.60, 0.005, "60% H2 at 1073 K");
near(W.minFraction("FeO", "H2", 1273), 0.47, 0.005, "47% H2 at 1273 K");
near(W.minFraction("FeO", "CO", 873), 0.64, 0.005, "64% CO at 873 K");
near(W.minFraction("FeO", "CO", 1273), 0.74, 0.005, "74% CO at 1273 K");

// crossings
near(-L.Ag2O.dH * 1000 / -L.Ag2O.dS, 469, 0.5, "Ag2O line crosses zero at 469 K");
near(W.crossing("CO", "NiO"), 703, 0.5, "CO crosses NiO at 703 K");
near(W.crossing("CO", "FeO"), 1019, 0.5, "CO crosses FeO at 1019 K");
near(W.crossing("H2O", "COCO2"), 979.16, 0.05, "H2O and CO2-from-CO lines cross at 979 K");
// at the crossing the H2 and CO requirements are equal
{
  const Tx = W.crossing("H2O", "COCO2");
  near(W.minFraction("FeO", "H2", Tx), W.minFraction("FeO", "CO", Tx), 1e-12, "equal H2 and CO need at 979 K");
}

// gas lines
for (const T of [400, 1000, 1600]) {
  near(W.gasPotential("O2", -20, T), R * T * -20 * Math.LN10 / 1000, 1e-9, `O2 line is RT ln pO2 at ${T} K`);
  near(W.gasPotential("H2", 0, T), W.dG("H2O", T), 1e-9, `ratio 1 H2 gas sits on the H2 line at ${T} K`);
  // the gas line through the minimum ratio meets the oxide line
  for (const id of ["NiO", "FeO", "Cr2O3", "Al2O3"]) {
    for (const gas of ["H2", "CO"]) {
      const lr = Math.log10(W.minRatio(id, gas, T));
      near(W.gasPotential(gas, lr, T), W.dG(id, T), 1e-8, `${gas} at the minimum ratio meets ${id} at ${T} K`);
    }
  }
}
// gas lines at T = 0 pass through the O, H, and C points
near(W.gasPotential("O2", -30, 0), 0, 1e-12, "O point");
near(W.gasPotential("H2", 3, 0), L.H2O.dH, 1e-9, "H point = dH of 2H2 + O2 -> 2H2O");
near(W.gasPotential("CO", 3, 0), -565.96, 1e-9, "C point = dH of 2CO + O2 -> 2CO2");
// gas pO2 from the page's hydrogen equilibrium: (pH2O/pH2)^2 exp(dG_H/RT)
rel(W.gasPO2("H2", Math.log10(2), 1000), 0.25 * Math.exp(W.dG("H2O", 1000) * 1000 / (R * 1000)), 1e-12, "H2 gas pO2");

// verdicts
ok(W.reduced("FeO", "H2", Math.log10(3), 1000), "75% H2 reduces FeO at 1000 K");
ok(!W.reduced("FeO", "H2", Math.log10(1.5), 1000), "60% H2 does not reduce FeO at 1000 K");
ok(W.reduced("NiO", "H2", Math.log10(0.01), 1000), "1% H2 reduces NiO at 1000 K");
ok(!W.reduced("Al2O3", "H2", 4, 1700), "99.99% H2 does not reduce Al2O3 at 1700 K");
ok(W.reduced("Ag2O", "O2", 0, 500), "Ag2O decomposes in 1 bar O2 at 500 K");
ok(!W.reduced("Ag2O", "O2", 0, 450), "Ag2O stable in 1 bar O2 at 450 K");
ok(!W.reduced("NiO", "O2", -12, 1000), "UHV at 1e-12 bar still oxidizes Ni at 1000 K");
// more stable oxides need more reducing gas, at every temperature
for (const T of [500, 1000, 1500]) {
  const order = ["Ag2O", "Cu2O", "NiO", "FeO", "Cr2O3", "SiO2", "Al2O3", "CaO"];
  const f = order.map(id => W.minRatio(id, "H2", T));
  ok(f.every((v, i) => i === 0 || v > f[i - 1]), `H2 need rises down the diagram at ${T} K`);
}

console.log(fails ? `\n${fails} FAILED` : "\nall passed");
process.exit(fails ? 1 : 0);
