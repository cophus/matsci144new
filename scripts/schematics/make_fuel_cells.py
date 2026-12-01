"""Module 2 schematics (fuel cells, equilibrium, and green steel).

    /Users/cophus/repos/quantem/.venv/bin/python scripts/schematics/make_fuel_cells.py [name ...]

With no names, draws all of them.
"""
import sys

import numpy as np
from scipy.spatial import Voronoi

from schemstyle import (ACCENT, BLUE, CERAMIC, CONCRETE, COPPER, ELECTROLYTE,
                        GOLD, GRAPHITE, GRAY, GREEN, STEEL, TEXT, Drawing,
                        blob_d, darken, lighten, mix, pack)

H2C = "#cdd2d9"                  # hydrogen
O2C = BLUE                       # oxygen
HPLUS = ACCENT                   # protons
OXIDE = BLUE                     # oxide ions
GDL_C = mix(GRAPHITE, GRAY, 0.35)
CL_C = "#3b3c40"
PT = "#d9dce1"
MEMBRANE = mix(ELECTROLYTE, "#ffffff", 0.35)
YSZ = "#d6ccb4"
NI = "#a3a8b0"
LSM = "#56505c"
INTERCONNECT = mix(STEEL, GRAY, 0.3)
WIRE = "#7a7f86"


def h2(dr, x, y, r=6.0, angle=0.0):
    dr.diatomic(x, y, r, H2C, angle)


def o2(dr, x, y, r=6.5, angle=0.0):
    dr.diatomic(x, y, r, O2C, angle)


def n2(dr, x, y, r=6.0, angle=0.0):
    dr.diatomic(x, y, r, BLUE, angle)


def co2(dr, x, y, r=5.4, angle=0.0):
    dr.triatomic(x, y, r, ACCENT, center=darken(GRAY, 0.25), angle=angle)


def drop(dr, x, y, r):
    d = (f"M{x},{y - 1.8 * r}C{x + 0.4 * r},{y - 1.1 * r} {x + r},{y - 0.5 * r} {x + r},{y + 0.1 * r}"
         f"A{r},{r} 0 1 1 {x - r},{y + 0.1 * r}C{x - r},{y - 0.5 * r} {x - 0.4 * r},{y - 1.1 * r} {x},{y - 1.8 * r}Z")
    dr.path(d, fill=dr.sphere(lighten(BLUE, 0.15)), stroke=darken(BLUE, 0.3), sw=0.8)


# ------------------------------------------------------------ cell layers --
def plate(dr, x0, x1, y0, y1, face, n_ch, color, depth=0.5):
    """Bipolar plate or interconnect with gas channels cut into its face."""
    dr.rect(x0, y0, x1 - x0, y1 - y0, fill=dr.cyl_v(color), stroke=darken(color, 0.45), sw=1.1)
    pitch = (y1 - y0) / n_ch
    ch_h = 0.56 * pitch
    d = depth * (x1 - x0)
    out = []
    for k in range(n_ch):
        cy = y0 + (k + 0.5) * pitch
        cx0 = x1 - d if face == "right" else x0
        dr.rect(cx0, cy - ch_h / 2, d, ch_h, fill="#ffffff", opacity=0.55)
        dr.rect(cx0, cy - ch_h / 2, d, ch_h, fill=dr.linear([(0, "#000000", 0.25), (0.3, "#000000", 0.0)], 0, 0, 0, 1),
                stroke=darken(color, 0.5), sw=1)
        out.append((cx0, cy - ch_h / 2, cx0 + d, cy + ch_h / 2))
    return out


def gdl(dr, x0, x1, y0, y1, seed):
    """Carbon fiber paper: a mat of fibers."""
    clip = dr.clip(f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}"/>')
    dr.rect(x0, y0, x1 - x0, y1 - y0, fill=lighten(GDL_C, 0.25))
    rng = np.random.default_rng(seed)
    dr.open_group(clip_path=clip)
    for _ in range(int((x1 - x0) * (y1 - y0) / 90)):
        x, y = rng.uniform(x0 - 10, x1 + 10), rng.uniform(y0 - 10, y1 + 10)
        a = rng.uniform(0, np.pi)
        L = rng.uniform(16, 34)
        c = darken(GDL_C, rng.uniform(0, 0.35))
        dr.line(x, y, x + L * np.cos(a), y + L * np.sin(a), stroke=c, sw=2.4)
    dr.close_group()
    dr.rect(x0, y0, x1 - x0, y1 - y0, stroke=darken(GDL_C, 0.4), sw=1)


def catalyst(dr, x0, x1, y0, y1, seed, pt=True):
    clip = dr.clip(f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}"/>')
    dr.rect(x0, y0, x1 - x0, y1 - y0, fill=CL_C)
    rng = np.random.default_rng(seed)
    dr.open_group(clip_path=clip)
    for _ in range(int((y1 - y0) / 4)):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
        dr.circle(x, y, rng.uniform(3, 6), fill=mix(CL_C, "#ffffff", 0.12))
        if pt:
            dr.circle(x + rng.uniform(-3, 3), y + rng.uniform(-3, 3), 1.4, fill=PT)
    dr.close_group()
    dr.rect(x0, y0, x1 - x0, y1 - y0, stroke="#202124", sw=1)


def membrane(dr, x0, x1, y0, y1, color=MEMBRANE):
    dr.rect(x0, y0, x1 - x0, y1 - y0, fill=dr.linear([(0, darken(color, 0.08)), (0.4, lighten(color, 0.2)), (1, darken(color, 0.1))]),
            stroke=darken(color, 0.4), sw=1)


def porous(dr, x0, x1, y0, y1, colors, seed, rmin=5, rmax=9):
    """Porous electrode: sintered particles with gas-filled pores between them."""
    clip = dr.clip(f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}"/>')
    dr.rect(x0, y0, x1 - x0, y1 - y0, fill=lighten(GRAY, 0.55), opacity=0.55)
    dr.open_group(clip_path=clip)
    parts = pack((x0 - 6, y0 - 6, x1 + 6, y1 + 6), 4000, lambda r: r.uniform(rmin, rmax), seed, gap=-1.5)
    rng = np.random.default_rng(seed)
    for (p, r) in parts:
        c = colors[rng.integers(len(colors))]
        dr.circle(*p, r, fill=dr.sphere(c), stroke=darken(c, 0.4), sw=0.6)
    dr.close_group()
    dr.rect(x0, y0, x1 - x0, y1 - y0, stroke=darken(GRAY, 0.3), sw=1)


def dense(dr, x0, x1, y0, y1, color, seed, grain=12):
    """Dense polycrystalline ceramic: grains and grain boundaries."""
    dr.rect(x0, y0, x1 - x0, y1 - y0, fill=dr.linear([(0, darken(color, 0.05)), (0.5, lighten(color, 0.12)), (1, darken(color, 0.08))]))
    rng = np.random.default_rng(seed)
    nx, ny = int((x1 - x0) / grain) + 3, int((y1 - y0) / grain) + 3
    pts = np.array([[x0 - grain + i * grain + rng.uniform(-4, 4), y0 - grain + j * grain + rng.uniform(-4, 4)]
                    for i in range(nx) for j in range(ny)])
    vor = Voronoi(pts)
    clip = dr.clip(f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}"/>')
    dr.open_group(clip_path=clip)
    for a, b in vor.ridge_vertices:
        if a < 0 or b < 0:
            continue
        p, q = vor.vertices[a], vor.vertices[b]
        dr.line(*p, *q, stroke=darken(color, 0.3), sw=0.9, opacity=0.8)
    dr.close_group()
    dr.rect(x0, y0, x1 - x0, y1 - y0, stroke=darken(color, 0.45), sw=1.1)


def circuit(dr, xa, xc, y_cell, wy, load="lamp", e_x=None, e_dir=1, label="load"):
    """Wire from the anode terminal over a load to the cathode terminal, electrons in it."""
    bx = (xa + xc) / 2
    dr.polyline([(xa, y_cell), (xa, wy), (bx - 9, wy), (bx - 9, wy - 14)], stroke=WIRE, sw=3.5)
    dr.polyline([(xc, y_cell), (xc, wy), (bx + 9, wy), (bx + 9, wy - 14)], stroke=WIRE, sw=3.5)
    if load == "lamp":
        dr.lamp(bx, wy - 6, label=label)
    for x in e_x or ((xa + bx) / 2, (xc + bx) / 2):
        dr.electron(x, wy)
        a, b = (x - 22, x + 22) if e_dir > 0 else (x + 22, x - 22)
        dr.arrow([(a, wy - 20), (b, wy - 20)], color=GOLD, sw=2.2, head=10)
    return bx


def pem_layers(dr, cx, y0, y1, plate_w=120, gdl_w=80, cl_w=24, mem_w=60, n_ch=4, seed=0):
    xs = {}
    x = cx - mem_w / 2 - cl_w - gdl_w - plate_w
    for key, w in (("apl", plate_w), ("agdl", gdl_w), ("acl", cl_w), ("mem", mem_w),
                   ("ccl", cl_w), ("cgdl", gdl_w), ("cpl", plate_w)):
        xs[key] = (x, x + w)
        x += w
    ch_a = plate(dr, *xs["apl"], y0, y1, "right", n_ch, GRAPHITE)
    ch_c = plate(dr, *xs["cpl"], y0, y1, "left", n_ch, GRAPHITE)
    gdl(dr, *xs["agdl"], y0, y1, seed)
    gdl(dr, *xs["cgdl"], y0, y1, seed + 1)
    catalyst(dr, *xs["acl"], y0, y1, seed + 2)
    catalyst(dr, *xs["ccl"], y0, y1, seed + 3)
    membrane(dr, *xs["mem"], y0, y1)
    return xs, ch_a, ch_c


