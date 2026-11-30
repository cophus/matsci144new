// Physics tests for reaction-gibbs.js against the reader's chemical
// equilibrium page (modules/fuel-cells/chemical-equilibrium.md).
// Run: node --experimental-detect-module widgets/tests/reaction-gibbs.test.mjs
import W from "../reaction-gibbs.js";

let fails = 0;
const ok = (c, msg) => { if (!c) { fails++; console.log("FAIL", msg); } else console.log("ok  ", msg); };
const near = (a, b, tol, msg) => ok(Math.abs(a - b) <= tol, `${msg}: ${a} vs ${b}`);
const rel = (a, b, tol, msg) => ok(Math.abs(a / b - 1) <= tol, `${msg}: ${a} vs ${b}`);
const { smr, wgs, nh3 } = W.RXNS;
const R = 8.314462618;

// steam methane reforming
near(smr.dH, 206.17, 0.01, "SMR dH");
near(smr.dS, 214.62, 0.01, "SMR dS");
near(W.dG0(smr, 298.15) / 1000, 142.18, 0.01, "SMR dG0 at 298 K");
rel(W.Kc(smr, 298.15), 1.2e-25, 0.05, "SMR K at 298 K");
near(smr.dH * 1000 / smr.dS, 961, 0.5, "SMR dG0 = 0 at 961 K");
near(W.dG0(smr, 900) / 1000, 13.01, 0.01, "SMR dG0 at 900 K");
near(W.Kc(smr, 900), 0.176, 0.001, "SMR K at 900 K");
near(W.equilibrium(smr, 900, 1), 0.373, 0.0005, "SMR xi = 0.373 at 900 K, 1 bar");
near(W.fractions(smr, W.equilibrium(smr, 900, 1)).H2, 0.41, 0.005, "41% H2");
near(W.fractions(smr, W.equilibrium(smr, 900, 1)).CH4, 0.23, 0.005, "23% CH4");
near(W.equilibrium(smr, 900, 10), 0.126, 0.0005, "SMR xi = 0.126 at 10 bar");
near(W.Kc(smr, 1100), 26.3, 0.05, "SMR K at 1100 K");
near(W.equilibrium(smr, 1100, 1), 0.815, 0.0005, "SMR xi = 0.815 at 1100 K");
// water-gas shift
near(wgs.dH, -41.15, 0.01, "WGS dH");
// ammonia
near(nh3.dH, -91.88, 0.01, "NH3 dH");
near(nh3.dS, -198.11, 0.01, "NH3 dS");
rel(W.Kc(nh3, 298.15), 5.6e5, 0.02, "NH3 K at 298 K");
rel(W.Kc(nh3, 700), 3.2e-4, 0.02, "NH3 K at 700 K");
near(W.fractions(nh3, W.equilibrium(nh3, 700, 1)).NH3, 0.006, 0.0005, "0.6% NH3 at 700 K, 1 bar");
near(W.fractions(nh3, W.equilibrium(nh3, 700, 200)).NH3, 0.41, 0.005, "41% NH3 at 700 K, 200 bar");

// G(xi) structure
for (const [r, T, P] of [[smr, 900, 1], [smr, 700, 5], [wgs, 800, 1], [nh3, 700, 50]]) {
  const xe = W.equilibrium(r, T, P);
  near(W.dGr(r, T, P, xe), 0, 1e-6, `dGr = 0 at equilibrium (${r.name}, ${T} K)`);
  // numerical slope of G equals dGr
  for (const f of [0.1, 0.5, 0.9]) {
    const xi = f * r.xmax, h = 1e-6;
    const sl = (W.gibbs(r, T, P, xi + h).G - W.gibbs(r, T, P, xi - h).G) / (2 * h);
    rel(sl === 0 ? 1e-30 : sl, W.dGr(r, T, P, xi) === 0 ? 1e-30 : W.dGr(r, T, P, xi), 1e-5, `dG/dxi = dGr at xi = ${f} xmax (${r.name})`);
  }
  // the equilibrium is the minimum of G on a grid
  let best = Infinity, bx = 0;
  for (let i = 1; i < 20000; i++) { const xi = r.xmax * i / 20000, g = W.gibbs(r, T, P, xi).G; if (g < best) { best = g; bx = xi; } }
  near(bx, xe, r.xmax / 10000, `grid minimum of G at xi_eq (${r.name}, ${T} K)`);
  near(W.gibbs(r, T, P, 0).G, 0, 1e-9, "G is measured from the feed");
}
// pressure has no effect on the shift (dn = 0) and pushes SMR back
near(W.equilibrium(wgs, 800, 50), W.equilibrium(wgs, 800, 1), 1e-9, "WGS independent of pressure");
ok(W.equilibrium(nh3, 700, 100) > W.equilibrium(nh3, 700, 1), "pressure favors ammonia");
// law of mass action at equilibrium
rel(W.quotient(smr, 3, W.equilibrium(smr, 950, 3)), W.Kc(smr, 950), 1e-8, "Q = K at equilibrium");

console.log(fails ? `\n${fails} FAILED` : "\nall passed");
process.exit(fails ? 1 : 0);
