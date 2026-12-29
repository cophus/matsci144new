// Physics tests for water-phase.js against the numbers on the reader's
// phase equilibria page (modules/heat-engines/phase-equilibria.md).
// Run: node --experimental-detect-module widgets/tests/water-phase.test.mjs
import W from "../water-phase.js";

let fails = 0;
const ok = (c, msg) => { if (!c) { fails++; console.log("FAIL", msg); } else console.log("ok  ", msg); };
const near = (a, b, tol, msg) => ok(Math.abs(a - b) <= tol, `${msg}: ${a} vs ${b}`);
const R = 8.314462618, ATM = 0.101325, K = 273.15;
const { WATER, CO2 } = W;

// water
near(W.tboil(WATER, ATM) - K, 99.97, 0.01, "water boils at 99.97 C at 1 atm");
near(W.psat(WATER, 298.15) * 1000, 3.170, 0.002, "vapor pressure at 25 C = 3.17 kPa");
near(W.ccP(298.15, 40650) * 10, 0.0376, 0.0001, "Clausius-Clapeyron with 40.65 kJ/mol: 0.0376 bar at 25 C");
near(W.ccP(298.15, 42300) * 1000, 3.29, 0.01, "Clausius-Clapeyron with 42.3 kJ/mol: 3.29 kPa at 25 C");
near(W.ccT(0.2, 40650), 393.5, 0.1, "Clausius-Clapeyron boiling point at 2 bar = 393.5 K");
near(W.tboil(WATER, 0.2) - K, 120.2, 0.05, "NIST boiling point at 2 bar = 120.2 C");
near(W.dHvap(373.12), 40.65, 0.03, "dH_vap = 40.65 kJ/mol at 100 C");
near(W.dHvap(298.15), 43.99, 0.03, "dH_vap = 43.99 kJ/mol at 25 C");
near(W.tboil(WATER, 1.585e-3) - K, 13.9, 0.05, "dew point of 1.585 kPa = 13.9 C");
near(W.waterMeltP(WATER.Tt), WATER.Pt, 1e-12, "melting line starts at the triple point");
near(W.waterSubP(WATER.Tt), WATER.Pt, 1e-9, "sublimation line ends at the triple point");
near(W.waterMeltT(ATM) - K, 0.00, 0.005, "ice melts at 0.00 C at 1 atm");
{
  const dPdT = (W.waterMeltP(273.15 + 0.01) - W.waterMeltP(273.15 - 0.01)) / 0.02 * 10;   // bar/K
  near(dPdT, -135, 3, "melting line slope near 0 C, bar/K");
}
ok(W.psat(WATER, 647.0) < WATER.Pc && W.psat(WATER, 647.0) > 22.0, "vaporization line ends near the critical point");

// CO2
{
  const Tsub = (() => { let lo = 180, hi = 216; for (let i = 0; i < 80; i++) { const m = (lo + hi) / 2; if (W.co2SubP(m) < ATM) lo = m; else hi = m; } return lo; })();
  near(Tsub, 194.69, 0.02, "dry ice sublimes at 194.69 K at 1 atm");
  const dHsub = R * Math.log(CO2.Pt / ATM) / (1 / 194.69 - 1 / CO2.Tt) / 1000;
  near(dHsub, 26.1, 0.05, "sublimation enthalpy from the triple point and 1 atm = 26.1 kJ/mol");
}
near(W.psat(CO2, 298.15) * 10, 64.3, 0.1, "CO2 vapor pressure at 25 C = 64.3 bar");
near(W.co2MeltP(CO2.Tt), CO2.Pt, 1e-12, "CO2 melting line starts at the triple point");
near(W.co2SubP(CO2.Tt), CO2.Pt, 1e-12, "CO2 sublimation line ends at the triple point");
ok(W.co2MeltP(230) > W.co2MeltP(220), "CO2 melting line slopes forward");

// storage geotherm (page table)
const rows = [[0, 15.0, 1.0, 1.87, 1.86, 0.994, 534], [500, 27.5, 50.1, 128, 88, 0.690, 7.83],
  [1000, 40.0, 99.1, 622, 168, 0.269, 1.61], [2000, 65.0, 197.2, 687, 309, 0.450, 1.46], [3000, 90.0, 295.3, 698, 430, 0.617, 1.43]];