def stair_labels(dr, items, x_text, y_start, dy, y_cell, size=None):
    """Labels in a column below and to the right of the cell. items run from the
    rightmost layer to the leftmost, so the leaders never cross."""
    for k, (text, x_layer) in enumerate(items):
        y = y_start + k * dy
        dr.text(text, x_text, y, anchor="start", size=size)
        dr.leader([(x_text - 6, y), (x_layer, y), (x_layer, y_cell + 4)], dot=True)


# ===================================================================== L5 ==
def pem_fuel_cell():
    W, H = 1000, 720
    dr = Drawing(W, H, font_size=19)
    y0, y1 = 222, 512
    xs, ch_a, ch_c = pem_layers(dr, 500, y0, y1, seed=3)
    rng = np.random.default_rng(1)
    for k, (cx0, cy0, cx1, cy1) in enumerate(ch_a):
        for j in range(2):
            h2(dr, cx0 + 16 + j * 26, (cy0 + cy1) / 2 + (6 if j else -6), angle=rng.uniform(0, 3))
    for k, (cx0, cy0, cx1, cy1) in enumerate(ch_c):
        if k < 2:
            o2(dr, (cx0 + cx1) / 2, (cy0 + cy1) / 2, angle=rng.uniform(0, 3))
        else:
            drop(dr, (cx0 + cx1) / 2 - 10, (cy0 + cy1) / 2 + 4, 7)
            o2(dr, (cx0 + cx1) / 2 + 16, (cy0 + cy1) / 2 - 4, angle=rng.uniform(0, 3))
    # reactants moving through the diffusion layers
    for y in (282, 432):
        h2(dr, xs["agdl"][0] + 22, y, angle=0.4)
        dr.arrow([(xs["agdl"][0] + 36, y), (xs["acl"][0] - 4, y)], color=darken(H2C, 0.35), sw=2, head=9)
    o2(dr, xs["cgdl"][1] - 22, 332, angle=1.2)
    dr.arrow([(xs["cgdl"][1] - 38, 332), (xs["ccl"][1] + 4, 332)], color=O2C, sw=2, head=9)
    dr.water(xs["cgdl"][0] + 40, 472, 7)
    dr.arrow([(xs["cgdl"][0] + 52, 472), (xs["cgdl"][1] + 6, 472)], color=O2C, sw=2, head=9)
    # protons across the membrane
    for y in (264, 332, 400, 468):
        dr.arrow([(xs["acl"][1] - 2, y), (xs["ccl"][0] + 8, y)], color=HPLUS, sw=2.4, head=11)
        dr.ion(xs["mem"][0] + 16, y, 8, HPLUS)
    # circuit
    xa, xc = xs["apl"][0] + 6, xs["cpl"][1] - 6
    bx = circuit(dr, xa, xc, y0, 96)
    dr.text("$e^-$", (xa + bx) / 2, 124, color=GOLD, size=20)
    dr.text("$e^-$", (xc + bx) / 2, 124, color=GOLD, size=20)
    dr.text("$-$", xa - 18, y0 - 18, size=24)
    dr.text("$+$", xc + 18, y0 - 18, size=24)
    ax_c, cx_c = (xs["apl"][0] + xs["acl"][1]) / 2, (xs["ccl"][0] + xs["cpl"][1]) / 2
    dr.text("anode", ax_c, 158, size=20)
    dr.text("cathode", cx_c, 158, size=20)
    dr.text("$\\mathrm{H_2} \\rightarrow 2\\mathrm{H^+} + 2e^-$", ax_c + 8, 190, size=16)
    dr.text("$\\frac{1}{2}\\mathrm{O_2} + 2\\mathrm{H^+} + 2e^- \\rightarrow \\mathrm{H_2O}$", cx_c - 12, 190, size=16)
    dr.text("about 60 to 80 °C", 20, 30, anchor="start", size=17, color=GRAY)
    # gases in the flow channels
    dr.text("H$_2$ in the\nflow channels", xs["apl"][0] - 14, 332, anchor="end")
    dr.text("air in,\nwater out", xs["cpl"][1] + 14, 332, anchor="start")
    dr.text("H$^+$", 470, y1 + 26, color=HPLUS, size=20)
    stair_labels(dr, [("bipolar plate", (xs["cpl"][0] + xs["cpl"][1]) / 2),
                      ("gas diffusion layer", (xs["cgdl"][0] + xs["cgdl"][1]) / 2),
                      ("catalyst layer", (xs["ccl"][0] + xs["ccl"][1]) / 2),
                      ("membrane", 500)],
                 xs["cpl"][1] + 30, 560, 36, y1, size=18)
    # inset: the catalyst layer
    icx, icy, R = 150, 624, 80
    src = ((xs["acl"][0] + xs["acl"][1]) / 2, y1 - 30)
    for s in (-1, 1):
        dr.line(*src, icx + s * R * 0.7, icy - R * 0.71, stroke=GRAY, sw=1, opacity=0.7)
    dr.circle(*src, 3, fill=GRAY)
    clip = dr.clip(f'<circle cx="{icx}" cy="{icy}" r="{R}"/>')
    dr.open_group(clip_path=clip)
    dr.rect(icx - R, icy - R, 2 * R, 2 * R, fill=MEMBRANE, opacity=0.35)
    for (p, r) in pack((icx - R - 20, icy - R - 20, icx + R + 20, icy + R + 20), 60, lambda g: g.uniform(17, 22), 9, gap=-2):
        dr.circle(*p, r + 3, fill=MEMBRANE, opacity=0.9)
        dr.circle(*p, r, fill=dr.sphere("#4a4b50"), stroke="#222", sw=0.6)
        g = np.random.default_rng(int(p[0] * 7 + p[1]))
        for a in g.uniform(0, 2 * np.pi, 4):
            dr.circle(p[0] + r * 0.92 * np.cos(a), p[1] + r * 0.92 * np.sin(a), 3.2, fill=dr.sphere(PT), stroke=darken(PT, 0.4), sw=0.5)
    dr.close_group()
    dr.circle(icx, icy, R, stroke=GRAY, sw=1.6)
    dr.text("carbon particles\ncarrying platinum,\ncoated with ionomer", icx + R + 14, icy + 40, anchor="start", size=16)
    dr.save("pem-fuel-cell.svg")


def sofc():
    W, H = 1000, 700
    dr = Drawing(W, H, font_size=19)
    y0, y1 = 222, 512
    ic_w, an_w, el_w, ca_w = 110, 130, 34, 90
    x = 500 - (2 * ic_w + an_w + el_w + ca_w) / 2
    xs = {}
    for key, w in (("aic", ic_w), ("an", an_w), ("el", el_w), ("ca", ca_w), ("cic", ic_w)):
        xs[key] = (x, x + w)
        x += w
    ch_a = plate(dr, *xs["aic"], y0, y1, "right", 4, INTERCONNECT)
    ch_c = plate(dr, *xs["cic"], y0, y1, "left", 4, INTERCONNECT)
    porous(dr, *xs["an"], y0, y1, [NI, YSZ], 4)
    dense(dr, *xs["el"], y0, y1, YSZ, 5, grain=11)
    porous(dr, *xs["ca"], y0, y1, [LSM, LSM, YSZ], 6)
    rng = np.random.default_rng(2)
    for k, (cx0, cy0, cx1, cy1) in enumerate(ch_a):
        h2(dr, cx0 + 16, (cy0 + cy1) / 2 - 5, angle=rng.uniform(0, 3))
        dr.water(cx0 + 40, (cy0 + cy1) / 2 + 5, 6.5)
    for k, (cx0, cy0, cx1, cy1) in enumerate(ch_c):
        o2(dr, (cx0 + cx1) / 2, (cy0 + cy1) / 2, angle=rng.uniform(0, 3))
    for y in (264, 332, 400, 468):
        dr.arrow([(xs["ca"][0] + 18, y), (xs["an"][1] - 16, y)], color=OXIDE, sw=2.4, head=11)
        dr.ion(xs["ca"][0] + 26, y, 8.5, OXIDE, sign="2-")
    xa, xc = xs["aic"][0] + 6, xs["cic"][1] - 6
    bx = circuit(dr, xa, xc, y0, 96)
    dr.text("$e^-$", (xa + bx) / 2, 124, color=GOLD, size=20)
    dr.text("$e^-$", (xc + bx) / 2, 124, color=GOLD, size=20)
    dr.text("$-$", xa - 18, y0 - 18, size=24)
    dr.text("$+$", xc + 18, y0 - 18, size=24)
    ax_c, cx_c = (xs["aic"][0] + xs["an"][1]) / 2, (xs["ca"][0] + xs["cic"][1]) / 2
    dr.text("anode", ax_c, 158, size=20)
    dr.text("cathode", cx_c, 158, size=20)
    dr.text("$\\mathrm{H_2} + \\mathrm{O^{2-}} \\rightarrow \\mathrm{H_2O} + 2e^-$", ax_c + 14, 190, size=16)
    dr.text("$\\frac{1}{2}\\mathrm{O_2} + 2e^- \\rightarrow \\mathrm{O^{2-}}$", cx_c - 6, 190, size=16)
    dr.text("about 600 to 1000 °C", 20, 30, anchor="start", size=17, color=GRAY)
    dr.text("H$_2$ in,\nH$_2$O out", xs["aic"][0] - 14, 332, anchor="end")
    dr.text("air in", xs["cic"][1] + 14, 332, anchor="start")
    dr.text("O$^{2-}$", xs["el"][0] - 24, y1 + 26, color=OXIDE, size=20)
    stair_labels(dr, [("interconnect", (xs["cic"][0] + xs["cic"][1]) / 2),
                      ("cathode, porous LSM", (xs["ca"][0] + xs["ca"][1]) / 2),
                      ("electrolyte, dense YSZ", (xs["el"][0] + xs["el"][1]) / 2),
                      ("anode, porous nickel and YSZ", (xs["an"][0] + xs["an"][1]) / 2)],
                 xs["cic"][1] - 10, 556, 34, y1, size=18)
    dr.text("YSZ: zirconia doped with yttria\nLSM: lanthanum strontium manganite", 20, 660, anchor="start", size=16, color=GRAY)
    dr.save("sofc.svg")


