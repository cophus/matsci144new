"""Module 1 schematics (CO2 and entropy).

    /Users/cophus/repos/quantem/.venv/bin/python scripts/schematics/make_entropy.py [name ...]

With no names, draws all of them.
"""
import sys

import numpy as np

from schemstyle import (ACCENT, ALUMINUM, BLUE, CERAMIC, CONCRETE, COPPER, GOLD, GRAY,
                        GREEN, INSULATION, SOIL, STEEL, TEXT, Drawing, darken,
                        lighten, mix)

SAND = "#c4a46b"
RESERVOIR = mix(ACCENT, GRAY, 0.45)
COLD_RES = mix(BLUE, GRAY, 0.35)
N2C = BLUE                       # N2 and other gases
CO2C = ACCENT                    # CO2
CORK = "#a07a52"


def n2(dr, x, y, r=6.0, angle=0.0):
    dr.diatomic(x, y, r, N2C, angle)


def co2(dr, x, y, r=5.4, angle=0.0):
    dr.triatomic(x, y, r, CO2C, center=darken(GRAY, 0.25), angle=angle)


def mixture(dr, pts, kinds, seed=0, r_n2=6.0, r_co2=5.4):
    rng = np.random.default_rng(seed)
    for p, k in zip(pts, kinds):
        a = rng.uniform(0, np.pi)
        (co2 if k else n2)(dr, *p, r_co2 if k else r_n2, a)


def legend_gases(dr, x, y, other="N$_2$", gap=110):
    n2(dr, x, y)
    dr.text(other, x + 16, y, anchor="start")
    co2(dr, x + gap + 6, y)
    dr.text("CO$_2$", x + gap + 24, y, anchor="start")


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


# ===================================================================== L1 ==
def gas_box(dr, x0, y0, w, h, wall=9):
    """Rigid steel box in cross-section; returns the interior rectangle."""
    d = (f"M{x0},{y0}H{x0 + w}V{y0 + h}H{x0}Z "
         f"M{x0 + wall},{y0 + wall}V{y0 + h - wall}H{x0 + w - wall}V{y0 + wall}Z")
    dr.path(d, fill=dr.linear([(0, lighten(STEEL, 0.2)), (1, darken(STEEL, 0.2))], 0, 0, 1, 1),
            stroke=darken(STEEL, 0.45), sw=1.1, fill_rule="evenodd")
    dr.rect(x0 + wall, y0 + wall, w - 2 * wall, h - 2 * wall, fill=BLUE, opacity=0.07)
    return x0 + wall, y0 + wall, x0 + w - wall, y0 + h - wall


def partial_pressure_box():
    W, H = 900, 400
    dr = Drawing(W, H, font_size=17)
    bw, bh, by = 230, 170, 108
    centers = (150, 450, 750)
    # one set of molecule positions, shared by the three boxes
    rng = np.random.default_rng(4)
    ix0, iy0, ix1, iy1 = 0, 0, bw - 18, bh - 18
    pts = dr.scatter_points(ix0 + 4, iy0 + 4, ix1 - 4, iy1 - 4, 16, 15, seed=8)
    kinds = np.zeros(16, int)
    kinds[rng.choice(16, 4, replace=False)] = 1          # x_CO2 = 4/16 = 0.25
    show = ((0, 1), (0,), (1,))
    reading = (0.8, 0.6, 0.2)
    rtext = ("$P$", "$0.75\\,P$", "$0.25\\,P$")
    title = ("N$_2$ and CO$_2$ mixed", "N$_2$ alone", "CO$_2$ alone")
    sub = ("total pressure $P$", "$p_{\\mathrm{N_2}} = x_{\\mathrm{N_2}}P$", "$p_{\\mathrm{CO_2}} = x_{\\mathrm{CO_2}}P$")
    for cx, s, rd, rt, t1, t2 in zip(centers, show, reading, rtext, title, sub):
        x0 = cx - bw / 2
        # gauge on a short stub
        dr.rect(cx - 5, by - 26, 10, 26, fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.45), sw=0.8)
        dr.gauge(cx, by - 52, 27, rd)
        dr.text(rt, cx + 40, by - 52, anchor="start", size=18)
        ix, iy, _, _ = gas_box(dr, x0, by, bw, bh)
        sel = [(ix + p[0], iy + p[1]) for p, k in zip(pts, kinds) if k in s]
        ks = [k for k in kinds if k in s]
        mixture(dr, sel, ks, seed=2)
        dr.text(t1, cx, by + bh + 28)
        dr.text(t2, cx, by + bh + 56)
    dr.text("$x_{\\mathrm{CO_2}} = 0.25$, $x_{\\mathrm{N_2}} = 0.75$", 150, H - 22)
    dr.text("same $V$ and $T$", 450, H - 22)
    dr.text("$P = p_{\\mathrm{N_2}} + p_{\\mathrm{CO_2}}$", 750, H - 22)
    dr.save("partial-pressure-box.svg")


def tree(dr, x, ground, h, seed):
    dr.rect(x - 4, ground - h * 0.45, 8, h * 0.45, fill=dr.cyl_v("#7a5a3c"), stroke=darken("#7a5a3c", 0.4), sw=0.8)
    from schemstyle import blob_d
    c = mix(GREEN, "#5c8a3a", 0.5)
    dr.path(blob_d(x, ground - h * 0.68, h * 0.32, h * 0.36, rough=0.14, seed=seed),
            fill=dr.sphere(c), stroke=darken(c, 0.35), sw=0.8)


def stack(dr, x, top, ground, w):
    dr.polygon([(x - w / 2, ground), (x - w * 0.36, top), (x + w * 0.36, top), (x + w / 2, ground)],
               fill=dr.cyl_v(CONCRETE), stroke=darken(CONCRETE, 0.45), sw=1)
    for k in (0.2, 0.5):
        y = top + k * (ground - top) * 0.3
        dr.line(x - w * 0.38, y, x + w * 0.38, y, stroke=ACCENT, sw=3, cap="butt", opacity=0.8)


def plume(dr, x, y, seed, n=5, scale=1.0, drift=1.0):
    rng = np.random.default_rng(seed)
    for k in range(n):
        dr.ellipse(x + drift * k * 16 * scale + rng.uniform(-3, 3), y - k * 12 * scale,
                   (12 + 5 * k) * scale, (8 + 3 * k) * scale, fill="#d8dadc", opacity=0.5 - 0.06 * k)


