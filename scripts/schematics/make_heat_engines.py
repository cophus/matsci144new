"""Module 3 schematics (geothermal energy and heat engines).

    /Users/cophus/repos/quantem/.venv/bin/python scripts/schematics/make_heat_engines.py [name ...]

With no names, draws all of them.
"""
import sys

import numpy as np

from schemstyle import (TEXT, ACCENT, BLUE, CAPROCK, CERAMIC, CONCRETE, COPPER, GOLD, GRAY,
                        GREEN, HOT_ROCK, ROCK, SOIL, STEEL, Drawing, band,
                        blob_d, darken, lighten, mix, pack, smooth_open_d,
                        wavy)

BRINE = ACCENT
STEAM = GOLD
CONDENSATE = BLUE
COOLING = lighten(BLUE, 0.25)
REINJECT = mix(ACCENT, BLUE, 0.45)


def wavy(x0, x1, y, amp, seed, n=9):
    rng = np.random.default_rng(seed)
    xs = np.linspace(x0, x1, n)
    ys = y + amp * rng.uniform(-1, 1, n)
    return np.stack([xs, ys], axis=1)


def wellhead(dr, x, ground, fluid):
    """Casing stub, two valve bodies, and a handwheel."""
    dr.rect(x - 12, ground - 56, 24, 56, fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.45), sw=1)
    for y in (ground - 46, ground - 22):
        dr.rect(x - 17, y, 34, 12, fill=dr.cyl_v(darken(STEEL, 0.1)), stroke=darken(STEEL, 0.5), sw=1, rx=2)
    dr.line(x + 17, ground - 40, x + 30, ground - 40, stroke=darken(STEEL, 0.3), sw=2.4)
    dr.circle(x + 33, ground - 40, 7, fill="none", stroke=darken(STEEL, 0.2), sw=2.4)
    dr.rect(x - 22, ground - 4, 44, 6, fill=CONCRETE, stroke=darken(CONCRETE, 0.4), sw=0.8)


def vessel_v(dr, x, y, w, h, color=STEEL):
    """Vertical vessel with domed heads, shaded as a cylinder."""
    r = w / 2
    d = (f"M{x},{y + r * 0.55}A{r},{r * 0.55} 0 0 1 {x + w},{y + r * 0.55}"
         f"V{y + h - r * 0.55}A{r},{r * 0.55} 0 0 1 {x},{y + h - r * 0.55}Z")
    dr.path(d, fill=dr.cyl_v(color), stroke=darken(color, 0.45), sw=1.1)


def geothermal_flash_plant():
    W, H = 1000, 800
    dr = Drawing(W, H, font_size=20)
    G = 330                      # ground surface
    PW, IW = 88, 935            # production and injection well x

    # ---------------------------------------------------------- the ground
    b_soil = wavy(0, W, G + 40, 4, 1)
    b_cap_top = wavy(0, W, 470, 9, 2)
    b_cap_bot = wavy(0, W, 532, 9, 3)
    b_hot = wavy(0, W, 690, 12, 4)
    top_line = np.array([[0, G], [W, G]])
    bottom = np.array([[0, H], [W, H]])

    def band(top, bot, fill, stroke=None):
        rev = smooth_open_d(bot[::-1])
        d = (smooth_open_d(top) + f"L{bot[-1][0]:.1f},{bot[-1][1]:.1f}"
             + rev[rev.index("C"):] + "Z")
        dr.path(d, fill=fill, stroke=stroke, sw=1.0)

    band(top_line, b_soil, dr.linear([(0, lighten(SOIL, 0.08)), (1, darken(SOIL, 0.08))], 0, 0, 0, 1))
    band(b_soil, b_cap_top, dr.linear([(0, ROCK), (1, darken(ROCK, 0.12))], 0, 0, 0, 1))
    band(b_cap_top, b_cap_bot, dr.linear([(0, CAPROCK), (1, darken(CAPROCK, 0.15))], 0, 0, 0, 1),
         stroke=darken(CAPROCK, 0.4))
    res_fill = dr.linear([(0, mix(ROCK, ACCENT, 0.22)), (1, mix(ROCK, ACCENT, 0.42))], 0, 0, 0, 1)
    band(b_cap_bot, b_hot, res_fill)
    band(b_hot, bottom, dr.linear([(0, mix(ROCK, HOT_ROCK, 0.6)), (1, mix(HOT_ROCK, "#e07a2a", 0.5))], 0, 0, 0, 1))

    # strata lines in the overburden and cap rock
    for k, y in enumerate((395, 430)):
        dr.path(smooth_open_d(wavy(0, W, y, 6, 10 + k)), stroke=darken(ROCK, 0.2), sw=1, opacity=0.6)
    for k, y in enumerate((490, 512)):
        dr.path(smooth_open_d(wavy(0, W, y, 6, 20 + k)), stroke=darken(CAPROCK, 0.3), sw=1, opacity=0.7)
    # fractures and pores in the reservoir
    rng = np.random.default_rng(7)
    for _ in range(26):
        x, y = rng.uniform(20, W - 20), rng.uniform(548, 676)
        pts = [(x, y)]
        for _ in range(3):
            x += rng.uniform(-22, 22)
            y += rng.uniform(4, 14)
            pts.append((x, min(y, 682)))
        dr.polyline(pts, stroke=darken(mix(ROCK, ACCENT, 0.3), 0.35), sw=1.1, opacity=0.8)
    for _ in range(140):
        x, y = rng.uniform(10, W - 10), rng.uniform(545, 680)
        dr.circle(x, y, rng.uniform(1.4, 2.6), fill=lighten(mix(ROCK, ACCENT, 0.3), 0.35), opacity=0.7)

    # heat rising from the hot rock
    for x in np.linspace(90, W - 90, 9):
        pts = [(x + 6 * np.sin(t), 770 - 14 * t) for t in np.linspace(0, 5.5, 14)]
        dr.arrow(pts, color=mix("#f0a050", "#ffffff", 0.2), sw=2.0, head=9)

    # circulation through the reservoir, from the injection well to the production well
    flow = "#f4e3d6"
    for dy, x0, x1 in ((0, IW - 40, PW + 40), (34, IW - 70, PW + 60)):
        y = 588 + dy
        pts = [(x0, y - 6), ((x0 + x1) / 2 + 120, y + 26), ((x0 + x1) / 2 - 120, y + 26), (x1, y - 6)]
        c = np.array(pts)
        xs = np.linspace(0, 1, 40)
        bez = ((1 - xs) ** 3)[:, None] * c[0] + (3 * (1 - xs) ** 2 * xs)[:, None] * c[1] \
            + (3 * (1 - xs) * xs ** 2)[:, None] * c[2] + (xs ** 3)[:, None] * c[3]
        dr.arrow(bez, color=flow, sw=2.2, head=11, opacity=0.9)

    dr.text("cap rock", 520, 503, color="#ffffff", size=19)
    dr.text("hydrothermal reservoir", 520, 562, color="#ffffff", size=19)
    dr.text("hot rock", 520, 745, color="#ffffff", size=19)

    # depth bar
    dx = 36
    dr.line(dx, G + 6, dx, 545, stroke="#ffffff", sw=1.4, opacity=0.85)
    for y in (G + 6, 545):
        dr.line(dx - 6, y, dx + 6, y, stroke="#ffffff", sw=1.4, opacity=0.85)
    dr.text("1 to 3 km", dx + 14, 440, color="#ffffff", size=17, rotate=-90)

    # ------------------------------------------------------------- the wells
    well_w = 18
    # production well: liquid brine below the flash point, two-phase above it
    flash_y = 430
    dr.pipe([(PW, 640), (PW, G - 50)], BRINE, width=well_w)
    rng = np.random.default_rng(3)
    for y in np.arange(G - 40, flash_y, 7):
        frac = (flash_y - y) / (flash_y - G + 40)
        for _ in range(1 + int(2 * frac)):
            dr.circle(PW + rng.uniform(-4.5, 4.5), y + rng.uniform(-3, 3), 1.2 + 1.8 * frac * rng.uniform(0.6, 1),
                      fill=lighten(STEAM, 0.55), opacity=0.95)
    dr.text("flashing", PW + 22, flash_y - 35, anchor="start", size=17, color="#ffffff")
    # injection well
    dr.pipe([(IW, G - 50), (IW, 640)], REINJECT, width=well_w)
    dr.chevrons([(IW, G + 60), (IW, 640)], lighten(REINJECT, 0.6), every=70, size=5)
    dr.chevrons([(PW, 640), (PW, flash_y)], lighten(BRINE, 0.6), every=70, size=5)
    # perforated sections where the wells meet the reservoir
    for x in (PW, IW):
        for y in np.arange(560, 640, 12):
            dr.line(x - 13, y, x - 9, y, stroke="#ffffff", sw=1.6, opacity=0.8)
            dr.line(x + 9, y, x + 13, y, stroke="#ffffff", sw=1.6, opacity=0.8)

    # buried brine line from the separator to the injection well
    SX, SW_ = 172, 52            # separator x and width
    scx = SX + SW_ / 2
    brine_pts = [(scx, 305), (scx, G + 22), (IW, G + 22)]
    dr.pipe(brine_pts, BRINE, width=11)
    dr.chevrons(brine_pts[1:], lighten(BRINE, 0.6), every=90, size=4)
    dr.text("separated brine", 560, G + 44, size=16, color="#ffffff")

    # grass line
    dr.line(0, G, W, G, stroke=mix(GREEN, SOIL, 0.35), sw=4, cap="butt")

    # ------------------------------------------------------------- surface
    wellhead(dr, PW, G, BRINE)
    wellhead(dr, IW, G, REINJECT)

    # two-phase line to the separator
    tp = [(PW + 12, G - 30), (145, G - 30), (145, 250), (SX + 2, 250)]
    dr.pipe(tp, mix(BRINE, STEAM, 0.35), width=12)
    dr.chevrons(tp, lighten(BRINE, 0.6), every=55, size=4, offset=0.8)

    # separator with a cutaway showing the liquid level
    sy, sh = 165, 140
    for lx in (SX + 6, SX + SW_ - 10):
        dr.rect(lx, sy + sh - 4, 4, G - sy - sh + 4, fill=darken(STEEL, 0.25))
    vessel_v(dr, SX, sy, SW_, sh)
    cut_x, cut_w, cut_y, cut_h = SX + 11, SW_ - 22, sy + 24, sh - 46
    dr.rect(cut_x, cut_y, cut_w, cut_h, fill=lighten(STEAM, 0.35), stroke=darken(STEEL, 0.5), sw=1)
    lvl = cut_y + cut_h * 0.62
    dr.rect(cut_x, lvl, cut_w, cut_y + cut_h - lvl, fill=BRINE)
    for k in range(7):
        dr.circle(cut_x + 4 + (k * 7.3) % (cut_w - 6), lvl - 6 - (k * 11) % 30, 1.6, fill=BRINE, opacity=0.8)

    # steam line to the turbine
    tx0, tx1, ty = 310, 410, 178
    steam = [(scx, sy + 4), (scx, 118), (272, 118), (272, ty), (tx0 + 2, ty)]
    dr.pipe(steam, STEAM, width=13)
    dr.chevrons(steam, lighten(STEAM, 0.65), every=60, size=4, offset=0.7)

    # turbine on a deck, generator beside it
    deck_y = 230
    dr.rect(tx0 - 8, deck_y, 250, 14, fill=dr.cyl_h(CONCRETE), stroke=darken(CONCRETE, 0.4), sw=1)
    for x in (tx0, tx0 + 110, tx0 + 222):
        dr.rect(x, deck_y + 14, 12, G - deck_y - 14, fill=dr.cyl_v(CONCRETE), stroke=darken(CONCRETE, 0.4), sw=0.8)
    turb = [(tx0, ty - 24), (tx1, ty - 50), (tx1, ty + 50), (tx0, ty + 24)]
    dr.polygon(turb, fill=dr.cyl_h(STEEL), stroke=darken(STEEL, 0.45), sw=1.2)
    for k, x in enumerate(np.linspace(tx0 + 12, tx1 - 10, 7)):
        hh = 18 + (x - tx0) / (tx1 - tx0) * 26
        dr.line(x, ty - hh, x, ty + hh, stroke=lighten(STEEL, 0.5), sw=3, cap="butt", opacity=0.85)
    dr.rect(tx0 + 4, ty - 3, tx1 - tx0 - 8, 6, fill=darken(STEEL, 0.35))
    # shaft and generator
    GEN = mix(GREEN, GRAY, 0.25)
    dr.rect(tx1, ty - 5, 34, 10, fill=dr.cyl_h(darken(STEEL, 0.1)), stroke=darken(STEEL, 0.5), sw=0.8)
    gx0, gx1 = tx1 + 34, tx1 + 126
    dr.rect(gx0, ty - 44, gx1 - gx0, 88, rx=10, fill=dr.cyl_h(GEN), stroke=darken(GEN, 0.45), sw=1.2)
    for x in np.arange(gx0 + 12, gx1 - 6, 10):
        dr.line(x, ty - 40, x, ty + 40, stroke=darken(GEN, 0.25), sw=1.2, opacity=0.7)
    # electrical output
    dr.block_arrow(((gx0 + gx1) / 2, ty - 48), ((gx0 + gx1) / 2, 64), GOLD, shaft=14, head=30, head_len=22)
    dr.text("$W$", (gx0 + gx1) / 2 + 26, 84, color=GOLD, size=22, anchor="start")

    # condenser under the deck, fed by the turbine exhaust
    cx0, cx1, cy0, cy1 = tx0 + 10, tx1, 262, 312
    dr.pipe([(tx1 - 30, ty + 40), (tx1 - 30, cy0 + 4)], STEAM, width=16)
    for x in (cx0 + 14, cx1 - 18):
        dr.rect(x, cy1 - 2, 5, G - cy1 + 2, fill=darken(STEEL, 0.25))
    dr.rect(cx0, cy0, cx1 - cx0, cy1 - cy0, rx=22, fill=dr.cyl_h(STEEL), stroke=darken(STEEL, 0.45), sw=1.1)

    # cooling tower (mechanical draft) and its water loop
    kx0, kx1, ky0 = 652, 787, 196
    warm = [(cx1 - 2, 274), (598, 274), (598, 216), (kx0 + 2, 216)]
    dr.pipe(warm, COOLING, width=10)
    dr.pipe([(kx0 + 2, 312), (cx1 - 2, 312)], COOLING, width=10)
    dr.chevrons(warm, lighten(COOLING, 0.6), every=55, size=4, offset=0.6)
    dr.chevrons([(kx0 + 2, 312), (cx1 - 2, 312)], lighten(COOLING, 0.6), every=55, size=4, offset=0.5)
    # plume
    for (px, py, rx, ry) in ((690, 128, 34, 18), (727, 108, 40, 22), (767, 128, 36, 19), (715, 82, 30, 16), (760, 92, 28, 15)):
        dr.ellipse(px, py, rx, ry, fill="#d8dadc", opacity=0.45)
    # body with louvers
    dr.rect(kx0, ky0, kx1 - kx0, G - ky0, fill=dr.cyl_h(CONCRETE), stroke=darken(CONCRETE, 0.45), sw=1.2)
    for y in np.arange(ky0 + 64, G - 8, 9):
        dr.line(kx0 + 10, y, kx1 - 10, y + 4, stroke=darken(CONCRETE, 0.35), sw=2, cap="butt")
    dr.rect(kx0 + 6, ky0 + 10, kx1 - kx0 - 12, 40, fill=darken(CONCRETE, 0.12), stroke=darken(CONCRETE, 0.4), sw=0.8)
    for fx in (kx0 + 40, kx1 - 40):
        dr.rect(fx - 26, ky0 - 22, 52, 24, fill=dr.cyl_v(CONCRETE), stroke=darken(CONCRETE, 0.45), sw=1)
        dr.ellipse(fx, ky0 - 22, 26, 6, fill=darken(CONCRETE, 0.3), stroke=darken(CONCRETE, 0.45), sw=1)

    # excess condensate from the basin, through the pump, to the injection well
    PX, PY = 838, G - 18
    cond = [(kx1 - 2, G - 18), (PX - 14, PY)]
    dr.pipe(cond, CONDENSATE, width=10)
    cond2 = [(PX + 14, PY), (880, PY), (880, G - 66), (IW, G - 66), (IW, G - 56)]
    dr.pipe(cond2, CONDENSATE, width=10)
    dr.circle(PX, PY, 15, fill=dr.sphere(STEEL), stroke=darken(STEEL, 0.5), sw=1.1)
    dr.rect(PX - 9, PY - 30, 18, 14, fill=dr.cyl_v(GRAY), stroke=darken(GRAY, 0.4), sw=0.8, rx=2)

    # ------------------------------------------------------------- labels
    dr.text("production\nwell", PW, 222)
    dr.text("separator", SX - 12, 140, anchor="end")
    dr.leader([(SX - 8, 147), (SX + 4, 178)])
    dr.text("steam", 236, 96, color=STEAM)
    dr.text("turbine", (tx0 + tx1) / 2 - 4, 105)
    dr.text("generator", gx1 + 8, ty - 60, anchor="start")
    dr.text("condenser", (cx0 + cx1) / 2, (cy0 + cy1) / 2, size=16, color="#ffffff")
    dr.text("cooling\ntower", (kx0 + kx1) / 2, ky0 + 30, size=17, color="#ffffff")
    dr.text("cooling\nwater", 598, 180, size=17, color=COOLING)
    dr.text("pump", PX, PY - 48, size=17)
    dr.text("condensate", 872, G - 92, size=17, color=CONDENSATE)
    dr.text("injection\nwell", IW, 178)

    dr.save("geothermal-flash-plant.svg")