def heat_wave(dr, x0, y0, x1, y1, color=ACCENT, sw=2.2):
    """A wavy heat arrow from (x0, y0) to (x1, y1)."""
    L = np.hypot(x1 - x0, y1 - y0)
    u = np.array([x1 - x0, y1 - y0]) / L
    n = np.array([-u[1], u[0]])
    t = np.linspace(0, 1, 30)
    pts = [np.array([x0, y0]) + u * L * tt + n * 5 * np.sin(tt * 4 * np.pi) * (1 - tt) for tt in t]
    dr.arrow(pts, color=color, sw=sw, head=10)


def x_mark(dr, x, y, s=9, color=ACCENT):
    dr.line(x - s, y - s, x + s, y + s, stroke=color, sw=3.2)
    dr.line(x - s, y + s, x + s, y - s, stroke=color, sw=3.2)


def simple_cell(dr, x0, x1, y0, y1, el_w=44, el_color=MEMBRANE, seed=0):
    """Compact cell: porous anode, electrolyte, porous cathode. Returns the layer edges."""
    w = (x1 - x0 - el_w) / 2
    a1, c0 = x0 + w, x0 + w + el_w
    porous(dr, x0, a1, y0, y1, [NI, mix(NI, CL_C, 0.5)], seed, rmin=5, rmax=8)
    membrane(dr, a1, c0, y0, y1, el_color)
    porous(dr, c0, x1, y0, y1, [NI, mix(NI, CL_C, 0.5)], seed + 1, rmin=5, rmax=8)
    return a1, c0


def gas_room(dr, x0, x1, y0, y1, color):
    dr.rect(x0, y0, x1 - x0, y1 - y0, fill=color, opacity=0.08)
    dr.rect(x0, y0 - 8, x1 - x0, 8, fill=dr.cyl_h(STEEL), stroke=darken(STEEL, 0.45), sw=0.8)
    dr.rect(x0, y1, x1 - x0, 8, fill=dr.cyl_h(STEEL), stroke=darken(STEEL, 0.45), sw=0.8)


def flame_vs_fuel_cell():
    W, H = 900, 540
    dr = Drawing(W, H, font_size=17)
    # ---- (a) flame
    bx, base = 120, 400
    dr.rect(bx - 12, base, 24, 60, fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.45), sw=1)
    dr.rect(bx - 40, base + 60, 80, 12, fill=dr.cyl_h(STEEL), stroke=darken(STEEL, 0.45), sw=1, rx=3)
    dr.flame(bx, base + 4, 70, 230, seed=3)
    for a in (-0.9, -0.45, 0.45, 0.9):
        x0, y0 = bx + 60 * np.sin(a), base - 120 - 60 * np.cos(a)
        heat_wave(dr, x0, y0, x0 + 80 * np.sin(a), y0 - 80 * np.cos(a))
    dr.text("$Q$", bx - 100, 170, color=ACCENT, size=21)
    # zoom on a collision
    icx, icy, R = 315, 300, 96
    for s in (-1, 1):
        dr.line(bx + 8, base - 110, icx - R * 0.6, icy + s * R * 0.8, stroke=GRAY, sw=1, opacity=0.7)
    dr.circle(bx + 8, base - 110, 3, fill=GRAY)
    dr.circle(icx, icy, R, fill="#ffffff", opacity=0.1)
    h2(dr, icx - 34, icy + 6, r=11, angle=0.3)
    o2(dr, icx + 34, icy - 6, r=12, angle=-0.4)
    dr.electron(icx - 14, icy - 30, 7)
    dr.arrow([(icx - 4, icy - 34), (icx + 18, icy - 30)], color=GOLD, sw=2.2, head=9)
    dr.circle(icx, icy, R, stroke=GRAY, sw=1.6)
    dr.text("H$_2$", icx - 40, icy + 38, size=16)
    dr.text("O$_2$", icx + 42, icy + 30, size=16)
    dr.text("(a) flame", 200, 26, size=19)
    dr.text("electrons pass directly\nfrom H$_2$ to O$_2$", icx, icy + R + 34, size=16)
    dr.text("energy leaves as heat", 200, 506, size=17)

    # ---- (b) fuel cell
    x0, x1, y0, y1 = 560, 760, 230, 430
    gas_room(dr, 480, x0, y0, y1, H2C)
    gas_room(dr, x1, 840, y0, y1, O2C)
    a1, c0 = simple_cell(dr, x0, x1, y0, y1, seed=7)
    for k, p in enumerate(dr.scatter_points(486, y0 + 6, x0 - 6, y1 - 6, 5, 14, seed=4)):
        h2(dr, *p, angle=k)
    for k, p in enumerate(dr.scatter_points(x1 + 6, y0 + 6, 834, y1 - 6, 4, 14, seed=5)):
        o2(dr, *p, angle=k)
    for y in (300, 355, 410):
        dr.ion(a1 + 12, y, 7, HPLUS)
        dr.arrow([(a1 + 20, y), (c0 + 10, y)], color=HPLUS, sw=2.2, head=10)
    # the blocked direct path
    dr.electron(a1 - 48, 256, 6)
    dr.arrow([(a1 - 38, 256), (a1 + 6, 256)], color=GOLD, sw=2.2, head=9, dash="4 3")
    x_mark(dr, a1 + 22, 256, 8)
    xa, xc = x0 + 30, x1 - 30
    bx2 = circuit(dr, xa, xc, y0, 150, label=None)
    dr.block_arrow((bx2 + 40, 104), (bx2 + 104, 104), GOLD, shaft=12, head=26, head_len=16)
    dr.text("$W$", bx2 + 114, 104, color=GOLD, size=21, anchor="start")
    dr.text("load", bx2 - 40, 104, anchor="end")
    dr.text("(b) fuel cell", 660, 26, size=19)
    dr.text("electrolyte", (a1 + c0) / 2, y0 - 18, size=16)
    dr.text("the electrolyte blocks the direct path;\nelectrons reach O$_2$ through the load", 660, 480, size=16)
    dr.text("energy leaves as work", 660, 526, size=17)
    dr.save("flame-vs-fuel-cell.svg")