def sample_circle(dr, cx, cy, r, n_co2, seed, n=28, src=None):
    if src is not None:
        for s in (-1, 1):
            dr.line(src[0], src[1], cx + s * r * 0.82, cy - r * 0.57, stroke=GRAY, sw=1, opacity=0.7)
        dr.circle(*src, 3, fill=GRAY)
    dr.circle(cx, cy, r, fill="#ffffff", opacity=0.10)
    clip = dr.clip(f'<circle cx="{cx}" cy="{cy}" r="{r - 2}"/>')
    rng = np.random.default_rng(seed + 1)
    a = 25.0                                          # jittered hexagonal grid
    pts = [np.array([cx + (i + 0.5 * (j % 2)) * a + rng.uniform(-4, 4), cy + j * a * 0.87 + rng.uniform(-3, 3)])
           for j in range(-4, 5) for i in range(-4, 5)]
    pts = [p for p in pts if np.hypot(p[0] - cx, p[1] - cy) < r - 9]
    pts = [pts[i] for i in rng.permutation(len(pts))[:n]]
    kinds = np.zeros(len(pts), int)
    kinds[rng.choice(len(pts), n_co2, replace=False)] = 1
    dr.open_group(clip_path=clip)
    mixture(dr, pts, kinds, seed=seed, r_n2=5.0, r_co2=4.7)
    dr.close_group()
    dr.circle(cx, cy, r, stroke=GRAY, sw=1.6)


def co2_sources():
    W, H = 900, 560
    dr = Drawing(W, H, font_size=17)
    G = 276
    cxs = (112, 337, 562, 787)
    # ground strip
    dr.rect(0, G, W, 16, fill=dr.linear([(0, SOIL), (1, darken(SOIL, 0.15))], 0, 0, 0, 1))
    dr.line(0, G, W, G, stroke=mix(GREEN, SOIL, 0.35), sw=4, cap="butt")
    for x in (225, 450, 675):
        dr.line(x, 40, x, H - 30, stroke=GRAY, sw=1, dash="3 5", opacity=0.5)

    # ---- ambient air: trees and moving air
    cx = cxs[0]
    tree(dr, cx - 58, G, 92, 1)
    tree(dr, cx + 52, G, 70, 2)
    for k, y in enumerate((150, 178, 206)):
        xs = np.linspace(cx - 85, cx + 85, 20)
        pts = np.stack([xs, y + 5 * np.sin(xs / 18 + k)], axis=1)
        dr.arrow(pts, color=lighten(GRAY, 0.2), sw=1.6, head=8)
    src0 = (cx, 178)

    # ---- natural gas combined cycle plant
    cx = cxs[1]
    dr.box3d(cx - 90, G - 52, 92, 52, 26, mix(CONCRETE, BLUE, 0.15))     # gas turbine hall
    dr.box3d(cx + 2, G - 82, 50, 82, 26, mix(CONCRETE, GRAY, 0.2))       # heat recovery boiler
    stack(dr, cx + 62, G - 130, G - 70, 18)
    plume(dr, cx + 68, G - 144, 3, n=4, scale=0.8)
    dr.text("gas turbine", cx - 48, G - 24, size=13, color="#ffffff")
    src1 = (cx + 76, G - 152)

    # ---- coal-fired plant
    cx = cxs[2]
    dr.polygon([(cx - 96, G), (cx - 78, G - 22), (cx - 52, G - 28), (cx - 34, G)], fill=dr.linear(
        [(0, "#4a4744"), (1, "#2e2c2a")], 0, 0, 0, 1), stroke="#252321", sw=1)
    dr.line(cx - 60, G - 24, cx - 20, G - 112, stroke=darken(STEEL, 0.3), sw=5, cap="butt")
    dr.box3d(cx - 30, G - 122, 74, 122, 26, mix(CONCRETE, SOIL, 0.2))     # boiler house
    stack(dr, cx + 72, G - 170, G, 22)
    plume(dr, cx + 78, G - 184, 5, n=4, scale=0.8)
    dr.text("coal", cx - 64, G + 26, size=14)
    src2 = (cx + 86, G - 192)

    # ---- CO2 pipeline with its compressor station
    cx = cxs[3]
    dr.box3d(cx - 92, G - 70, 70, 70, 22, mix(CONCRETE, GREEN, 0.12))
    dr.text("compressor", cx - 57, G + 26, size=14)
    pipe_pts = [(cx - 20, G - 30), (cx + 96, G - 30)]
    dr.pipe(pipe_pts, CO2C, width=18)
    for x in (cx + 10, cx + 60):
        dr.rect(x - 3, G - 22, 6, 22, fill=darken(STEEL, 0.2))
    dr.chevrons(pipe_pts, lighten(CO2C, 0.6), every=40, size=4)
    src3 = (cx + 40, G - 30)

    titles = ("ambient air", "natural gas\ncombined cycle plant", "coal-fired\npower plant", "CO$_2$ pipeline")
    values = ("about 420 ppm", "about 3 to 4%", "about 12 to 15%", "above 95%")
    n_co2 = (0, 1, 4, 27)
    for cx, t, v, n, src, sd in zip(cxs, titles, values, n_co2, (src0, src1, src2, src3), (11, 12, 13, 14)):
        dr.text(t, cx, 30 if "\n" not in t else 40, size=17)
        sample_circle(dr, cx, 392, 76, n, sd, src=src)
        dr.text(v, cx, 496)
        dr.text("CO$_2$ mole fraction", cx, 520, size=14, color=GRAY)
    legend_gases(dr, 330, H - 12, other="N$_2$ and other gases", gap=220)
    dr.save("co2-sources.svg")


# ===================================================================== L2 ==
def boundary(dr, x0, y0, x1, y1, rx=8):
    dr.rect(x0, y0, x1 - x0, y1 - y0, rx=rx, stroke=GREEN, sw=2, stroke_dasharray="7 5")


def flask(dr, cx, top, bot, w):
    """Vacuum flask cut open: double wall, vacuum gap, stopper, liquid inside."""
    r = w / 2
    outer = (f"M{cx - r},{top + 30}V{bot - 24}Q{cx - r},{bot} {cx - r + 24},{bot}H{cx + r - 24}"
             f"Q{cx + r},{bot} {cx + r},{bot - 24}V{top + 30}Z")
    dr.path(outer, fill=dr.cyl_v(mix(STEEL, BLUE, 0.15)), stroke=darken(STEEL, 0.45), sw=1.2)
    g = 9
    inner = (f"M{cx - r + g},{top + 30}V{bot - 24 - g}Q{cx - r + g},{bot - g} {cx - r + 24},{bot - g}H{cx + r - 24}"
             f"Q{cx + r - g},{bot - g} {cx + r - g},{bot - 24 - g}V{top + 30}Z")
    dr.path(inner, fill="#ffffff", opacity=0.12)
    dr.path(inner, fill="none", stroke=darken(STEEL, 0.3), sw=1, stroke_dasharray="2 3")
    g2 = 15
    dr.rect(cx - r + g2, top + 30, w - 2 * g2, bot - top - 30 - g2, rx=12,
            fill=dr.cyl_v(ALUMINUM), stroke=darken(ALUMINUM, 0.4), sw=1)
    lx0, lx1 = cx - r + g2 + 4, cx + r - g2 - 4
    lvl = top + 98
    dr.rect(lx0, lvl, lx1 - lx0, bot - g2 - 4 - lvl, rx=9, fill=dr.cyl_v(mix(BLUE, GRAY, 0.2)))
    # neck and stopper
    dr.rect(cx - r * 0.55, top, r * 1.1, 34, fill=dr.cyl_v(CORK), stroke=darken(CORK, 0.45), sw=1, rx=3)
    return lx0, top + 34, lx1, bot - g2


