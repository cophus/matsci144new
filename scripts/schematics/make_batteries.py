"""Module 4 schematics (batteries and solid phase transformations).

    /Users/cophus/repos/quantem/.venv/bin/python scripts/schematics/make_batteries.py [name ...]

With no names, draws all of them.
"""
import sys

import numpy as np
from scipy.spatial import Voronoi

from schemstyle import (ACCENT, ALUMINUM, BLUE, CERAMIC, CONCRETE, COPPER, ELECTROLYTE, GOLD,
                        GRAPHITE, GRAY, PLASTIC, STEEL, TEXT, Drawing, blob_d,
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


# ==================================================================== L15 ==
NEG = darken(GRAPHITE, 0.05)
SEP = "#e8e4dc"
POS = mix(BLUE, GRAY, 0.35)
SEI = "#c9a35a"


def spiral(dr, cx, cy, r0, r1, pitch, color, phase, sw, squash=1.0, clip=None):
    th = np.arange(0, 2 * np.pi * (r1 - r0) / pitch, 0.06)
    r = r0 + pitch * th / (2 * np.pi)
    pts = [(cx + rr * np.cos(t + phase), cy + squash * rr * np.sin(t + phase)) for rr, t in zip(r, th)]
    dr.polyline(pts, stroke=color, sw=sw, **({"clip_path": clip} if clip else {}))


def cell_formats():
    W, H = 1000, 560
    dr = Drawing(W, H, font_size=18)
    # (a) cylindrical: can, cap, and the jelly roll seen on the cut top
    cx, top, bot, R = 170, 150, 420, 88
    dr.rect(cx - R, top, 2 * R, bot - top, fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.45), sw=1.2)
    dr.ellipse(cx, bot, R, R * 0.3, fill=darken(STEEL, 0.2), stroke=darken(STEEL, 0.45), sw=1.2)
    dr.rect(cx - R + 1, top, 2 * R - 2, 6, fill=darken(STEEL, 0.1))
    dr.ellipse(cx, top, R, R * 0.3, fill=lighten(STEEL, 0.1), stroke=darken(STEEL, 0.45), sw=1.2)
    dr.ellipse(cx, top, R - 6, (R - 6) * 0.3, fill=SEP)
    for k, (c, w) in enumerate(((NEG, 3.2), (SEP, 1.6), (POS, 3.2), (SEP, 1.6))):
        spiral(dr, cx, top, 8, R - 8, 13, c, k * np.pi / 2, w, squash=0.3)
    dr.rect(cx - 12, top - 22, 24, 16, fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.45), sw=1)
    dr.ellipse(cx, top - 22, 12, 4, fill=lighten(STEEL, 0.2), stroke=darken(STEEL, 0.45), sw=1)
    dr.text("$+$", cx + 26, top - 30, size=20)
    dr.text("(a) cylindrical", cx, 40, size=19)
    dr.text("electrodes and separators\nwound into a spiral", cx, 480, size=16)

    # (b) prismatic: a flattened winding behind a cutaway
    px, py, pw, ph = 380, 150, 200, 270
    dr.box3d(px, py, pw, ph, 50, mix(STEEL, "#ffffff", 0.1))
    wx0, wy0, ww, wh = px + 22, py + 24, pw - 44, ph - 48
    dr.rect(wx0, wy0, ww, wh, fill=SEP, stroke=darken(STEEL, 0.45), sw=1)
    for k in range(9):
        inset = 6 + k * 5.5
        x0, y0, x1, y1 = wx0 + inset, wy0 + inset, wx0 + ww - inset, wy0 + wh - inset
        if x1 - x0 < 10:
            break
        rr = (x1 - x0) / 2
        d = (f"M{x0},{y0 + rr}A{rr},{rr} 0 0 1 {x1},{y0 + rr}V{y1 - rr}A{rr},{rr} 0 0 1 {x0},{y1 - rr}Z")
        dr.path(d, stroke=(NEG, POS)[k % 2], sw=2.8)
    for x, s in ((px + 50, "$-$"), (px + pw - 50, "$+$")):
        dr.rect(x - 14, py - 18, 28, 12, fill=dr.cyl_v(darken(STEEL, 0.1)), stroke=darken(STEEL, 0.45), sw=1)
        dr.text(s, x, py - 32, size=20)
    dr.text("(b) prismatic", px + pw / 2, 40, size=19)
    dr.text("a flattened winding\nin a rigid case", px + pw / 2, 480, size=16)

    # (c) pouch: stacked sheets, the corner of the pouch peeled back
    qx, qy, qw, qh = 700, 170, 220, 250
    # stack seen at the open corner
    pouch = (f"M{qx},{qy}H{qx + qw}V{qy + qh}H{qx + 90}L{qx},{qy + qh - 110}Z")
    dr.path(pouch, fill=dr.linear([(0, lighten(ALUMINUM, 0.15)), (1, darken(ALUMINUM, 0.15))], 0, 0, 1, 1),
            stroke=darken(ALUMINUM, 0.45), sw=1.2)
    tri = f"M{qx},{qy + qh - 110}L{qx + 90},{qy + qh}L{qx},{qy + qh}Z"
    cid = dr.clip(f'<path d="{tri}"/>')
    dr.open_group(clip_path=cid)
    u = np.array([90, 110]) / np.hypot(90, 110)
    nrm = np.array([-u[1], u[0]])
    for k in range(-2, 40):
        p0 = np.array([qx, qy + qh - 110]) + nrm * (k * 4.5)
        dr.line(*(p0 - u * 200), *(p0 + u * 200), stroke=(NEG, SEP, POS, SEP)[k % 4], sw=4.6, cap="butt")
    dr.close_group()
    dr.path(f"M{qx},{qy + qh - 110}L{qx + 90},{qy + qh}L{qx + 60},{qy + qh - 60}Z", fill=lighten(ALUMINUM, 0.3),
            stroke=darken(ALUMINUM, 0.45), sw=1)
    for x, c in ((qx + 60, COPPER), (qx + qw - 60, ALUMINUM)):
        dr.rect(x - 16, qy - 40, 32, 42, fill=dr.cyl_v(c), stroke=darken(c, 0.45), sw=1)
    dr.text("(c) pouch", qx + qw / 2, 40, size=19)
    dr.text("stacked sheets in\na laminated foil pouch", qx + qw / 2, 480, size=16)
    # legend
    for k, (name, c) in enumerate((("negative electrode\non copper foil", NEG), ("separator", SEP), ("positive electrode\non aluminum foil", POS))):
        x = 200 + k * 260
        dr.rect(x - 70, 528, 22, 14, fill=c, stroke=darken(c, 0.35), sw=0.8)
        dr.text(name, x - 40, 535, anchor="start", size=15)
    dr.save("cell-formats.svg")