# =================================================================== shared ==
HOTRES = mix(ACCENT, "#e07a2a", 0.3)
COLDRES = mix(BLUE, GRAY, 0.2)
QC = BLUE
INSUL = "#c9a86a"


def reservoir(dr, x, y, w, h, color, label, sub=None, size=19):
    dr.box3d(x, y, w, h, 26, color)
    if sub:
        dr.text(label, x + w / 2, y + h / 2 - 12, color="#ffffff", size=size)
        dr.text(sub, x + w / 2, y + h / 2 + 14, color="#ffffff", size=size - 2)
    else:
        dr.text(label, x + w / 2, y + h / 2, color="#ffffff", size=size)


def engine_icon(dr, cx, cy, s=1.0):
    """A small engine: cylinder block, connecting rod, and flywheel."""
    bw, bh = 70 * s, 96 * s
    dr.rect(cx - bw / 2 - 30 * s, cy - bh / 2, bw, bh, rx=8 * s, fill=dr.cyl_h(STEEL), stroke=darken(STEEL, 0.45), sw=1.2)
    for k in range(4):
        y = cy - bh / 2 + 14 * s + k * 9 * s
        dr.line(cx - bw / 2 - 26 * s, y, cx + bw / 2 - 34 * s, y, stroke=darken(STEEL, 0.3), sw=2 * s)
    fx, fy, R = cx + 38 * s, cy + 10 * s, 34 * s
    dr.line(cx - 30 * s, cy + 12 * s, fx + 16 * s, fy - 14 * s, stroke=darken(STEEL, 0.4), sw=6 * s)
    dr.circle(fx, fy, R, fill=dr.sphere(darken(STEEL, 0.1)), stroke=darken(STEEL, 0.5), sw=1.4)
    dr.circle(fx, fy, R * 0.72, fill=darken(STEEL, 0.25), stroke=darken(STEEL, 0.5), sw=1)
    for a in np.linspace(0, 2 * np.pi, 6, endpoint=False):
        dr.line(fx, fy, fx + R * 0.72 * np.cos(a + 0.3), fy + R * 0.72 * np.sin(a + 0.3), stroke=darken(STEEL, 0.05), sw=4 * s)
    dr.circle(fx, fy, 6 * s, fill=dr.sphere(STEEL), stroke=darken(STEEL, 0.5), sw=0.8)
    return fx, fy, R


def turbine(dr, tx0, tx1, ty, h0=48, h1=100):
    dr.compressor(tx0, ty, tx1 - tx0, h1, flip=True)
    for x in np.linspace(tx0 + 12, tx1 - 10, 7):
        hh = h0 / 2 - 6 + (x - tx0) / (tx1 - tx0) * (h1 - h0) / 2
        dr.line(x, ty - hh, x, ty + hh, stroke=lighten(STEEL, 0.5), sw=3, cap="butt", opacity=0.85)
    dr.rect(tx0 + 4, ty - 3, tx1 - tx0 - 8, 6, fill=darken(STEEL, 0.35))


def generator(dr, gx0, ty, w=92, h=88):
    GEN = mix(GREEN, GRAY, 0.25)
    dr.rect(gx0, ty - h / 2, w, h, rx=10, fill=dr.cyl_h(GEN), stroke=darken(GEN, 0.45), sw=1.2)
    for x in np.arange(gx0 + 12, gx0 + w - 6, 10):
        dr.line(x, ty - h / 2 + 4, x, ty + h / 2 - 4, stroke=darken(GEN, 0.25), sw=1.2, opacity=0.7)


def cooling_tower(dr, kx0, kx1, ky0, G):
    for (px, py, rx, ry) in ((kx0 + 30, ky0 - 60, 34, 18), (kx0 + 70, ky0 - 80, 40, 22), (kx0 + 110, ky0 - 62, 36, 19)):
        dr.ellipse(px, py, rx, ry, fill="#d8dadc", opacity=0.45)
    dr.rect(kx0, ky0, kx1 - kx0, G - ky0, fill=dr.cyl_h(CONCRETE), stroke=darken(CONCRETE, 0.45), sw=1.2)
    for y in np.arange(ky0 + 64, G - 8, 9):
        dr.line(kx0 + 10, y, kx1 - 10, y + 4, stroke=darken(CONCRETE, 0.35), sw=2, cap="butt")
    dr.rect(kx0 + 6, ky0 + 10, kx1 - kx0 - 12, 40, fill=darken(CONCRETE, 0.12), stroke=darken(CONCRETE, 0.4), sw=0.8)
    for fx in (kx0 + (kx1 - kx0) * 0.3, kx1 - (kx1 - kx0) * 0.3):
        dr.rect(fx - 22, ky0 - 20, 44, 22, fill=dr.cyl_v(CONCRETE), stroke=darken(CONCRETE, 0.45), sw=1)
        dr.ellipse(fx, ky0 - 20, 22, 5, fill=darken(CONCRETE, 0.3), stroke=darken(CONCRETE, 0.45), sw=1)


def flow(dr, pts, color, width=11, every=60, offset=0.5):
    dr.pipe(pts, color, width=width)
    dr.chevrons(pts, lighten(color, 0.6), every=every, size=4, offset=offset)