def cylinder_h_piston(dr, cx, top, base, bore, piston_y, gas_seed, n_gas=9, wall=11, base_color=COPPER):
    gtop = piston_y + 18
    dr.rect(cx - bore / 2, gtop, bore, base - gtop, fill=BLUE, opacity=0.10)
    gas(dr, cx - bore / 2, gtop, cx + bore / 2, base, n_gas, seed=gas_seed, r=6)
    for x in (cx - bore / 2 - wall, cx + bore / 2):
        dr.rect(x, top, wall, base - top, fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.4), sw=1)
    dr.rect(cx - bore / 2 - wall, base, bore + 2 * wall, 10, fill=dr.cyl_h(base_color),
            stroke=darken(base_color, 0.4), sw=1)
    piston(dr, cx, piston_y, bore=bore)
    return gtop


def system_types():
    W, H = 900, 450
    dr = Drawing(W, H, font_size=17)
    cxs = (150, 450, 750)
    for cx, t in zip(cxs, ("isolated", "closed", "open")):
        dr.text(t, cx, 24, size=19)

    # ---- isolated: a vacuum flask
    cx = cxs[0]
    lx0, ly0, lx1, ly1 = flask(dr, cx, 62, 330, 150)
    boundary(dr, lx0 - 3, ly0 + 4, lx1 + 3, ly1 + 3)
    dr.text("vacuum gap", cx - 92, 352, anchor="start", size=15)
    dr.leader([(cx - 60, 342), (cx - 70, 300)])

    # ---- closed: gas under a piston, heated from below
    cx = cxs[1]
    top, base, bore = 90, 300, 140
    gtop = cylinder_h_piston(dr, cx, top, base, bore, 172, 21)
    dr.rect(cx - 6, 92, 12, 80, fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.4), sw=0.8)
    boundary(dr, cx - bore / 2 + 3, gtop + 3, cx + bore / 2 - 3, base - 3, rx=4)
    dr.block_arrow((cx, 360), (cx, base + 14), ACCENT, shaft=14, head=30, head_len=18)
    dr.text("$Q$", cx + 26, 350, color=ACCENT, size=19, anchor="start")
    dr.block_arrow((cx + 42, 150), (cx + 42, 76), GOLD, shaft=14, head=30, head_len=18)
    dr.text("$W$", cx + 92, 90, color=GOLD, size=19, anchor="start")

    # ---- open: a steam turbine
    cx = cxs[2]
    ty = 200
    tx0, tx1 = cx - 70, cx + 50
    inlet = [(cx - 115, 92), (cx - 115, ty), (tx0 + 2, ty)]
    dr.pipe(inlet, GOLD, width=16)
    dr.chevrons(inlet, lighten(GOLD, 0.6), every=50, size=4)
    exh = [(tx1 - 26, ty + 40), (tx1 - 26, 340)]
    dr.pipe(exh, lighten(GOLD, 0.3), width=26)
    dr.chevrons(exh, lighten(GOLD, 0.7), every=50, size=5)
    dr.compressor(tx0, ty, tx1 - tx0, 104, flip=True)
    for x in np.linspace(tx0 + 12, tx1 - 10, 6):
        hh = 16 + (x - tx0) / (tx1 - tx0) * 30
        dr.line(x, ty - hh, x, ty + hh, stroke=lighten(STEEL, 0.5), sw=3, cap="butt", opacity=0.85)
    dr.rect(tx1, ty - 5, 52, 10, fill=dr.cyl_h(darken(STEEL, 0.1)), stroke=darken(STEEL, 0.5), sw=0.8)
    boundary(dr, tx0 - 22, ty - 68, tx1 + 22, ty + 66)
    dr.block_arrow((tx1 + 30, ty - 30), (tx1 + 92, ty - 30), GOLD, shaft=14, head=30, head_len=18)
    dr.text("$W$", tx1 + 70, ty - 62, color=GOLD, size=19)
    dr.text("steam in", cx - 98, 84, anchor="start", size=15, color=darken(GOLD, 0.1))
    dr.text("steam out", tx1 - 4, 360, anchor="start", size=15, color=darken(GOLD, 0.1))

    rows = (("no energy or matter", "crosses the boundary"),
            ("energy crosses,", "matter does not"),
            ("energy and matter", "cross the boundary"))
    for cx, (a, b) in zip(cxs, rows):
        dr.text(a, cx, 394)
        dr.text(b, cx, 418)
    dr.line(30, 440, 70, 440, stroke=GREEN, sw=2, dash="7 5")
    dr.text("boundary", 78, 440, anchor="start", size=15)
    dr.save("system-types.svg")


def piston_work():
    W, H = 900, 400
    dr = Drawing(W, H, font_size=17)
    cy, ry, ex = 180, 92, 24          # axis height, bore radius, end-ellipse half width
    x0, x1 = 110, 690                 # cylinder ends
    xp, dx = 430, 90                  # piston face and displacement
    # back end cap and the bore
    dr.ellipse(x0, cy, ex, ry, fill=dr.cyl_h(STEEL), stroke=darken(STEEL, 0.45), sw=1.2)
    dr.rect(x0, cy - ry, x1 - x0, 2 * ry, fill=BLUE, opacity=0.06)
    # gas
    gas(dr, x0 + 10, cy - ry + 10, xp - 30, cy + ry - 10, 14, seed=31, r=6.5)
    # swept volume dV
    dr.path(f"M{xp},{cy - ry}H{xp + dx}A{ex},{ry} 0 0 1 {xp + dx},{cy + ry}H{xp}A{ex},{ry} 0 0 0 {xp},{cy - ry}Z",
            fill=GOLD, opacity=0.22)
    # piston (thickness drawn to the left of its face)
    th = 26
    dr.path(f"M{xp - th},{cy - ry}H{xp}V{cy + ry}H{xp - th}A{ex},{ry} 0 0 1 {xp - th},{cy - ry}Z",
            fill=dr.cyl_h(STEEL), stroke=darken(STEEL, 0.45), sw=1.1)
    dr.ellipse(xp, cy, ex, ry, fill=dr.linear([(0, lighten(STEEL, 0.35)), (1, darken(STEEL, 0.15))], 0, 0, 1, 1),
               stroke=darken(STEEL, 0.45), sw=1.2)
    # rod
    dr.rect(xp, cy - 9, 360, 18, fill=dr.cyl_h(darken(STEEL, 0.05)), stroke=darken(STEEL, 0.45), sw=1)
    # moved position, dashed
    dr.ellipse(xp + dx, cy, ex, ry, stroke=GRAY, sw=1.4, stroke_dasharray="6 4")
    # bore walls drawn last so they sit in front
    for y in (cy - ry, cy + ry):
        dr.line(x0, y, x1, y, stroke=darken(STEEL, 0.2), sw=5, cap="butt")
    dr.ellipse(x1, cy, ex, ry, stroke=darken(STEEL, 0.2), sw=4)
    # external pressure on the face, gas pressure from inside
    for y in (cy - 62, cy - 34, cy + 34, cy + 62):
        dr.arrow([(xp + 70, y), (xp + 14, y)], color=GRAY, sw=2, head=10)
    dr.text("$P_{\\mathrm{ext}}$", xp + dx + 60, cy - 48, size=19, anchor="start")
    for y in (cy - 50, cy + 50):
        dr.arrow([(xp - 82, y), (xp - 34, y)], color=darken(BLUE, 0.15), sw=2, head=10)
    dr.text("$P$", xp - 98, cy - 2, size=19, color=darken(BLUE, 0.15))
    # dimensions and labels
    dr.dim_h(xp, xp + dx, cy - ry - 22, "$\\mathrm{d}x$")
    dr.text("piston of area $A$", xp + 6, cy + ry + 40, anchor="end")
    dr.leader([(xp - 30, cy + ry + 28), (xp - 8, cy + 60)])
    dr.text("$\\mathrm{d}V = A\\,\\mathrm{d}x$", xp + dx + 40, cy + ry + 40, anchor="start")
    dr.leader([(xp + dx + 36, cy + ry + 34), (xp + dx / 2 + 6, cy + 66)])
    dr.text("gas", x0 + 60, cy - ry - 22)
    dr.text("$\\delta W = P_{\\mathrm{ext}}A\\,\\mathrm{d}x = P_{\\mathrm{ext}}\\,\\mathrm{d}V$", W / 2, H - 28, size=20)
    dr.save("piston-work.svg")