# ===================================================================== L6 ==
def constant_tp_system():
    W, H = 900, 560
    dr = Drawing(W, H, font_size=17)
    # bath
    bx0, bx1, by0, by1 = 140, 760, 220, 500
    dr.rect(bx0 - 12, by0 - 30, 12, by1 - by0 + 42, fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.45), sw=1)
    dr.rect(bx1, by0 - 30, 12, by1 - by0 + 42, fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.45), sw=1)
    dr.rect(bx0 - 12, by1, bx1 - bx0 + 24, 12, fill=dr.cyl_h(STEEL), stroke=darken(STEEL, 0.45), sw=1)
    surf = [(x, by0 + 4 * np.sin(x / 22)) for x in np.linspace(bx0, bx1, 40)]
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in surf) + f" L{bx1},{by1} L{bx0},{by1} Z"
    dr.path(d, fill=dr.linear([(0, lighten(BLUE, 0.25)), (1, darken(BLUE, 0.1))], 0, 0, 0, 1), opacity=0.55)
    # thermometer
    tx = 700
    dr.rect(tx - 6, 150, 12, 260, rx=6, fill="#ffffff", opacity=0.85, stroke=darken(STEEL, 0.3), sw=1)
    dr.rect(tx - 2.5, 250, 5, 160, fill=ACCENT)
    dr.circle(tx, 414, 11, fill=dr.sphere(ACCENT), stroke=darken(ACCENT, 0.4), sw=0.8)
    # system: cylinder with a weighted piston
    cx, bore, top, base = 420, 170, 130, 440
    py = 230
    dr.rect(cx - bore / 2, py + 18, bore, base - py - 18, fill="#ffffff", opacity=0.6)
    rng = np.random.default_rng(3)
    pts = dr.scatter_points(cx - bore / 2 + 4, py + 22, cx + bore / 2 - 4, base - 4, 14, 13, seed=9)
    for k, p in enumerate(pts):
        if k % 3 == 0:
            co2(dr, *p, angle=rng.uniform(0, 3))
        else:
            n2(dr, *p, angle=rng.uniform(0, 3))
    for x in (cx - bore / 2 - 11, cx + bore / 2):
        dr.rect(x, top, 11, base - top, fill=dr.cyl_v(COPPER), stroke=darken(COPPER, 0.4), sw=1)
    dr.rect(cx - bore / 2 - 11, base, bore + 22, 11, fill=dr.cyl_h(COPPER), stroke=darken(COPPER, 0.4), sw=1)
    dr.rect(cx - bore / 2 + 1, py, bore - 2, 18, fill=dr.cyl_h(STEEL), stroke=darken(STEEL, 0.4), sw=1, rx=2)
    dr.box3d(cx - 46, py - 50, 92, 50, 16, darken(STEEL, 0.15))
    dr.text("weight", cx, py - 25, color="#ffffff", size=15)
    # atmosphere pushing down
    for x in (cx - 120, cx + 120):
        dr.arrow([(x, 40), (x, 100)], color=GRAY, sw=2, head=10)
    dr.text("atmosphere at $P$", cx, 52)
    # heat both ways through the walls, work against the atmosphere
    for y, sgn in ((330, 1), (390, -1)):
        if sgn > 0:
            dr.block_arrow((cx - bore / 2 - 80, y), (cx - bore / 2 + 6, y), ACCENT, shaft=12, head=26, head_len=16)
        else:
            dr.block_arrow((cx + bore / 2 + 6, y), (cx + bore / 2 + 86, y), ACCENT, shaft=12, head=26, head_len=16)
    dr.text("$Q$", cx - bore / 2 - 96, 330, color=ACCENT, size=20, anchor="end")
    dr.text("$Q$", cx + bore / 2 + 100, 390, color=ACCENT, size=20, anchor="start")
    dr.block_arrow((cx + 66, py - 4), (cx + 66, py - 62), GOLD, shaft=12, head=26, head_len=16)
    dr.text("$P\\,\\mathrm{d}V$", cx + bore / 2 + 22, py - 40, color=GOLD, size=19, anchor="start")
    dr.text("system", cx, 476, color="#ffffff" , size=16)
    dr.text("bath at $T$", bx0 + 70, 470, color="#ffffff", size=18)
    dr.text("heat flows both ways to keep $T$ fixed", W / 2, 540, size=16)
    dr.save("constant-tp-system.svg")


def species_box(dr, x0, y0, w, h, n_left, n_right, others, seed):
    xm = x0 + w / 2
    dr.rect(x0, y0, w, h, fill=BLUE, opacity=0.06)
    dr.rect(x0, y0, w, h, stroke=darken(STEEL, 0.3), sw=6)
    pat = dr.hatch(ACCENT, spacing=6, width=2.2, angle=0, bg=lighten(ACCENT, 0.6))
    dr.rect(xm - 4, y0 + 3, 8, h - 6, fill=pat, stroke=darken(ACCENT, 0.2), sw=1.2, stroke_dasharray="4 3")
    rng = np.random.default_rng(seed)
    L = dr.scatter_points(x0 + 6, y0 + 6, xm - 10, y0 + h - 6, n_left + others[0], 11, seed=seed)
    R = dr.scatter_points(xm + 10, y0 + 6, x0 + w - 6, y0 + h - 6, n_right + others[1], 11, seed=seed + 1)
    for pts, n in ((L, n_left), (R, n_right)):
        for k, p in enumerate(pts):
            c = ACCENT if k < n else BLUE
            dr.molecule(*p, 7.5, c)


def chemical_potential_transfer():
    W, H = 900, 450
    dr = Drawing(W, H, font_size=17)
    bw, bh, by = 360, 210, 90
    species_box(dr, 40, by, bw, bh, 12, 3, (6, 8), 3)
    species_box(dr, 500, by, bw, bh, 7, 8, (6, 8), 5)
    dr.arrow([(40 + bw / 2 - 50, by - 22), (40 + bw / 2 + 50, by - 22)], color=ACCENT, sw=2.8, head=13)
    dr.arrow([(440, by + bh / 2), (468, by + bh / 2)], color=GRAY, sw=2.2, head=11)
    for x0 in (40, 500):
        dr.text("$\\alpha$", x0 + bw / 4, by + bh + 26, size=20)
        dr.text("$\\beta$", x0 + 3 * bw / 4, by + bh + 26, size=20)
    dr.text("(a) before: $\\mu_i^{\\alpha} > \\mu_i^{\\beta}$", 40 + bw / 2, 30, size=18)
    dr.text("(b) equilibrium: $\\mu_i^{\\alpha} = \\mu_i^{\\beta}$", 500 + bw / 2, 30, size=18)
    dr.text("$i$ moves to lower $\\mu_i$", 40 + bw / 2 + 64, by - 22, anchor="start", size=15, color=ACCENT)
    dr.text("$\\mathrm{d}G = (\\mu_i^{\\beta} - \\mu_i^{\\alpha})\\,\\mathrm{d}n < 0$ while $i$ moves from $\\alpha$ to $\\beta$",
            W / 2, 372, size=18)
    dr.molecule(250, 422, 7.5, ACCENT)
    dr.text("species $i$, passes the membrane", 264, 422, anchor="start", size=16)
    dr.molecule(560, 422, 7.5, BLUE)
    dr.text("other species, blocked", 574, 422, anchor="start", size=16)
    dr.save("chemical-potential-transfer.svg")


# ===================================================================== L9 ==
def open_circuit_cell():
    W, H = 900, 560
    dr = Drawing(W, H, font_size=17)
    x0, x1, y0, y1 = 340, 560, 200, 420
    gas_room(dr, 220, x0, y0, y1, H2C)
    gas_room(dr, x1, 680, y0, y1, O2C)
    a1, c0 = simple_cell(dr, x0, x1, y0, y1, el_w=46, el_color=YSZ, seed=11)
    dense(dr, a1, c0, y0, y1, YSZ, 12, grain=11)
    for k, p in enumerate(dr.scatter_points(226, y0 + 6, x0 - 6, y1 - 6, 6, 14, seed=14)):
        if k % 2:
            h2(dr, *p, angle=k)
        else:
            dr.water(*p, 7)
    for k, p in enumerate(dr.scatter_points(x1 + 6, y0 + 6, 674, y1 - 6, 5, 14, seed=15)):
        o2(dr, *p, angle=k)
    # charge layers at the two interfaces
    for y in np.linspace(y0 + 18, y1 - 18, 7):
        dr.electron(a1 - 10, y, 6)
        dr.text("$+$", c0 + 10, y, size=15, color=ACCENT)
    for y in (250, 330, 380):
        dr.ion((a1 + c0) / 2, y, 7.5, OXIDE, sign="2-")
    dr.arrow([(a1 - 44, 222), (a1 + 4, 222)], color=GOLD, sw=2.2, head=9, dash="4 3")
    x_mark(dr, a1 + 18, 222, 7)
    # voltmeter across the cell, no current
    xa, xc = x0 + 20, x1 - 20
    dr.polyline([(xa, y0 - 8), (xa, 110), (450 - 50, 110)], stroke=WIRE, sw=3.5)
    dr.polyline([(xc, y0 - 8), (xc, 110), (450 + 50, 110)], stroke=WIRE, sw=3.5)
    dr.gauge(450, 110, 46, 0.72, label="V", label_size=20)
    dr.text("$-$", xa - 18, 140, size=24)
    dr.text("$+$", xc + 18, 140, size=24)
    dr.text("voltmeter reads $\\mathsf{V}_{\\mathrm{rev}}$; no current flows", 450, 38, size=18)
    dr.text("anode", (x0 + a1) / 2, y1 + 30, size=16)
    dr.text("electrolyte", (a1 + c0) / 2, y1 + 54, size=16)
    dr.text("cathode", (c0 + x1) / 2, y1 + 30, size=16)
    dr.text("H$_2$ and H$_2$O", 280, y0 - 24, size=16)
    dr.text("O$_2$", 620, y0 - 24, size=16)
    dr.text("excess electrons\nin the anode", 180, 470, size=16)
    dr.leader([(230, 452), (a1 - 12, y1 - 20)])
    dr.text("electrons drawn\nfrom the cathode", 720, 470, size=16)
    dr.leader([(670, 452), (c0 + 12, y1 - 20)])
    dr.text("O$^{2-}$ can cross, $e^-$ cannot", 450, 530, size=16)
    dr.save("open-circuit-cell.svg")


def porous_ti(dr, x0, x1, y0, y1, seed):
    porous(dr, x0, x1, y0, y1, ["#b7bcc3", "#9ea4ac"], seed, rmin=6, rmax=10)


