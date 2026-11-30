"""Module 1 schematics (CO2 and entropy).

    /Users/cophus/repos/quantem/.venv/bin/python scripts/schematics/make_entropy.py [name ...]

With no names, draws all of them.
"""
import sys

import numpy as np

from schemstyle import (ACCENT, BLUE, GOLD, GRAY, INSULATION, STEEL, TEXT,
                        Drawing, darken, lighten, mix)

SAND = "#c4a46b"
RESERVOIR = mix(ACCENT, GRAY, 0.45)


def gas(dr, x0, y0, x1, y1, n, seed, r=6.5):
    """Blue gas molecules in a box."""
    for p in dr.scatter_points(x0, y0, x1, y1, n, r + 2.5, seed=seed):
        dr.molecule(*p, r, BLUE)


def sand_pile(dr, cx, base_y, half_w, rows, seed=0, r=3.4):
    """A heap of sand grains on a piston, rows of grains narrowing upward."""
    rng = np.random.default_rng(seed)
    for k in range(rows):
        w = half_w * (1 - k / (rows + 0.6))
        y = base_y - r - k * (1.75 * r)
        n = max(1, int(2 * w / (2.05 * r)))
        xs = np.linspace(cx - w + r, cx + w - r, n) + rng.uniform(-0.6, 0.6, n)
        for x in xs:
            c = mix(SAND, "#ffffff", rng.uniform(-0.05, 0.12)) if rng.random() > 0.5 else darken(SAND, rng.uniform(0, 0.12))
            dr.circle(x, y + rng.uniform(-0.5, 0.5), r, fill=c, stroke=darken(SAND, 0.35), sw=0.6)
    return base_y - r - (rows - 1) * 1.75 * r - r


def cylinder(dr, cx, top, base, bore=140, wall=11):
    """Vertical steel cylinder in cross-section: two walls and a conducting base."""
    for x in (cx - bore / 2 - wall, cx + bore / 2):
        dr.rect(x, top, wall, base - top, fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.4), sw=1)
    # conducting base plate
    dr.rect(cx - bore / 2 - wall, base, bore + 2 * wall, 10,
            fill=dr.cyl_h("#b07850"), stroke=darken("#b07850", 0.4), sw=1)


def piston(dr, cx, y, bore=140, h=18):
    dr.rect(cx - bore / 2 + 1, y, bore - 2, h, fill=dr.cyl_h(STEEL), stroke=darken(STEEL, 0.4), sw=1, rx=2)


def dimension(dr, x, y_top, y_bot, label):
    dr.line(x, y_top, x, y_bot, stroke=GRAY, sw=1.1)
    for y in (y_top, y_bot):
        dr.line(x - 5, y, x + 5, y, stroke=GRAY, sw=1.1)
    dr.text(label, x + 10, (y_top + y_bot) / 2, anchor="start")