def weight(dr, cx, y_bot, w, h, label="mass"):
    dr.box3d(cx - w / 2, y_bot - h, w, h, 16, darken(STEEL, 0.15))
    if label:
        dr.text(label, cx, y_bot - h / 2, color="#ffffff", size=15)


def burner(dr, cx, y, seed=0):
    dr.rect(cx - 26, y + 34, 52, 10, fill=dr.cyl_h(STEEL), stroke=darken(STEEL, 0.45), sw=0.8, rx=2)
    dr.rect(cx - 8, y + 14, 16, 22, fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.45), sw=0.8)
    for k, dx in enumerate((-24, 0, 24)):
        dr.flame(cx + dx, y + 16, 22, 40 if dx == 0 else 30, seed=seed + k)


def heating_v_and_p():
    W, H = 900, 520
    dr = Drawing(W, H, font_size=17)
    L, R = 225, 665
    top, base, bore = 90, 330, 150
    dr.text("(a) rigid container", L, 24, size=18)
    dr.text("(b) free piston under a weight", R, 24, size=18)

    # (a) rigid closed cylinder with a bolted lid
    gtop = 120
    dr.rect(L - bore / 2, gtop, bore, base - gtop, fill=BLUE, opacity=0.10)
    gas(dr, L - bore / 2, gtop, L + bore / 2, base, 11, seed=41, r=6)
    for x in (L - bore / 2 - 11, L + bore / 2):
        dr.rect(x, gtop - 10, 11, base - gtop + 10, fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.4), sw=1)
    dr.rect(L - bore / 2 - 22, gtop - 22, bore + 44, 14, fill=dr.cyl_h(STEEL), stroke=darken(STEEL, 0.45), sw=1)
    for x in (L - bore / 2 - 14, L + bore / 2 + 14):
        dr.rect(x - 4, gtop - 30, 8, 8, fill=darken(STEEL, 0.3))
    dr.rect(L - bore / 2 - 11, base, bore + 22, 10, fill=dr.cyl_h(COPPER), stroke=darken(COPPER, 0.4), sw=1)
    burner(dr, L, base + 18, seed=1)
    dr.block_arrow((L - 60, base + 62), (L - 60, base + 12), ACCENT, shaft=14, head=30, head_len=18)
    dr.text("$Q_V$", L - 84, base + 46, color=ACCENT, size=19, anchor="end")
    dr.text("volume fixed", L + bore / 2 + 22, 200, anchor="start", size=15)
    dr.text("$Q_V = \\Delta U$", L, 444, size=20)
    dr.text("all of the heat raises $U$", L, 474, size=16)

    # (b) free piston carrying a weight, after heating
    p0, p1 = 196, 140                    # piston top before and after
    gtop = cylinder_h_piston(dr, R, 96, base, bore, p1, 42, n_gas=11)
    dr.rect(R - bore / 2 + 1, p0, bore - 2, 18, stroke=GRAY, sw=1.4, stroke_dasharray="6 4")
    weight(dr, R, p1, 88, 46)
    dr.dim_v(R + bore / 2 + 30, p1 + 18, p0 + 18, "$\\Delta V$")
    burner(dr, R, base + 18, seed=4)
    dr.block_arrow((R - 60, base + 62), (R - 60, base + 12), ACCENT, shaft=14, head=30, head_len=18)
    dr.text("$Q_P$", R - 84, base + 46, color=ACCENT, size=19, anchor="end")
    dr.block_arrow((R, p1 - 54), (R, p1 - 92), GOLD, shaft=14, head=30, head_len=16)
    dr.text("$W = P\\Delta V$", R + 24, p1 - 80, color=GOLD, size=19, anchor="start")
    dr.text("$Q_P = \\Delta U + P\\Delta V = \\Delta H$", R, 444, size=20)
    dr.text("part of the heat lifts the weight", R, 474, size=16)

    dr.text("same gas, same $\\Delta T$:  $Q_P > Q_V$, so $C_P > C_V$", W / 2, H - 10, size=18)
    dr.save("heating-v-and-p.svg")


# ===================================================================== L3 ==
HOT = mix(ACCENT, "#e07a2a", 0.3)
COLD = mix(BLUE, GRAY, 0.2)


def heat_flow_sgen():
    W, H = 900, 400
    dr = Drawing(W, H, font_size=17)
    by0, by1 = 110, 280
    dr.box3d(50, by0, 190, by1 - by0, 40, HOT)
    dr.box3d(630, by0, 190, by1 - by0, 40, COLD)
    dr.text("$T_H$", 145, 182, color="#ffffff", size=30)
    dr.text("hot block", 145, 226, color="#ffffff", size=17)
    dr.text("$T_C$", 725, 182, color="#ffffff", size=30)
    dr.text("cold block", 725, 226, color="#ffffff", size=17)
    # insulated copper bar
    y0, y1 = 176, 214
    ins = dr.hatch(darken(INSULATION, 0.3), spacing=7, width=1.3, bg=INSULATION)
    dr.rect(240, y0 - 22, 390, y1 - y0 + 44, fill=ins, stroke=darken(INSULATION, 0.45), sw=1)
    dr.rect(240, y0, 390, y1 - y0, fill=dr.linear([(0, mix(COPPER, ACCENT, 0.35)), (1, mix(COPPER, BLUE, 0.45))]),
            stroke=darken(COPPER, 0.4), sw=1)
    dr.rect(240, y0, 390, y1 - y0, fill=dr.linear([(0, "#ffffff", 0.25), (0.4, "#ffffff", 0), (1, "#000000", 0.2)], 0, 0, 0, 1))
    dr.block_arrow((300, 112), (570, 112), ACCENT, shaft=16, head=34, head_len=22)
    dr.text("$Q$", 435, 82, color=ACCENT, size=22)
    dr.text("copper bar in insulation", 435, 262, size=16)
    dr.text("loses entropy $Q/T_H$", 145, 312)
    dr.text("gains entropy $Q/T_C$", 725, 312)
    dr.text("$S_{\\mathrm{gen}} = \\dfrac{Q}{T_C} - \\dfrac{Q}{T_H} > 0$  when  $T_H > T_C$", W / 2, 362, size=20)
    dr.save("heat-flow-sgen.svg")