def electrolyzer():
    W, H = 1000, 700
    dr = Drawing(W, H, font_size=19)
    y0, y1 = 222, 512
    xs, ch_a, ch_c = pem_layers(dr, 500, y0, y1, seed=21)
    porous_ti(dr, *xs["agdl"], y0, y1, 22)
    catalyst(dr, *xs["acl"], y0, y1, 23, pt=False)
    rng = np.random.default_rng(4)
    for k, (cx0, cy0, cx1, cy1) in enumerate(ch_a):
        drop(dr, cx0 + 18, (cy0 + cy1) / 2 + 6, 7)
        o2(dr, cx0 + 42, (cy0 + cy1) / 2 - 4, angle=rng.uniform(0, 3))
    for k, (cx0, cy0, cx1, cy1) in enumerate(ch_c):
        h2(dr, cx0 + 18, (cy0 + cy1) / 2 - 5, angle=rng.uniform(0, 3))
        h2(dr, cx0 + 40, (cy0 + cy1) / 2 + 6, angle=rng.uniform(0, 3))
    for y in (264, 332, 400, 468):
        dr.arrow([(xs["acl"][1] - 2, y), (xs["ccl"][0] + 8, y)], color=HPLUS, sw=2.4, head=11)
        dr.ion(xs["mem"][0] + 16, y, 8, HPLUS)
    # power supply in place of the load
    xa, xc = xs["apl"][0] + 6, xs["cpl"][1] - 6
    wy, bx = 110, 500
    dr.polyline([(xa, y0), (xa, wy), (bx - 60, wy)], stroke=WIRE, sw=3.5)
    dr.polyline([(xc, y0), (xc, wy), (bx + 60, wy)], stroke=WIRE, sw=3.5)
    dr.box3d(bx - 60, wy - 36, 120, 72, 18, mix(STEEL, GRAY, 0.3))
    dr.text("power\nsupply", bx, wy, color="#ffffff", size=16)
    dr.text("$+$", bx - 76, wy - 18, size=20)
    dr.text("$-$", bx + 94, wy - 18, size=20)
    dr.block_arrow((bx, 18), (bx, wy - 46), GOLD, shaft=12, head=26, head_len=14)
    dr.text("$W$", bx + 22, 30, color=GOLD, size=21, anchor="start")
    for x in ((xa + bx - 60) / 2, (xc + bx + 60) / 2):
        dr.electron(x, wy)
        dr.arrow([(x - 22, wy - 20), (x + 22, wy - 20)], color=GOLD, sw=2.2, head=10)
    ax_c, cx_c = (xs["apl"][0] + xs["acl"][1]) / 2, (xs["ccl"][0] + xs["cpl"][1]) / 2
    dr.text("$+$", xa - 18, y0 - 18, size=24)
    dr.text("$-$", xc + 18, y0 - 18, size=24)
    dr.text("anode", ax_c, 158, size=20)
    dr.text("cathode", cx_c, 158, size=20)
    dr.text("$\\mathrm{H_2O} \\rightarrow \\frac{1}{2}\\mathrm{O_2} + 2\\mathrm{H^+} + 2e^-$", ax_c + 6, 190, size=16)
    dr.text("$2\\mathrm{H^+} + 2e^- \\rightarrow \\mathrm{H_2}$", cx_c - 6, 190, size=16)
    dr.text("water in,\nO$_2$ and\nwater out", xs["apl"][0] - 14, 360, anchor="end")
    dr.text("H$_2$ out", xs["cpl"][1] + 14, 360, anchor="start")
    dr.text("H$^+$", 470, y1 + 26, color=HPLUS, size=20)
    stair_labels(dr, [("bipolar plate", (xs["cpl"][0] + xs["cpl"][1]) / 2),
                      ("gas diffusion layer", (xs["cgdl"][0] + xs["cgdl"][1]) / 2),
                      ("catalyst layer", (xs["ccl"][0] + xs["ccl"][1]) / 2),
                      ("membrane", 500)],
                 xs["cpl"][1] + 30, 560, 36, y1, size=18)
    dr.text("anode side: porous titanium\nwith an iridium oxide catalyst", 20, 600, anchor="start", size=16, color=GRAY)
    dr.save("electrolyzer.svg")


def callout(dr, x0, x1, y, text, color, above=True, size=17):
    t = 10 if above else -10
    dr.polyline([(x0, y + t), (x0, y), (x1, y), (x1, y + t)], stroke=color, sw=2)
    dr.text(text, (x0 + x1) / 2, y - 18 if above else y + 22, size=size, color=color)


def fuel_cell_loss_sites():
    W, H = 1000, 660
    dr = Drawing(W, H, font_size=19)
    y0, y1 = 220, 470
    xs, ch_a, ch_c = pem_layers(dr, 500, y0, y1, seed=31)
    rng = np.random.default_rng(6)
    for (cx0, cy0, cx1, cy1) in ch_a:
        h2(dr, cx0 + 20, (cy0 + cy1) / 2, angle=rng.uniform(0, 3))
        h2(dr, cx0 + 44, (cy0 + cy1) / 2, angle=rng.uniform(0, 3))
    for (cx0, cy0, cx1, cy1) in ch_c:
        o2(dr, (cx0 + cx1) / 2, (cy0 + cy1) / 2, angle=rng.uniform(0, 3))
    # reactant thinning across the diffusion layers
    for k, f in enumerate((0.15, 0.35, 0.6, 0.85)):
        n = (5, 3, 2, 1)[k]
        for j in range(n):
            y = y0 + (j + 0.5) * (y1 - y0) / n + rng.uniform(-8, 8)
            h2(dr, xs["agdl"][0] + f * (xs["agdl"][1] - xs["agdl"][0]), y, r=5.4, angle=rng.uniform(0, 3))
            o2(dr, xs["cgdl"][1] - f * (xs["cgdl"][1] - xs["cgdl"][0]), y, r=5.8, angle=rng.uniform(0, 3))
    for y in (262, 345, 428):
        dr.arrow([(xs["acl"][1] - 2, y), (xs["ccl"][0] + 8, y)], color=HPLUS, sw=2.4, head=11)
        dr.ion(xs["mem"][0] + 16, y, 8, HPLUS)
    # highlight frames
    ACT, OHM, CONC = "#d4473f", mix(GOLD, ACCENT, 0.25), lighten(BLUE, 0.12)
    for key in ("acl", "ccl"):
        dr.rect(xs[key][0] - 2, y0 - 6, xs[key][1] - xs[key][0] + 4, y1 - y0 + 12, stroke=ACT, sw=2.6)
    dr.rect(xs["mem"][0] + 2, y0 - 2, xs["mem"][1] - xs["mem"][0] - 4, y1 - y0 + 4, stroke=OHM, sw=2.6, stroke_dasharray="6 4")
    for key in ("agdl", "cgdl"):
        dr.rect(xs[key][0] + 2, y0 + 2, xs[key][1] - xs[key][0] - 4, y1 - y0 - 4, stroke=CONC, sw=2.6, stroke_dasharray="2 4")
    # callouts
    callout(dr, xs["acl"][0], xs["ccl"][1], y0 - 40, "", ACT)
    dr.text("activation loss: slow electrode reactions\nin the catalyst layers", 500, 96, color=ACT, size=18)
    dr.line(500, 128, 500, y0 - 40, stroke=ACT, sw=2)
    callout(dr, xs["mem"][0] + 4, xs["mem"][1] - 4, y1 + 36, "", OHM, above=False)
    dr.line(500, y1 + 36, 500, 548, stroke=OHM, sw=2)
    dr.text("ohmic loss: resistance to ions in the membrane\nand to electrons in the plates and contacts", 500, 580, color=OHM, size=18)
    for key, xt in (("agdl", 150), ("cgdl", 850)):
        xm = (xs[key][0] + xs[key][1]) / 2
        dr.leader([(xt, 520), (xm, 520), (xm, y1 + 2)], color=CONC)
    dr.text("concentration loss:\nreactant depleted\nnear the catalyst", 120, 560, color=CONC, size=17)
    dr.text("concentration loss:\nreactant depleted\nnear the catalyst", 880, 560, color=CONC, size=17)
    dr.text("anode", (xs["apl"][0] + xs["acl"][1]) / 2, y0 - 72, size=18)
    dr.text("cathode", (xs["ccl"][0] + xs["cpl"][1]) / 2, y0 - 72, size=18)
    dr.save("fuel-cell-loss-sites.svg")


# ===================================================================== L7 ==
BRICK = mix(CERAMIC, ACCENT, 0.15)
FLUE = mix(GRAY, CONCRETE, 0.3)


def flow(dr, pts, color, width=11, every=60, offset=0.5):
    dr.pipe(pts, color, width=width)
    dr.chevrons(pts, lighten(color, 0.6), every=every, size=4, offset=offset)


def brick_wall(dr, x, y, w, h):
    pat = dr.hatch(darken(BRICK, 0.3), spacing=9, width=1.2, angle=0, bg=BRICK)
    dr.rect(x, y, w, h, fill=pat, stroke=darken(BRICK, 0.45), sw=1)


def lumps(dr, region, color_fn, seed, rmin=6, rmax=11, clip=None):
    """Irregular lumps (ore, coke, limestone) filling a region."""
    if clip:
        dr.open_group(clip_path=clip)
    for k, (p, r) in enumerate(pack(region, 3000, lambda g: g.uniform(rmin, rmax), seed, gap=-1)):
        c = color_fn(p)
        dr.path(blob_d(p[0], p[1], r, r * 0.85, rough=0.18, n=8, seed=seed * 1000 + k, rot=k),
                fill=dr.sphere(c), stroke=darken(c, 0.4), sw=0.6)
    if clip:
        dr.close_group()