def free_vs_reversible_expansion():
    W, H = 900, 662
    dr = Drawing(W, H, font_size=17)
    L, R = 215, 700          # centers of the before and after states

    # ---------------- (a) free expansion ----------------
    dr.text("(a) free expansion", 20, 18, anchor="start", size=18)
    wall = 15
    y0, y1 = 66, 246
    ins = dr.hatch(darken(INSULATION, 0.3), spacing=7, width=1.3, bg=INSULATION)
    for cx, after in ((L, False), (R, True)):
        x0, x1 = cx - 150, cx + 150
        # insulation frame drawn as one even-odd path
        d = (f"M{x0},{y0}H{x1}V{y1}H{x0}Z "
             f"M{x0 + wall},{y0 + wall}V{y1 - wall}H{x1 - wall}V{y0 + wall}Z")
        dr.path(d, fill=ins, stroke=darken(INSULATION, 0.45), sw=1.2, fill_rule="evenodd")
        cy0, cy1 = y0 + wall, y1 - wall
        if not after:
            dr.rect(cx - 4, cy0, 8, cy1 - cy0, fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.4), sw=0.8)
            gas(dr, x0 + wall, cy0, cx - 4, cy1, 13, seed=3)
            dr.text("vacuum", (cx + 4 + x1 - wall) / 2, (cy0 + cy1) / 2)
        else:
            dr.line(cx, cy0 + 4, cx, cy1 - 4, stroke=GRAY, sw=1.2, dash="5 5", opacity=0.7)
            gas(dr, x0 + wall, cy0, x1 - wall, cy1, 13, seed=5)
    # labels
    dr.text("insulated rigid walls", L - 150, y1 + 24, anchor="start")
    dr.leader([(L - 150 + 95, y1 + 12), (L - 110, y1 - 7)])
    dr.text("partition", L + 75, y1 + 24, anchor="start")
    dr.leader([(L + 100, y1 + 12), (L + 3, y1 - 40)])
    dr.text("gas fills $2V$", R, y1 + 24)
    for xa, xb in ((L - 150, L - 2), (L + 2, L + 150)):
        dr.line(xa, y0 - 12, xb, y0 - 12, stroke=GRAY, sw=1.1)
        for x in (xa, xb):
            dr.line(x, y0 - 17, x, y0 - 7, stroke=GRAY, sw=1.1)
        dr.text("$V$", (xa + xb) / 2, y0 - 28)
    # transition arrow and result
    ya = (y0 + y1) / 2
    dr.arrow([(L + 175, ya), (R - 175, ya)], color=GRAY, sw=2.2, head=13)
    dr.text("partition removed", (L + R) / 2, ya - 24)
    dr.text("$W = 0,\\ \\ Q = 0$", (L + R) / 2, ya + 26)

    # ---------------- (b) reversible isothermal expansion ----------------
    dr.text("(b) reversible isothermal expansion", 20, 322, anchor="start", size=18)
    top, base = 356, 594
    bore = 140
    h_V = 85
    res_top, res_bot = base + 10, base + 52
    dr.rect(40, res_top, W - 80, res_bot - res_top, fill=dr.cyl_h(RESERVOIR),
            stroke=darken(RESERVOIR, 0.35), sw=1.2, rx=4)
    dr.text("reservoir at 298 K", W / 2, (res_top + res_bot) / 2, color="#ffffff")

    for cx, nV, seed, rows in ((L, 1, 11, 6), (R, 2, 12, 3)):
        gtop = base - nV * h_V
        dr.rect(cx - bore / 2, gtop, bore, base - gtop, fill=BLUE, opacity=0.10)
        gas(dr, cx - bore / 2, gtop, cx + bore / 2, base, 9, seed=seed, r=6)
        cylinder(dr, cx, top, base, bore=bore)
        piston(dr, cx, gtop - 18, bore=bore)
        pile_top = sand_pile(dr, cx, gtop - 18, 58, rows, seed=seed)
        dimension(dr, cx + bore / 2 + 26, gtop, base, "$V$" if nV == 1 else "$2V$")
        if nV == 2:
            # heat in from the reservoir, work out as the load rises
            dr.block_arrow((cx - 30, res_bot - 8), (cx - 30, base - 40), ACCENT, shaft=13, head=28, head_len=20)
            dr.text("$Q$", cx - 52, base - 30, color=ACCENT, size=19)
            dr.block_arrow((cx + 45, pile_top + 4), (cx + 45, top - 2), GOLD, shaft=13, head=28, head_len=18)
            dr.text("$W$", cx + 66, top - 4, color=GOLD, size=19, anchor="start")

    # labels on the left of the first cylinder
    gtop = base - h_V
    lx = L - bore / 2 - 30
    dr.text("sand", lx, gtop - 46, anchor="end")
    dr.leader([(lx + 4, gtop - 46), (L - 30, gtop - 28)])
    dr.text("piston", lx, gtop - 9, anchor="end")
    dr.leader([(lx + 4, gtop - 9), (L - bore / 2 + 14, gtop - 9)])
    dr.text("1 mol gas", lx, gtop + 40, anchor="end")
    dr.leader([(lx + 4, gtop + 40), (L - bore / 2 + 20, gtop + 40)])
    dr.text("copper base", lx, base + 1, anchor="end")
    dr.leader([(lx + 4, base + 1), (L - bore / 2 - 6, base + 5)])

    ya = top + 120
    dr.arrow([(L + 175, ya), (R - 175, ya)], color=GRAY, sw=2.2, head=13)
    dr.text("grains removed\none at a time", (L + R) / 2, ya - 34)
    dr.text("$W = Q = RT\\,\\ln 2$", (L + R) / 2, ya + 28)

    dr.save("free-vs-reversible-expansion.svg")


DRAWINGS = {
    "free-vs-reversible-expansion": free_vs_reversible_expansion,
}

if __name__ == "__main__":
    for name in sys.argv[1:] or DRAWINGS:
        DRAWINGS[name]()
