"""Module 4 schematics (batteries and solid phase transformations).

    /Users/cophus/repos/quantem/.venv/bin/python scripts/schematics/make_batteries.py [name ...]

With no names, draws all of them.
"""
import sys

import numpy as np

from schemstyle import (ACCENT, ALUMINUM, BLUE, COPPER, ELECTROLYTE, GOLD,
                        GRAPHITE, GRAY, PLASTIC, TEXT, Drawing, blob_d,
                        darken, lighten, mix)

LFP = mix(BLUE, GRAY, 0.35)
LI = ACCENT


def li_ion(dr, x, y, r=7):
    """A Li+ ion: red sphere with a plus sign."""
    dr.circle(x, y, r, fill=dr.sphere(LI), stroke=darken(LI, 0.4), sw=0.8)
    dr.line(x - r * 0.5, y, x + r * 0.5, y, stroke="#ffffff", sw=1.5)
    dr.line(x, y - r * 0.5, x, y + r * 0.5, stroke="#ffffff", sw=1.5)


def electron(dr, x, y, r=8):
    dr.circle(x, y, r, fill=dr.sphere(GOLD), stroke=darken(GOLD, 0.4), sw=0.8)
    dr.line(x - r * 0.5, y, x + r * 0.5, y, stroke="#ffffff", sw=1.6)


def pack(region, n, size_fn, seed, gap=3, tries=6000):
    """Random non-overlapping discs (approximate particle packing)."""
    x0, y0, x1, y1 = region
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(tries):
        if len(out) >= n:
            break
        r = size_fn(rng)
        p = np.array([rng.uniform(x0 + r * 0.6, x1 - r * 0.6), rng.uniform(y0 + r * 0.6, y1 - r * 0.6)])
        if all(np.hypot(*(p - q)) > r + rq + gap for q, rq in out):
            out.append((p, r))
    return out


def graphite_particle(dr, cx, cy, r, seed, li_frac=0.5):
    rng = np.random.default_rng(seed)
    rot = np.pi / 2 + rng.uniform(-0.35, 0.35)      # flakes lie along the foil
    rx, ry = r * 1.35, r * 0.72
    d = blob_d(cx, cy, rx, ry, rough=0.12, n=10, seed=seed, rot=rot)
    cid = dr.clip(f'<path d="{d}"/>')
    dr.path(d, fill=dr.sphere(GRAPHITE), stroke=darken(GRAPHITE, 0.45), sw=1.0)
    # carbon layers along the long axis, with lithium between some of them
    u = np.array([np.cos(rot), np.sin(rot)])
    n = np.array([-u[1], u[0]])
    dr.open_group(clip_path=cid)
    for k in np.arange(-ry * 1.2, ry * 1.2, 5.2):
        a = np.array([cx, cy]) + n * k - u * rx * 1.3
        b = np.array([cx, cy]) + n * k + u * rx * 1.3
        dr.line(*a, *b, stroke=lighten(GRAPHITE, 0.35), sw=1.0, opacity=0.7)
    for k in np.arange(-ry * 1.2 + 2.6, ry * 1.2, 5.2):
        for t in np.arange(-rx * 1.1, rx * 1.1, 9):
            if rng.random() < li_frac:
                p = np.array([cx, cy]) + n * k + u * (t + rng.uniform(-1, 1))
                dr.circle(*p, 1.9, fill=lighten(LI, 0.1))
    dr.close_group()


def lfp_particle(dr, cx, cy, r, seed, li_frac):
    d = blob_d(cx, cy, r * 1.08, r * 0.95, rough=0.1, n=8, seed=seed, rot=seed * 0.7)
    dr.path(d, fill=dr.sphere(LFP), stroke=darken(LFP, 0.45), sw=0.9)
    rng = np.random.default_rng(seed)
    for p in dr.scatter_points(cx - r * 0.7, cy - r * 0.7, cx + r * 0.7, cy + r * 0.7,
                               int(li_frac * r * r / 14), 2.6, seed=seed):
        if np.hypot(*(p - (cx, cy))) < r * 0.75:
            dr.circle(*p, 1.8, fill=lighten(LI, 0.1))


