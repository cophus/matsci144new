// Unit tests for the physics in widgets/common-tangent.js.
// Run: node --experimental-detect-module widgets/tests/common-tangent.test.mjs
import assert from "node:assert/strict";
import ct from "../common-tangent.js";

const { dGmix, muMix, voltage, binodal, spinodal, equilibrium, Tcrit, V0 } = ct;
const R = 8.314462618, F = 96485.33212;
const close = (a, b, tol, msg) =>
  assert.ok(Math.abs(a - b) <= tol, `${msg}: got ${a}, expected ${b} (tol ${tol})`);

// 1. ideal lattice gas: V = V0 - (RT/F) ln(x/(1-x)), V(0.5) = V0
close(voltage(0.5, 298, 0), V0, 1e-12, "ideal V(0.5)");
close(voltage(0.1, 298, 0), V0 - R * 298 / F * Math.log(0.1 / 0.9), 1e-12, "ideal V(0.1)");
assert.equal(binodal(298, 0), null, "no gap for Omega = 0");

// 2. mu is the derivative of G (central difference)
for (const [x, T, W] of [[0.2, 298, 11000], [0.7, 500, 6000], [0.05, 900, -3000]]) {
  const h = 1e-6;
  close(muMix(x, T, W), (dGmix(x + h, T, W) - dGmix(x - h, T, W)) / (2 * h), 1e-3, `mu = dG/dx at ${x}`);
}

// 3. critical temperature T_c = Omega/(2R): gap just below, none just above
for (const W of [4000, 11000, 16000]) {
  const Tc = Tcrit(W);
  close(Tc, W / (2 * R), 1e-9, `Tc for W=${W}`);
  assert.equal(binodal(Tc * 1.001, W), null, `no gap above Tc, W=${W}`);
  const b = binodal(Tc * 0.999, W);
  assert.ok(b && b[1] - b[0] < 0.2, `narrow gap just below Tc, W=${W}`);
}

// 4. binodal = common tangent: equal mu in both phases, and the chord slope
//    equals that mu; the spinodal lies inside the binodal and has G'' = 0
for (const [T, W] of [[298, 11000], [298, 6000], [600, 11000], [150, 16000]]) {
  const [xa, xb] = binodal(T, W);
  const tol = 1e-6 * R * T;
  close(muMix(xa, T, W), muMix(xb, T, W), tol, `equal mu T=${T} W=${W}`);
  const slope = (dGmix(xb, T, W) - dGmix(xa, T, W)) / (xb - xa);
  close(slope, muMix(xa, T, W), tol, `tangent slope T=${T} W=${W}`);
  const [sa, sb] = spinodal(T, W);
  assert.ok(xa < sa && sb < xb, `spinodal inside binodal T=${T} W=${W}`);
  const h = 1e-5, g2 = (dGmix(sa + h, T, W) - 2 * dGmix(sa, T, W) + dGmix(sa - h, T, W)) / (h * h);
  close(g2, 0, 1e-2 * R * T, `G'' = 0 at spinodal T=${T} W=${W}`);
}

// 5. numeric lower convex hull of G on a fine grid reproduces the binodal
function hullGap(T, W, N) {
  const pts = [];
  for (let i = 1; i < N; i++) { const x = i / N; pts.push([x, dGmix(x, T, W)]); }
  const hull = [];
  for (const p of pts) {
    while (hull.length >= 2) {
      const [a, b] = [hull[hull.length - 2], hull[hull.length - 1]];
      if ((b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]) <= 0) hull.pop(); else break;
    }
    hull.push(p);
  }
  let best = [0, 0];
  for (let i = 1; i < hull.length; i++)
    if (hull[i][0] - hull[i - 1][0] > best[1] - best[0]) best = [hull[i - 1][0], hull[i][0]];
  return best;
}
for (const [T, W] of [[298, 6000], [400, 11000], [600, 11000]]) {
  const [xa, xb] = binodal(T, W), [ha, hb] = hullGap(T, W, 20000);
  close(ha, xa, 2e-4, `hull left edge T=${T} W=${W}`);
  close(hb, xb, 2e-4, `hull right edge T=${T} W=${W}`);
}

// 6. two-phase state: flat plateau at V0 (symmetric model), lever rule
const T = 298, W = 11000, [xa, xb] = binodal(T, W);
for (const x of [0.2, 0.5, 0.8]) {
  const e = equilibrium(x, T, W);
  assert.ok(e.two, `two phases at x=${x}`);
  close(e.V, V0, 1e-9, `plateau voltage at x=${x}`);
  close(e.phi, (x - xa) / (xb - xa), 1e-12, `lever rule at x=${x}`);
  close((1 - e.phi) * xa + e.phi * xb, x, 1e-12, `Li balance at x=${x}`);
  assert.ok(e.G < dGmix(x, T, W), `phase separation lowers G at x=${x}`);
}
console.log("common-tangent: all tests passed");
console.log("LiFePO4-like (11 kJ/mol) at 298 K: gap", binodal(298, 11000).map(v => v.toFixed(4)),
  "Tc", Tcrit(11000).toFixed(0), "K; 6 kJ/mol at 298 K:", binodal(298, 6000).map(v => v.toFixed(3)));