# ==================================================================== L11 ==
def heat_engine():
    W, H = 640, 600
    dr = Drawing(W, H, font_size=20)
    reservoir(dr, 120, 30, 340, 90, HOTRES, "hot reservoir", "at $T_H$")
    reservoir(dr, 120, 470, 340, 90, COLDRES, "cold reservoir", "at $T_C$")
    fx, fy, R = engine_icon(dr, 290, 300, 1.15)
    dr.block_arrow((250, 128), (250, 236), ACCENT, shaft=26, head=52, head_len=30)
    dr.text("$Q_H$", 218, 180, color=ACCENT, size=24, anchor="end")
    dr.block_arrow((250, 368), (250, 462), QC, shaft=18, head=40, head_len=26)
    dr.text("$Q_C$", 218, 416, color=QC, size=24, anchor="end")
    dr.block_arrow((fx + R + 6, fy), (fx + R + 120, fy), GOLD, shaft=16, head=38, head_len=24)
    dr.text("$W = Q_H - Q_C$", fx + R + 30, fy - 40, color=GOLD, size=22, anchor="start")
    dr.text("engine", 200, 300, anchor="end", size=19)
    dr.save("heat-engine.svg")


def steam_power_plant():
    W, H = 1000, 620
    dr = Drawing(W, H, font_size=19)
    G = 560
    STEAM, FEED, COOL = GOLD, BLUE, lighten(BLUE, 0.25)
    dr.rect(0, G, W, 10, fill=CONCRETE, opacity=0.6)
    # boiler: furnace with water tubes and a drum
    bx0, bx1, by0 = 130, 310, 190
    dr.rect(bx0, by0, bx1 - bx0, G - by0, fill=dr.linear([(0, "#f7b25a"), (0.6, "#e9763a"), (1, "#c8502f")], 0, 0, 0, 1))
    for x in np.linspace(bx0 + 14, bx1 - 14, 9):
        dr.line(x, by0 - 30, x, G - 60, stroke=lighten(STEEL, 0.2), sw=5, cap="butt")
    for k, x in enumerate(np.linspace(bx0 + 40, bx1 - 40, 3)):
        dr.flame(x, G - 14, 46, 110, seed=k)
    pat = dr.hatch(darken(mix(CERAMIC, ACCENT, 0.15), 0.3), spacing=9, width=1.2, angle=0, bg=mix(CERAMIC, ACCENT, 0.15))
    for (x, y, w, h) in ((bx0 - 18, by0, 18, G - by0), (bx1, by0, 18, G - by0), (bx0 - 18, by0 - 18, bx1 - bx0 + 36, 18)):
        dr.rect(x, y, w, h, fill=pat, stroke=darken(CERAMIC, 0.45), sw=1)
    dr.vessel_h(bx0 + 4, by0 - 72, bx1 - bx0 - 8, 46)
    # steam to the turbine
    tx0, tx1, ty = 430, 550, 200
    flow(dr, [((bx0 + bx1) / 2, by0 - 72), ((bx0 + bx1) / 2, 70), (370, 70), (370, ty), (tx0 + 2, ty)], STEAM, width=14)
    turbine(dr, tx0, tx1, ty)
    dr.rect(tx1, ty - 5, 36, 10, fill=dr.cyl_h(darken(STEEL, 0.1)), stroke=darken(STEEL, 0.5), sw=0.8)
    generator(dr, tx1 + 36, ty)
    gx = tx1 + 36 + 46
    dr.block_arrow((gx, ty - 48), (gx, 70), GOLD, shaft=16, head=34, head_len=22)
    dr.text("$W$", gx + 26, 88, color=GOLD, size=24, anchor="start")
    # condenser and cooling water loop to the tower
    cx0, cx1, cy0, cy1 = 440, 560, 330, 390
    flow(dr, [(tx1 - 30, ty + 44), (tx1 - 30, cy0 + 4)], lighten(STEAM, 0.25), width=18, every=40)
    dr.vessel_h(cx0, cy0, cx1 - cx0, cy1 - cy0)
    kx0, kx1, ky0 = 790, 940, 300
    flow(dr, [(cx1 - 2, 346), (730, 346), (730, 320), (kx0 + 2, 320)], COOL, width=10, every=50)
    flow(dr, [(kx0 + 2, 520), (710, 520), (710, 376), (cx1 - 2, 376)], COOL, width=10, every=50)
    cooling_tower(dr, kx0, kx1, ky0, G)
    # condensate pump back to the boiler
    PX, PY = 410, 480
    flow(dr, [((cx0 + cx1) / 2, cy1 - 4), ((cx0 + cx1) / 2, PY), (PX + 14, PY)], FEED, width=10, every=40)
    flow(dr, [(PX - 14, PY), (bx1 + 18, PY)], FEED, width=10, every=40)
    dr.pump(PX, PY, 15)
    # energy arrows
    dr.block_arrow((bx0 - 92, 420), (bx0 - 24, 420), ACCENT, shaft=16, head=34, head_len=20)
    dr.text("$Q_H$", bx0 - 60, 386, color=ACCENT, size=24)
    dr.block_arrow((880, ky0 - 90), (880, ky0 - 170), QC, shaft=16, head=34, head_len=20)
    dr.text("$Q_C$", 906, ky0 - 140, color=QC, size=24, anchor="start")
    dr.block_arrow((PX, PY + 72), (PX, PY + 20), GOLD, shaft=10, head=24, head_len=14)
    dr.text("$W_{\\mathrm{pump}}$", PX + 22, PY + 56, color=GOLD, size=19, anchor="start")
    # labels
    dr.text("boiler", bx0 - 12, by0 - 49, anchor="end")
    dr.text("steam", 300, 52, color=STEAM)
    dr.text("turbine", (tx0 + tx1) / 2, ty - 74)
    dr.text("generator", tx1 + 82, ty + 66)
    dr.text("condenser", cx0 - 12, 360, anchor="end", size=18)
    dr.text("cooling\nwater", 636, 444, size=17, color=COOL)
    dr.text("cooling tower", (kx0 + kx1) / 2, G - 38, size=17, color="#ffffff")
    dr.text("feed pump", PX, PY - 46, size=17)
    dr.save("steam-power-plant.svg")


def carnot_steps():
    W, H = 1000, 420
    dr = Drawing(W, H, font_size=18)
    bore, base, top = 110, 330, 110
    heights = (70, 110, 170, 120, 70)            # gas column at states 1..4 and back to 1
    titles = ("1 → 2  isothermal\nexpansion at $T_H$", "2 → 3  adiabatic\nexpansion",
              "3 → 4  isothermal\ncompression at $T_C$", "4 → 1  adiabatic\ncompression")
    stands = ("hot", "ins", "cold", "ins")
    ins = dr.hatch(darken(INSUL, 0.3), spacing=7, width=1.3, bg=INSUL)
    for k in range(4):
        cx = 125 + 250 * k
        h0, h1 = heights[k], heights[k + 1]
        g = base - h1
        tint = ACCENT if stands[k] == "hot" else (BLUE if stands[k] == "cold" else GRAY)
        dr.rect(cx - bore / 2, g, bore, h1, fill=tint, opacity=0.12)
        n = 10
        for p in dr.scatter_points(cx - bore / 2 + 2, g + 2, cx + bore / 2 - 2, base - 2, n, 9, seed=k + 3):
            dr.molecule(*p, 5.5, BLUE)
        for x in (cx - bore / 2 - 10, cx + bore / 2):
            dr.rect(x, top, 10, base - top, fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.4), sw=1)
        dr.rect(cx - bore / 2 + 1, g - 16, bore - 2, 16, fill=dr.cyl_h(STEEL), stroke=darken(STEEL, 0.4), sw=1, rx=2)
        dr.rect(cx - bore / 2 + 1, base - h0 - 16, bore - 2, 16, stroke=GRAY, sw=1.3, stroke_dasharray="5 4")
        dr.rect(cx - 5, g - 50, 10, 34, fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.4), sw=0.8)
        # what the cylinder stands on
        sy0, sy1 = base, base + 40
        if stands[k] == "hot":
            dr.box3d(cx - 95, sy0, 190, 40, 26, HOTRES)
            dr.text("$T_H$", cx - 56, sy0 + 20, color="#ffffff", size=18)
        elif stands[k] == "cold":
            dr.box3d(cx - 95, sy0, 190, 40, 26, COLDRES)
            dr.text("$T_C$", cx - 56, sy0 + 20, color="#ffffff", size=18)
        else:
            dr.rect(cx - 95, sy0, 190, 40, fill=ins, stroke=darken(INSUL, 0.45), sw=1)
            dr.text("insulating stand", cx, sy0 + 20, color="#ffffff", size=15)
        # work and heat
        up = h1 > h0
        if up:
            dr.block_arrow((cx, g - 52), (cx, g - 88), GOLD, shaft=12, head=26, head_len=14)
        else:
            dr.block_arrow((cx, g - 92), (cx, g - 54), GOLD, shaft=12, head=26, head_len=14)
        dr.text("$W$ out" if up else "$W$ in", cx + bore / 2 + 16, g - 72, color=GOLD, size=17, anchor="start")
        if stands[k] == "hot":
            dr.block_arrow((cx + 20, base + 36), (cx + 20, base - 24), ACCENT, shaft=12, head=26, head_len=14)
            dr.text("$Q_H$", cx + 40, base + 20, color="#ffffff", size=18, anchor="start")
        if stands[k] == "cold":
            dr.block_arrow((cx + 20, base - 24), (cx + 20, base + 36), QC, shaft=12, head=26, head_len=14)
            dr.text("$Q_C$", cx + 40, base + 20, color="#ffffff", size=18, anchor="start")
        if stands[k] == "ins":
            dr.text("$T_H \\rightarrow T_C$" if k == 1 else "$T_C \\rightarrow T_H$", cx, base + 66, size=17)
        dr.text(titles[k], cx, 36, size=18)
    dr.save("carnot-steps.svg")


def big_x(dr, cx, cy, s):
    for a, b in (((cx - s, cy - s), (cx + s, cy + s)), ((cx - s, cy + s), (cx + s, cy - s))):
        dr.line(*a, *b, stroke=ACCENT, sw=8, opacity=0.6)


def kelvin_clausius():
    W, H = 900, 560
    dr = Drawing(W, H, font_size=18)
    # (a) Kelvin-Planck
    reservoir(dr, 70, 70, 280, 80, HOTRES, "reservoir at $T$")
    fx, fy, R = engine_icon(dr, 200, 290, 1.0)
    dr.block_arrow((170, 158), (170, 236), ACCENT, shaft=20, head=44, head_len=24)
    dr.text("$Q$", 144, 196, color=ACCENT, size=22, anchor="end")
    dr.block_arrow((fx + R + 4, fy), (fx + R + 96, fy), GOLD, shaft=20, head=44, head_len=24)
    dr.text("$W = Q$", fx + R + 30, fy - 42, color=GOLD, size=21, anchor="start")
    dr.text("no cold reservoir", 200, 400, size=17, color=GRAY)
    big_x(dr, 220, 270, 120)
    dr.text("(a) Kelvin-Planck: all of $Q$\nfrom one reservoir into work", 220, 470)
    dr.text("$S_{\\mathrm{gen}} = -Q/T < 0$", 220, 530, size=19)
    # (b) Clausius
    reservoir(dr, 530, 60, 280, 80, HOTRES, "hot reservoir at $T_H$")
    reservoir(dr, 530, 330, 280, 80, COLDRES, "cold reservoir at $T_C$")
    dr.block_arrow((670, 322), (670, 270), QC, shaft=18, head=40, head_len=20)
    dr.text("$Q$", 644, 300, color=QC, size=22, anchor="end")
    dr.block_arrow((670, 202), (670, 148), ACCENT, shaft=18, head=40, head_len=20)
    dr.text("$Q$", 644, 172, color=ACCENT, size=22, anchor="end")
    dr.circle(670, 236, 42, fill=dr.sphere(STEEL), stroke=darken(STEEL, 0.5), sw=1.2)
    dr.text("device", 614, 236, size=17, anchor="end")
    dr.text("no work in", 730, 236, size=17, color=GRAY, anchor="start")
    big_x(dr, 680, 236, 120)
    dr.text("(b) Clausius: heat from cold\nto hot with no other effect", 680, 470)
    dr.text("$S_{\\mathrm{gen}} = Q/T_H - Q/T_C < 0$", 680, 530, size=19)
    dr.save("kelvin-clausius.svg")