def steam_reformer():
    W, H = 900, 680
    dr = Drawing(W, H, font_size=17)
    fx0, fx1, fy0, fy1, wall = 170, 730, 160, 530, 24
    FEED = mix(GOLD, GRAY, 0.45)
    SYNG = mix(BLUE, H2C, 0.35)
    tubes = (283, 397, 510, 623)
    # headers and outlet streams (behind the furnace)
    flow(dr, [(0, 82), (650, 82)], FEED, width=16, every=70)
    flow(dr, [(250, 604), (W, 604)], SYNG, width=16, every=70)
    flow(dr, [(fx1 - 4, fy1 - 40), (W, fy1 - 40)], FLUE, width=20, every=50)
    flow(dr, [(60, 136), (fx1 - 30, 136)], mix(GRAY, ACCENT, 0.2), width=8, every=60)
    # furnace box with a glowing interior
    dr.rect(fx0, fy0, fx1 - fx0, fy1 - fy0, fill=dr.linear([(0, "#f7b25a"), (0.5, "#e9763a"), (1, "#c8502f")], 0, 0, 0, 1))
    dr.rect(fx0, fy0, fx1 - fx0, fy1 - fy0, fill=dr.radial([(0, "#fff0c0", 0.7), (1, "#fff0c0", 0)], cx=0.5, cy=0.3, r=0.6))
    for (x, y, w, h) in ((fx0 - wall, fy0 - wall, fx1 - fx0 + 2 * wall, wall), (fx0 - wall, fy1, fx1 - fx0 + 2 * wall, wall),
                         (fx0 - wall, fy0, wall, fy1 - fy0), (fx1, fy0, wall, fy1 - fy0)):
        brick_wall(dr, x, y, w, h)
    # roof burners firing down between the tubes
    for k, x in enumerate((226, 340, 453, 567, 680)):
        dr.rect(x - 7, fy0 - wall - 6, 14, wall + 8, fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.45), sw=0.8)
        dr.flame(x, fy0 + 2, 34, 150, seed=k, down=True)
    # catalyst tubes
    for k, x in enumerate(tubes):
        dr.pipe([(x, 82), (x, 104)], FEED, width=8)
        dr.rect(x - 15, 104, 30, 500 - 104 + 16 + (fy1 + wall - 500), fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.5), sw=1)
        clip = dr.clip(f'<rect x="{x - 10}" y="{fy0 + 6}" width="20" height="{fy1 - fy0 - 12}"/>')
        dr.open_group(clip_path=clip)
        dr.rect(x - 10, fy0 + 6, 20, fy1 - fy0 - 12, fill=darken(STEEL, 0.35))
        for j, y in enumerate(np.arange(fy0 + 10, fy1 - 4, 9)):
            for xx in (x - 5 + (j % 2) * 3, x + 4 + (j % 2) * 3):
                dr.circle(xx, y, 3.6, fill=lighten(CERAMIC, 0.1), stroke=darken(CERAMIC, 0.45), sw=0.6)
        dr.close_group()
        dr.pipe([(x, fy1 + wall), (x, 604)], SYNG, width=8)
    dr.block_arrow((fx0 + 18, 360), (tubes[0] - 20, 360), ACCENT, shaft=10, head=22, head_len=12)
    dr.text("$Q$", fx0 + 40, 336, color="#ffffff", size=19)
    # labels
    dr.text("CH$_4$ and steam", 8, 60, anchor="start", color=darken(FEED, 0.1))
    dr.text("fuel and air", 8, 116, anchor="start", size=16)
    dr.text("burners", 760, 186, anchor="start", size=16)
    dr.leader([(756, 186), (fx1 - 50, 186)])
    dr.text("tubes filled with\nnickel catalyst", 760, 300, anchor="start", size=16)
    dr.leader([(756, 300), (tubes[-1] + 16, 300)])
    dr.text("flue gas", W - 4, fy1 - 64, anchor="end", size=16)
    dr.text("H$_2$, CO, CO$_2$, and\nunreacted CH$_4$", W - 4, 644, anchor="end", color=darken(SYNG, 0.1))
    dr.text("$\\mathrm{CH_4} + \\mathrm{H_2O} \\rightleftharpoons \\mathrm{CO} + 3\\mathrm{H_2}$,  $\\Delta_r H^\\circ = +206$ kJ/mol",
            20, 652, anchor="start", size=18)
    dr.save("steam-reformer.svg")


SYN = mix(BLUE, GRAY, 0.4)
PROD = mix(SYN, GREEN, 0.5)
NH3 = GREEN


def ammonia_loop():
    W, H = 900, 600
    dr = Drawing(W, H, font_size=17)
    MX = 210
    flow(dr, [(0, 110), (64, 110)], SYN, width=14, every=40)
    flow(dr, [(136, 110), (300, 110), (300, 132)], SYN, width=14, every=60)
    flow(dr, [(800, 200), (800, 50), (MX, 50), (MX, 110)], SYN, width=14, every=70, offset=0.3)
    flow(dr, [(300, 452), (300, 500), (402, 500)], PROD, width=14, every=50)
    flow(dr, [(558, 500), (580, 500), (580, 400), (604, 400)], PROD, width=14, every=40)
    flow(dr, [(640, 262), (640, 200), (702, 200)], SYN, width=14, every=40)
    flow(dr, [(758, 200), (800, 200)], SYN, width=14, every=40)
    flow(dr, [(640, 470), (640, 540), (W, 540)], NH3, width=12, every=60)
    for x in (430, 530):
        dr.pipe([(x, 478), (x, 456)], lighten(BLUE, 0.2), width=7)
    dr.compressor(64, 110, 72, 58)
    dr.compressor(702, 200, 56, 46)
    # converter with three catalyst beds
    dr.vessel_v(262, 126, 76, 330)
    for y0, y1 in ((176, 250), (272, 346), (368, 432)):
        dr.rect(274, y0, 52, y1 - y0, fill="#3d3c3b", stroke=darken(STEEL, 0.5), sw=1)
        g = np.random.default_rng(int(y0))
        for _ in range(30):
            dr.circle(g.uniform(278, 322), g.uniform(y0 + 4, y1 - 4), g.uniform(2, 3.6), fill="#5d5a58")
    dr.vessel_h(400, 476, 160, 48)
    for y in np.linspace(488, 512, 3):
        dr.line(420, y, 540, y, stroke=darken(STEEL, 0.35), sw=2)
    dr.vessel_v(604, 258, 72, 216)
    dr.rect(616, 420, 48, 34, fill=NH3, opacity=0.9)
    for k in range(6):
        dr.circle(620 + k * 8, 410 - (k % 3) * 9, 2.4, fill=NH3)
    # labels
    dr.text("N$_2$ + 3H$_2$", 6, 70, anchor="start", size=16, color=darken(SYN, 0.05))
    dr.text("compressor", 100, 160, size=16)
    dr.text("converter,\niron catalyst", 250, 300, anchor="end")
    dr.text("condenser", 480, 550, size=16)
    dr.text("separator", 690, 360, anchor="start", size=16)
    dr.text("recycle\ncompressor", 730, 252, size=16)
    dr.text("unreacted N$_2$ and H$_2$ recycled", 505, 26, size=16, color=darken(SYN, 0.05))
    dr.text("liquid NH$_3$", W - 4, 516, anchor="end", color=NH3)
    dr.text("$\\mathrm{N_2} + 3\\mathrm{H_2} \\rightleftharpoons 2\\mathrm{NH_3}$,  $\\Delta_r H^\\circ = -91.9$ kJ/mol, run at high pressure",
            20, 584, anchor="start", size=17)
    dr.save("ammonia-loop.svg")


LIMESTONE = mix(CERAMIC, GRAY, 0.25)
LIME = "#e4e0d8"