ATOM = mix(STEEL, BLUE, 0.35)


def third_law_crystal():
    W, H = 900, 430
    dr = Drawing(W, H, font_size=17)
    nx, ny, a, r = 7, 6, 46, 15
    rng = np.random.default_rng(5)
    for cx, hot in ((225, False), (675, True)):
        x0 = cx - (nx - 1) * a / 2
        y0 = 90
        vac = (4, 2) if hot else None
        for j in range(ny):
            for i in range(nx):
                x, y = x0 + i * a, y0 + j * a
                if hot and (i, j) == vac:
                    dr.circle(x, y, r, stroke=GRAY, sw=1.4, stroke_dasharray="4 3")
                    continue
                if hot:
                    th = rng.uniform(0, 2 * np.pi)
                    u = np.array([np.cos(th), np.sin(th)])
                    amp = rng.uniform(4, 7)
                    for s in (-1, 1):
                        dr.circle(x + s * amp * u[0], y + s * amp * u[1], r, fill=ATOM, opacity=0.22)
                    dx, dy = rng.uniform(-3, 3, 2)
                    dr.molecule(x + dx, y + dy, r, ATOM)
                else:
                    dr.molecule(x, y, r, ATOM)
        if hot:
            vx, vy = x0 + vac[0] * a, y0 + vac[1] * a
            dr.text("vacancy", cx + 190, 52, anchor="end", size=16)
            dr.leader([(vx + 6, 62), (vx, vy - r - 3)])
    dr.text("perfect crystal at 0 K", 225, 30, size=19)
    dr.text("the same crystal at 298 K", 675, 30, size=19)
    dr.text("one arrangement, $\\Omega = 1$", 225, 362)
    dr.text("$S = k_B \\ln 1 = 0$", 225, 392)
    dr.text("vibrating atoms and vacancies", 675, 362)
    dr.text("many arrangements, $S > 0$", 675, 392)
    dr.save("third-law-crystal.svg")


# ===================================================================== L4 ==
def porous_piston(dr, x, y0, y1, color, w=10):
    pat = dr.hatch(color, spacing=6, width=2.2, angle=0, bg=lighten(color, 0.55))
    dr.rect(x - w / 2, y0, w, y1 - y0, fill=pat, stroke=darken(color, 0.2), sw=1.4, stroke_dasharray="4 3")


def reversible_separation():
    W, H = 900, 700
    dr = Drawing(W, H, font_size=17)
    X0, X1 = 170, 770              # inside of the cylinder
    x = 0.3
    xm = X0 + x * (X1 - X0)        # where the pistons meet
    hgt = 92
    rows = (120, 320, 520)          # top of each cylinder
    stages = ((X0 + 5, X1 - 5), (X0 + 0.5 * (xm - X0), X1 - 0.5 * (X1 - xm)), (xm - 5, xm + 5))
    titles = ("mixed, total pressure $P$", "pistons pushed slowly together", "separated, each gas at $P$")
    for k, (top, (a, b), title) in enumerate(zip(rows, stages, titles)):
        bot = top + hgt
        # reservoir slab
        dr.rect(X0 - 40, bot + 12, X1 - X0 + 80, 26, rx=4, fill=dr.cyl_h(RESERVOIR), stroke=darken(RESERVOIR, 0.35), sw=1)
        dr.text("reservoir at $T_0$", X0 + 50, bot + 26, color="#ffffff", size=15)
        # gas
        dr.rect(X0, top, X1 - X0, hgt, fill=BLUE, opacity=0.07)
        c_pts = dr.scatter_points(X0 + 4, top + 4, b - 8, bot - 4, 6, 11, seed=60 + k)
        n_pts = dr.scatter_points(a + 8, top + 4, X1 - 4, bot - 4, 14, 11, seed=70 + k, avoid=c_pts)
        rng = np.random.default_rng(k)
        for p in c_pts:
            co2(dr, *p, angle=rng.uniform(0, np.pi))
        for p in n_pts:
            n2(dr, *p, angle=rng.uniform(0, np.pi))
        # walls: steel top, copper bottom, end caps
        dr.rect(X0 - 12, top - 10, X1 - X0 + 24, 10, fill=dr.cyl_h(STEEL), stroke=darken(STEEL, 0.4), sw=1)
        dr.rect(X0 - 12, bot, X1 - X0 + 24, 12, fill=dr.cyl_h(COPPER), stroke=darken(COPPER, 0.4), sw=1)
        for xc in (X0 - 12, X1):
            dr.rect(xc, top, 12, hgt, fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.4), sw=1)
        porous_piston(dr, a, top, bot, CO2C)
        porous_piston(dr, b, top, bot, N2C)
        dr.text(title, X0 - 30, top - 52, anchor="start", size=18)
        if k == 0:
            dr.text("passes CO$_2$ only", X0 + 34, top - 22, anchor="start", size=15, color=darken(CO2C, 0.05))
            dr.leader([(X0 + 30, top - 22), (a, top - 22), (a, top - 4)], color=CO2C, dot=False)
            dr.text("passes N$_2$ only", X1 - 34, top - 22, anchor="end", size=15, color=darken(N2C, 0.05))
            dr.leader([(X1 - 30, top - 22), (b, top - 22), (b, top - 4)], color=N2C, dot=False)
        if k == 1:
            dr.block_arrow((a - 60, top - 24), (a + 10, top - 24), GOLD, shaft=12, head=26, head_len=16)
            dr.text("$W_B$", a + 18, top - 24, color=GOLD, size=19, anchor="start")
            dr.block_arrow((b + 60, top - 24), (b - 10, top - 24), GOLD, shaft=12, head=26, head_len=16)
            dr.text("$W_A$", b - 18, top - 24, color=GOLD, size=19, anchor="end")
            dr.block_arrow((X1 - 120, bot + 2), (X1 - 120, bot + 40), ACCENT, shaft=12, head=26, head_len=14)
            dr.text("$Q$", X1 - 98, bot + 50, color=ACCENT, size=19, anchor="start")
        if k == 2:
            dr.dim_h(X0, xm, bot + 54, None)
            dr.text("$xV$", (X0 + xm) / 2, bot + 74, size=17)
            dr.dim_h(xm, X1, bot + 54, None)
            dr.text("$(1-x)V$", (xm + X1) / 2, bot + 74, size=17)
    legend_gases(dr, 660, 30)
    dr.save("reversible-separation.svg")


FLUE = mix(GRAY, CONCRETE, 0.3)
LEAN = GREEN
RICH = mix(GREEN, ACCENT, 0.45)
STEAMC = GOLD
WATER = BLUE
PACKING = lighten(STEEL, 0.35)