# ==================================================================== L12 ==
WATER_L = mix(BLUE, "#6f9fd8", 0.5)


def small_burner(dr, cx, y, seed=0):
    dr.rect(cx - 26, y + 34, 52, 10, fill=dr.cyl_h(STEEL), stroke=darken(STEEL, 0.45), sw=0.8, rx=2)
    dr.rect(cx - 8, y + 14, 16, 22, fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.45), sw=0.8)
    for k, dx in enumerate((-24, 0, 24)):
        dr.flame(cx + dx, y + 16, 22, 40 if dx == 0 else 30, seed=seed + k)


def boiling_cylinder():
    W, H = 900, 560
    dr = Drawing(W, H, font_size=17)
    bore, top, base = 130, 70, 380
    states = ((300, None), (210, 320), (110, None))     # piston bottom, liquid level
    names = ("(a) compressed liquid", "(b) liquid and vapor", "(c) superheated vapor")
    temps = ("$T < T_{\\mathrm{sat}}$", "$T = T_{\\mathrm{sat}}$ while it boils", "$T > T_{\\mathrm{sat}}$")
    for k, (cx, (pb, lvl)) in enumerate(zip((150, 450, 750), states)):
        if k == 0:
            dr.rect(cx - bore / 2, pb, bore, base - pb, fill=dr.linear([(0, lighten(WATER_L, 0.1)), (1, darken(WATER_L, 0.15))], 0, 0, 0, 1))
        else:
            dr.rect(cx - bore / 2, pb, bore, base - pb, fill=GOLD, opacity=0.10)
            ly = lvl if lvl else base
            if lvl:
                dr.rect(cx - bore / 2, lvl, bore, base - lvl, fill=dr.linear([(0, lighten(WATER_L, 0.1)), (1, darken(WATER_L, 0.15))], 0, 0, 0, 1))
                g = np.random.default_rng(k)
                for _ in range(12):
                    dr.circle(g.uniform(cx - 55, cx + 55), g.uniform(lvl + 8, base - 6), g.uniform(2.5, 5), fill="#ffffff", opacity=0.55)
            rng = np.random.default_rng(k + 4)
            for p in dr.scatter_points(cx - bore / 2 + 4, pb + 4, cx + bore / 2 - 4, ly - 6, 7 if lvl else 9, 13, seed=k + 7):
                dr.water(*p, 6, color=WATER_L, angle=rng.uniform(0, 6))
        for x in (cx - bore / 2 - 11, cx + bore / 2):
            dr.rect(x, top, 11, base - top, fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.4), sw=1)
        dr.rect(cx - bore / 2 - 11, base, bore + 22, 10, fill=dr.cyl_h("#b07850"), stroke=darken("#b07850", 0.4), sw=1)
        dr.rect(cx - bore / 2 + 1, pb - 18, bore - 2, 18, fill=dr.cyl_h(STEEL), stroke=darken(STEEL, 0.4), sw=1, rx=2)
        dr.box3d(cx - 40, pb - 58, 80, 40, 14, darken(STEEL, 0.15))
        small_burner(dr, cx, base + 10, seed=3 * k)
        dr.block_arrow((cx - 58, base + 62), (cx - 58, base + 14), ACCENT, shaft=12, head=26, head_len=14)
        dr.text("$Q$", cx - 80, base + 46, color=ACCENT, size=18, anchor="end")
        dr.text(names[k], cx, 480)
        dr.text(temps[k], cx, 506, size=16)
    dr.text("the same weight on each piston, so the same pressure $P$", W / 2, 540, size=16, color=GRAY)
    dr.save("boiling-cylinder.svg")


def vdw_molecules():
    W, H = 900, 520
    dr = Drawing(W, H, font_size=17)
    r = 17
    MOL = BLUE
    # (a) excluded volume
    x0, y0, x1, y1 = 40, 80, 410, 380
    dr.rect(x0, y0, x1 - x0, y1 - y0, fill=MOL, opacity=0.05, stroke=GRAY, sw=1.2)
    pts = dr.scatter_points(x0 + 2 * r, y0 + 2 * r, x1 - 2 * r, y1 - 2 * r, 9, 2.05 * r, seed=3)
    for p in pts:
        dr.circle(*p, 2 * r, fill=GRAY, opacity=0.12, stroke=GRAY, sw=1.1, stroke_dasharray="4 3")
    for p in pts:
        dr.molecule(*p, r, MOL)
    p = pts[0]
    dr.line(p[0], p[1], p[0] + 2 * r, p[1], stroke=TEXT, sw=1.2)
    dr.text("$\\sigma$", p[0] + 1.4 * r, p[1] - 12, size=17)
    dr.text("(a) each molecule excludes a volume", 225, 30, size=18)
    dr.text("centers cannot come closer than one diameter $\\sigma$;\nthe free volume per mole is $\\bar{V} - b$", 225, 420, size=16)

    # (b) attraction at the wall
    x0, y0, x1, y1 = 490, 80, 840, 380
    dr.rect(x0, y0, x1 - x0, y1 - y0, fill=MOL, opacity=0.05)
    dr.rect(x1, y0 - 10, 14, y1 - y0 + 20, fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.45), sw=1)
    bulk = np.array([600, 170])
    wallm = np.array([x1 - r - 6, 300])
    others = [np.array(q) for q in ((540, 120), (650, 120), (520, 236), (684, 236), (720, 170), (580, 300), (740, 352), (760, 260), (520, 350), (790, 365))]
    for q in others:
        dr.molecule(*q, r, MOL)
    for c, nb in ((bulk, [others[0], others[1], others[2], others[3], others[4]]), (wallm, [others[6], others[7], others[9], others[3]])):
        for q in nb:
            u = (q - c) / np.hypot(*(q - c))
            dr.arrow([c + u * (r + 2), c + u * (r + 24)], color=ACCENT, sw=1.8, head=8)
        dr.molecule(*c, r, darken(MOL, 0.1))
    dr.arrow([wallm + np.array([-r - 4, 30]), wallm + np.array([-r - 4 - 52, 30])], color=ACCENT, sw=3.2, head=13)
    dr.arrow([wallm + np.array([0, -r - 6]), wallm + np.array([12, -r - 40])], color=GRAY, sw=2, head=9)
    dr.text("net pull back", wallm[0] - 160, wallm[1] + 31, size=15, color="#d4473f", anchor="end")
    dr.text("pulls cancel", bulk[0], bulk[1] + 42, size=15, color="#d4473f")
    dr.text("(b) attractions lower the pressure", 665, 30, size=18)
    dr.text("a molecule about to hit the wall is pulled back,\nso it pushes less; the drop scales as $a/\\bar{V}^2$", 665, 420, size=16)
    dr.text("$P = \\dfrac{RT}{\\bar{V} - b} - \\dfrac{a}{\\bar{V}^2}$", W / 2, 488, size=21)
    dr.save("vdw-molecules.svg")


def co2_storage_depth():
    W, H = 900, 800
    dr = Drawing(W, H, font_size=17)
    S, K = 180, 200                     # surface y, px per km
    gx0 = 100
    y = lambda km: S + K * km

    bnd = [np.array([[gx0, S], [W, S]])] + [wavy(gx0, W, y(km), 5, k) for k, km in enumerate((0.15, 1.0, 1.25, 2.3))] \
        + [np.array([[gx0, y(3.05)], [W, y(3.05)]])]
    AQ = mix(CERAMIC, BLUE, 0.35)
    fills = [dr.linear([(0, lighten(SOIL, 0.05)), (1, darken(SOIL, 0.1))], 0, 0, 0, 1),
             dr.linear([(0, ROCK), (1, darken(ROCK, 0.15))], 0, 0, 0, 1),
             dr.linear([(0, CAPROCK), (1, darken(CAPROCK, 0.15))], 0, 0, 0, 1),
             dr.linear([(0, AQ), (1, darken(AQ, 0.15))], 0, 0, 0, 1),
             dr.linear([(0, darken(ROCK, 0.1)), (1, darken(ROCK, 0.25))], 0, 0, 0, 1)]
    for k in range(5):
        band(dr, bnd[k], bnd[k + 1], fills[k])
    g = np.random.default_rng(2)
    for _ in range(260):
        dr.circle(g.uniform(gx0 + 4, W - 4), g.uniform(y(1.28), y(2.27)), g.uniform(1.4, 2.6), fill=lighten(AQ, 0.4), opacity=0.7)
    dr.line(gx0, S, W, S, stroke=mix(GREEN, SOIL, 0.35), sw=4, cap="butt")
    # supercritical region and the two critical depths
    dr.rect(gx0, y(0.742), W - gx0, y(3.05) - y(0.742), fill="#ffffff", opacity=0.07)
    for km, txt in ((0.639, "$T > T_c$ below 639 m"), (0.742, "$P > P_c$ below 742 m")):
        dr.line(gx0, y(km), W, y(km), stroke="#ffffff", sw=1.6, dash="7 5", opacity=0.9)
    dr.text("$T > T_c$ below 639 m", 120, y(0.639) - 12, anchor="start", color="#ffffff", size=16)
    dr.text("$P > P_c$ below 742 m", 120, y(0.742) + 18, anchor="start", color="#ffffff", size=16)
    # injection well and plume under the cap rock
    wx = 300
    plume = (f"M{wx - 10},{y(1.27)}C{wx - 80},{y(1.27)} {wx - 150},{y(1.3)} {wx - 170},{y(1.4)}"
             f"C{wx - 150},{y(1.52)} {wx - 60},{y(1.58)} {wx - 10},{y(1.6)}L{wx + 10},{y(1.6)}"
             f"C{wx + 80},{y(1.56)} {wx + 200},{y(1.48)} {wx + 230},{y(1.36)}C{wx + 200},{y(1.29)} {wx + 90},{y(1.27)} {wx + 10},{y(1.27)}Z")
    dr.path(plume, fill=ACCENT, opacity=0.45, stroke=ACCENT, sw=1)
    dr.pipe([(wx, S - 40), (wx, y(1.6))], ACCENT, width=14)
    dr.chevrons([(wx, S + 10), (wx, y(1.6))], lighten(ACCENT, 0.6), every=70, size=5)
    dr.rect(wx - 18, S - 50, 36, 50, fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.45), sw=1)
    dr.pipe([(wx - 120, S - 30), (wx - 18, S - 30)], ACCENT, width=12)
    dr.text("CO$_2$ from capture", wx - 26, S - 54, anchor="end", size=16, color=ACCENT)
    dr.text("injection well", wx + 16, S + 60, anchor="start", color="#ffffff", size=16)
    dr.text("cap rock", 470, y(1.12), color="#ffffff")
    dr.text("saline aquifer", 470, y(1.85), color="#ffffff")
    dr.text("supercritical CO$_2$", wx + 10, y(1.44), color="#ffffff", size=16)
    # depth axis
    for km in (0, 0.5, 1, 1.5, 2, 2.5, 3):
        dr.line(gx0 - 8, y(km), gx0, y(km), stroke=GRAY, sw=1.2)
        dr.text(f"{km:g} km" if km else "0", gx0 - 12, y(km), anchor="end", size=15)
    dr.text("depth", 40, S - 22, size=15, color=GRAY)
    # volume of one tonne at each depth
    cx = 740
    dr.text("volume of one\ntonne of CO$_2$", cx - 70, 96, anchor="end", size=17)
    for km, V in ((0, 534), (0.5, 7.83), (1, 1.61), (2, 1.46), (3, 1.43)):
        s = 110 * (V / 534) ** (1 / 3)
        yb = y(km) if km else S
        dr.box3d(cx - s / 2, yb - s / 2 if km else yb - s, s, s, 0.6 * s, mix(ACCENT, "#ffffff", 0.25))
        lbl = f"{V:g} m$^3$"
        if km == 0:
            dr.text(lbl, cx, yb - s / 2, color="#ffffff", size=18)
        else:
            dr.text(lbl, cx + s / 2 + 0.5 * s + 10, yb, anchor="start", color="#ffffff", size=16)
    dr.save("co2-storage-depth.svg")