def lime_kiln():
    W, H = 800, 700
    dr = Drawing(W, H, font_size=17)
    x0, x1, y0, y1, wall = 290, 470, 120, 590, 18
    ix0, ix1 = x0 + wall, x1 - wall
    GAS = mix(ACCENT, GRAY, 0.55)
    flow(dr, [(x1 - 4, 150), (660, 150), (660, 50)], GAS, width=20, every=50)
    # shell and lining
    dr.rect(x0 - 8, y0, x1 - x0 + 16, y1 - y0, fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.45), sw=1)
    brick_wall(dr, x0, y0, wall, y1 - y0)
    brick_wall(dr, ix1, y0, wall, y1 - y0)
    clip = dr.clip(f'<rect x="{ix0}" y="{y0 + 30}" width="{ix1 - ix0}" height="{y1 - y0 - 30}"/>')
    dr.rect(ix0, y0, ix1 - ix0, y1 - y0, fill=dr.linear([(0, "#3a2f2a"), (0.45, "#a2401f"), (0.62, "#d8682c"), (1, "#3b3a3a")], 0, 0, 0, 1))

    def zone_color(p):
        y = p[1]
        if y < 290:
            return LIMESTONE
        if y < 440:
            t = (y - 290) / 150
            return mix(mix(LIMESTONE, "#f0a050", 0.6), mix(LIME, "#f4b070", 0.5), t)
        return mix(LIME, "#c8c4bc", (y - 440) / 150 * 0.5)
    lumps(dr, (ix0 - 4, y0 + 26, ix1 + 4, y1 + 4), zone_color, 3, rmin=8, rmax=13, clip=clip)
    # hopper and discharge
    dr.polygon([(330, 70), (430, 70), (410, y0 + 30), (350, y0 + 30)], fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.45), sw=1)
    lumps(dr, (340, 52, 420, 76), lambda p: LIMESTONE, 5, rmin=7, rmax=10)
    dr.polygon([(x0 - 8, y1), (x1 + 8, y1), (410, 640), (350, 640)], fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.45), sw=1)
    lumps(dr, (352, 646, 408, 690), lambda p: LIME, 6, rmin=6, rmax=9)
    # fuel lances and flames
    for s in (-1, 1):
        xw = x0 - 70 if s < 0 else x1 + 70
        dr.pipe([(xw, 360), (ix0 + 14 if s < 0 else ix1 - 14, 360)], mix(GRAY, ACCENT, 0.2), width=10)
        dr.open_group(transform=f"rotate({90 * -s} {ix0 + 18 if s < 0 else ix1 - 18} 360)")
        dr.flame(ix0 + 18 if s < 0 else ix1 - 18, 360, 24, 42, seed=s + 5)
        dr.close_group()
    # cooling air in at the bottom
    for s in (-1, 1):
        xw = x0 - 60 if s < 0 else x1 + 60
        dr.block_arrow((xw, 560), (x0 - 10 if s < 0 else x1 + 10, 560), BLUE, shaft=12, head=26, head_len=14)
    # gas rising
    for x in (340, 420):
        dr.arrow([(x, 540), (x, 470)], color="#ffffff", sw=2.2, head=10, opacity=0.8)
        dr.arrow([(x, 250), (x, 180)], color="#ffffff", sw=2.2, head=10, opacity=0.8)
    # zones
    for (ya, yb, name) in ((y0 + 30, 290, "preheating"), (290, 440, "burning"), (440, y1, "cooling")):
        dr.polyline([(x1 + 116, ya + 3), (x1 + 124, ya + 3), (x1 + 124, yb - 3), (x1 + 116, yb - 3)], stroke=GRAY, sw=1.4)
        dr.text(name, x1 + 134, (ya + yb) / 2, anchor="start", size=16)
    dr.text("limestone in", 300, 40, anchor="end")
    dr.text("CO$_2$ and\ncombustion gas", 646, 80, anchor="end", size=16)
    dr.text("fuel", x0 - 76, 336, size=16)
    dr.text("fuel", x1 + 76, 336, size=16)
    dr.text("air", x0 - 72, 534, size=16, color=BLUE)
    dr.text("air", x1 + 72, 534, size=16, color=BLUE)
    dr.text("CaO out", 430, 676, anchor="start")
    dr.text("$\\mathrm{CaCO_3} \\rightarrow \\mathrm{CaO} + \\mathrm{CO_2}$", 20, 420, anchor="start", size=18)
    dr.leader([(150, 404), (ix0 + 4, 400)])
    dr.save("lime-kiln.svg")


# ===================================================================== L8 ==
ORE = "#8a4b35"
COKE = "#3a3836"
FE = "#9ea3a9"
FEO = "#6d625a"
MAG = "#3e3a38"
SLAG = "#c9b27a"
HOT_METAL = "#ff8a3c"
H2_LINE = mix(H2C, BLUE, 0.25)


def blast_furnace(dr, X):
    prof = [(130, 62), (420, 118), (470, 122), (584, 94), (700, 94)]
    inner = [(X - w, y) for y, w in prof] + [(X + w, y) for y, w in prof[::-1]]
    outer = [(X - w - 22, y) for y, w in prof] + [(X + w + 22, y) for y, w in prof[::-1]]
    outer[0] = (outer[0][0], 122)
    outer[-1] = (outer[-1][0], 122)
    outer = outer[:len(prof)] + [(X + 94 + 22, 716), (X - 94 - 22, 716)][::-1][::-1] + outer[len(prof):]
    dr.polygon([(X - 84, 122), (X - 140, 420), (X - 144, 470), (X - 116, 584), (X - 116, 716),
                (X + 116, 716), (X + 116, 584), (X + 144, 470), (X + 140, 420), (X + 84, 122)],
               fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.45), sw=1.2)
    pat = dr.hatch(darken(BRICK, 0.3), spacing=9, width=1.2, angle=0, bg=BRICK)
    dr.polygon([(X - 74, 126), (X - 130, 420), (X - 134, 470), (X - 106, 584), (X - 106, 706),
                (X + 106, 706), (X + 106, 584), (X + 134, 470), (X + 130, 420), (X + 74, 126)],
               fill=pat, stroke=darken(BRICK, 0.45), sw=1)
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in inner + [(X + 94, 700)][:0])
    poly = [(X - 62, 130), (X - 118, 420), (X - 122, 470), (X - 94, 584), (X - 94, 700),
            (X + 94, 700), (X + 94, 584), (X + 122, 470), (X + 118, 420), (X + 62, 130)]
    pstr = " ".join(f"{x:.1f},{y:.1f}" for x, y in poly)
    clip = dr.clip(f'<polygon points="{pstr}"/>')
    dr.open_group(clip_path=clip)
    dr.rect(X - 130, 130, 260, 580, fill=COKE)
    # alternating V-shaped layers of ore and coke in the stack
    for k in range(9):
        ya = 140 + k * 34
        xs = np.linspace(X - 130, X + 130, 20)
        top = [(x, ya + 0.16 * abs(x - X)) for x in xs]
        bot = [(x, ya + 18 + 0.16 * abs(x - X)) for x in xs]
        d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in top + bot[::-1]) + "Z"
        dr.path(d, fill=ORE)
    g = np.random.default_rng(3)
    for _ in range(420):
        x, y = g.uniform(X - 125, X + 125), g.uniform(132, 560)
        dr.circle(x, y, g.uniform(2, 4), fill="#000000", opacity=0.18)
    # hearth: slag over hot metal
    dr.rect(X - 100, 622, 200, 26, fill=dr.linear([(0, lighten(SLAG, 0.1)), (1, darken(SLAG, 0.1))], 0, 0, 0, 1))
    dr.rect(X - 100, 648, 200, 60, fill=dr.linear([(0, "#ffd08a"), (0.4, HOT_METAL), (1, "#c8502f")], 0, 0, 0, 1))
    # raceways
    for s in (-1, 1):
        dr.open_group(transform=f"rotate({-90 * s} {X + s * 92} 592)")
        dr.flame(X + s * 92, 592, 22, 44, seed=s + 9)
        dr.close_group()
    for y in (520, 440, 330, 230):
        for dx in (-50, 0, 50):
            dr.arrow([(X + dx, y + 30), (X + dx, y - 14)], color="#ffffff", sw=1.8, head=8, opacity=0.65)
    dr.close_group()
    # tuyeres and bustle pipe
    HOTAIR = mix(ACCENT, GOLD, 0.35)
    for s in (-1, 1):
        dr.pipe([(X + s * 176, 552), (X + s * 176, 592), (X + s * 96, 592)], HOTAIR, width=10)
    dr.pipe([(X - 176, 552), (X + 176, 552)], HOTAIR, width=14)
    flow(dr, [(X - 250, 520), (X - 200, 520), (X - 200, 552), (X - 178, 552)], HOTAIR, width=14, every=40)
    # top: charging hopper and gas uptakes
    dr.polygon([(X - 46, 84), (X + 46, 84), (X + 18, 126), (X - 18, 126)], fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.45), sw=1)
    for s in (-1, 1):
        flow(dr, [(X + s * 56, 130), (X + s * 56, 104), (X + s * 100, 60), (X + s * 100, 30)], FLUE, width=16, every=40)
    # taps
    dr.pipe([(X - 116, 690), (X - 160, 690), (X - 176, 724)], HOT_METAL, width=9)
    dr.pipe([(X + 116, 636), (X + 160, 636), (X + 176, 670)], SLAG, width=9)


def dr_shaft(dr, X):
    sx0, sx1, sy0, sy1 = X - 70, X + 70, 170, 600
    dr.rect(sx0 - 20, sy0, sx1 - sx0 + 40, sy1 - sy0, fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.45), sw=1)
    brick_wall(dr, sx0 - 12, sy0, 12, sy1 - sy0)
    brick_wall(dr, sx1, sy0, 12, sy1 - sy0)
    dr.polygon([(sx0 - 20, sy1), (sx1 + 20, sy1), (X + 22, 664), (X - 22, 664)], fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.45), sw=1)
    clip = dr.clip(f'<polygon points="{sx0},{sy0 + 20} {sx1},{sy0 + 20} {sx1},{sy1} {X + 16},{660} {X - 16},{660} {sx0},{sy1}"/>')
    dr.open_group(clip_path=clip)
    dr.rect(sx0, sy0, sx1 - sx0, 500, fill="#2e2a28")
    for (p, r) in pack((sx0 - 8, sy0 + 12, sx1 + 8, 668), 600, lambda g: g.uniform(8, 9.5), 4, gap=0.5):
        t = np.clip((p[1] - 220) / 340, 0, 1)
        c = mix(ORE, FE, t)
        dr.circle(*p, r, fill=dr.sphere(c), stroke=darken(c, 0.4), sw=0.5)
    for y in (440, 340, 240):
        for dx in (-34, 34):
            dr.arrow([(X + dx, y + 30), (X + dx, y - 14)], color="#ffffff", sw=1.8, head=8, opacity=0.7)
    dr.close_group()
    dr.polygon([(X - 40, 120), (X + 40, 120), (X + 14, sy0 + 20), (X - 14, sy0 + 20)], fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.45), sw=1)
    for k, x in enumerate((X - 18, X, X + 18)):
        dr.circle(x, 112 - (k % 2) * 6, 8, fill=dr.sphere(ORE), stroke=darken(ORE, 0.4), sw=0.5)
    for k, (x, y) in enumerate(((X - 8, 676), (X + 8, 690), (X - 4, 706))):
        dr.circle(x, y, 8, fill=dr.sphere(FE), stroke=darken(FE, 0.4), sw=0.5)
    return sx0, sx1, sy0, sy1