def li_ion_cell_particles():
    W, H = 1000, 790
    dr = Drawing(W, H, font_size=19)

    top, bot = 190, 470
    CU0, NEG0, SEP0, POS0, AL0, AL1 = 60, 84, 452, 512, 916, 940

    # electrolyte fills every pore between the collectors
    dr.rect(NEG0, top, AL0 - NEG0, bot - top, fill=ELECTROLYTE, opacity=0.32)

    # negative electrode: graphite flakes
    g = pack((NEG0 + 4, top + 4, SEP0 - 4, bot - 4), 34, lambda r: r.uniform(19, 27), seed=4, gap=2)
    for k, (p, r) in enumerate(g):
        graphite_particle(dr, *p, r, seed=100 + k, li_frac=0.45)
    gsel = min(g, key=lambda q: np.hypot(q[0][0] - 300, q[0][1] - 330))

    # positive electrode: LiFePO4 particles and carbon additive
    lf = pack((POS0 + 4, top + 4, AL0 - 4, bot - 4), 90, lambda r: r.uniform(11, 17), seed=8, gap=3)
    rng = np.random.default_rng(9)
    for k, (p, r) in enumerate(lf):
        lfp_particle(dr, *p, r, seed=200 + k, li_frac=rng.choice([0.15, 0.6, 1.0]))
    for _ in range(260):
        x, y = rng.uniform(POS0 + 3, AL0 - 3), rng.uniform(top + 3, bot - 3)
        if all(np.hypot(x - q[0][0], y - q[0][1]) > q[1] + 2.5 for q in lf):
            dr.circle(x, y, 2.4, fill="#3d3d40", opacity=0.9)
    lsel = min(lf, key=lambda q: np.hypot(q[0][0] - 700, q[0][1] - 330))

    # separator: porous polymer
    dr.rect(SEP0, top, POS0 - SEP0, bot - top, fill=dr.cyl_v(PLASTIC), stroke=darken(PLASTIC, 0.4), sw=1)
    for p in dr.scatter_points(SEP0 + 2, top + 2, POS0 - 2, bot - 2, 60, 4.5, seed=12):
        dr.ellipse(*p, 4.5, 3.0, fill=mix(ELECTROLYTE, PLASTIC, 0.35), opacity=0.95)

    # current collectors
    dr.rect(CU0, top - 50, NEG0 - CU0, bot - top + 50, fill=dr.cyl_v(COPPER), stroke=darken(COPPER, 0.45), sw=1)
    dr.rect(AL0, top - 50, AL1 - AL0, bot - top + 50, fill=dr.cyl_v(ALUMINUM), stroke=darken(ALUMINUM, 0.45), sw=1)

    # Li+ crossing the separator during discharge
    for y in (250, 335, 420):
        dr.arrow([(SEP0 - 70, y), (POS0 + 62, y)], color=LI, sw=3, head=14)
        li_ion(dr, SEP0 - 80, y, r=9)

    # ---------------------------------------------------------------- circuit
    wy = 92
    bx = (CU0 + AL1) / 2
    wire = "#7a7f86"
    dr.polyline([((CU0 + NEG0) / 2, top - 50), ((CU0 + NEG0) / 2, wy), (bx - 9, wy), (bx - 9, 78)], stroke=wire, sw=3.5)
    dr.polyline([((AL0 + AL1) / 2, top - 50), ((AL0 + AL1) / 2, wy), (bx + 9, wy), (bx + 9, 78)], stroke=wire, sw=3.5)
    # lamp as the load
    glow = dr.radial([(0, "#fff3c4"), (0.55, lighten(GOLD, 0.45)), (1, GOLD, 0.0)], cx=0.5, cy=0.5, r=0.5)
    dr.circle(bx, 42, 44, fill=glow)
    dr.path(f"M{bx - 13},{70}C{bx - 13},{58} {bx - 27},{52} {bx - 27},{36}A27,27 0 1 1 {bx + 27},{36}"
            f"C{bx + 27},{52} {bx + 13},{58} {bx + 13},{70}Z",
            fill=dr.sphere(lighten(GOLD, 0.55)), stroke=darken(GOLD, 0.2), sw=1.2)
    dr.polyline([(bx - 6, 66), (bx - 6, 40), (bx - 2, 32), (bx + 2, 40), (bx + 6, 32), (bx + 6, 66)],
                stroke=darken(GOLD, 0.35), sw=1.4)
    dr.rect(bx - 13, 68, 26, 14, fill=dr.cyl_v("#9a9fa6"), stroke=darken("#9a9fa6", 0.4), sw=1, rx=2)
    for y in (72, 76):
        dr.line(bx - 13, y, bx + 13, y + 2, stroke=darken("#9a9fa6", 0.35), sw=1)
    dr.text("load", bx + 42, 46, anchor="start")

    # electrons in the wire, negative to positive
    for x in (180, 300):
        electron(dr, x, wy)
        dr.arrow([(x + 14, wy - 18), (x + 52, wy - 18)], color=GOLD, sw=2.2, head=10)
    for x in (700, 820):
        electron(dr, x, wy)
        dr.arrow([(x + 14, wy - 18), (x + 52, wy - 18)], color=GOLD, sw=2.2, head=10)
    dr.text("$e^-$", 240, wy + 26, color=GOLD, size=20)
    dr.text("$e^-$", 760, wy + 26, color=GOLD, size=20)

    # terminals
    dr.text("$-$", (CU0 + NEG0) / 2 - 22, top - 30, size=24)
    dr.text("$+$", (AL0 + AL1) / 2 + 22, top - 30, size=24)

    # ---------------------------------------------------------------- labels
    dr.text("negative electrode", (NEG0 + SEP0) / 2, top - 22)
    dr.text("positive electrode", (POS0 + AL0) / 2, top - 22)
    ly = bot + 34
    dr.text("copper", (CU0 + NEG0) / 2, ly)
    dr.text("graphite", 160, ly)
    dr.leader([(160, ly - 14), (160, bot - 18)])
    dr.text("separator", (SEP0 + POS0) / 2, ly)
    dr.text("LiFePO$_4$", 600, ly)
    dr.leader([(600, ly - 14), (600, bot - 16)])
    dr.text("carbon additive", 752, ly)
    dr.leader([(752, ly - 14), (764, bot - 8)])
    dr.text("aluminum", AL1 + 6, ly, anchor="end")
    dr.text("electrolyte", 330, ly)
    dr.leader([(330, ly - 14), (330, bot - 4)])

    # ---------------------------------------------------------------- insets
    R = 104
    insets = ((gsel, (300, 662)), (lsel, (700, 662)))
    for (p, r), (ix, iy) in insets:
        rr = r * 1.45 + 6
        dr.circle(*p, rr, stroke=TEXT, sw=1.4, dash="4 3")
        # tangent-ish connectors
        for s in (-1, 1):
            dr.line(p[0] + s * rr * 0.9, p[1] + rr * 0.45, ix + s * R * 0.86, iy - R * 0.5,
                    stroke=TEXT, sw=1.1, dash="4 3", opacity=0.8)

    # graphite inset: carbon layers with lithium between them
    ix, iy = insets[0][1]
    cid = dr.clip(f'<circle cx="{ix}" cy="{iy}" r="{R}"/>')
    dr.circle(ix, iy, R, fill=GRAPHITE, opacity=0.25)
    dr.open_group(clip_path=cid)
    sp = 26
    for k, y in enumerate(np.arange(iy - 4 * sp, iy + 4 * sp + 1, sp)):
        xs = np.arange(ix - R - 10, ix + R + 10, 15) + (7.5 if k % 2 else 0)
        dr.line(ix - R, y, ix + R, y, stroke=lighten(GRAPHITE, 0.15), sw=2.2)
        for x in xs:
            dr.circle(x, y, 4.2, fill=dr.sphere(lighten(GRAPHITE, 0.1)), stroke=darken(GRAPHITE, 0.4), sw=0.6)
        if k < 8:
            for j, x in enumerate(np.arange(ix - R + 8, ix + R, 30)):
                if (j + k) % 3 != 0 and x < ix + R - 40:
                    dr.circle(x + 4, y + sp / 2, 6.5, fill=dr.sphere(LI), stroke=darken(LI, 0.4), sw=0.7)
    dr.close_group()
    dr.circle(ix, iy, R, stroke=TEXT, sw=1.6)
    # one Li+ leaving at the edge of the layers
    li_ion(dr, ix + R + 26, iy + sp / 2, r=8)
    dr.arrow([(ix + R - 22, iy + sp / 2), (ix + R + 12, iy + sp / 2)], color=LI, sw=2.4, head=10)
    dr.text("Li between the\ncarbon layers", ix - R - 16, iy - 20, anchor="end", size=18)

    # LiFePO4 inset: phosphate framework with lithium in channels
    ix, iy = insets[1][1]
    cid = dr.clip(f'<circle cx="{ix}" cy="{iy}" r="{R}"/>')
    dr.circle(ix, iy, R, fill=LFP, opacity=0.22)
    dr.open_group(clip_path=cid)
    sp = 40
    FE = mix(LFP, "#7a5a8a", 0.35)
    P_ = lighten(LFP, 0.25)
    for k, y in enumerate(np.arange(iy - 3 * sp, iy + 3 * sp + 1, sp)):
        off = 0 if k % 2 else 20
        for x in np.arange(ix - R - 40 + off, ix + R + 40, 40):
            dr.polygon([(x, y - 13), (x + 13, y), (x, y + 13), (x - 13, y)],
                       fill=dr.sphere(FE), stroke=darken(FE, 0.4), sw=0.9)
            dr.polygon([(x + 20, y - 10), (x + 29, y + 7), (x + 11, y + 7)],
                       fill=dr.sphere(P_), stroke=darken(P_, 0.4), sw=0.9)
        if k < 6:
            for j, x in enumerate(np.arange(ix - R + 6, ix + R, 22)):
                if x < ix + R - 46:
                    dr.circle(x, y + sp / 2, 6.5, fill=dr.sphere(LI), stroke=darken(LI, 0.4), sw=0.7)
    dr.close_group()
    dr.circle(ix, iy, R, stroke=TEXT, sw=1.6)
    li_ion(dr, ix - R - 26, iy + sp / 2, r=8)
    dr.arrow([(ix - R - 12, iy + sp / 2), (ix - R + 22, iy + sp / 2)], color=LI, sw=2.4, head=10)
    dr.text("Li in channels of\nthe phosphate\nframework", ix + R + 16, iy - 20, anchor="start", size=18)

    dr.save("li-ion-cell-particles.svg")


DRAWINGS = {
    "li-ion-cell-particles": li_ion_cell_particles,
}

if __name__ == "__main__":
    for name in sys.argv[1:] or DRAWINGS:
        DRAWINGS[name]()