# ==================================================================== L13 ==
VAPOR = lighten(GREEN, 0.35)
LIQUID = darken(GREEN, 0.2)
TWOPH = GREEN
UNIT = "#c9cdd2"


def tp_pipe(dr, pts, width=12, seed=0):
    """Two-phase refrigerant: green pipe with vapor bubbles along it."""
    dr.pipe(pts, TWOPH, width=width)
    pts = np.asarray(pts, float)
    rng = np.random.default_rng(seed)
    for a, b in zip(pts[:-1], pts[1:]):
        L = np.hypot(*(b - a))
        for t in np.arange(8, L - 4, 11):
            p = a + (b - a) * t / L
            dr.circle(p[0] + rng.uniform(-1.5, 1.5), p[1] + rng.uniform(-1.5, 1.5), 1.9, fill="#ffffff", opacity=0.8)


def house(dr, x0, x1, ytop, G, roof_h=130, wall=14):
    """House in cross-section: walls, floor, roof; returns the interior box."""
    dr.rect(x0 + wall, ytop, x1 - x0 - 2 * wall, G - ytop, fill=ACCENT, opacity=0.06)
    for x in (x0, x1 - wall):
        dr.rect(x, ytop, wall, G - ytop, fill=dr.cyl_v(mix(CONCRETE, CERAMIC, 0.4)), stroke=darken(CONCRETE, 0.45), sw=1)
    dr.polygon([(x0 - 26, ytop + 4), ((x0 + x1) / 2, ytop - roof_h), (x1 + 26, ytop + 4)],
               fill=dr.linear([(0, mix(ACCENT, ROCK, 0.6)), (1, darken(mix(ACCENT, ROCK, 0.6), 0.25))], 0, 0, 0, 1),
               stroke=darken(ROCK, 0.45), sw=1.2)
    dr.rect(x0, ytop - 2, x1 - x0, 10, fill=dr.cyl_h(mix(CONCRETE, CERAMIC, 0.4)), stroke=darken(CONCRETE, 0.45), sw=1)
    return x0 + wall, ytop + 8, x1 - wall, G


def heat_pump_house():
    W, H = 1060, 640
    dr = Drawing(W, H, font_size=18)
    G = 560
    dr.rect(0, G, W, 18, fill=dr.linear([(0, SOIL), (1, darken(SOIL, 0.2))], 0, 0, 0, 1))
    dr.line(0, G, W, G, stroke=mix(GREEN, SOIL, 0.35), sw=4, cap="butt")
    ix0, iy0, ix1, _ = house(dr, 100, 560, 250, G)
    dr.line(ix0, 410, ix1, 410, stroke=darken(CONCRETE, 0.3), sw=8, cap="butt")
    # indoor unit and the heat it delivers
    dr.box3d(150, 290, 170, 48, 12, UNIT)
    for x in np.linspace(162, 308, 10):
        dr.line(x, 326, x + 4, 334, stroke=darken(UNIT, 0.3), sw=1.6)
    for k, x in enumerate((180, 235, 290)):
        pts = [(x + 6 * np.sin(t * 2), 344 + 12 * t) for t in np.linspace(0, 4.5, 20)]
        dr.arrow(pts, color=ACCENT, sw=2.4, head=10)
    for k, x in enumerate((200, 300)):
        pts = [(x + 6 * np.sin(t * 2), 424 + 12 * t) for t in np.linspace(0, 4.5, 20)]
        dr.arrow(pts, color=ACCENT, sw=2.4, head=10)
    dr.text("$Q_H$ to the rooms", 330, 470, color=ACCENT, size=19, anchor="start")
    # refrigerant lines through the wall, expansion valve outside
    liq = [(320 + 12, 322), (600, 322), (600, 470), (690, 470)]
    hot = [(320 + 12, 304), (620, 304), (620, 430), (720, 430), (720, 452)]
    dr.pipe(liq, LIQUID, width=10)
    dr.pipe(hot, VAPOR, width=10)
    dr.valve(648, 470, 10)
    # outdoor unit: coil on the side, fan in front, compressor in a cutaway
    ux0, uy0, uw, uh = 690, 440, 210, 120
    ux0 += 0
    dr.box3d(ux0, uy0, uw, uh, 40, mix(STEEL, "#ffffff", 0.2))
    for k in range(12):
        x = ux0 + uw + 3 + k * 2.4
        dr.line(x, uy0 - k * 1.6 + 2, x, uy0 + uh - k * 1.6 - 2, stroke=darken(STEEL, 0.25), sw=1)
    dr.fan(ux0 + 70, uy0 + 60, 44)
    dr.rect(ux0 + 126, uy0 + 16, 72, 92, fill=darken(STEEL, 0.4))
    dr.vessel_v(ux0 + 144, uy0 + 34, 36, 70, color=mix(STEEL, GREEN, 0.15))
    # energy flows
    for y in (470, 520):
        dr.block_arrow((W - 10, y), (ux0 + uw + 34, y), BLUE, shaft=12, head=26, head_len=14)
    dr.text("$Q_C$ from outdoor air", W - 6, 386, anchor="end", color=BLUE)
    dr.block_arrow((ux0 + 162, 330), (ux0 + 162, uy0 - 6), GOLD, shaft=14, head=30, head_len=16)
    dr.text("$W$ from the grid", ux0 + 146, 342, color=GOLD, anchor="end")
    # labels
    dr.text("indoor unit, condenser", 235, 270, size=18)
    dr.text("outdoor unit: evaporator\ncoil, fan, and compressor", ux0 + 80, 612, size=18)
    dr.text("expansion\nvalve", 636, 512, size=18)
    dr.text("refrigerant lines", 466, 288, size=18, color=darken(GREEN, 0.05))
    dr.save("heat-pump-house.svg")


def cv_box(dr, x0, y0, x1, y1):
    dr.rect(x0, y0, x1 - x0, y1 - y0, rx=8, stroke=GRAY, sw=1.8, stroke_dasharray="7 5")


def steady_flow_devices():
    W, H = 900, 660
    dr = Drawing(W, H, font_size=18)
    cells = ((225, 140), (675, 140), (225, 470), (675, 470))
    names = ("compressor", "turbine", "heat exchanger", "throttling valve")
    eqs = ("$w_{\\mathrm{in}} = h_2 - h_1$", "$w_s = h_1 - h_2$", "$q = h_2 - h_1$", "$h_2 = h_1$")
    for k, ((cx, cy), name, eq) in enumerate(zip(cells, names, eqs)):
        col = VAPOR if k < 2 else (LIQUID if k == 3 else GREEN)
        dr.pipe([(cx - 190, cy), (cx - 50, cy)], col, width=14)
        dr.pipe([(cx + 50, cy), (cx + 190, cy)], col if k != 3 else TWOPH, width=14 if k != 1 else 18)
        if k == 3:
            tp_pipe(dr, [(cx + 50, cy), (cx + 190, cy)], width=14)
        dr.chevrons([(cx - 190, cy), (cx - 60, cy)], lighten(col, 0.6), every=40, size=4)
        dr.chevrons([(cx + 60, cy), (cx + 190, cy)], lighten(col, 0.6), every=40, size=4)
        if k == 0:
            dr.compressor(cx - 55, cy, 110, 90)
            dr.rect(cx - 5, cy + 30, 10, 40, fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.45), sw=0.8)
            dr.block_arrow((cx, cy + 118), (cx, cy + 72), GOLD, shaft=12, head=26, head_len=14)
            dr.text("$w_{\\mathrm{in}}$", cx + 18, cy + 104, color=GOLD, anchor="start")
        elif k == 1:
            turbine(dr, cx - 55, cx + 55, cy, h0=40, h1=90)
            dr.rect(cx - 5, cy + 30, 10, 40, fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.45), sw=0.8)
            dr.block_arrow((cx, cy + 72), (cx, cy + 118), GOLD, shaft=12, head=26, head_len=14)
            dr.text("$w_s$", cx + 18, cy + 104, color=GOLD, anchor="start")
        elif k == 2:
            dr.vessel_h(cx - 70, cy - 34, 140, 68)
            dr.pipe([(cx - 70, cy), (cx + 70, cy)], GREEN, width=12)
            for x in np.linspace(cx - 50, cx + 50, 6):
                dr.line(x, cy - 26, x, cy - 10, stroke=darken(STEEL, 0.3), sw=1.5)
            dr.block_arrow((cx, cy - 104), (cx, cy - 38), ACCENT, shaft=12, head=26, head_len=14)
            dr.text("$q$", cx + 18, cy - 80, color=ACCENT, anchor="start")
        else:
            dr.rect(cx - 50, cy - 9, 100, 18, fill=dr.cyl_h(STEEL), stroke=darken(STEEL, 0.45), sw=1)
            dr.valve(cx, cy, 20)
        cv_box(dr, cx - 110, cy - 70 if k != 2 else cy - 60, cx + 110, cy + 70 if k < 2 else cy + 56)
        dr.text("1", cx - 150, cy - 24, size=17)
        dr.text("$h_1$", cx - 150, cy + 28, size=17)
        dr.text("2", cx + 150, cy - 24, size=17)
        dr.text("$h_2$", cx + 150, cy + 28, size=17)
        dr.text(name, cx, cy - 100 if k != 2 else cy - 124, size=19)
        dr.text(eq, cx, cy + 140 if k < 2 else cy + 100, size=19)
    dr.line(450, 20, 450, 600, stroke=GRAY, sw=1, dash="3 5", opacity=0.5)
    dr.line(20, 310, 880, 310, stroke=GRAY, sw=1, dash="3 5", opacity=0.5)
    dr.text("each device at steady state:  $q - w_s = h_2 - h_1$", W / 2, 640, size=18)
    dr.save("steady-flow-devices.svg")


def coil_box(dr, x0, y0, x1, y1):
    dr.rect(x0, y0, x1 - x0, y1 - y0, rx=6, fill=dr.cyl_h(mix(STEEL, "#ffffff", 0.25)), stroke=darken(STEEL, 0.45), sw=1.2)
    for x in np.arange(x0 + 8, x1 - 4, 6):
        dr.line(x, y0 + 4, x, y1 - 4, stroke=darken(STEEL, 0.2), sw=1, opacity=0.7)


