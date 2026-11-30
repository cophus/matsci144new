"""Module 3 schematics (geothermal energy and heat engines).

    /Users/cophus/repos/quantem/.venv/bin/python scripts/schematics/make_heat_engines.py [name ...]

With no names, draws all of them.
"""
import sys

import numpy as np

from schemstyle import (ACCENT, BLUE, CAPROCK, CONCRETE, GOLD, GRAY, GREEN,
                        HOT_ROCK, ROCK, SOIL, STEEL, Drawing, darken, lighten,
                        mix, smooth_open_d)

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


DRAWINGS = {
    "geothermal-flash-plant": geothermal_flash_plant,
}

if __name__ == "__main__":
    for name in sys.argv[1:] or DRAWINGS:
        DRAWINGS[name]()