def battery_closed_fuel_cell():
    from make_fuel_cells import circuit, gas_room, h2, o2, simple_cell, HPLUS, H2C, O2C
    W, H = 900, 540
    dr = Drawing(W, H, font_size=18)
    # (a) open fuel cell
    x0, x1, y0, y1 = 160, 290, 220, 420
    gas_room(dr, 90, x0, y0, y1, H2C)
    gas_room(dr, x1, 360, y0, y1, O2C)
    simple_cell(dr, x0, x1, y0, y1, el_w=36, seed=3)
    for k, p in enumerate(dr.scatter_points(94, y0 + 6, x0 - 6, y1 - 6, 4, 14, seed=4)):
        h2(dr, *p, angle=k)
    for k, p in enumerate(dr.scatter_points(x1 + 6, y0 + 6, 354, y1 - 6, 3, 14, seed=5)):
        o2(dr, *p, angle=k)
    dr.block_arrow((20, 270), (88, 270), H2C, shaft=14, head=30, head_len=16, stroke=darken(H2C, 0.4))
    dr.block_arrow((430, 270), (362, 270), O2C, shaft=14, head=30, head_len=16)
    dr.block_arrow((362, 380), (430, 380), lighten(BLUE, 0.3), shaft=12, head=26, head_len=14)
    dr.text("H$_2$ in", 20, 244, anchor="start", size=16)
    dr.text("air in", 434, 244, anchor="end", size=16)
    dr.text("water out", 434, 410, anchor="end", size=16)
    circuit(dr, x0 + 20, x1 - 20, y0, 140, label=None)
    dr.text("(a) fuel cell: open, fed continuously", 225, 30, size=18)
    # (b) battery: the same cell sealed with a fixed charge of reactants
    x0, x1 = 610, 740
    dr.rect(500, y0 - 30, 350, y1 - y0 + 60, rx=14, fill=STEEL, opacity=0.2, stroke=darken(STEEL, 0.3), sw=4)
    gas_room(dr, 540, x0, y0, y1, H2C)
    gas_room(dr, x1, 810, y0, y1, O2C)
    simple_cell(dr, x0, x1, y0, y1, el_w=36, seed=6)
    for k, p in enumerate(dr.scatter_points(544, y0 + 6, x0 - 6, y1 - 30, 4, 14, seed=7)):
        h2(dr, *p, angle=k)
    for k, p in enumerate(dr.scatter_points(x1 + 6, y0 + 6, 804, y1 - 30, 2, 14, seed=8)):
        o2(dr, *p, angle=k)
    dr.rect(x1 + 2, y1 - 22, 806 - x1 - 2, 22, fill=lighten(BLUE, 0.2), opacity=0.8)
    circuit(dr, x0 + 20, x1 - 20, y0 - 30, 140, label=None)
    dr.text("(b) battery: closed, reactants inside", 675, 30, size=18)
    dr.text("sealed case", 675, y1 + 58, size=16, color=GRAY)
    dr.text("both deliver the reaction's free energy as electrical work", W / 2, 520, size=17)
    dr.save("battery-closed-fuel-cell.svg")


def li_potential_levels():
    W, H = 820, 600
    dr = Drawing(W, H, font_size=18)
    ax = 90
    dr.arrow([(ax, 560), (ax, 40)], color=GRAY, sw=1.8, head=11)
    dr.text("$\\mu_{\\mathrm{Li}}$", ax - 14, 54, anchor="end", size=21)
    lv = {"Li": 110, "C": 130, "P": 500}
    # Li metal
    dr.box3d(170, lv["Li"] - 40, 150, 40, 20, "#b9bec5")
    dr.text("Li metal", 245, lv["Li"] - 20, size=16, color="#3c3a37")
    # graphite with lithium between layers
    gx, gy = 380, lv["C"] - 44
    dr.box3d(gx, gy, 160, 44, 20, GRAPHITE)
    for k in range(4):
        dr.line(gx + 6, gy + 8 + k * 10, gx + 154, gy + 8 + k * 10, stroke=lighten(GRAPHITE, 0.35), sw=1.2)
        for x in np.arange(gx + 14 + (k % 2) * 8, gx + 150, 18):
            if k < 3:
                dr.circle(x, gy + 13 + k * 10, 2.4, fill=lighten(ACCENT, 0.1))
    dr.text("LiC$_6$", gx + 80, gy - 26, size=17)
    # LiFePO4
    fx, fy = 380, lv["P"] - 50
    dr.box3d(fx, fy, 160, 50, 20, mix(BLUE, GRAY, 0.35))
    dr.text("LiFePO$_4$", fx + 80, fy + 25, size=17, color="#ffffff")
    for name, y, c in (("Li", lv["Li"], "#b9bec5"), ("C", lv["C"], GRAPHITE), ("P", lv["P"], mix(BLUE, GRAY, 0.35))):
        dr.line(ax, y, 170 if name == "Li" else 380, y, stroke=c, sw=2, dash="5 4")
    # a lithium falling from graphite to iron phosphate during discharge
    t = np.linspace(0, 1, 30)
    pts = [(550 + 90 * np.sin(np.pi * tt), lv["C"] + 10 + (lv["P"] - 40 - lv["C"] - 10) * tt) for tt in t]
    dr.arrow(pts, color=ACCENT, sw=3, head=14)
    dr.ion(552, lv["C"] + 4, 9, ACCENT)
    dr.text("Li on discharge", 652, 300, anchor="start", size=16, color="#d4473f")
    dr.dim_v(330, lv["C"], lv["P"], None)
    dr.text("$\\mu_{\\mathrm{Li}}^{-} - \\mu_{\\mathrm{Li}}^{+} = F\\mathsf{V}$", 316, 300, anchor="end", size=19)
    dr.text("cell voltage about 3.3 V", 316, 336, anchor="end", size=16, color=GRAY)
    # potential against lithium metal
    rx = 760
    dr.line(rx, 100, rx, 520, stroke=GRAY, sw=1.2)
    for v, y in (("0", lv["Li"]), ("0.1 V", lv["C"]), ("3.4 V", lv["P"])):
        dr.line(rx - 5, y, rx + 5, y, stroke=GRAY, sw=1.2)
        dr.text(v, rx + 10, y, anchor="start", size=15)
    dr.text("potential\nagainst Li", rx, 560, size=15, color=GRAY)
    dr.text("negative electrode", fx + 80, lv["C"] + 26, size=15, color=GRAY)
    dr.text("positive electrode", fx + 80, lv["P"] + 30, size=15, color=GRAY)
    dr.save("li-potential-levels.svg")