def packed_column(dr, x, top, bot, w, beds, pool_color, pool_h=26):
    """Column with a cutaway showing packed beds and a liquid pool at the bottom."""
    dr.vessel_v(x, top, w, bot - top)
    wx0, wx1 = x + 12, x + w - 12
    for y0, y1 in beds:
        dr.rect(wx0, y0, wx1 - wx0, y1 - y0, fill=PACKING, stroke=darken(STEEL, 0.5), sw=1)
        dr.rect(wx0, y0, wx1 - wx0, y1 - y0, fill=dr.hatch(darken(STEEL, 0.25), spacing=8, width=1.2, angle=45))
        dr.rect(wx0, y0, wx1 - wx0, y1 - y0, fill=dr.hatch(darken(STEEL, 0.25), spacing=8, width=1.2, angle=-45))
    py = bot - 22 - pool_h
    dr.rect(wx0, py, wx1 - wx0, pool_h, fill=pool_color, stroke=darken(STEEL, 0.5), sw=1)


def flow(dr, pts, color, width=11, every=60, offset=0.5):
    dr.pipe(pts, color, width=width)
    dr.chevrons(pts, lighten(color, 0.6), every=every, size=4, offset=offset)


def amine_capture_plant():
    W, H = 1100, 680
    dr = Drawing(W, H, font_size=20)
    # ---------------- positions
    AX, AW, AT, AB = 120, 90, 110, 540      # absorber
    acx = AX + AW / 2
    SX, SW, ST, SB = 660, 90, 130, 490      # stripper
    scx = SX + SW / 2
    HX0, HX1, HY0, HY1 = 400, 560, 530, 620  # cross heat exchanger
    CX = 330                                # cooler
    # ---------------- streams (drawn first, under the equipment)
    flow(dr, [(0, 490), (AX + 2, 490)], FLUE, width=18, every=50)
    flow(dr, [(acx, AT + 4), (acx, 34)], lighten(FLUE, 0.3), width=16, every=40)
    rich = [(acx, AB - 4), (acx, 600), (HX0 + 2, 600)]
    flow(dr, rich, RICH)
    rich2 = [(HX1 - 2, 600), (600, 600), (600, 170), (SX + 2, 170)]
    flow(dr, rich2, RICH, offset=0.3)
    lean = [(scx, SB - 4), (scx, 548), (HX1 - 2, 548)]
    flow(dr, lean, LEAN)
    lean2 = [(HX0 + 2, 548), (CX, 548), (CX, 150), (AX + AW - 2, 150)]
    flow(dr, lean2, LEAN, offset=0.3)
    over = [(scx, ST + 4), (scx, 66), (790, 66)]
    flow(dr, over, mix(ACCENT, STEAMC, 0.4))
    flow(dr, [(890, 66), (915, 66), (915, 108)], mix(ACCENT, WATER, 0.3), every=40)
    reflux = [(892, 150), (892, 184), (780, 184), (780, 150), (SX + SW - 2, 150)]
    flow(dr, reflux, WATER, width=9, every=50)
    prod = [(950, 112), (950, 84), (985, 84)]
    flow(dr, prod, ACCENT, every=40)
    flow(dr, [(1045, 84), (W, 84)], ACCENT, width=13, every=30)
    # reboiler loop and steam
    RX0, RX1, RY0, RY1 = 790, 920, 420, 478
    flow(dr, [(SX + SW - 2, 466), (RX0 + 2, 466)], LEAN, width=9, every=40)
    flow(dr, [(RX0 + 2, 432), (SX + SW - 2, 432)], mix(LEAN, STEAMC, 0.5), width=9, every=40)
    flow(dr, [(W, 438), (RX1 - 2, 438)], STEAMC, width=10, every=50)
    flow(dr, [(RX1 - 2, 462), (W, 462)], WATER, width=10, every=50)
    # cooling water stubs
    for x in (806, 870):
        dr.pipe([(x, 48), (x, 26)], lighten(WATER, 0.2), width=7)
    for y in (352, 400):
        dr.pipe([(CX + 14, y), (CX + 44, y)], lighten(WATER, 0.2), width=7)

    # ---------------- equipment
    dr.fan(64, 490, 22)
    packed_column(dr, AX, AT, AB, AW, [(170, 300), (330, 460)], RICH)
    for x in np.linspace(AX + 20, AX + AW - 20, 5):          # spray from the distributor
        for k in range(3):
            dr.circle(x + (k - 1) * 3, 160 + 3 * k, 1.8, fill=LEAN)
    dr.line(AX + 14, 154, AX + AW - 14, 154, stroke=darken(LEAN, 0.3), sw=3)
    packed_column(dr, SX, ST, SB, SW, [(190, 320), (350, 450)], LEAN)
    dr.line(SX + 14, 178, SX + SW - 14, 178, stroke=darken(RICH, 0.3), sw=3)
    dr.pump(270, 600, 13)
    dr.pump(640, 548, 13)
    dr.vessel_h(HX0, HY0, HX1 - HX0, HY1 - HY0)
    for y in np.linspace(HY0 + 22, HY1 - 22, 5):
        dr.line(HX0 + 26, y, HX1 - 26, y, stroke=darken(STEEL, 0.35), sw=2)
    dr.vessel_v(CX - 18, 330, 36, 96)
    dr.vessel_h(790, 44, 100, 44)                             # condenser
    for x in np.linspace(806, 874, 6):
        dr.line(x, 52, x, 80, stroke=darken(STEEL, 0.35), sw=1.5)
    dr.vessel_h(880, 106, 92, 46)                             # reflux drum
    dr.rect(892, 130, 68, 14, fill=WATER, opacity=0.9)
    dr.compressor(985, 84, 60, 50)
    dr.vessel_h(RX0, RY0, RX1 - RX0, RY1 - RY0)                # reboiler
    dr.polyline([(RX1 - 8, 438), (RX0 + 30, 438), (RX0 + 30, 462), (RX1 - 8, 462)], stroke=STEAMC, sw=4)

    # ---------------- labels
    RT = lighten(RICH, 0.15)
    dr.text("absorber", 4, 250, anchor="start", size=21)
    dr.text("about 40 °C", 4, 280, anchor="start", size=17, color=GRAY)
    dr.text("stripper", SX + SW + 22, 272, anchor="start", size=21)
    dr.text("about 120 °C", SX + SW + 22, 302, anchor="start", size=19, color=GRAY)
    dr.text("flue gas", 4, 452, anchor="start", size=20, color=darken(FLUE, 0.1))
    dr.text("fan", 64, 534, size=18)
    dr.text("treated gas", acx + 18, 40, anchor="start", size=20, color=darken(FLUE, 0.05))
    dr.text("lean amine", CX + 14, 236, anchor="start", size=20, color=darken(LEAN, 0.05))
    dr.text("rich amine", 588, 360, anchor="end", size=20, color=RT)
    dr.text("cross heat exchanger", (HX0 + HX1) / 2, HY1 + 32, size=19)
    dr.text("pump", 270, 642, size=18)
    dr.text("cooler", CX - 26, 380, anchor="end", size=19)
    dr.text("condenser", 818, 120, size=18)
    dr.text("CO$_2$ and steam", 770, 40, anchor="end", size=18, color=mix(ACCENT, STEAMC, 0.4))
    dr.text("water", 836, 212, size=18, color=WATER)
    dr.text("compressor", W - 4, 128, anchor="end", size=18)
    dr.text("CO$_2$ to pipeline", W - 4, 46, anchor="end", size=19, color=ACCENT)
    dr.text("reboiler", (RX0 + RX1) / 2, RY1 + 30, size=19)
    dr.text("steam from the\npower plant", W - 4, 384, anchor="end", size=18, color=darken(STEAMC, 0.05))
    dr.text("condensate", W - 4, 494, anchor="end", size=18, color=WATER)
    dr.save("amine-capture-plant.svg")