def blast_furnace_vs_shaft():
    W, H = 1160, 800
    dr = Drawing(W, H, font_size=19)
    X1, X2 = 270, 700
    blast_furnace(dr, X1)
    dr.text("blast furnace", X1, 22, size=21)
    dr.text("top gas:\nCO, CO$_2$, N$_2$", X1 + 116, 40, anchor="start", size=19, color=darken(FLUE, 0.05))
    dr.text("iron ore\nand coke", X1 - 116, 80, anchor="end", size=19)
    dr.leader([(X1 - 112, 80), (X1 - 40, 100)])
    dr.text("CO rises\nthrough\nthe burden", X1 - 152, 300, anchor="end", size=19)
    dr.leader([(X1 - 148, 300), (X1 - 50, 300)])
    dr.text("hot air", X1 - 250, 494, anchor="start", size=19)
    dr.text("tuyeres", X1 + 186, 592, anchor="start", size=19)
    dr.leader([(X1 + 182, 592), (X1 + 120, 592)])
    dr.text("slag", X1 + 186, 684, anchor="start", size=19)
    dr.text("hot metal", X1 - 176, 746, anchor="middle", size=19)
    dr.text("$\\mathrm{Fe_2O_3} + 3\\mathrm{CO} \\rightarrow 2\\mathrm{Fe} + 3\\mathrm{CO_2}$", X1, 784, size=19)

    sx0, sx1, sy0, sy1 = dr_shaft(dr, X2)
    # top gas to the condenser
    flow(dr, [(sx1 + 18, 200), (880, 200), (880, 236)], mix(H2_LINE, BLUE, 0.3), width=14, every=50)
    dr.vessel_v(856, 232, 48, 120)
    for y in np.linspace(256, 330, 5):
        dr.line(866, y, 894, y, stroke=darken(STEEL, 0.35), sw=1.6)
    flow(dr, [(880, 350), (880, 400), (W, 400)], BLUE, width=10, every=50)
    rec = [(904, 252), (1060, 252), (1060, 480), (982, 480)]
    flow(dr, rec, H2_LINE, width=14, every=60)
    dr.pump(1060, 330, 14)
    # heater and hot H2 into the shaft
    HOTH2 = mix(H2_LINE, ACCENT, 0.55)
    flow(dr, [(900, 480), (sx1 + 18, 480)], HOTH2, width=14, every=40)
    dr.pipe([(sx0 - 18, 480), (sx0 - 40, 480), (sx0 - 40, 520), (sx1 + 40, 520), (sx1 + 40, 480)], HOTH2, width=10)
    dr.box3d(900, 452, 82, 56, 14, mix(STEEL, GRAY, 0.3))
    dr.polyline([(910, 480), (920, 466), (932, 494), (944, 466), (956, 494), (968, 466), (974, 480)], stroke=ACCENT, sw=2.6)
    # electrolyzer feeding make-up hydrogen
    dr.box3d(980, 610, 140, 70, 16, mix(GREEN, GRAY, 0.35))
    dr.text("electrolyzer", 1050, 645, color="#ffffff", size=17)
    flow(dr, [(1060, 606), (1060, 484)], H2_LINE, width=12, every=40)
    dr.block_arrow((1100, 772), (1100, 692), GOLD, shaft=12, head=26, head_len=14)
    dr.text("$W$", 1122, 752, color=GOLD, size=21, anchor="start")
    flow(dr, [(980, 660), (910, 660)], O2C, width=9, every=40)
    dr.text("O$_2$", 900, 660, anchor="end", size=19, color=O2C)
    dr.text("direct reduction shaft", X2, 22, size=21)
    dr.text("iron ore pellets", X2, 62, size=19)
    dr.text("H$_2$O and unused H$_2$", 800, 176, anchor="start", size=19)
    dr.text("condenser", 916, 292, anchor="start", size=18)
    dr.text("water", W - 4, 380, anchor="end", size=19, color=BLUE)
    dr.text("compressor", 1044, 336, anchor="end", size=18)
    dr.text("heater", 941, 430, size=18)
    dr.text("hot H$_2$", X2 - 116, 548, anchor="end", size=19, color=darken(HOTH2, 0.05))
    dr.text("H$_2$", 1074, 560, anchor="start", size=19, color=darken(H2_LINE, 0.3))
    dr.text("sponge iron", X2 + 40, 704, anchor="start", size=19)
    dr.text("$\\mathrm{Fe_2O_3} + 3\\mathrm{H_2} \\rightarrow 2\\mathrm{Fe} + 3\\mathrm{H_2O}$", X2 + 60, 784, size=19)
    dr.save("blast-furnace-vs-shaft.svg")


def pellet_reduction():
    W, H = 840, 540
    dr = Drawing(W, H, font_size=18)
    cx, cy = 290, 270
    shells = ((205, FE, 1), (162, FEO, 2), (118, MAG, 3), (80, ORE, 4))
    for R, c, sd in shells:
        th = np.linspace(0, 2 * np.pi, 90, endpoint=False)
        rr = R * (1 + 0.018 * np.sin(3 * th + sd) + 0.012 * np.sin(5 * th + 2 * sd))
        d = "M" + " L".join(f"{cx + a * np.cos(t):.1f},{cy + a * np.sin(t):.1f}" for a, t in zip(rr, th)) + "Z"
        dr.path(d, fill=dr.radial(
            [(0, lighten(c, 0.15)), (1, darken(c, 0.15))], cx=0.45, cy=0.42, r=0.65), stroke=darken(c, 0.4), sw=1.2)
    g = np.random.default_rng(5)
    for _ in range(320):
        a, r = g.uniform(0, 2 * np.pi), np.sqrt(g.uniform(0.02, 1)) * 200
        x, y = cx + r * np.cos(a), cy + r * np.sin(a)
        dr.circle(x, y, g.uniform(1.2, 2.6) * (1.6 if r > 162 else 1), fill="#000000", opacity=0.25)
    # gases moving through the pores
    for a in (3.5, 3.9, 4.3):
        p0 = (cx + 250 * np.cos(a), cy + 250 * np.sin(a))
        p1 = (cx + 130 * np.cos(a), cy + 130 * np.sin(a))
        dr.arrow([p0, p1], color=darken(H2C, 0.25), sw=2.6, head=12)
        h2(dr, cx + 262 * np.cos(a), cy + 262 * np.sin(a), r=7, angle=a)
    for a in (2.3, 2.8):
        p0 = (cx + 120 * np.cos(a), cy + 120 * np.sin(a))
        p1 = (cx + 240 * np.cos(a), cy + 240 * np.sin(a))
        dr.arrow([p0, p1], color=O2C, sw=2.6, head=12)
        dr.water(cx + 254 * np.cos(a), cy + 254 * np.sin(a), 8)
    dr.text("H$_2$ in", 20, 36, anchor="start", color=darken(H2C, 0.3))
    dr.text("H$_2$O out", 20, 520, anchor="start", color=O2C)
    labels = (("Fe, porous", 0.62, 186), ("FeO (wüstite)", 0.38, 140), ("Fe$_3$O$_4$ (magnetite)", 0.08, 100),
              ("Fe$_2$O$_3$ (hematite) core", -0.2, 30))
    for k, (t, a, r) in enumerate(labels):
        px, py = cx + r * np.cos(-a), cy + r * np.sin(-a)
        ty = 110 + k * 88
        dr.text(t, 560, ty, anchor="start")
        dr.leader([(554, ty), (px + 20, ty) if px + 20 < 550 else (548, ty), (px, py)])
    dr.text("reduction proceeds inward", 560, 470, anchor="start", size=16, color=GRAY)
    dr.save("pellet-reduction.svg")


DRAWINGS = {
    "pem-fuel-cell": pem_fuel_cell,
    "sofc": sofc,
    "flame-vs-fuel-cell": flame_vs_fuel_cell,
    "constant-tp-system": constant_tp_system,
    "chemical-potential-transfer": chemical_potential_transfer,
    "steam-reformer": steam_reformer,
    "ammonia-loop": ammonia_loop,
    "lime-kiln": lime_kiln,
    "blast-furnace-vs-shaft": blast_furnace_vs_shaft,
    "pellet-reduction": pellet_reduction,
    "open-circuit-cell": open_circuit_cell,
    "electrolyzer": electrolyzer,
    "fuel-cell-loss-sites": fuel_cell_loss_sites,
}

if __name__ == "__main__":
    for name in sys.argv[1:] or DRAWINGS:
        DRAWINGS[name]()