def graphene_stack(dr, x0, y0, w, n, gap, li_rows, li_r=4.2):
    """Side view of graphene layers with lithium in the listed galleries."""
    for k in range(n):
        y = y0 + k * gap
        dr.rect(x0, y - 2.5, w, 5, fill=dr.cyl_h(GRAPHITE), stroke=darken(GRAPHITE, 0.4), sw=0.6, rx=2)
        if k < n - 1 and k in li_rows:
            for x in np.arange(x0 + 10, x0 + w - 6, 15):
                dr.circle(x, y + gap / 2, li_r, fill=dr.sphere(ACCENT), stroke=darken(ACCENT, 0.4), sw=0.5)


def graphite_staging():
    W, H = 1000, 500
    dr = Drawing(W, H, font_size=18)
    n, gap, w = 9, 26, 150
    stages = ((4, (3, 7)), (3, (2, 5)), (2, (1, 3, 5, 7)), (1, tuple(range(8))))
    for k, (st, rows) in enumerate(stages):
        x0 = 30 + k * 180
        graphene_stack(dr, x0, 110, w, n, gap, rows)
        dr.text(f"stage {st}" if st > 1 else "stage 1, LiC$_6$", x0 + w / 2, 70, size=18)
    dr.arrow([(60, 380), (690, 380)], color=GRAY, sw=2, head=12)
    dr.text("more lithium, on charging", 375, 404, size=16)
    dr.text("carbon layers", 30, 450, anchor="start", size=16)
    dr.rect(14, 447, 12, 5, fill=GRAPHITE)
    dr.circle(206, 450, 5, fill=dr.sphere(ACCENT))
    dr.text("lithium", 216, 450, anchor="start", size=16)
    # particle with its SEI
    cx, cy = 860, 230
    d = blob_d(cx, cy, 95, 60, rough=0.1, n=10, seed=4, rot=0.15)
    dr.path(blob_d(cx, cy, 108, 72, rough=0.1, n=10, seed=4, rot=0.15), fill=SEI, opacity=0.85, stroke=darken(SEI, 0.35), sw=1)
    cid = dr.clip(f'<path d="{d}"/>')
    dr.path(d, fill=dr.sphere(GRAPHITE), stroke=darken(GRAPHITE, 0.45), sw=1)
    dr.open_group(clip_path=cid)
    for yy in np.arange(cy - 70, cy + 70, 7):
        dr.line(cx - 120, yy + 0.15 * 0, cx + 120, yy + 18, stroke=lighten(GRAPHITE, 0.35), sw=1, opacity=0.7)
    dr.close_group()
    dr.text("graphite particle", cx, 112, size=16)
    dr.text("solid electrolyte\ninterphase (SEI)", cx, 360, size=16)
    dr.leader([(cx, 336), (cx + 10, cy + 66)])
    dr.text("forms on the first charge", cx, 410, size=15, color=GRAY)
    dr.save("graphite-staging.svg")


# ==================================================================== L16 ==
def site_lattice(dr, x0, y0, occ, a=36, r_li=11):
    n = occ.shape[0]
    for i in range(n):
        dr.line(x0, y0 + i * a, x0 + (n - 1) * a, y0 + i * a, stroke=GRAY, sw=1, opacity=0.35)
        dr.line(x0 + i * a, y0, x0 + i * a, y0 + (n - 1) * a, stroke=GRAY, sw=1, opacity=0.35)
    for i in range(n):
        for j in range(n):
            x, y = x0 + j * a, y0 + i * a
            if occ[i, j]:
                dr.circle(x, y, r_li, fill=dr.sphere(ACCENT), stroke=darken(ACCENT, 0.4), sw=0.8)
            else:
                dr.circle(x, y, 5, fill=GRAY, opacity=0.5)