def membrane_capture():
    W, H = 900, 470
    dr = Drawing(W, H, font_size=17)
    MX0, MX1, MY0, MY1 = 210, 700, 100, 340      # housing
    wx0, wx1, wy0, wy1 = 250, 660, 118, 322      # cutaway
    my0, my1 = 202, 220                          # membrane
    # streams
    flow(dr, [(0, 160), (64, 160)], mix(N2C, CO2C, 0.3), width=14, every=40)
    flow(dr, [(136, 160), (MX0 + 2, 160)], mix(N2C, CO2C, 0.3), width=14, every=40)
    flow(dr, [(MX1 - 2, 160), (W, 160)], N2C, width=14, every=50)
    perm = [(600, MY1 - 2), (600, 400), (742, 400)]
    flow(dr, perm, CO2C, width=12, every=50)
    flow(dr, [(778, 400), (W, 400)], CO2C, width=12, every=40)
    # equipment
    dr.compressor(64, 160, 72, 64)
    dr.vessel_h(MX0, MY0, MX1 - MX0, MY1 - MY0)
    dr.rect(wx0, wy0, wx1 - wx0, my0 - wy0, fill="#ffffff", opacity=0.75)
    dr.rect(wx0, wy0, wx1 - wx0, my0 - wy0, fill=BLUE, opacity=0.12)
    dr.rect(wx0, my1, wx1 - wx0, wy1 - my1, fill="#ffffff", opacity=0.75)
    dr.rect(wx0, my1, wx1 - wx0, wy1 - my1, fill=ACCENT, opacity=0.08)
    dr.rect(wx0, my0 + 4, wx1 - wx0, my1 - my0 - 4, fill=dr.hatch(darken(CERAMIC, 0.3), spacing=5, width=1.2, bg=CERAMIC))
    dr.rect(wx0, my0, wx1 - wx0, 4, fill=darken(GREEN, 0.25))
    dr.rect(wx0, wy0, wx1 - wx0, wy1 - wy0, stroke=darken(STEEL, 0.5), sw=1.2)
    # molecules: CO2 thins out along the feed side
    rng = np.random.default_rng(3)
    feed = dr.scatter_points(wx0 + 4, wy0 + 4, wx1 - 4, my0 - 6, 34, 11, seed=21)
    for p in feed:
        f = (p[0] - wx0) / (wx1 - wx0)
        (co2 if rng.random() < 0.45 * (1 - f) + 0.04 else n2)(dr, *p, angle=rng.uniform(0, np.pi))
    perm_pts = dr.scatter_points(wx0 + 4, my1 + 6, wx1 - 4, wy1 - 4, 22, 11, seed=22)
    for k, p in enumerate(perm_pts):
        (n2 if k % 9 == 4 else co2)(dr, *p, angle=rng.uniform(0, np.pi))
    for x in np.linspace(wx0 + 40, wx1 - 120, 6):
        dr.arrow([(x, my0 - 14), (x, my1 + 14)], color=CO2C, sw=2, head=9)
    dr.arrow([(wx1 - 50, my0 - 10), (wx1 - 50, my1 + 8)], color=N2C, sw=1.6, head=8, dash="3 3")
    # labels
    dr.text("feed side at $P_F$, CO$_2$ mole fraction $x_F$", (MX0 + MX1) / 2, MY0 - 34)
    dr.leader([((MX0 + MX1) / 2, MY0 - 24), ((MX0 + MX1) / 2, wy0 + 6)])
    dr.text("permeate side at $P_P$, CO$_2$ mole fraction $x_P$", 380, MY1 + 34)
    dr.leader([(380, MY1 + 22), (380, wy1 - 6)])
    dr.text("membrane", wx0 - 50, 248, anchor="end")
    dr.leader([(wx0 - 46, 248), (wx0 + 10, my0 + 8)])
    dr.text("compressor", 100, 216, size=16)
    dr.text("feed", 10, 136, anchor="start", size=16)
    dr.text("retentate,\nless CO$_2$", W - 4, 112, anchor="end", size=16, color=darken(N2C, 0.05))
    dr.text("vacuum pump", 760, 442, size=16)
    dr.text("permeate,\nCO$_2$-rich", W - 4, 352, anchor="end", size=16, color=CO2C)
    dr.pump(760, 400, 16)
    dr.text("CO$_2$ crosses only while  $x_F P_F > x_P P_P$", 300, H - 14, size=18)
    legend_gases(dr, 24, 24, gap=96)
    dr.save("membrane-capture.svg")


SORB = CERAMIC


def contactor(dr, x0, y0, x1, y1, open_):
    """Side cut of a contactor: inlet louvers, sorbent bed, outlet fan or damper."""
    dr.rect(x0, y0, x1 - x0, y1 - y0, fill=BLUE if open_ else ACCENT, opacity=0.06)
    for y in (y0 - 12, y1):
        dr.rect(x0 - 6, y, x1 - x0 + 12, 12, fill=dr.cyl_h(STEEL), stroke=darken(STEEL, 0.45), sw=1)
    # inlet louvers
    for y in np.linspace(y0 + 10, y1 - 22, 8):
        if open_:
            dr.line(x0 - 6, y, x0 + 12, y + 12, stroke=darken(STEEL, 0.25), sw=3.4, cap="butt")
        else:
            dr.line(x0 + 3, y - 2, x0 + 3, y + 22, stroke=darken(STEEL, 0.25), sw=5, cap="butt")
    # sorbent bed: a cartridge of pellets
    bx0, bx1 = x0 + 150, x0 + 206
    dr.rect(bx0, y0, bx1 - bx0, y1 - y0, fill=lighten(SORB, 0.2), stroke=darken(SORB, 0.45), sw=1)
    for j, y in enumerate(np.arange(y0 + 8, y1 - 4, 11)):
        for x in np.arange(bx0 + 7 + (j % 2) * 5.5, bx1 - 4, 11):
            dr.circle(x, y, 5, fill=dr.sphere(SORB), stroke=darken(SORB, 0.4), sw=0.6)
            if open_ and (x * 7 + y * 3) % 5 < 1.2:
                dr.circle(x + 3, y - 3, 2.2, fill=CO2C)
    # outlet: fan in an open shroud, or a closed damper
    fx = x1 - 34
    dr.rect(fx - 8, y0, 16, y1 - y0, fill=darken(STEEL, 0.2), opacity=0.25)
    if open_:
        cy = (y0 + y1) / 2
        dr.rect(fx - 4, cy - 6, 30, 12, fill=dr.cyl_h(GRAY), stroke=darken(GRAY, 0.4), sw=0.8)
        for s in (-1, 1):
            dr.ellipse(fx, cy + s * 38, 9, 34, fill=dr.cyl_h(STEEL), stroke=darken(STEEL, 0.45), sw=0.8)
        dr.circle(fx, cy, 8, fill=dr.sphere(STEEL), stroke=darken(STEEL, 0.5), sw=0.8)
    else:
        dr.rect(x1 - 6, y0, 12, y1 - y0, fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.45), sw=1)
    return bx0, bx1