def vapor_compression_parts():
    W, H = 900, 660
    dr = Drawing(W, H, font_size=18)
    LX, RX, TY, BY = 150, 740, 130, 500
    cx0, cx1 = 270, 620
    # condenser: vapor in at the top right, three passes, liquid out at the bottom left
    coil_box(dr, cx0, TY - 40, cx1, TY + 40)
    dr.pipe([(cx1 + 2, TY - 22), (cx1 - 90, TY - 22)], VAPOR, width=11)
    tp_pipe(dr, [(cx1 - 90, TY - 22), (cx0 + 20, TY - 22), (cx0 + 20, TY), (cx1 - 20, TY), (cx1 - 20, TY + 22), (cx0 + 110, TY + 22)], width=11, seed=1)
    dr.pipe([(cx0 + 110, TY + 22), (cx0 - 2, TY + 22)], LIQUID, width=11)
    # evaporator: two-phase in at the bottom left, three passes, vapor out at the top right
    coil_box(dr, cx0, BY - 40, cx1, BY + 40)
    tp_pipe(dr, [(cx0 - 2, BY + 22), (cx1 - 20, BY + 22), (cx1 - 20, BY), (cx0 + 20, BY), (cx0 + 20, BY - 22), (cx1 - 110, BY - 22)], width=11, seed=2)
    dr.pipe([(cx1 - 110, BY - 22), (cx1 + 2, BY - 22)], VAPOR, width=11)
    # connecting lines
    dr.pipe([(cx0 - 2, TY + 22), (LX, TY + 22), (LX, 290)], LIQUID, width=12)
    tp_pipe(dr, [(LX, 330), (LX, BY + 22), (cx0 - 2, BY + 22)], width=12, seed=3)
    dr.pipe([(cx1 + 2, BY - 22), (RX, BY - 22), (RX, 380)], VAPOR, width=12)
    dr.pipe([(RX, 260), (RX, TY - 22), (cx1 + 2, TY - 22)], VAPOR, width=12)
    for pts in ([(LX, TY + 22), (LX, 290)], [(LX, 330), (LX, BY + 22)], [(RX, BY - 22), (RX, 380)], [(RX, 260), (RX, TY - 22)]):
        dr.chevrons(pts, "#ffffff", every=50, size=4)
    dr.valve(LX, 310, 16, vertical=True)
    # compressor: hermetic shell with its motor
    dr.vessel_v(RX - 36, 250, 72, 140, color=mix(STEEL, GREEN, 0.12))
    dr.rect(RX + 36, 300, 40, 40, fill=dr.cyl_h(GRAY), stroke=darken(GRAY, 0.4), sw=1, rx=4)
    dr.block_arrow((W - 10, 320), (RX + 80, 320), GOLD, shaft=14, head=30, head_len=16)
    dr.text("$W_{\\mathrm{in}}$", W - 10, 290, color=GOLD, anchor="end", size=20)
    # heat in and out
    for x in (340, 445, 550):
        dr.block_arrow((x, BY + 110), (x, BY + 46), BLUE, shaft=12, head=26, head_len=14)
        dr.block_arrow((x, TY - 46), (x, TY - 110), ACCENT, shaft=12, head=26, head_len=14)
    dr.text("$Q_H$ to the house", 600, 34, color=ACCENT, anchor="start", size=19)
    dr.text("$Q_C$ from the air or ground", 600, 620, color=BLUE, anchor="start", size=19)
    # state numbers
    for n, (x, y) in (("1", (RX + 26, 450)), ("2", (RX + 26, 200)), ("3", (LX - 26, 200)), ("4", (LX - 26, 450))):
        dr.circle(x, y, 15, fill="#ffffff", stroke=GRAY, sw=1.5)
        dr.text(n, x, y, size=18, color="#3c3a37")
    dr.text("condenser", (cx0 + cx1) / 2, TY + 62, size=17)
    dr.text("evaporator", (cx0 + cx1) / 2, BY - 62, size=17)
    dr.text("compressor", RX - 46, 320, anchor="end", size=17)
    dr.text("expansion\nvalve", LX + 28, 310, anchor="start", size=17)
    dr.text("high pressure", 20, 40, anchor="start", size=16, color=GRAY)
    dr.text("low pressure", 20, 620, anchor="start", size=16, color=GRAY)
    # phase legend
    for k, (name, c) in enumerate((("liquid", LIQUID), ("liquid and vapor", TWOPH), ("vapor", VAPOR))):
        x = 250 + k * 120
        if c == TWOPH:
            tp_pipe(dr, [(x, 320), (x + 34, 320)], width=12)
        else:
            dr.pipe([(x, 320), (x + 34, 320)], c, width=12)
        dr.text(name, x + 17, 344, size=15)
    dr.save("vapor-compression-parts.svg")


def ground_source_loop():
    W, H = 900, 700
    dr = Drawing(W, H, font_size=18)
    G = 260
    dr.rect(0, G, W, H - G, fill=dr.linear([(0, SOIL), (0.25, ROCK), (1, darken(ROCK, 0.2))], 0, 0, 0, 1))
    dr.line(0, G, W, G, stroke=mix(GREEN, SOIL, 0.35), sw=4, cap="butt")
    # house with a basement
    ix0, iy0, ix1, _ = house(dr, 80, 380, 140, G, roof_h=90)
    dr.rect(96, G, 268, 100, fill=dr.linear([(0, CONCRETE), (1, darken(CONCRETE, 0.2))], 0, 0, 0, 1),
            stroke=darken(CONCRETE, 0.45), sw=1)
    dr.rect(110, G + 10, 240, 80, fill="#ffffff", opacity=0.12)
    # heat pump in the basement
    dr.box3d(150, G + 30, 90, 56, 12, UNIT)
    dr.text("heat pump", 195, G + 58, size=15, color="#3c3a37")
    for x in (175, 215):
        pts = [(x + 5 * np.sin(t * 2), G - 10 - 12 * t) for t in np.linspace(0, 6, 20)]
        dr.arrow(pts, color=ACCENT, sw=2.4, head=10)
    dr.text("$Q_H$", 250, G - 70, color=ACCENT, size=20, anchor="start")
    dr.block_arrow((60, G + 58), (148, G + 58), GOLD, shaft=12, head=26, head_len=14)
    dr.text("$W$", 60, G + 30, color=GOLD, size=20)
    # closed loop to two boreholes
    SUP, RET = lighten(BLUE, 0.15), mix(BLUE, GREEN, 0.4)
    for k, bx in enumerate((560, 760)):
        dr.rect(bx - 24, G + 70, 48, 610 - G, fill=lighten(CONCRETE, 0.1), opacity=0.55, rx=6)
        dr.pipe([(bx - 9, G + 76), (bx - 9, 660), (bx + 9, 660), (bx + 9, G + 76)], SUP if True else RET, width=8)
        dr.chevrons([(bx - 9, G + 90), (bx - 9, 650)], "#ffffff", every=80, size=4)
        dr.chevrons([(bx + 9, 650), (bx + 9, G + 90)], "#ffffff", every=80, size=4)
        for y in (420, 560):
            dr.block_arrow((bx - 70, y), (bx - 28, y), BLUE, shaft=10, head=22, head_len=12)
            dr.block_arrow((bx + 70, y), (bx + 28, y), BLUE, shaft=10, head=22, head_len=12)
    dr.pipe([(240, G + 54), (751, G + 54), (751, G + 76)], SUP, width=8)
    dr.pipe([(551, G + 54), (551, G + 76)], SUP, width=8)
    dr.pipe([(240, G + 36), (769, G + 36), (769, G + 76)], RET, width=8)
    dr.pipe([(569, G + 36), (569, G + 76)], RET, width=8)
    # labels
    dr.text("closed loop in vertical boreholes", 660, G - 30, size=17)
    dr.text("$Q_C$ from the ground", 660, 700 - 14, color="#ffffff", size=18)
    dr.text("ground near the annual mean\nair temperature all year", 470, 620 - 120, anchor="end", color="#ffffff", size=16)
    dr.text("outdoor air: colder in winter", 620, 60, size=16, color=GRAY)
    dr.save("ground-source-loop.svg")


# ==================================================================== L14 ==
def wavy_arrow(dr, x0, y0, x1, y1, color=ACCENT, sw=2.2, amp=5):
    L = np.hypot(x1 - x0, y1 - y0)
    u = np.array([x1 - x0, y1 - y0]) / L
    n = np.array([-u[1], u[0]])
    pts = [np.array([x0, y0]) + u * L * t + n * amp * np.sin(t * 4 * np.pi) * (1 - t) for t in np.linspace(0, 1, 30)]
    dr.arrow(pts, color=color, sw=sw, head=10)


def irreversibility_sources():
    W, H = 900, 660
    dr = Drawing(W, H, font_size=18)
    # (a) friction
    cx, cy = 225, 150
    dr.rect(40, cy + 40, 370, 26, fill=dr.linear([(0, CONCRETE), (1, darken(CONCRETE, 0.25))], 0, 0, 0, 1))
    teeth = "M40," + str(cy + 40) + "".join(f"L{x + 5},{cy + 34} L{x + 10},{cy + 40}" for x in range(40, 410, 10))
    dr.path(teeth + f"L410,{cy + 66} L40,{cy + 66}Z", fill=darken(CONCRETE, 0.1), stroke=darken(CONCRETE, 0.45), sw=0.8)
    dr.box3d(cx - 60, cy - 30, 120, 64, 22, mix(STEEL, CERAMIC, 0.3))
    dr.block_arrow((cx - 170, cy + 2), (cx - 66, cy + 2), GOLD, shaft=14, head=30, head_len=16)
    dr.text("$W_f$", cx - 140, cy - 26, color=GOLD, size=20)
    for x in (cx - 40, cx, cx + 40):
        wavy_arrow(dr, x, cy + 40, x + 6, cy + 84)
    dr.text("friction", cx, 30, size=20)
    dr.text("$S_{\\mathrm{gen}} = W_f/T$", cx, 272, size=19)
    # (b) heat flow across a temperature difference
    cx = 675
    dr.box3d(500, 110, 100, 90, 22, HOTRES)
    dr.box3d(760, 110, 100, 90, 22, COLDRES)
    dr.text("$T_H$", 550, 155, color="#ffffff", size=22)
    dr.text("$T_C$", 810, 155, color="#ffffff", size=22)
    dr.rect(600, 140, 160, 30, fill=dr.linear([(0, mix(COPPER, ACCENT, 0.35)), (1, mix(COPPER, BLUE, 0.45))]), stroke=darken(COPPER, 0.4), sw=1)
    dr.block_arrow((620, 96), (740, 96), ACCENT, shaft=12, head=26, head_len=14)
    dr.text("$Q$", 680, 72, color=ACCENT, size=20)
    dr.text("heat flow across a\ntemperature difference", cx, 36, size=20)
    dr.text("$S_{\\mathrm{gen}} = Q\\left(\\dfrac{1}{T_C} - \\dfrac{1}{T_H}\\right)$", cx, 262, size=19)
    # (c) throttling
    cx, cy = 225, 450
    dr.rect(40, cy - 40, 370, 80, fill=BLUE, opacity=0.06)
    for y in (cy - 46, cy + 40):
        dr.rect(40, y, 370, 6, fill=dr.cyl_h(STEEL), stroke=darken(STEEL, 0.45), sw=0.8)
    dr.rect(cx - 6, cy - 40, 12, 30, fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.45), sw=0.8)
    dr.rect(cx - 6, cy + 10, 12, 30, fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.45), sw=0.8)
    for p in dr.scatter_points(44, cy - 38, cx - 10, cy + 38, 16, 8.5, seed=4):
        dr.molecule(*p, 5.5, BLUE)
    for p in dr.scatter_points(cx + 10, cy - 38, 406, cy + 38, 6, 12, seed=5):
        dr.molecule(*p, 5.5, BLUE)
    dr.arrow([(cx - 30, cy), (cx + 40, cy)], color=GRAY, sw=2.2, head=10)
    dr.text("$P_1$", 80, cy - 66, size=19)
    dr.text("$P_2 < P_1$", 370, cy - 66, size=19)
    dr.text("throttling", cx, 340, size=20)
    dr.text("$S_{\\mathrm{gen}} = R\\ln(P_1/P_2)$ per mole", cx, 560, size=19)
    # (d) mixing
    cx = 675
    dr.rect(500, cy - 60, 350, 120, fill=BLUE, opacity=0.05, stroke=darken(STEEL, 0.3), sw=5)
    dr.line(cx, cy - 56, cx, cy + 56, stroke=GRAY, sw=1.4, dash="5 5", opacity=0.7)
    rng = np.random.default_rng(3)
    pts = dr.scatter_points(506, cy - 54, 844, cy + 54, 22, 9, seed=8)
    for k, p in enumerate(pts):
        left = p[0] < cx
        red = (rng.random() < (0.75 if left else 0.25))
        dr.molecule(*p, 6.5, ACCENT if red else BLUE)
    dr.text("partition removed", cx, cy + 82, size=16, color=GRAY)
    dr.text("mixing", cx, 340, size=20)
    dr.text("$S_{\\mathrm{gen}} = \\Delta S_{\\mathrm{mix}}$", cx, 560, size=19)
    dr.line(450, 20, 450, 600, stroke=GRAY, sw=1, dash="3 5", opacity=0.5)
    dr.line(20, 310, 880, 310, stroke=GRAY, sw=1, dash="3 5", opacity=0.5)
    dr.text("lost work $= T_0 S_{\\mathrm{gen}}$ in each case", W / 2, 630, size=18)
    dr.save("irreversibility-sources.svg")