def lattice_filling():
    W, H = 980, 470
    dr = Drawing(W, H, font_size=18)
    n = 8
    rng = np.random.default_rng(11)
    rand = np.zeros(n * n, int)
    rand[rng.choice(n * n, n * n // 2, replace=False)] = 1
    rand = rand.reshape(n, n)
    yy, xx = np.mgrid[0:n, 0:n]
    score = np.hypot(xx - 1.6, yy - 2.2) + 0.25 * rng.standard_normal((n, n))
    clus = np.zeros(n * n, int)
    clus[np.argsort(score.ravel())[: n * n // 2]] = 1
    clus = clus.reshape(n, n)
    order = ((xx + yy) % 2 == 0).astype(int)
    titles = ("(a) random", "(b) clustered", "(c) ordered")
    subs = ("ideal solution, $\\Omega = 0$", "$\\Omega > 0$: Li prefers Li neighbors", "$\\Omega < 0$: Li prefers vacancy neighbors")
    for k, occ in enumerate((rand, clus, order)):
        x0 = 50 + k * 320
        site_lattice(dr, x0, 90, occ)
        dr.text(titles[k], x0 + 126, 40, size=19)
        dr.text(subs[k], x0 + 126, 380, size=16)
    dr.text("all three have $X = 0.5$: half the sites hold lithium", W / 2, 430, size=17)
    dr.save("lattice-filling.svg")


def pair_bonds():
    W, H = 900, 460
    dr = Drawing(W, H, font_size=18)
    rng = np.random.default_rng(3)
    n, a, x0, y0 = 7, 48, 60, 80
    occ = (rng.random((n, n)) < 0.5).astype(int)
    occ[2, 1], occ[2, 2] = 1, 1          # a Li-Li pair
    occ[4, 3], occ[4, 4] = 1, 0          # a Li-vacancy pair
    occ[1, 5], occ[2, 5] = 0, 0          # a vacancy-vacancy pair
    occ[5, 1] = 1
    for (i, j), (k, l), c, lbl, off in (((2, 1), (2, 2), ACCENT, "$\\varepsilon_{\\mathrm{LL}}$", (0, -30)),
                                       ((4, 3), (4, 4), lighten(mix(ACCENT, BLUE, 0.5), 0.2), "$\\varepsilon_{\\mathrm{LV}}$", (0, 34)),
                                       ((1, 5), (2, 5), GRAY, "$\\varepsilon_{\\mathrm{VV}}$", (38, 0))):
        p, q = (x0 + j * a, y0 + i * a), (x0 + l * a, y0 + k * a)
        dr.line(*p, *q, stroke=c, sw=8, opacity=0.9)
        dr.text(lbl, (p[0] + q[0]) / 2 + off[0], (p[1] + q[1]) / 2 + off[1], size=20, color=c if c != GRAY else TEXT)
    site_lattice(dr, x0, y0, occ, a=a, r_li=13)
    # neighbors of one site
    ci, cj = 5, 1
    for di, dj in ((0, 1), (1, 0), (-1, 0), (0, -1)):
        if 0 <= ci + di < n and 0 <= cj + dj < n:
            dr.line(x0 + cj * a, y0 + ci * a, x0 + (cj + dj) * a, y0 + (ci + di) * a, stroke=GOLD, sw=3)
    dr.circle(x0 + cj * a, y0 + ci * a, 19, stroke=GOLD, sw=2.4)
    # text panel
    tx = 440
    dr.text("pair energies", tx, 100, anchor="start", size=19)
    dr.text("Li-Li: $\\varepsilon_{\\mathrm{LL}}$", tx, 140, anchor="start", size=18)
    dr.text("Li-vacancy: $\\varepsilon_{\\mathrm{LV}}$", tx, 172, anchor="start", size=18)
    dr.text("vacancy-vacancy: $\\varepsilon_{\\mathrm{VV}}$", tx, 204, anchor="start", size=18)
    dr.text("each site has $z$ neighbors ($z = 4$ in this\nsquare lattice, outlined in gold)", tx, 258, anchor="start", size=16)
    dr.text("$\\Omega = zN_A\\left(\\varepsilon_{\\mathrm{LV}} - \\dfrac{\\varepsilon_{\\mathrm{LL}} + \\varepsilon_{\\mathrm{VV}}}{2}\\right)$",
            tx, 338, anchor="start", size=21)
    dr.text("$\\Delta\\bar{H}_{\\mathrm{mix}} \\approx \\Omega X(1 - X)$", tx, 400, anchor="start", size=20)
    dr.save("pair-bonds.svg")


# ==================================================================== L17 ==
LFP_POOR = lighten(mix(BLUE, GRAY, 0.35), 0.35)
LFP_RICH = darken(mix(BLUE, GRAY, 0.35), 0.1)


def two_phase_particle():
    W, H = 960, 440
    dr = Drawing(W, H, font_size=18)
    rng = np.random.default_rng(2)
    for k, f in enumerate((0.25, 0.55, 0.85)):
        x0, y0, w, h = 40 + k * 310, 110, 260, 170
        xi = x0 + f * w
        body = f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="22"/>'
        clip = dr.clip(body)
        dr.open_group(clip_path=clip)
        dr.rect(x0, y0, w, h, fill=LFP_POOR)
        dr.rect(x0, y0, xi - x0, h, fill=LFP_RICH)
        for p in dr.scatter_points(x0 + 4, y0 + 4, x0 + w - 4, y0 + h - 4, 160, 6.5, seed=10 + k):
            rich = p[0] < xi
            if rich and rng.random() < 0.96 or (not rich and rng.random() < 0.05):
                dr.circle(*p, 3.2, fill=dr.sphere(ACCENT), stroke=darken(ACCENT, 0.4), sw=0.4)
        dr.close_group()
        dr.rect(x0, y0, w, h, rx=22, fill=dr.radial([(0, "#ffffff", 0.25), (1, "#ffffff", 0)], cx=0.3, cy=0.25, r=0.8),
                stroke=darken(LFP_RICH, 0.4), sw=1.2)
        dr.line(xi, y0 - 6, xi, y0 + h + 6, stroke=GOLD, sw=2.6, dash="6 4")
        dr.arrow([(xi + 6, y0 + h + 22), (xi + 50, y0 + h + 22)], color=GOLD, sw=2.2, head=10)
        dr.text(f"$X = {f:.2f}$", x0 + w / 2, 70, size=18)
    # legend and labels
    dr.rect(60, 352, 26, 18, fill=LFP_RICH, rx=3)
    dr.text("Li-rich phase at $X_\\beta$", 96, 361, anchor="start", size=16)
    dr.rect(360, 352, 26, 18, fill=LFP_POOR, rx=3)
    dr.text("Li-poor phase at $X_\\alpha$", 396, 361, anchor="start", size=16)
    dr.line(660, 361, 690, 361, stroke=GOLD, sw=2.6, dash="6 4")
    dr.text("interface", 700, 361, anchor="start", size=16)
    dr.text("Li enters on discharge; the interface sweeps across while $X_\\alpha$ and $X_\\beta$ stay fixed", W / 2, 400, size=16)
    dr.save("two-phase-particle.svg")


def lamellar_colony(dr, poly, angle, spacing, c_a, c_b):
    pstr = " ".join(f"{x:.1f},{y:.1f}" for x, y in poly)
    clip = dr.clip(f'<polygon points="{pstr}"/>')
    cx, cy = np.mean(poly, axis=0)
    dr.open_group(clip_path=clip)
    dr.polygon(poly, fill=c_b)
    u = np.array([np.cos(angle), np.sin(angle)])
    n = np.array([-u[1], u[0]])
    ext = np.max(np.hypot(poly[:, 0] - cx, poly[:, 1] - cy)) + spacing
    for t in np.arange(-ext, ext, spacing):
        p = np.array([cx, cy]) + n * t
        a, b = p - u * ext, p + u * ext
        dr.line(*a, *b, stroke=c_a, sw=spacing * 0.45, cap="butt")
    dr.close_group()
    dr.polygon(poly, stroke=darken(c_b, 0.45), sw=0.8)


def eutectic_microstructure():
    W, H = 900, 500
    dr = Drawing(W, H, font_size=18)
    A, B = "#5d6168", "#cfd3d8"            # Pb-rich and Sn-rich solids
    R = 170
    for k, (cx, cy) in enumerate(((225, 230), (675, 230))):
        rng = np.random.default_rng(3 + k)
        clip = dr.clip(f'<circle cx="{cx}" cy="{cy}" r="{R}"/>')
        dr.open_group(clip_path=clip)
        pts = np.column_stack([rng.uniform(cx - R - 160, cx + R + 160, 60), rng.uniform(cy - R - 160, cy + R + 160, 60)])
        vor = Voronoi(pts)
        for i in range(len(pts)):
            reg = vor.regions[vor.point_region[i]]
            if -1 in reg or not reg:
                continue
            poly = np.array([vor.vertices[v] for v in reg])
            ang = rng.uniform(0, np.pi)
            if np.min(np.hypot(poly[:, 0] - cx, poly[:, 1] - cy)) > R + 2 and \
               np.hypot(*(poly.mean(axis=0) - (cx, cy))) > R + 60:
                continue
            lamellar_colony(dr, poly, ang, 9, A, B)
        if k == 1:
            for j in range(9):
                gx, gy = rng.uniform(cx - R + 20, cx + R - 20), rng.uniform(cy - R + 20, cy + R - 20)
                d = blob_d(gx, gy, rng.uniform(26, 40), rng.uniform(18, 30), rough=0.25, n=9, seed=j, rot=rng.uniform(0, 3))
                dr.path(d, fill=dr.sphere(A), stroke=darken(A, 0.5), sw=1)
        dr.close_group()
        dr.circle(cx, cy, R, stroke=GRAY, sw=2)
    dr.text("(a) at the eutectic composition", 225, 30, size=18)
    dr.text("(b) away from the eutectic composition", 675, 30, size=18)
    dr.text("colonies of alternating lamellae", 225, 430, size=16)
    dr.text("primary Pb-rich grains in a\nlamellar eutectic matrix", 675, 436, size=16)
    for k, (name, c) in enumerate((("Pb-rich solid", A), ("Sn-rich solid", B))):
        dr.rect(330 + k * 170, 470, 20, 14, fill=c, stroke=darken(c, 0.4), sw=0.8)
        dr.text(name, 358 + k * 170, 477, anchor="start", size=16)
    dr.save("eutectic-microstructure.svg")


# ==================================================================== L18 ==
CU = "#c98a5a"
PARENT = mix(BLUE, GRAY, 0.3)
NEWPH = "#c9a24a"


def tri_neighbors(cx, cy, a):
    inplane = [(cx + a * np.cos(t), cy + a * np.sin(t)) for t in np.radians(np.arange(0, 360, 60))]
    h = a / np.sqrt(3)
    below = [(cx + h * np.cos(t), cy + h * np.sin(t)) for t in np.radians((30, 150, 270))]
    above = [(cx + h * np.cos(t), cy + h * np.sin(t)) for t in np.radians((90, 210, 330))]
    return inplane, below, above


def surface_bonds():
    W, H = 900, 500
    dr = Drawing(W, H, font_size=18)
    a, r = 104, 27
    for k, cx in enumerate((225, 675)):
        cy = 250
        inplane, below, above = tri_neighbors(cx, cy, a)
        for p in below:
            dr.circle(*p, r, fill=dr.sphere(darken(CU, 0.35)), stroke=darken(CU, 0.6), sw=0.8)
        for p in inplane:
            dr.line(cx, cy, *p, stroke=TEXT, sw=2)
        for p in below:
            dr.line(cx, cy, *p, stroke=TEXT, sw=2)
        for p in inplane:
            dr.circle(*p, r, fill=dr.sphere(CU), stroke=darken(CU, 0.5), sw=0.8)
        dr.circle(cx, cy, r, fill=dr.sphere(GOLD), stroke=darken(GOLD, 0.45), sw=1.2)
        if k == 0:
            for p in above:
                dr.line(cx, cy, *p, stroke=TEXT, sw=2)
                dr.circle(*p, r, fill=dr.sphere(lighten(CU, 0.35)), stroke=darken(CU, 0.4), sw=0.8, opacity=0.85)
        else:
            for p in above:
                dr.line(cx, cy, *p, stroke="#d4473f", sw=2.4, dash="5 4")
                dr.circle(*p, r, stroke="#d4473f", sw=1.6, stroke_dasharray="5 4")
    dr.text("(a) interior atom: 12 neighbors", 225, 40, size=19)
    dr.text("6 in its own plane, 3 above, 3 below", 225, 72, size=16, color=GRAY)
    dr.text("(b) atom on a (111) surface: 9 neighbors", 675, 40, size=19)
    dr.text("the 3 above are missing; 3 bonds broken", 675, 72, size=16, color="#d4473f")
    # legend
    items = (("atom considered", GOLD), ("same (111) plane", CU), ("plane below", darken(CU, 0.35)), ("plane above", lighten(CU, 0.35)))
    for k, (name, c) in enumerate(items):
        x = 80 + k * 200
        dr.circle(x, 470, 10, fill=dr.sphere(c), stroke=darken(c, 0.45), sw=0.8)
        dr.text(name, x + 18, 470, anchor="start", size=16)
    dr.text("seen from above the (111) plane of an fcc crystal such as copper", W / 2, 428, size=16, color=GRAY)
    dr.save("surface-bonds.svg")


def vapor(dr, x0, y0, x1, y1, n, seed, avoid_c=None, avoid_r=0):
    rng = np.random.default_rng(seed)
    pts = []
    for p in dr.scatter_points(x0, y0, x1, y1, n * 3, 10, seed=seed):
        if avoid_c is not None and np.hypot(*(p - avoid_c)) < avoid_r + 12:
            continue
        pts.append(p)
        if len(pts) >= n:
            break
    for p in pts:
        dr.water(*p, 5.5, angle=rng.uniform(0, 6))


def droplet(dr, cx, cy, r):
    dr.circle(cx, cy, r, fill=dr.radial([(0, lighten(BLUE, 0.6)), (0.6, BLUE), (1, darken(BLUE, 0.3))], cx=0.5, cy=0.5, r=0.6, fx=0.35, fy=0.3),
              stroke=darken(BLUE, 0.4), sw=1)


def laplace_droplet():
    W, H = 900, 520
    dr = Drawing(W, H, font_size=18)
    # (a) Laplace pressure
    cx, cy, r = 225, 230, 110
    droplet(dr, cx, cy, r)
    for t in np.radians(np.arange(0, 360, 30)):
        p0 = (cx + (r + 34) * np.cos(t), cy + (r + 34) * np.sin(t))
        p1 = (cx + (r + 6) * np.cos(t), cy + (r + 6) * np.sin(t))
        dr.arrow([p0, p1], color=GRAY, sw=1.8, head=9)
    dr.line(cx, cy, cx + r * np.cos(-0.6), cy + r * np.sin(-0.6), stroke="#ffffff", sw=1.6)
    dr.text("$r$", cx + 44, cy - 42, color="#ffffff", size=20)
    dr.text("$P_{\\mathrm{in}}$", cx - 30, cy + 30, color="#ffffff", size=20)
    dr.text("$P_{\\mathrm{out}}$", cx + r + 56, cy + r - 6, anchor="start", size=18)
    dr.text("(a) pressure inside a droplet", 225, 36, size=19)
    dr.text("$P_{\\mathrm{in}} - P_{\\mathrm{out}} = \\dfrac{2\\gamma}{r}$", 225, 416, size=20)
    dr.text("surface energy $\\gamma$ squeezes the droplet", 225, 456, size=16, color=GRAY)
    # (b) vapor over a small and a large droplet
    x0, x1 = 480, 880
    for k, (cx, rr, n) in enumerate(((580, 34, 12), (780, 86, 6))):
        bx0, bx1 = cx - 96, cx + 96
        dr.rect(bx0, 90, bx1 - bx0, 290, rx=6, fill=BLUE, opacity=0.05, stroke=GRAY, sw=1)
        droplet(dr, cx, 300 - (rr - 34) * 0.4, rr)
        vapor(dr, bx0 + 6, 96, bx1 - 6, 374, n, 20 + k, avoid_c=np.array([cx, 300 - (rr - 34) * 0.4]), avoid_r=rr)
    dr.text("small droplet:\nhigher vapor pressure", 580, 400 + 10, size=16)
    dr.text("large droplet:\nlower vapor pressure", 780, 400 + 10, size=16)
    dr.text("(b) vapor pressure depends on size", 680, 36, size=19)
    dr.text("$RT\\ln\\dfrac{P_{\\mathrm{sat}}(r)}{P_{\\mathrm{sat}}(\\infty)} = \\dfrac{2\\gamma\\bar{V}}{r}$", 680, 482, size=18)
    dr.save("laplace-droplet.svg")


def nucleus():
    W, H = 800, 500
    dr = Drawing(W, H, font_size=18)
    cx, cy, R = 330, 230, 110
    dr.rect(30, 50, 600, 360, rx=10, fill=PARENT, opacity=0.12, stroke=GRAY, sw=1)
    rng = np.random.default_rng(4)
    for p in dr.scatter_points(36, 56, 624, 404, 260, 10.5, seed=7):
        if np.hypot(p[0] - cx, p[1] - cy) > R + 10:
            dr.circle(*p + rng.uniform(-2, 2, 2), 8, fill=dr.sphere(PARENT), stroke=darken(PARENT, 0.4), sw=0.5)
    # ordered nucleus
    clip = dr.clip(f'<circle cx="{cx}" cy="{cy}" r="{R}"/>')
    dr.circle(cx, cy, R, fill=lighten(NEWPH, 0.45), opacity=0.6)
    dr.open_group(clip_path=clip)
    a = 19
    for j in range(-7, 8):
        for i in range(-7, 8):
            x = cx + (i + 0.5 * (j % 2)) * a
            y = cy + j * a * np.sqrt(3) / 2
            if np.hypot(x - cx, y - cy) < R - 4:
                dr.circle(x, y, 8.5, fill=dr.sphere(NEWPH), stroke=darken(NEWPH, 0.4), sw=0.5)
    dr.close_group()
    dr.circle(cx, cy, R, stroke=GOLD, sw=3.5)
    dr.line(cx, cy, cx + R * np.cos(-2.4), cy + R * np.sin(-2.4), stroke=TEXT, sw=1.6)
    dr.circle(cx, cy, 3, fill=TEXT)
    dr.text("$r$", cx - 46, cy - 26, size=21)
    dr.text("nucleus of the\nnew phase", 690, 160, size=17)
    dr.leader([(640, 160), (cx + 70, cy - 40)])
    dr.text("interface\nenergy $\\gamma$", 690, 260, size=17, color=darken(GOLD, 0.05))
    dr.leader([(644, 262), (cx + R, cy + 10)], color=GOLD)
    dr.text("parent phase", 690, 360, size=17)
    dr.leader([(640, 360), (560, 350)])
    dr.text("$\\Delta G(r) = -\\dfrac{4}{3}\\pi r^3\\,\\Delta g_v + 4\\pi r^2\\gamma$", 330, 452, size=20)
    dr.save("nucleus.svg")


def ostwald_ripening():
    W, H = 900, 440
    dr = Drawing(W, H, font_size=18)
    for k, x0 in enumerate((40, 480)):
        dr.rect(x0, 70, 380, 270, rx=8, fill=PARENT, opacity=0.12, stroke=GRAY, sw=1)
    early = ((100, 140, 16), (160, 250, 38), (240, 130, 22), (300, 230, 12), (350, 140, 44), (110, 300, 10), (250, 300, 18), (380, 300, 14), (200, 190, 9))
    late = ((620, 210, 62), (790, 170, 48), (740, 300, 26), (540, 290, 16))
    for (x, y, r) in early:
        dr.circle(x, y, r, fill=dr.sphere(NEWPH), stroke=darken(NEWPH, 0.4), sw=0.8)
    for (x, y, r) in late:
        dr.circle(x, y, r, fill=dr.sphere(NEWPH), stroke=darken(NEWPH, 0.4), sw=0.8)
    # atoms diffusing from small to large particles
    rng = np.random.default_rng(1)
    for (xs, ys, rs), (xl, yl, rl) in (((300, 230, 12), (350, 140, 44)), ((200, 190, 9), (160, 250, 38)), ((110, 300, 10), (160, 250, 38)), ((240, 130, 22), (350, 140, 44)), ((380, 300, 14), (350, 140, 44))):
        u = np.array([xl - xs, yl - ys], float)
        L = np.hypot(*u)
        u /= L
        a, b = np.array([xs, ys]) + u * (rs + 4), np.array([xl, yl]) - u * (rl + 6)
        dr.arrow([a, b], color=darken(NEWPH, 0.2), sw=1.8, head=9, dash="4 3")
        for t in (0.35, 0.65):
            p = a + (b - a) * t
            dr.circle(*p, 3.2, fill=darken(NEWPH, 0.15))
    dr.arrow([(430, 205), (470, 205)], color=GRAY, sw=2.4, head=12)
    dr.text("earlier", 230, 44, size=19)
    dr.text("later", 670, 44, size=19)
    dr.text("small particles dissolve, atoms diffue through\nthe matrix, and large particles grow".replace("diffue", "diffuse"), 230, 376, size=16)
    dr.text("fewer, larger particles;\nless total interface", 670, 376, size=16)
    dr.text("for diffusion-limited ripening, $\\bar{r}^{\\,3}$ grows in proportion to time", W / 2, 424, size=16, color=GRAY)
    dr.save("ostwald-ripening.svg")


# =========================================================== kinetics (S1) ==
def diffusion_hop():
    W, H = 900, 640
    dr = Drawing(W, H, font_size=18)
    a, r = 70, 24
    x0, y0 = 170, 80
    vac = (2, 1)
    hop = (1, 1)
    for j in range(4):
        for i in range(5):
            x, y = x0 + i * a, y0 + j * a
            if (i, j) == vac:
                dr.circle(x, y, r, stroke=GRAY, sw=1.6, stroke_dasharray="5 4")
                continue
            if (i, j) == hop:
                dr.circle(x, y, r, fill=dr.sphere(lighten(ACCENT, 0.3)), opacity=0.35)
                continue
            push = {(1, 0): (0, -9), (2, 0): (0, -9), (1, 2): (0, 9), (2, 2): (0, 9)}.get((i, j), (0, 0))
            dr.circle(x + push[0], y + push[1], r, fill=dr.sphere(BLUE), stroke=darken(BLUE, 0.4), sw=0.8)
    # the atom at the saddle point, squeezing between two neighbors
    sx, sy = x0 + 1.5 * a, y0 + 1 * a
    dr.circle(sx, sy, r, fill=dr.sphere(ACCENT), stroke=darken(ACCENT, 0.4), sw=1)
    dr.arrow([(x0 + a + 4, y0 + a - 40), (x0 + 2 * a - 4, y0 + a - 40)], color=ACCENT, sw=2.4, head=11)
    dr.text("vacancy", x0 + 4 * a + 44, y0 + a / 2, anchor="start", size=16)
    dr.leader([(x0 + 4 * a + 40, y0 + a / 2), (x0 + 2 * a + 30, y0 + a / 2), (x0 + 2 * a + 14, y0 + a - 18)])
    dr.text("neighbors pushed\napart at the saddle", x0 + 5 * a, y0 + 2.6 * a, anchor="start", size=16)
    dr.leader([(x0 + 5 * a - 4, y0 + 2.6 * a), (x0 + 2 * a + 16, y0 + 2 * a + 4)])
    # free energy along the path, aligned with the jump
    gx0, gx1, gb = x0 + a - 60, x0 + 2 * a + 60, 560
    xs = np.linspace(gx0, gx1, 80)
    s = (xs - (x0 + a)) / a
    G = gb - 120 * np.sin(np.pi * np.clip(s, 0, 1)) ** 2
    G = np.where((s < 0) | (s > 1), gb, G)
    dr.polyline(np.column_stack([xs, G]), stroke=TEXT, sw=2.4)
    dr.arrow([(gx0 - 20, gb + 30), (gx1 + 40, gb + 30)], color=GRAY, sw=1.4, head=9)
    dr.arrow([(gx0 - 20, gb + 30), (gx0 - 20, 400)], color=GRAY, sw=1.4, head=9)
    dr.text("$G$", gx0 - 34, 410, size=19, anchor="end")
    dr.text("position along the jump", (gx0 + gx1) / 2 + 10, gb + 54, size=16)
    for x in (x0 + a, x0 + 1.5 * a, x0 + 2 * a):
        dr.line(x, y0 + a + 30, x, gb + 30, stroke=GRAY, sw=1, dash="3 4", opacity=0.6)
    dr.dim_v(x0 + 1.5 * a + 60, gb - 120, gb, None)
    dr.line(x0 + 1.5 * a, gb - 120, x0 + 1.5 * a + 66, gb - 120, stroke=GRAY, sw=1, dash="3 3")
    dr.text("$\\Delta G^\\ddagger$", x0 + 1.5 * a + 72, gb - 60, anchor="start", size=20)
    dr.text("rate $\\propto \\nu\\,e^{-\\Delta G^\\ddagger/RT}$", 700, 470, size=19)
    dr.save("diffusion-hop.svg")


def nucleus_on_substrate():
    W, H = 900, 500
    dr = Drawing(W, H, font_size=18)
    s = 330                                  # substrate surface
    th = np.radians(60)
    r = 170
    cx = 400
    ccy = s + r * np.cos(th)                 # center of the sphere, below the substrate
    dr.rect(20, 40, 860, s - 40, fill=PARENT, opacity=0.12)
    ss = dr.hatch(darken(CONCRETE, 0.35), spacing=9, width=1.3, bg=CONCRETE)
    dr.rect(20, s, 860, 120, fill=ss, stroke=darken(CONCRETE, 0.45), sw=1)
    # cap
    half = r * np.sin(th)
    d = f"M{cx - half:.1f},{s}A{r},{r} 0 0 1 {cx + half:.1f},{s}Z"
    dr.path(d, fill=dr.linear([(0, lighten(NEWPH, 0.25)), (1, darken(NEWPH, 0.1))], 0, 0, 0, 1), stroke=darken(NEWPH, 0.4), sw=1.4)
    # tensions at the right edge of the cap
    E = np.array([cx + half, s])
    L = 120
    tdir = np.array([-np.cos(th), -np.sin(th)])
    dr.arrow([E, E + tdir * L], color=GOLD, sw=3, head=13)
    dr.arrow([E, E + np.array([-L, 0])], color=ACCENT, sw=3, head=13)
    dr.arrow([E, E + np.array([L, 0])], color=BLUE, sw=3, head=13)
    dr.text("$\\gamma$", *(E + tdir * L + np.array([-14, -10])), size=21, color=darken(GOLD, 0.05), anchor="end")
    dr.text("$\\gamma_{ns}$", E[0] - L - 8, s + 26, size=20, color=ACCENT, anchor="end")
    dr.text("$\\gamma_{ps}$", E[0] + L + 10, s + 26, size=20, color=BLUE, anchor="start")
    phi = np.linspace(0, th, 20)
    arc = [E + 44 * np.array([-np.cos(p), -np.sin(p)]) for p in phi]
    dr.polyline(arc, stroke=TEXT, sw=1.6)
    dr.text("$\\theta$", E[0] - 60, s - 20, size=20)
    dr.text("parent phase", 120, 90, size=18)
    dr.text("nucleus", cx - 40, s - 40, size=18, color="#ffffff")
    dr.text("substrate", 120, s + 60, size=18, color="#ffffff")
    dr.text("Young's equation:  $\\gamma_{ps} = \\gamma_{ns} + \\gamma\\cos\\theta$", W / 2, 478, size=19)
    dr.save("nucleus-on-substrate.svg")


def growth_regimes():
    W, H = 900, 640
    dr = Drawing(W, H, font_size=18)
    rng = np.random.default_rng(5)
    for k, x0 in enumerate((30, 480)):
        cx, cy, R = x0 + 195, 190, 56
        box = (x0, 50, x0 + 390, 330)
        dr.rect(x0, 50, 390, 280, rx=8, fill=PARENT, opacity=0.1, stroke=GRAY, sw=1)
        # solute atoms: depleted near the particle when growth is diffusion-limited
        for p in dr.scatter_points(x0 + 6, 56, x0 + 384, 324, 400, 7.5, seed=10 + k):
            rho = np.hypot(p[0] - cx, p[1] - cy)
            if rho < R + 6:
                continue
            keep = 1 - R / rho if k == 0 else 0.62
            if rng.random() < (keep if k == 0 else 0.55):
                dr.circle(*p, 3.4, fill=GOLD, opacity=0.9)
        dr.circle(cx, cy, R, fill=dr.sphere(NEWPH), stroke=darken(NEWPH, 0.4), sw=1)
        if k == 1:
            dr.circle(cx, cy, R + 4, stroke=ACCENT, sw=3, stroke_dasharray="4 3")
            dr.rect(cx - 84, cy + R + 14, 168, 26, rx=4, fill="#ffffff", opacity=0.8)
            dr.text("barrier at the interface", cx, cy + R + 27, size=14, color="#b0302a")
        # concentration profile
        px0, px1, py0, py1 = x0 + 30, x0 + 370, 370, 520
        dr.arrow([(px0, py1), (px1, py1)], color=GRAY, sw=1.4, head=9)
        dr.arrow([(px0, py1), (px0, py0 - 10)], color=GRAY, sw=1.4, head=9)
        dr.text("$c$", px0 - 10, py0, anchor="end", size=18)
        dr.text("distance from the center, $\\rho$", (px0 + px1) / 2, py1 + 24, size=15)
        xr = px0 + 60
        dr.line(xr, py0, xr, py1, stroke=GRAY, sw=1, dash="4 4")
        cinf, cr = py0 + 20, py1 - 30
        rho = np.linspace(xr, px1 - 10, 60)
        if k == 0:
            c = cinf + (cr - cinf) * (xr - px0) / (rho - px0)
        else:
            c = np.full_like(rho, cinf)
        dr.polyline(np.column_stack([rho, c]), stroke=GOLD, sw=2.6)
        dr.line(px0 - 4, cinf, px1 - 10, cinf, stroke=GRAY, sw=1, dash="2 4")
        dr.text("$c_\\infty$", px1 - 6, cinf - 14, size=16, anchor="end")
        if k == 0:
            dr.text("$c_r$", xr + 10, cr + 2, size=16, anchor="start")
        dr.text("interface", xr, py0 - 18, size=14, color=GRAY)
    dr.text("(a) diffusion-limited", 225, 24, size=19)
    dr.text("(b) attachment-limited", 675, 24, size=19)
    dr.text("solute depleted near the particle;\n$c$ rises from $c_r$ to $c_\\infty$", 225, 600, size=16)
    dr.text("concentration flat up to the interface;\nthe slow step is crossing it", 675, 600, size=16)
    dr.save("growth-regimes.svg")


DRAWINGS = {
    "cell-formats": cell_formats,
    "battery-closed-fuel-cell": battery_closed_fuel_cell,
    "li-ion-cell-particles": li_ion_cell_particles,
    "li-potential-levels": li_potential_levels,
    "graphite-staging": graphite_staging,
    "lattice-filling": lattice_filling,
    "pair-bonds": pair_bonds,
    "two-phase-particle": two_phase_particle,
    "eutectic-microstructure": eutectic_microstructure,
    "surface-bonds": surface_bonds,
    "laplace-droplet": laplace_droplet,
    "nucleus": nucleus,
    "ostwald-ripening": ostwald_ripening,
    "diffusion-hop": diffusion_hop,
    "nucleus-on-substrate": nucleus_on_substrate,
    "growth-regimes": growth_regimes,
}

if __name__ == "__main__":
    for name in sys.argv[1:] or DRAWINGS:
        DRAWINGS[name]()