for (const [z, T, P, rho, rig, Z, vol] of rows) {
  const s = W.geotherm(z);
  near(s.T - K, T, 0.01, `T at ${z} m`);
  near(s.P * 10, P, 0.1, `P at ${z} m`);
  near(s.rho, rho, Math.max(0.01, rho * 0.004), `NIST density at ${z} m`);
  near(s.rhoIG, rig, Math.max(0.01, rig * 0.006), `ideal-gas density at ${z} m`);
  near(s.Z, Z, 0.002, `Z at ${z} m`);
  near(s.vol, vol, vol * 0.004, `volume per tonne at ${z} m`);
}
// the geotherm crosses the critical temperature at 639 m and pressure at 742 m
near((CO2.Tc - 288.15) / 0.025, 639, 0.5, "T exceeds Tc below 639 m");
near((CO2.Pc - 0.101325) * 1e6 / (1000 * 9.81), 742, 0.5, "P exceeds Pc below 742 m");

// phases
const ph = (w, Tc, Pbar) => W.phase(w, Tc + K, Pbar / 10);
ok(ph("water", 25, 1.01325) === "liquid", "water at 25 C, 1 atm is liquid");
ok(ph("water", 120, 1.01325) === "vapor", "water at 120 C, 1 atm is vapor");
ok(ph("water", 119, 2) === "liquid", "water at 119 C, 2 bar is liquid");
ok(ph("water", -10, 1.01325) === "solid", "water at -10 C, 1 atm is ice");
ok(ph("water", -10, 1e-3) === "vapor", "water at -10 C, 1 mbar is vapor (ice sublimes)");
ok(ph("water", -5, 900) === "liquid", "water at -5 C, 900 bar is liquid (melting line slopes back)");
ok(ph("water", 400, 300) === "supercritical fluid", "water at 400 C, 300 bar is supercritical");
ok(ph("co2", 25, 1.01325) === "vapor", "CO2 at 25 C, 1 atm is vapor");
ok(ph("co2", -85, 1) === "solid" && ph("co2", -70, 1) === "vapor", "CO2 at 1 bar: solid at -85 C, vapor at -70 C");
ok(ph("co2", 0, 50) === "liquid", "CO2 at 0 C, 50 bar is liquid");
ok(ph("co2", -50, 100) === "liquid" && ph("co2", -55, 1000) === "solid", "CO2 melting line slopes forward");
ok(W.phase("co2", W.geotherm(500).T, W.geotherm(500).P) === "vapor", "CO2 at 500 m is vapor");
ok(W.phase("co2", W.geotherm(1000).T, W.geotherm(1000).P) === "supercritical fluid", "CO2 at 1 km is supercritical");

// the diagram labels match the constants, and each view holds its triple and critical points
const lab = (F, T, P) => [(T - K).toFixed(2), (P * 10).toPrecision(3)];
for (const [key, F, tri, crit] of [["water", WATER, ["0.01 °C", "0.0061 bar"], ["374 °C", "221 bar"]], ["co2", CO2, ["−56.6 °C", "5.18 bar"], ["31.0 °C", "73.8 bar"]]]) {
  const V = W.VIEWS[key];
  ok(V.triple[1] === tri.join(", ") && V.critical[1] === crit.join(", "), `${key}: triple and critical point labels`);
  const degs = s => +s.replace("−", "-").replace(" °C", "");
  near(degs(tri[0]), F.Tt - K, 0.051, `${key}: triple point temperature label`);
  near(degs(crit[0]), F.Tc - K, key === "water" ? 0.5 : 0.051, `${key}: critical temperature label`);
  near(parseFloat(tri[1]), F.Pt * 10, F.Pt * 10 * 0.01, `${key}: triple point pressure label`);
  near(parseFloat(crit[1]), F.Pc * 10, F.Pc * 10 * 0.005, `${key}: critical pressure label`);
  for (const [T, P] of [[F.Tt, F.Pt], [F.Tc, F.Pc]]) {
    const lp = Math.log10(P * 10);
    ok(T > V.Tlo && T < V.Thi && lp > V.lPlo && lp < V.lPhi, `${key}: (${T} K, ${(P * 10).toPrecision(3)} bar) lies inside the diagram`);
  }
}
ok(W.fmtBar(0.00611657) === "6.12 × 10^{−3} bar" && W.fmtBar(1.01325) === "1.01 bar" && W.fmtBar(220.64) === "221 bar", "pressures format with a real superscript");
ok(W.fmtBar(0.0099999) === "1.00 × 10^{−2} bar", `a mantissa that rounds to 10 moves to the next power (${W.fmtBar(0.0099999)})`);

console.log(fails ? `\n${fails} FAILED` : "\nall passed");
process.exit(fails ? 1 : 0);
