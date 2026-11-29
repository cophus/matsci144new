// Unit tests for the physics in widgets/min-work.js.
// Run: node --experimental-detect-module widgets/tests/min-work.test.mjs
import assert from "node:assert/strict";
import mw from "../min-work.js";

const { separation, g } = mw;
const R = 8.314462618, T = 298.15, M = 44.009e-3;
const close = (a, b, tol, msg) =>
  assert.ok(Math.abs(a - b) <= tol, `${msg}: got ${a}, expected ${b} (tol ${tol})`);

// 1. Full separation into pure CO2 matches the reader formula
//    W_min,CO2 = (R T / a) [a ln a + (1 - a) ln(1 - a)]
for (const a of [1e-4, 4.2e-4, 0.01, 0.065, 0.125, 0.5, 0.9]) {
  const r = separation(a, 1, 1, T);
  const ref = R * T / a * (a * Math.log(a) + (1 - a) * Math.log(1 - a));
  close(r.perCO2, ref, 1e-9 * Math.abs(ref), `full separation at a=${a}`);
  close(r.xD, 0, 0, "lean stream is CO2-free");
}

// 2. Hand-checked numbers at 298.15 K: air (420 ppm) and coal flue gas (13%)
const air = separation(4.2e-4, 1, 1, T);
close(air.perCO2 / 1000, -21.75, 0.01, "air, kJ/mol");
close(-air.perCO2 / 1000 / M, 494.2, 0.5, "air, kJ/kg (cited figure reads ~500)");
const coal = separation(0.13, 1, 1, T);
close(coal.perCO2 / 1000, -7.368, 0.005, "coal, kJ/mol");
close(-coal.perCO2 / 1000 / M, 167.4, 0.5, "coal, kJ/kg (cited figure reads ~170)");

// 3. Dilute limit: taking a vanishing fraction of the CO2 as pure product
//    costs R T ln(1/xF) per mole, the chemical-potential difference
for (const x of [1e-4, 4.2e-4, 1e-3]) {
  const r = separation(x, 1e-6, 1, T);
  close(r.perCO2, R * T * Math.log(x), 1e-3 * R * T, `dilute limit at x=${x}`);
}

// 4. Mass balance: CO2 and total moles are conserved
for (const [x, f, y] of [[4.2e-4, 0.75, 0.98], [0.125, 0.9, 0.95], [0.5, 0.3, 0.7]]) {
  const r = separation(x, f, y, T);
  close(r.nP + r.nD, 1, 1e-12, "total moles");
  close(r.nP * y + r.nD * r.xD, x, 1e-12, "CO2 moles");
  assert.ok(r.xD < x && y > x, "lean is leaner and product richer than source");
}

// 5. Second law: W_min <= 0 (work is done on the gas) for every valid input,
//    and it scales linearly with T
let seed = 7;
const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
for (let i = 0; i < 20000; i++) {
  const x = Math.pow(10, -4 + 3.99 * rnd());
  const f = 0.01 + 0.99 * rnd();
  const y = x + (1 - x) * rnd();
  const r = separation(x, f, y, T);
  assert.ok(r && r.W <= 1e-9, `W_min > 0 at x=${x} f=${f} y=${y}`);
}
close(separation(0.1, 0.9, 0.99, 400).W / separation(0.1, 0.9, 0.99, 200).W, 2, 1e-12, "linear in T");

// 6. Monotonic trends per mole of CO2: more work for a leaner source, a
//    higher capture fraction, and a purer product
const per = (x, f, y) => -separation(x, f, y, T).perCO2;
assert.ok(per(4.2e-4, 0.9, 0.99) > per(0.04, 0.9, 0.99), "leaner source costs more");
assert.ok(per(0.125, 0.95, 0.99) > per(0.125, 0.5, 0.99), "higher capture costs more");
assert.ok(per(0.125, 0.9, 0.999) > per(0.125, 0.9, 0.9), "purer product costs more");

// 7. No separation when the product is leaner than the source; zero work when
//    the product has the source composition
assert.equal(separation(0.5, 0.9, 0.4, T), null);
close(separation(0.3, 0.5, 0.3, T).W, 0, 1e-9, "product equal to source");
close(g(0), 0, 0, "g(0)"); close(g(1), 0, 0, "g(1)");

console.log("min-work: all tests passed");
for (const [x, f, y] of [[4.2e-4, 1, 1], [4.2e-4, 0.9, 0.99], [4.2e-4, 0.5, 0.99], [0.065, 0.9, 0.99],
  [0.125, 1, 1], [0.125, 0.9, 0.99], [0.5, 0.9, 0.99]]) {
  const r = separation(x, f, y, 298);
  console.log(`x=${x} f=${f} y=${y}: W=${(r.perCO2 / 1000).toFixed(2)} kJ/mol CO2, xD=${r.xD.toExponential(2)}, source per CO2=${(1 / r.nCO2).toFixed(1)} mol`);
}