def hx_block(dr, x, y, w, h, label):
    dr.rect(x, y, w, h, rx=4, fill=dr.cyl_h(mix(COPPER, STEEL, 0.4)), stroke=darken(COPPER, 0.45), sw=1)
    for xx in np.arange(x + 8, x + w - 4, 8):
        dr.line(xx, y + 3, xx, y + h - 3, stroke=darken(COPPER, 0.35), sw=1.2)
    dr.text(label, x + w + 14, y + h / 2, anchor="start", size=18)


def endoreversible_engine():
    W, H = 900, 640
    dr = Drawing(W, H, font_size=18)
    reservoir(dr, 80, 30, 300, 70, HOTRES, "hot reservoir at $T_H$")
    hx_block(dr, 150, 150, 160, 34, "heat exchanger, $K_H$\n$\\dot{Q}_H = K_H(T_H - T_1)$")
    fx, fy, R = engine_icon(dr, 220, 320, 1.0)
    hx_block(dr, 150, 450, 160, 34, "heat exchanger, $K_C$\n$\\dot{Q}_C = K_C(T_2 - T_C)$")
    reservoir(dr, 80, 540, 300, 70, COLDRES, "cold reservoir at $T_C$")
    dr.block_arrow((230, 104), (230, 146), ACCENT, shaft=18, head=36, head_len=16)
    dr.block_arrow((230, 188), (230, 262), ACCENT, shaft=18, head=36, head_len=18)
    dr.text("$\\dot{Q}_H$", 200, 230, color=ACCENT, size=21, anchor="end")
    dr.block_arrow((230, 376), (230, 446), QC, shaft=14, head=30, head_len=16)
    dr.block_arrow((230, 488), (230, 536), QC, shaft=14, head=30, head_len=16)
    dr.text("$\\dot{Q}_C$", 200, 410, color=QC, size=21, anchor="end")
    dr.block_arrow((fx + R + 4, fy), (fx + R + 80, fy), GOLD, shaft=14, head=32, head_len=18)
    dr.text("$\\dot{W}$", fx + R + 92, fy, color=GOLD, size=21, anchor="start")
    dr.text("reversible cycle\nbetween $T_1$ and $T_2$", 6, 320, anchor="start", size=15)
    # temperature ladder
    ax = 640
    levels = (("$T_H$", 80, HOTRES), ("$T_1$", 200, mix(HOTRES, GRAY, 0.4)), ("$T_2$", 430, mix(COLDRES, GRAY, 0.4)), ("$T_C$", 560, COLDRES))
    dr.arrow([(ax, 600), (ax, 40)], color=GRAY, sw=1.6, head=10)
    dr.text("$T$", ax - 16, 44, size=19, anchor="end")
    for name, y, c in levels:
        dr.line(ax - 6, y, ax + 180, y, stroke=c, sw=3)
        dr.text(name, ax - 14, y, anchor="end", size=19)
    dr.rect(ax + 40, 80, 60, 120, fill=ACCENT, opacity=0.18)
    dr.rect(ax + 40, 430, 60, 130, fill=BLUE, opacity=0.18)
    dr.rect(ax + 110, 200, 60, 230, fill=GRAY, opacity=0.12, stroke=GRAY, sw=1, stroke_dasharray="4 3")
    dr.text("drop across\nthe hot\nexchanger", ax + 70, 140, size=15)
    dr.text("drop across\nthe cold\nexchanger", ax + 70, 495, size=15)
    dr.text("reversible\ncycle", ax + 140, 315, size=15)
    dr.save("endoreversible-engine.svg")


def ground_bands(dr, W, G, H, cap=(380, 450), res_bot=600, seed=0):
    """Soil, overburden, cap rock, reservoir, and hot rock between shared boundaries."""
    lines = [np.array([[0, G], [W, G]]), wavy(0, W, G + 34, 4, seed + 1), wavy(0, W, cap[0], 8, seed + 2),
             wavy(0, W, cap[1], 8, seed + 3), wavy(0, W, res_bot, 10, seed + 4), np.array([[0, H], [W, H]])]
    fills = [dr.linear([(0, lighten(SOIL, 0.08)), (1, darken(SOIL, 0.08))], 0, 0, 0, 1),
             dr.linear([(0, ROCK), (1, darken(ROCK, 0.12))], 0, 0, 0, 1),
             dr.linear([(0, CAPROCK), (1, darken(CAPROCK, 0.15))], 0, 0, 0, 1),
             dr.linear([(0, mix(ROCK, ACCENT, 0.22)), (1, mix(ROCK, ACCENT, 0.42))], 0, 0, 0, 1),
             dr.linear([(0, mix(ROCK, HOT_ROCK, 0.6)), (1, mix(HOT_ROCK, "#e07a2a", 0.5))], 0, 0, 0, 1)]
    for k in range(5):
        band(dr, lines[k], lines[k + 1], fills[k])
    rng = np.random.default_rng(seed + 7)
    for _ in range(120):
        dr.circle(rng.uniform(5, W - 5), rng.uniform(cap[1] + 8, res_bot - 8), rng.uniform(1.3, 2.5),
                  fill=lighten(mix(ROCK, ACCENT, 0.3), 0.35), opacity=0.7)
    dr.line(0, G, W, G, stroke=mix(GREEN, SOIL, 0.35), sw=4, cap="butt")


def hydrothermal_reservoir():
    W, H = 1000, 720
    dr = Drawing(W, H, font_size=19)
    G = 200
    ground_bands(dr, W, G, H, cap=(380, 450), res_bot=640, seed=10)
    # magma body at depth
    dr.ellipse(500, 735, 260, 90, fill=dr.radial([(0, "#ffd08a"), (0.5, "#f08a3c"), (1, HOT_ROCK, 0.0)], cx=0.5, cy=0.3, r=0.6))
    for x in np.linspace(330, 670, 6):
        pts = [(x + 6 * np.sin(t), 700 - 14 * t) for t in np.linspace(0, 3.6, 12)]
        dr.arrow(pts, color=mix("#f0a050", "#ffffff", 0.2), sw=2.0, head=9)
    # faults carrying rain water down
    for (xa, xb) in ((120, 250), (900, 780)):
        dr.line(xa, G + 2, xb, 600, stroke=darken(ROCK, 0.45), sw=2.2, dash="8 5")
        for t in (0.25, 0.55):
            x0, y0 = xa + (xb - xa) * t, G + (600 - G) * t
            x1, y1 = xa + (xb - xa) * (t + 0.18), G + (600 - G) * (t + 0.18)
            dr.arrow([(x0 + (12 if xa < xb else -12), y0), (x1 + (12 if xa < xb else -12), y1)], color=lighten(BLUE, 0.2), sw=2.6, head=11)
    # cloud and rain
    for (cx, cy, rx, ry) in ((120, 70, 60, 26), (170, 56, 54, 30), (220, 74, 50, 24)):
        dr.ellipse(cx, cy, rx, ry, fill="#c9cdd2", opacity=0.75)
    for x in np.linspace(90, 250, 9):
        dr.line(x, 104, x - 10, 140, stroke=lighten(BLUE, 0.15), sw=1.8)
    # convection in the reservoir: rising over the heat source, sinking at the sides
    for sg in (-1, 1):
        cx, rx, ry, cy = 500 + sg * 200, 175, 50, 530
        u = np.linspace(0.06, 0.94, 30) * np.pi
        top = [(cx - sg * rx * np.cos(f), cy - ry * np.sin(f)) for f in u]
        bot = [(cx + sg * rx * np.cos(f), cy + ry * np.sin(f)) for f in u]
        dr.arrow(top, color="#ffe2c8", sw=2.4, head=11)
        dr.arrow(bot, color=lighten(BLUE, 0.35), sw=2.4, head=11)
    # wells and the plant
    for x, c in ((360, ACCENT), (660, mix(ACCENT, BLUE, 0.45))):
        dr.pipe([(x, G - 30), (x, 560)], c, width=14)
        for y in np.arange(470, 560, 12):
            dr.line(x - 10, y, x - 7, y, stroke="#ffffff", sw=1.5, opacity=0.8)
            dr.line(x + 7, y, x + 10, y, stroke="#ffffff", sw=1.5, opacity=0.8)
    dr.chevrons([(360, 556), (360, G)], lighten(ACCENT, 0.6), every=70, size=5)
    dr.chevrons([(660, G), (660, 556)], lighten(BLUE, 0.6), every=70, size=5)
    dr.box3d(450, G - 70, 120, 70, 22, mix(CONCRETE, GRAY, 0.2))
    dr.pipe([(360, G - 30), (450, G - 30)], ACCENT, width=10)
    dr.pipe([(570, G - 30), (660, G - 30)], mix(ACCENT, BLUE, 0.45), width=10)
    # hot spring
    dr.ellipse(860, G + 2, 46, 8, fill=lighten(BLUE, 0.25))
    for k, (dx, dy, r) in enumerate(((0, -20, 12), (10, -40, 16), (-6, -64, 20))):
        dr.ellipse(860 + dx, G + dy, r * 1.4, r, fill="#d8dadc", opacity=0.5)
    # labels
    dr.text("rain", 258, 96, anchor="start")
    dr.text("recharge\nalong faults", 70, 300, color="#ffffff", size=17)
    dr.text("cap rock", 500, 416, color="#ffffff")
    dr.text("hydrothermal reservoir, 150 to 350 °C", 500, 618, color="#ffffff", size=18)
    dr.text("hot rock", 840, 680, color="#ffffff")
    dr.text("production\nwell", 348, G - 50, anchor="end", size=17)
    dr.text("injection\nwell", 672, G - 50, anchor="start", size=17)
    dr.text("power plant", 510, G - 108, size=17)
    dr.text("hot spring", 860, G - 100, size=17)
    dx = 966
    dr.line(dx, G + 6, dx, 600, stroke="#ffffff", sw=1.4, opacity=0.85)
    for y in (G + 6, 600):
        dr.line(dx - 6, y, dx + 6, y, stroke="#ffffff", sw=1.4, opacity=0.85)
    dr.text("1 to 3 km", dx - 14, 470, color="#ffffff", size=17, rotate=-90)
    dr.save("hydrothermal-reservoir.svg")


