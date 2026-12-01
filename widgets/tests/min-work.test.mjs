// Unit tests for the physics in widgets/min-work.js.
// Run: node --experimental-detect-module widgets/tests/min-work.test.mjs
import assert from "node:assert/strict";
import mw from "../min-work.js";

const { separation, g } = mw;
const R = 8.314462618, T = 298.15, M = 44.009e-3;
const close = (a, b, tol, msg) =>
  assert.ok(Math.abs(a - b) <= tol, `${msg}: got ${a}, expected ${b} (tol ${tol})`);

// 1. Full separation into pure CO2 matches the reader formula
//    w_complete = -(R T / a) [a ln a + (1 - a) ln(1 - a)], a positive work input
for (const a of [1e-4, 4.2e-4, 0.01, 0.065, 0.125, 0.5, 0.9]) {
  const r = separation(a, 1, 1, T);
  const ref = -R * T / a * (a * Math.log(a) + (1 - a) * Math.log(1 - a));
  close(r.perCO2, ref, 1e-9 * Math.abs(ref), `full separation at a=${a}`);
  close(r.xD, 0, 0, "lean stream is CO2-free");
}

// 2. Hand-checked numbers at 298.15 K: air (420 ppm) and coal flue gas (13%)
const air = separation(4.2e-4, 1, 1, T);
close(air.perCO2 / 1000, 21.75, 0.01, "air, kJ/mol");
close(air.perCO2 / 1000 / M, 494.2, 0.5, "air, kJ/kg (cited figure reads ~500)");
const coal = separation(0.13, 1, 1, T);
close(coal.perCO2 / 1000, 7.368, 0.005, "coal, kJ/mol");
close(coal.perCO2 / 1000 / M, 167.4, 0.5, "coal, kJ/kg (cited figure reads ~170)");

// 3. Dilute limit: taking a vanishing fraction of the CO2 as pure product
//    costs R T ln(1/xF) per mole, the chemical-potential difference
for (const x of [1e-4, 4.2e-4, 1e-3]) {
  const r = separation(x, 1e-6, 1, T);
  close(r.perCO2, R * T * Math.log(1 / x), 1e-3 * R * T, `dilute limit at x=${x}`);
}

// 4. Mass balance: CO2 and total moles are conserved
for (const [x, f, y] of [[4.2e-4, 0.75, 0.98], [0.125, 0.9, 0.95], [0.5, 0.3, 0.7]]) {
  const r = separation(x, f, y, T);
  close(r.nP + r.nD, 1, 1e-12, "total moles");
  close(r.nP * y + r.nD * r.xD, x, 1e-12, "CO2 moles");
  assert.ok(r.xD < x && y > x, "lean is leaner and product richer than source");
}

// 5. Second law: the minimum work input W_min >= 0 for every valid input,
//    and it scales linearly with T
let seed = 7;
const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
for (let i = 0; i < 20000; i++) {
  const x = Math.pow(10, -4 + 3.99 * rnd());
  const f = 0.01 + 0.99 * rnd();
  const y = x + (1 - x) * rnd();
  const r = separation(x, f, y, T);
  assert.ok(r && r.Wmin >= -1e-9, `W_min < 0 at x=${x} f=${f} y=${y}`);
}
close(separation(0.1, 0.9, 0.99, 400).Wmin / separation(0.1, 0.9, 0.99, 200).Wmin, 2, 1e-12, "linear in T");

// 6. Monotonic trends per mole of CO2: more work for a leaner source, a
//    higher capture fraction, and a purer product
const per = (x, f, y) => separation(x, f, y, T).perCO2;
assert.ok(per(4.2e-4, 0.9, 0.99) > per(0.04, 0.9, 0.99), "leaner source costs more");
assert.ok(per(0.125, 0.95, 0.99) > per(0.125, 0.5, 0.99), "higher capture costs more");
assert.ok(per(0.125, 0.9, 0.999) > per(0.125, 0.9, 0.9), "purer product costs more");

// 7. No separation when the product is leaner than the source; zero work when
//    the product has the source composition
assert.equal(separation(0.5, 0.9, 0.4, T), null);
close(separation(0.3, 0.5, 0.3, T).Wmin, 0, 1e-9, "product equal to source");
close(g(0), 0, 0, "g(0)"); close(g(1), 0, 0, "g(1)");

console.log("min-work: all tests passed");
for (const [x, f, y] of [[4.2e-4, 1, 1], [4.2e-4, 0.9, 0.99], [4.2e-4, 0.5, 0.99], [0.065, 0.9, 0.99],
  [0.125, 1, 1], [0.125, 0.9, 0.99], [0.5, 0.9, 0.99]]) {
  const r = separation(x, f, y, 298);
  console.log(`x=${x} f=${f} y=${y}: W_min=${(r.perCO2 / 1000).toFixed(2)} kJ/mol CO2, xD=${r.xD.toExponential(2)}, source per CO2=${(1 / r.nCO2).toFixed(1)} mol`);
}

// the capture table on the reader's minimum work page, kJ per mol CO2 and GJ/t at 298.15 K
for (const [x, f, kj, gj] of [[4.2e-4, 0.9, 21.1, 0.480], [4.2e-4, 0.5, 20.0, 0.455], [4.2e-4, 1, 21.8, 0.494],
  [0.04, 0.9, 9.8, 0.222], [0.04, 1, 10.4, 0.236], [0.04, 0.5, 8.7, 0.198],
  [0.13, 0.9, 6.8, 0.153], [0.13, 1, 7.4, 0.167], [0.13, 0.5, 5.7, 0.130]]) {
  const w = separation(x, f, 1, T).perCO2;
  close(w / 1000, kj, 0.05, `page table x=${x} f=${f}: ${kj} kJ/mol`);
  close(w / M / 1e6, gj, 0.0006, `page table x=${x} f=${f}: ${gj} GJ/t`);
}
// lean stream for air at f = 0.9 is 42.0 ppm
close(separation(4.2e-4, 0.9, 1, T).xD * 1e6, 42.0, 0.05, "air at f = 0.9 leaves 42.0 ppm");
// separations page: 90% capture from coal flue gas at 0.85 GJ/t has eta_II = 0.153/0.85 = 18%
close(separation(0.13, 0.9, 1, T).perCO2 / M / 1e6 / 0.85, 0.18, 0.005, "coal capture at 0.85 GJ/t: eta_II = 18%");
console.log("page table checks passed");