def dac_contactor():
    W, H = 900, 640
    dr = Drawing(W, H, font_size=17)
    y0, y1 = 136, 300
    # (a) air drawn through the bed
    ax0, ax1 = 40, 410
    bx0, bx1 = contactor(dr, ax0, y0, ax1, y1, True)
    rng = np.random.default_rng(2)
    pts = dr.scatter_points(ax0 + 18, y0 + 6, bx0 - 6, y1 - 6, 13, 12, seed=31)
    for k, p in enumerate(pts):
        (co2 if k in (2, 9) else n2)(dr, *p, angle=rng.uniform(0, np.pi))
    for p in dr.scatter_points(bx1 + 8, y0 + 6, ax1 - 52, y1 - 6, 9, 12, seed=32):
        n2(dr, *p, angle=rng.uniform(0, np.pi))
    for y in (y0 + 40, y1 - 40):
        dr.arrow([(0, y), (ax0 - 10, y)], color=GRAY, sw=2, head=10)
        dr.arrow([(ax1 + 8, y), (ax1 + 44, y)], color=GRAY, sw=2, head=10)
    dr.text("(a) air drawn through the sorbent", 225, 30, size=18)
    dr.text("air in", 6, y0 - 26, anchor="start", size=16)
    dr.text("air out,\nless CO$_2$", ax1 + 46, y0 - 30, anchor="end", size=16)
    dr.text("sorbent", (bx0 + bx1) / 2, y1 + 32, size=16)
    dr.text("fan", ax1 - 34, y1 + 32, size=16)
    dr.text("louvers", ax0 + 6, y1 + 32, size=16)

    # (b) sealed, heated, and evacuated
    cx0, cx1 = 480, 850
    ex0, ex1 = contactor(dr, cx0, y0, cx1, y1, False)
    for k, p in enumerate(dr.scatter_points(cx0 + 18, y0 + 6, cx1 - 18, y1 - 6, 22, 12, seed=33,
                                            avoid=[np.array([x, y]) for x in (ex0 + 10, ex1 - 10) for y in np.linspace(y0, y1, 12)])):
        if ex0 - 10 < p[0] < ex1 + 10:
            continue
        co2(dr, *p, angle=rng.uniform(0, np.pi))
    vac = [(cx1 - 80, y0 - 10), (cx1 - 80, 78), (cx1 - 30, 78)]
    flow(dr, vac, CO2C, width=11, every=40)
    flow(dr, [(cx1 + 6, 78), (W, 78)], CO2C, width=11, every=30)
    dr.pump(cx1 - 12, 78, 15)
    dr.block_arrow(((ex0 + ex1) / 2, y1 + 62), ((ex0 + ex1) / 2, y1 + 14), ACCENT, shaft=14, head=30, head_len=18)
    dr.text("$Q$", (ex0 + ex1) / 2 + 24, y1 + 48, color=ACCENT, size=19, anchor="start")
    dr.text("(b) sealed, heated, and evacuated", 665, 30, size=18)
    dr.text("vacuum pump", cx1 - 92, 74, anchor="end", size=16)
    dr.text("pure CO$_2$", W - 4, 108, anchor="end", size=16, color=CO2C)
    dr.text("louvers closed", cx0 + 6, y1 + 32, size=16)

    # inset: CO2 bound in a pore of the sorbent
    icx, icy, R = 330, 520, 106
    src = ((bx0 + bx1) / 2, y1 - 20)
    for s in (-1, 1):
        dr.line(*src, icx + s * R * 0.7, icy - R * 0.71, stroke=GRAY, sw=1, opacity=0.7)
    dr.circle(*src, 3, fill=GRAY)
    clip = dr.clip(f'<circle cx="{icx}" cy="{icy}" r="{R}"/>')
    dr.open_group(clip_path=clip)
    dr.rect(icx - R, icy - R, 2 * R, 2 * R, fill="#ffffff", opacity=0.08)
    from schemstyle import smooth_open_d
    for side in (-1, 1):
        xs = np.linspace(icx - R - 10, icx + R + 10, 9)
        wall = [(x, icy + side * (44 + 6 * np.sin(x / 23 + side))) for x in xs]
        far = [(icx + R + 10, icy + side * (R + 20)), (icx - R - 10, icy + side * (R + 20))]
        d = smooth_open_d(wall) + "".join(f"L{p[0]:.1f},{p[1]:.1f}" for p in far) + "Z"
        dr.path(d, fill=dr.linear([(0, lighten(SORB, 0.1)), (1, darken(SORB, 0.15))], 0, 0, 0, 1), stroke=darken(SORB, 0.4), sw=1)
        for k, (x, y) in enumerate(wall[1:-1]):
            tip = (x, y - side * 18)
            dr.line(x, y, *tip, stroke=darken(GREEN, 0.1), sw=3)
            dr.circle(*tip, 5, fill=dr.sphere(N2C), stroke=darken(N2C, 0.4), sw=0.6)
            if k % 2 == (0 if side < 0 else 1):
                co2(dr, tip[0], tip[1] - side * 12, r=5.6, angle=0.3 * side)
    n2(dr, icx - 40, icy + 4, angle=0.4)
    n2(dr, icx + 50, icy - 6, angle=2.0)
    dr.close_group()
    dr.circle(icx, icy, R, stroke=GRAY, sw=1.6)
    dr.text("CO$_2$ bound to amine\ngroups on the pore walls", icx + R + 24, icy - 20, anchor="start")
    dr.text("N$_2$ passes through", icx + R + 24, icy + 36, anchor="start", color=GRAY)
    legend_gases(dr, 600, H - 22)
    dr.save("dac-contactor.svg")


DRAWINGS = {
    "partial-pressure-box": partial_pressure_box,
    "co2-sources": co2_sources,
    "system-types": system_types,
    "piston-work": piston_work,
    "heating-v-and-p": heating_v_and_p,
    "free-vs-reversible-expansion": free_vs_reversible_expansion,
    "heat-flow-sgen": heat_flow_sgen,
    "third-law-crystal": third_law_crystal,
    "reversible-separation": reversible_separation,
    "amine-capture-plant": amine_capture_plant,
    "membrane-capture": membrane_capture,
    "dac-contactor": dac_contactor,
}

if __name__ == "__main__":
    for name in sys.argv[1:] or DRAWINGS:
        DRAWINGS[name]()