def acc(dr, x0, x1, top, bot):
    """Air-cooled condenser: two finned coil banks in an A, fans underneath."""
    xm = (x0 + x1) / 2
    for xa in (x0, x1):
        dr.polygon([(xm - 6 if xa < xm else xm + 6, top), (xm + 6 if xa < xm else xm - 6, top), (xa + (16 if xa < xm else -16), bot), (xa, bot)],
                   fill=dr.hatch(darken(STEEL, 0.3), spacing=5, width=1, angle=90 if xa < xm else 90, bg=lighten(STEEL, 0.15)),
                   stroke=darken(STEEL, 0.45), sw=1)
    dr.rect(x0 - 10, bot, x1 - x0 + 20, 26, fill=dr.cyl_h(CONCRETE), stroke=darken(CONCRETE, 0.45), sw=1)
    for fx in (x0 + (x1 - x0) * 0.3, x0 + (x1 - x0) * 0.7):
        dr.ellipse(fx, bot + 13, 28, 8, fill=darken(STEEL, 0.4), stroke=darken(STEEL, 0.55), sw=1)


def geothermal_binary_plant():
    W, H = 1000, 720
    dr = Drawing(W, H, font_size=19)
    G = 340
    PW, IW = 90, 930
    ground_bands(dr, W, G, H, cap=(480, 540), res_bot=670, seed=20)
    REINJ = mix(ACCENT, BLUE, 0.45)
    WF = GREEN
    for x, c in ((PW, ACCENT), (IW, REINJ)):
        dr.pipe([(x, G - 40), (x, 650)], c, width=16)
        for y in np.arange(560, 650, 12):
            dr.line(x - 12, y, x - 8, y, stroke="#ffffff", sw=1.5, opacity=0.8)
            dr.line(x + 8, y, x + 12, y, stroke="#ffffff", sw=1.5, opacity=0.8)
    dr.chevrons([(PW, 640), (PW, G)], lighten(ACCENT, 0.6), every=70, size=5)
    dr.chevrons([(IW, G), (IW, 640)], lighten(REINJ, 0.6), every=70, size=5)
    # brine through the vaporizer and back underground
    VX0, VX1, VY0, VY1 = 220, 400, 226, 286
    flow(dr, [(PW + 10, G - 30), (150, G - 30), (150, 244), (VX0 + 2, 244)], ACCENT, width=12)
    flow(dr, [(VX0 + 2, 270), (186, 270), (186, G + 22), (IW, G + 22), (IW, G + 4)], REINJ, width=11, every=80)
    # working fluid loop
    tx0, tx1, ty = 470, 570, 150
    flow(dr, [(330, VY0 + 2), (330, ty), (tx0 + 2, ty)], lighten(WF, 0.3), width=13)
    flow(dr, [(tx1 - 26, ty + 40), (tx1 - 26, 236), (712, 236), (712, 96), (812, 96), (812, 108)], lighten(WF, 0.3), width=14, every=60)
    flow(dr, [(742, 278), (742, 300), (882, 300), (882, 278)], darken(WF, 0.15), width=10, every=40)
    flow(dr, [(812, 300), (812, 318), (636, 318)], darken(WF, 0.15), width=10, every=50)
    flow(dr, [(604, 318), (450, 318), (450, 270), (VX1 - 2, 270)], darken(WF, 0.15), width=10, every=50)
    dr.pump(620, 318, 15)
    dr.vessel_h(VX0, VY0, VX1 - VX0, VY1 - VY0)
    dr.polyline([(VX0 + 10, 244), (VX1 - 30, 244), (VX1 - 30, 270), (VX0 + 10, 270)], stroke=ACCENT, sw=4)
    turbine(dr, tx0, tx1, ty, h0=44, h1=92)
    dr.rect(tx1, ty - 5, 36, 10, fill=dr.cyl_h(darken(STEEL, 0.1)), stroke=darken(STEEL, 0.5), sw=0.8)
    generator(dr, tx1 + 36, ty, w=80, h=80)
    dr.block_arrow((tx1 + 76, ty - 44), (tx1 + 76, 40), GOLD, shaft=14, head=30, head_len=18)
    dr.text("$W$", tx1 + 98, 56, color=GOLD, size=22, anchor="start")
    acc(dr, 742, 882, 108, 252)
    for x in (770, 812, 854):
        dr.arrow([(x, 112), (x, 62)], color=lighten(BLUE, 0.3), sw=2.2, head=10)
    dr.text("air", 900, 70, anchor="start", size=17, color=lighten(BLUE, 0.1))
    # labels
    dr.text("production\nwell", PW, 176, size=17)
    dr.text("injection\nwell", IW, 176, size=17)
    dr.text("heat exchanger", (VX0 + VX1) / 2, 306, size=17)
    dr.text("turbine", (tx0 + tx1) / 2, ty - 66, size=17)
    dr.text("generator", tx1 + 76, 214, size=17)
    dr.text("air-cooled condenser", 812, 30, size=17)
    dr.text("pump", 620, 274, size=17)
    dr.text("working fluid,\nclosed loop", 410, 120, size=17, color=darken(WF, 0.05), anchor="end")
    dr.text("brine", 140, 226, size=17, color=ACCENT, anchor="end")
    dr.text("cap rock", 500, 510, color="#ffffff", size=18)
    dr.text("hydrothermal reservoir", 500, 604, color="#ffffff", size=18)
    dr.save("geothermal-binary-plant.svg")


BASALT = "#55524f"
CALCITE = "#efe6d2"


def carbfix():
    W, H = 1000, 720
    dr = Drawing(W, H, font_size=19)
    G = 300
    lines = [np.array([[0, G], [W, G]]), wavy(0, W, G + 40, 4, 31), wavy(0, W, H, 4, 32)]
    band(dr, lines[0], lines[1], dr.linear([(0, lighten(SOIL, 0.05)), (1, darken(SOIL, 0.1))], 0, 0, 0, 1))
    band(dr, lines[1], lines[2], dr.linear([(0, BASALT), (1, darken(BASALT, 0.25))], 0, 0, 0, 1))
    rng = np.random.default_rng(5)
    for _ in range(260):
        dr.circle(rng.uniform(4, W - 4), rng.uniform(G + 46, H - 4), rng.uniform(1.5, 4), fill=darken(BASALT, 0.35), opacity=0.8)
    for _ in range(16):
        x, y = rng.uniform(20, W - 20), rng.uniform(G + 60, H - 40)
        pts = [(x, y)]
        for _ in range(4):
            x += rng.uniform(-30, 30)
            y += rng.uniform(8, 22)
            pts.append((x, y))
        dr.polyline(pts, stroke=darken(BASALT, 0.45), sw=1.4)
    dr.line(0, G, W, G, stroke=mix(GREEN, SOIL, 0.35), sw=4, cap="butt")
    # plant, gas line, dissolution tower, injection well
    dr.box3d(50, G - 100, 170, 100, 26, mix(CONCRETE, GRAY, 0.2))
    dr.text("geothermal\npower plant", 135, G - 50, color="#ffffff", size=17)
    GAS = mix(ACCENT, GOLD, 0.4)
    MIXW = mix(BLUE, ACCENT, 0.3)
    flow(dr, [(220, G - 70), (330, G - 70), (330, G - 170), (360, G - 170)], GAS, width=12, every=50)
    flow(dr, [(270, 20), (270, 60), (400, 60), (400, 74)], lighten(BLUE, 0.15), width=10, every=50)
    dr.vessel_v(360, G - 220, 80, 210)
    for k in range(8):
        dr.circle(380 + (k * 9) % 40, G - 196 + (k * 13) % 50, 2.2, fill=lighten(BLUE, 0.2))
    flow(dr, [(400, G - 12), (400, G - 30), (560, G - 30), (560, 560)], MIXW, width=14, every=60)
    dr.rect(542, G - 50, 36, 50, fill=dr.cyl_v(STEEL), stroke=darken(STEEL, 0.45), sw=1)
    plume = f"M548,470 C470,470 430,520 450,580 C470,640 650,650 680,590 C700,540 640,470 572,470 Z"
    dr.path(plume, fill=MIXW, opacity=0.4, stroke=MIXW, sw=1)
    # inset: carbonate minerals growing in a pore of the basalt
    icx, icy, R = 820, 520, 130
    for s in (-1, 1):
        dr.line(640, 560, icx - R * 0.95, icy + s * R * 0.3, stroke="#ffffff", sw=1, opacity=0.6)
    clip = dr.clip(f'<circle cx="{icx}" cy="{icy}" r="{R}"/>')
    dr.open_group(clip_path=clip)
    dr.rect(icx - R, icy - R, 2 * R, 2 * R, fill=lighten(MIXW, 0.35))
    for side in (-1, 1):
        xs = np.linspace(icx - R - 10, icx + R + 10, 10)
        wall = [(x, icy + side * (52 + 8 * np.sin(x / 19 + side))) for x in xs]
        far = [(icx + R + 10, icy + side * (R + 20)), (icx - R - 10, icy + side * (R + 20))]
        d = smooth_open_d(wall) + "".join(f"L{p[0]:.1f},{p[1]:.1f}" for p in far) + "Z"
        dr.path(d, fill=dr.linear([(0, lighten(BASALT, 0.15)), (1, darken(BASALT, 0.2))], 0, 0, 0, 1), stroke=darken(BASALT, 0.4), sw=1)
        for k, (x, y) in enumerate(wall[1:-1]):
            if k % 3 == 2:
                continue
            s = 9 + 4 * (k % 2)
            yy = y - side * s * 0.6
            dr.polygon([(x - s, yy), (x - s * 0.3, yy - side * s * 0.9), (x + s, yy - side * s * 0.4), (x + s * 0.3, yy + side * s * 0.4)],
                       fill=dr.linear([(0, "#ffffff"), (1, CALCITE)], 0, 0, 1, 1), stroke=darken(CALCITE, 0.35), sw=0.8)
    for k, p in enumerate(((icx - 50, icy - 4), (icx + 10, icy + 10), (icx + 60, icy - 8))):
        dr.triatomic(*p, 6, ACCENT, center=darken(GRAY, 0.25), angle=0.4 * k)
    dr.close_group()
    dr.circle(icx, icy, R, stroke="#ffffff", sw=1.8)
    # labels
    dr.text("CO$_2$ and H$_2$S", 140, G - 138, size=17, color=darken(GAS, 0.05))
    dr.text("water", 290, 36, anchor="start", size=17, color=lighten(BLUE, 0.05))
    dr.text("gases dissolved\nin water", 456, G - 160, anchor="start", size=17)
    dr.text("injection well", 584, G + 70, anchor="start", size=17, color="#ffffff")
    dr.text("basalt", 120, 520, color="#ffffff")
    dr.text("carbonate minerals grow\nin the pores of the basalt", icx, icy - R - 40, size=17, color="#ffffff")
    dr.text("most of the injected CO$_2$ was mineralized within two years", W / 2, H - 20, color="#ffffff", size=17)
    dr.save("carbfix.svg")


DRAWINGS = {
    "heat-engine": heat_engine,
    "steam-power-plant": steam_power_plant,
    "carnot-steps": carnot_steps,
    "kelvin-clausius": kelvin_clausius,
    "boiling-cylinder": boiling_cylinder,
    "vdw-molecules": vdw_molecules,
    "co2-storage-depth": co2_storage_depth,
    "heat-pump-house": heat_pump_house,
    "steady-flow-devices": steady_flow_devices,
    "vapor-compression-parts": vapor_compression_parts,
    "ground-source-loop": ground_source_loop,
    "irreversibility-sources": irreversibility_sources,
    "endoreversible-engine": endoreversible_engine,
    "hydrothermal-reservoir": hydrothermal_reservoir,
    "geothermal-binary-plant": geothermal_binary_plant,
    "carbfix": carbfix,
    "geothermal-flash-plant": geothermal_flash_plant,
}

if __name__ == "__main__":
    for name in sys.argv[1:] or DRAWINGS:
        DRAWINGS[name]()
