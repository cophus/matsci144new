// Unit tests for the physics in widgets/carnot-cycle.js.
// Run: node --experimental-detect-module widgets/tests/carnot-cycle.test.mjs
import assert from "node:assert/strict";
import cc from "../carnot-cycle.js";

const { cycle, pathPoint } = cc;
const R = 8.314462618;
const close = (a, b, tol, msg) =>
  assert.ok(Math.abs(a - b) <= tol, `${msg}: got ${a}, expected ${b} (tol ${tol})`);

for (const gamma of [5 / 3, 7 / 5]) {
  for (const [TH, TC, r] of [[600, 300, 2.5], [900, 250, 4], [400, 350, 1.2]]) {
    const c = cycle({ TH, TC, r, gamma });
    const tag = `TH=${TH} TC=${TC} r=${r} g=${gamma.toFixed(3)}`;
    // 1. reversible cycle reaches the Carnot efficiency, and W = QH - QC
    close(c.eta, 1 - TC / TH, 1e-12, `Carnot efficiency ${tag}`);
    close(c.W, c.QH - c.QC, 1e-9, `first law ${tag}`);
    assert.ok(c.QC > 0 && c.QC < c.QH, `QC is a positive magnitude below QH ${tag}`);
    close(c.QH, R * TH * Math.log(r), 1e-9, `QH ${tag}`);
    close(c.Sgen, 0, 1e-12, `no entropy generated ${tag}`);
    // 2. adiabats: P V^gamma constant on steps 2 and 4, and the cycle closes
    close(c.P[1] * c.V[1] ** gamma, c.P[2] * c.V[2] ** gamma, 1e-9 * c.P[1] * c.V[1] ** gamma, `adiabat 2-3 ${tag}`);
    close(c.P[3] * c.V[3] ** gamma, c.P[0] * c.V[0] ** gamma, 1e-9 * c.P[0] * c.V[0] ** gamma, `adiabat 4-1 ${tag}`);
    const end = pathPoint(c, 3.999999999);
    close(end.V, c.V[0], 1e-4, `cycle closes in V ${tag}`);
    close(end.T, c.Th, 1e-3, `cycle closes in T ${tag}`);
    // 3. entropy: S2 - S1 = R ln r, constant on the adiabats, back to zero
    close(pathPoint(c, 1).S, R * Math.log(r), 1e-9, `S2 ${tag}`);
    close(pathPoint(c, 1.5).S, R * Math.log(r), 1e-9, `S on adiabat ${tag}`);
    close(pathPoint(c, 3.5).S, 0, 1e-9, `S on return adiabat ${tag}`);
    // 4. the enclosed P-V area equals W (P in bar, V in L: 1 bar L = 100 J)
    let area = 0;
    const N = 200000;
    let p0 = pathPoint(c, 0);
    for (let j = 1; j <= N; j++) {
      const p1 = pathPoint(c, (4 * j / N) % 4);
      area += 0.5 * (p0.P + p1.P) * (p1.V - p0.V) * 100;
      p0 = p1;
    }
    close(area, c.W, 2e-4 * c.W, `P-V area ${tag}`);
    // and the enclosed T-S area equals the net heat QH - QC
    let tsArea = 0;
    p0 = pathPoint(c, 0);
    for (let j = 1; j <= N; j++) {
      const p1 = pathPoint(c, (4 * j / N) % 4);
      tsArea += 0.5 * (p0.T + p1.T) * (p1.S - p0.S);
      p0 = p1;
    }
    close(tsArea, c.QH - c.QC, 2e-4 * c.W, `T-S area ${tag}`);
  }
}

// 5. finite temperature drop: efficiency below Carnot, Sgen > 0, and the
//    Gouy-Stodola theorem: lost work TC Sgen = QH etaC - W
for (const dT of [10, 40, 100]) {
  const c = cycle({ TH: 700, TC: 300, r: 2, gamma: 7 / 5, dT });
  assert.ok(c.eta < c.etaC && c.Sgen > 0, `irreversible dT=${dT}`);
  close(c.eta, 1 - (300 + dT) / (700 - dT), 1e-12, `endoreversible efficiency dT=${dT}`);
  close(c.lost, c.QH * c.etaC - c.W, 1e-9, `Gouy-Stodola dT=${dT}`);
  close(c.etaII, c.eta / c.etaC, 1e-12, `second-law efficiency dT=${dT}`);
}
assert.equal(cycle({ TH: 400, TC: 350, r: 2, gamma: 5 / 3, dT: 30 }), null, "isotherms cross");

// 6. hand-checked default: 600 K / 300 K, r = 2.5, monatomic
const d = cycle({ TH: 600, TC: 300, r: 2.5, gamma: 5 / 3 });
close(d.QH / 1000, 4.571, 0.001, "default QH kJ/mol");
close(d.W / 1000, 2.285, 0.001, "default W kJ/mol");
close(d.V[2], 70.71, 0.01, "default V3 L");
close(d.P[0], 4.989, 0.001, "default P1 bar");
console.log("carnot-cycle: all tests passed");
