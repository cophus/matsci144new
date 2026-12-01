"""Shared drawing kit for the MATSCI 144 schematics.

Each make_*.py script builds a Drawing, adds shapes and labels, and calls
save(), which writes the same SVG to the reader (assets/schematics/) and to the
teaching site (images/schematics/). Teaching-only drawings pass
teaching_only=True.

Labels are converted to outline paths in the plots' font (matplotlib's
sans-serif with mathtext), so they match the figures and look the same in every
browser. The palette starts from scripts/figures/figstyle.py. Fills stay
mid-tone so every drawing reads on the light theme (#ffffff) and the dark theme
(#1c1917); the background is left transparent.

Run any make_*.py with /Users/cophus/repos/quantem/.venv/bin/python.
"""
import sys
from pathlib import Path

import numpy as np
from matplotlib.font_manager import FontProperties
from matplotlib.path import Path as MPath
from matplotlib.textpath import TextPath

HERE = Path(__file__).resolve().parent
READER = HERE.parents[1]
TEACHING = READER.parent / "matsci144teaching"
OUT_READER = READER / "assets" / "schematics"
OUT_TEACHING = TEACHING / "images" / "schematics"

sys.path.insert(0, str(READER / "scripts" / "figures"))
import figstyle  # noqa: E402

figstyle.apply()

# ---------------------------------------------------------------- palette --
ACCENT = figstyle.ACCENT   # hot, H+, Li+, brine
BLUE = figstyle.BLUE       # cold, water, condensate
GOLD = figstyle.GOLD       # electrons, work, steam
GREEN = figstyle.GREEN     # working fluids
GRAY = figstyle.GRAY       # leader lines, outlines
TEXT = figstyle.TEXT       # labels

# Materials, all mid-tone.
STEEL = "#8d97a3"
ALUMINUM = "#a9b1ba"
COPPER = "#c07a4c"
GRAPHITE = "#62666e"
CERAMIC = "#b9a98f"
ROCK = "#8f7660"
CAPROCK = "#7f7b77"
SOIL = "#9a8366"
HOT_ROCK = "#b4502f"
INSULATION = "#c9a86a"
CONCRETE = "#9c9a95"
PLASTIC = "#a3a7ad"
ELECTROLYTE = "#d9b45a"


def _rgb(c):
    c = c.lstrip("#")
    return np.array([int(c[i:i + 2], 16) for i in (0, 2, 4)], float)


def _hex(v):
    v = np.clip(np.round(v), 0, 255).astype(int)
    return "#{:02x}{:02x}{:02x}".format(*v)


def mix(c1, c2, t):
    """Blend color c1 toward c2 by fraction t."""
    return _hex((1 - t) * _rgb(c1) + t * _rgb(c2))


def lighten(c, t):
    return mix(c, "#ffffff", t)


def darken(c, t):
    return mix(c, "#000000", t)


def _f(x):
    """Compact number formatting for SVG coordinates."""
    s = f"{x:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def _attrs(**kw):
    out = []
    for k, v in kw.items():
        if v is None:
            continue
        out.append(f'{k.rstrip("_").replace("_", "-")}="{v}"')
    return " ".join(out)


# ------------------------------------------------------------- the canvas --
class Drawing:
    def __init__(self, width, height, font_size=16):
        self.w, self.h = width, height
        self.fs = font_size
        self.defs = []
        self.items = []
        self._n = 0
        self._cache = {}

    # -- low level
    def add(self, s):
        self.items.append(s)

    def _id(self, base):
        self._n += 1
        return f"{base}{self._n}"

    def open_group(self, **kw):
        self.add(f"<g {_attrs(**kw)}>")

    def close_group(self):
        self.add("</g>")

    # -- paint servers
    def linear(self, stops, x1=0, y1=0, x2=1, y2=0, units="objectBoundingBox"):
        """Linear gradient; stops is a list of (offset, color[, opacity])."""
        key = ("lg", tuple(map(tuple, stops)), x1, y1, x2, y2, units)
        if key in self._cache:
            return self._cache[key]
        gid = self._id("lg")
        self._cache[key] = f"url(#{gid})"
        s = "".join(
            f'<stop offset="{_f(st[0])}" stop-color="{st[1]}"'
            + (f' stop-opacity="{_f(st[2])}"' if len(st) > 2 else "")
            + "/>"
            for st in stops
        )
        self.defs.append(
            f'<linearGradient id="{gid}" gradientUnits="{units}" '
            f'x1="{_f(x1)}" y1="{_f(y1)}" x2="{_f(x2)}" y2="{_f(y2)}">{s}</linearGradient>'
        )
        return f"url(#{gid})"

    def radial(self, stops, cx=0.38, cy=0.35, r=0.75, fx=None, fy=None):
        key = ("rg", tuple(map(tuple, stops)), cx, cy, r, fx, fy)
        if key in self._cache:
            return self._cache[key]
        gid = self._id("rg")
        self._cache[key] = f"url(#{gid})"
        s = "".join(
            f'<stop offset="{_f(st[0])}" stop-color="{st[1]}"'
            + (f' stop-opacity="{_f(st[2])}"' if len(st) > 2 else "")
            + "/>"
            for st in stops
        )
        fxy = ""
        if fx is not None:
            fxy = f' fx="{_f(fx)}" fy="{_f(fy)}"'
        self.defs.append(
            f'<radialGradient id="{gid}" cx="{_f(cx)}" cy="{_f(cy)}" r="{_f(r)}"{fxy}>{s}</radialGradient>'
        )
        return f"url(#{gid})"

    def cyl_v(self, c):
        """Shading across a vertical cylinder (vessel, well, tank)."""
        return self.linear([(0, darken(c, 0.30)), (0.28, lighten(c, 0.28)),
                            (0.55, c), (1, darken(c, 0.38))])

    def cyl_h(self, c):
        """Shading across a horizontal cylinder (drum, shell, pipe run)."""
        return self.linear([(0, darken(c, 0.30)), (0.28, lighten(c, 0.28)),
                            (0.55, c), (1, darken(c, 0.38))], 0, 0, 0, 1)

    def sphere(self, c):
        return self.radial([(0, lighten(c, 0.55)), (0.45, c), (1, darken(c, 0.35))],
                           cx=0.5, cy=0.5, r=0.6, fx=0.36, fy=0.32)

    def hatch(self, color, spacing=7, width=1.2, angle=45, bg=None, opacity=1):
        pid = self._id("ht")
        bgrect = f'<rect width="{spacing}" height="{spacing}" fill="{bg}"/>' if bg else ""
        self.defs.append(
            f'<pattern id="{pid}" patternUnits="userSpaceOnUse" width="{spacing}" '
            f'height="{spacing}" patternTransform="rotate({angle})">{bgrect}'
            f'<line x1="0" y1="0" x2="0" y2="{spacing}" stroke="{color}" '
            f'stroke-width="{width}" stroke-opacity="{opacity}"/></pattern>'
        )
        return f"url(#{pid})"

    def clip(self, inner_svg):
        cid = self._id("cp")
        self.defs.append(f'<clipPath id="{cid}">{inner_svg}</clipPath>')
        return f"url(#{cid})"

    # -- shapes
    def rect(self, x, y, w, h, fill="none", stroke=None, sw=1.2, rx=0, **kw):
        self.add(f'<rect {_attrs(x=_f(x), y=_f(y), width=_f(w), height=_f(h), rx=_f(rx) if rx else None, fill=fill, stroke=stroke, stroke_width=_f(sw) if stroke else None, **kw)}/>')

    def circle(self, cx, cy, r, fill="none", stroke=None, sw=1.2, **kw):
        self.add(f'<circle {_attrs(cx=_f(cx), cy=_f(cy), r=_f(r), fill=fill, stroke=stroke, stroke_width=_f(sw) if stroke else None, **kw)}/>')

    def ellipse(self, cx, cy, rx, ry, fill="none", stroke=None, sw=1.2, **kw):
        self.add(f'<ellipse {_attrs(cx=_f(cx), cy=_f(cy), rx=_f(rx), ry=_f(ry), fill=fill, stroke=stroke, stroke_width=_f(sw) if stroke else None, **kw)}/>')

    def path(self, d, fill="none", stroke=None, sw=1.2, **kw):
        self.add(f'<path {_attrs(d=d, fill=fill, stroke=stroke, stroke_width=_f(sw) if stroke else None, **kw)}/>')

    def polygon(self, pts, fill="none", stroke=None, sw=1.2, **kw):
        p = " ".join(f"{_f(x)},{_f(y)}" for x, y in pts)
        self.add(f'<polygon {_attrs(points=p, fill=fill, stroke=stroke, stroke_width=_f(sw) if stroke else None, stroke_linejoin="round", **kw)}/>')

    def line(self, x1, y1, x2, y2, stroke=GRAY, sw=1.2, dash=None, cap="round", **kw):
        self.add(f'<line {_attrs(x1=_f(x1), y1=_f(y1), x2=_f(x2), y2=_f(y2), stroke=stroke, stroke_width=_f(sw), stroke_dasharray=dash, stroke_linecap=cap, **kw)}/>')

    def polyline(self, pts, stroke=GRAY, sw=1.2, dash=None, fill="none", **kw):
        p = " ".join(f"{_f(x)},{_f(y)}" for x, y in pts)
        self.add(f'<polyline {_attrs(points=p, fill=fill, stroke=stroke, stroke_width=_f(sw), stroke_dasharray=dash, stroke_linecap="round", stroke_linejoin="round", **kw)}/>')

    # -- composite parts
    def pipe(self, pts, color, width=10, opacity=None):
        """A tube along a polyline: dark rim, body, and a highlight."""
        p = " ".join(f"{_f(x)},{_f(y)}" for x, y in pts)
        common = 'fill="none" stroke-linecap="butt" stroke-linejoin="round"'
        op = f' opacity="{opacity}"' if opacity else ""
        self.add(f'<g{op}>'
                 f'<polyline points="{p}" {common} stroke="{darken(color, 0.35)}" stroke-width="{_f(width)}"/>'
                 f'<polyline points="{p}" {common} stroke="{color}" stroke-width="{_f(width - 3)}"/>'
                 f'<polyline points="{p}" {common} stroke="{lighten(color, 0.45)}" stroke-width="{_f(max(width * 0.22, 1.2))}" stroke-opacity="0.75"/>'
                 '</g>')

    def chevrons(self, pts, color, every=60, size=5, offset=0.5):
        """Flow-direction chevrons along a polyline."""
        pts = np.asarray(pts, float)
        seg = np.diff(pts, axis=0)
        lens = np.hypot(seg[:, 0], seg[:, 1])
        total = lens.sum()
        s = every * offset
        while s < total:
            i = np.searchsorted(np.cumsum(lens), s)
            i = min(i, len(lens) - 1)
            s0 = s - (np.cumsum(lens)[i] - lens[i])
            u = seg[i] / lens[i]
            c = pts[i] + u * s0
            n = np.array([-u[1], u[0]])
            a = c - u * size + n * size
            b = c - u * size - n * size
            tip = c + u * size * 0.4
            self.polyline([a, tip, b], stroke=color, sw=2.0)
            s += every

    def arrow(self, pts, color=GRAY, sw=2.0, head=10, head_w=None, dash=None, opacity=None):
        """Thin arrow along a polyline with a filled head at the end."""
        pts = [np.asarray(p, float) for p in pts]
        head_w = head_w or head * 0.8
        u = pts[-1] - pts[-2]
        u = u / np.hypot(*u)
        n = np.array([-u[1], u[0]])
        tip = pts[-1]
        base = tip - u * head
        line_pts = pts[:-1] + [tip - u * head * 0.6]
        op = {"opacity": opacity} if opacity else {}
        self.polyline(line_pts, stroke=color, sw=sw, dash=dash, **op)
        self.polygon([tip, base + n * head_w / 2, base - n * head_w / 2], fill=color, **op)

    def block_arrow(self, p0, p1, color, shaft=12, head=26, head_len=20, stroke=None):
        """Wide arrow for energy flows (Q, W)."""
        p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
        u = p1 - p0
        L = np.hypot(*u)
        u = u / L
        n = np.array([-u[1], u[0]])
        b = p1 - u * head_len
        pts = [p0 + n * shaft / 2, b + n * shaft / 2, b + n * head / 2, p1,
               b - n * head / 2, b - n * shaft / 2, p0 - n * shaft / 2]
        fill = self.linear([(0, lighten(color, 0.15)), (1, color)], *p0, *p1, units="userSpaceOnUse")
        self.polygon(pts, fill=fill, stroke=stroke or darken(color, 0.2), sw=1.0)

    def molecule(self, x, y, r, color):
        self.circle(x, y, r, fill=self.sphere(color), stroke=darken(color, 0.35), sw=0.8)

    def diatomic(self, x, y, r, color, angle=0.0):
        """Two fused atoms (N2, O2, H2), centered at (x, y)."""
        u = np.array([np.cos(angle), np.sin(angle)]) * 0.55 * r
        for s in (-1, 1):
            self.molecule(x + s * u[0], y + s * u[1], r, color)

    def triatomic(self, x, y, r, color, center=None, angle=0.0):
        """A linear three-atom molecule (CO2): outer atoms in color, center atom on top."""
        u = np.array([np.cos(angle), np.sin(angle)]) * 1.05 * r
        for s in (-1, 1):
            self.molecule(x + s * u[0], y + s * u[1], r, color)
        self.molecule(x, y, r * 0.95, center or darken(color, 0.35))

    def water(self, x, y, r, color=BLUE, angle=0.0):
        """Bent H2O: oxygen in color with two small gray hydrogens."""
        for a in (angle - 0.92, angle + 0.92):
            self.molecule(x + 0.85 * r * np.cos(a - np.pi / 2), y + 0.85 * r * np.sin(a - np.pi / 2),
                          0.55 * r, "#c9ccd1")
        self.molecule(x, y, r, color)

    def ion(self, x, y, r, color, sign="+"):
        """A charged sphere with a white sign; sign is '+', '-', or '2-'."""
        self.circle(x, y, r, fill=self.sphere(color), stroke=darken(color, 0.4), sw=0.8)
        if sign == "2-":
            for dy in (-0.3 * r, 0.3 * r):
                self.line(x - r * 0.5, y + dy, x + r * 0.5, y + dy, stroke="#ffffff", sw=1.4)
            return
        self.line(x - r * 0.5, y, x + r * 0.5, y, stroke="#ffffff", sw=1.5)
        if sign == "+":
            self.line(x, y - r * 0.5, x, y + r * 0.5, stroke="#ffffff", sw=1.5)

    def electron(self, x, y, r=8):
        self.ion(x, y, r, GOLD, "-")

    def lamp(self, bx, base, glow=True, label="load"):
        """A light bulb as the load; base is the bottom of its socket."""
        y = base - 82
        if glow:
            g = self.radial([(0, "#fff3c4"), (0.55, lighten(GOLD, 0.45)), (1, GOLD, 0.0)], cx=0.5, cy=0.5, r=0.5)
            self.circle(bx, y + 42, 44, fill=g)
        self.path(f"M{_f(bx - 13)},{_f(y + 70)}C{_f(bx - 13)},{_f(y + 58)} {_f(bx - 27)},{_f(y + 52)} {_f(bx - 27)},{_f(y + 36)}"
                  f"A27,27 0 1 1 {_f(bx + 27)},{_f(y + 36)}"
                  f"C{_f(bx + 27)},{_f(y + 52)} {_f(bx + 13)},{_f(y + 58)} {_f(bx + 13)},{_f(y + 70)}Z",
                  fill=self.sphere(lighten(GOLD, 0.55)) if glow else self.sphere("#cfd3d8"),
                  stroke=darken(GOLD, 0.2) if glow else darken(STEEL, 0.3), sw=1.2)
        self.polyline([(bx - 6, y + 66), (bx - 6, y + 40), (bx - 2, y + 32), (bx + 2, y + 40), (bx + 6, y + 32), (bx + 6, y + 66)],
                      stroke=darken(GOLD, 0.35), sw=1.4)
        self.rect(bx - 13, y + 68, 26, 14, fill=self.cyl_v("#9a9fa6"), stroke=darken("#9a9fa6", 0.4), sw=1, rx=2)
        for yy in (y + 72, y + 76):
            self.line(bx - 13, yy, bx + 13, yy + 2, stroke=darken("#9a9fa6", 0.35), sw=1)
        if label:
            self.text(label, bx + 42, y + 46, anchor="start")

    def gauge(self, x, y, r, frac, needle=ACCENT, face="#ecebe8", label=None, label_size=None):
        """Dial gauge or meter: steel rim, ticks over 270 degrees, needle at frac of full scale."""
        self.circle(x, y, r + 3, fill=self.sphere(STEEL), stroke=darken(STEEL, 0.5), sw=1)
        self.circle(x, y, r, fill=face, stroke=darken(STEEL, 0.35), sw=0.8)
        a0, a1 = np.radians(135), np.radians(405)
        for k, a in enumerate(np.linspace(a0, a1, 11)):
            r_in = r * (0.70 if k % 5 == 0 else 0.80)
            self.line(x + r_in * np.cos(a), y + r_in * np.sin(a), x + 0.9 * r * np.cos(a),
                      y + 0.9 * r * np.sin(a), stroke="#55524e", sw=1.4 if k % 5 == 0 else 0.9)
        a = a0 + frac * (a1 - a0)
        self.line(x, y, x + 0.78 * r * np.cos(a), y + 0.78 * r * np.sin(a), stroke=needle, sw=2.2)
        self.circle(x, y, 0.12 * r + 1, fill="#3c3a37")
        if label:
            self.text(label, x, y + 0.48 * r, size=label_size or 0.42 * r, color="#3c3a37")

    def flame(self, x, base, w, h, seed=0, down=False):
        """A burner flame: an outer red-gold tongue and a bright core. down=True
        points it downward from base (a roof-mounted burner)."""
        if down:
            self.open_group(transform=f"translate(0,{_f(2 * base)}) scale(1,-1)")
            self.flame(x, base, w, h, seed)
            self.close_group()
            return
        rng = np.random.default_rng(seed)
        for sc, c0, c1 in ((1.0, ACCENT, GOLD), (0.55, GOLD, "#fff2c4")):
            ww, hh = w * sc, h * sc
            tip = (x + rng.uniform(-0.12, 0.12) * w, base - hh)
            d = (f"M{_f(x - ww / 2)},{_f(base)}"
                 f"C{_f(x - ww * 0.75)},{_f(base - hh * 0.45)} {_f(tip[0] - ww * 0.15)},{_f(base - hh * 0.6)} {_f(tip[0])},{_f(tip[1])}"
                 f"C{_f(tip[0] + ww * 0.2)},{_f(base - hh * 0.6)} {_f(x + ww * 0.75)},{_f(base - hh * 0.45)} {_f(x + ww / 2)},{_f(base)}Z")
            fill = self.linear([(0, c1), (1, c0)], 0, 1, 0, 0)
            self.path(d, fill=fill, opacity=0.95)

    def box3d(self, x, y, w, h, d, color, stroke=None, top=True, side=True):
        """A block with its front face at (x, y, w, h) and depth d drawn up and to the right."""
        ox, oy = 0.75 * d, -0.5 * d
        st = stroke or darken(color, 0.45)
        if top:
            self.polygon([(x, y), (x + ox, y + oy), (x + w + ox, y + oy), (x + w, y)],
                         fill=lighten(color, 0.25), stroke=st, sw=1)
        if side:
            self.polygon([(x + w, y), (x + w + ox, y + oy), (x + w + ox, y + h + oy), (x + w, y + h)],
                         fill=darken(color, 0.22), stroke=st, sw=1)
        self.rect(x, y, w, h, fill=self.linear([(0, lighten(color, 0.08)), (1, darken(color, 0.08))], 0, 0, 0, 1),
                  stroke=st, sw=1)

    def fan(self, x, y, r, color=STEEL, blades=5, angle=0.3):
        """A fan seen face on: shroud, blades, and hub."""
        self.circle(x, y, r, fill=darken(color, 0.35), stroke=darken(color, 0.55), sw=1.2)
        for k in range(blades):
            a = angle + 2 * np.pi * k / blades
            p = [(x + 0.18 * r * np.cos(a - 0.5), y + 0.18 * r * np.sin(a - 0.5)),
                 (x + 0.9 * r * np.cos(a - 0.28), y + 0.9 * r * np.sin(a - 0.28)),
                 (x + 0.9 * r * np.cos(a + 0.22), y + 0.9 * r * np.sin(a + 0.22)),
                 (x + 0.18 * r * np.cos(a + 0.5), y + 0.18 * r * np.sin(a + 0.5))]
            self.polygon(p, fill=lighten(color, 0.2), stroke=darken(color, 0.4), sw=0.8)
        self.circle(x, y, 0.2 * r, fill=self.sphere(color), stroke=darken(color, 0.5), sw=0.8)

    def compressor(self, x, y, w, h, color=STEEL, flip=False):
        """Compressor (or turbine with flip=True): a trapezoid, wide at the inlet."""
        if not flip:
            pts = [(x, y - h / 2), (x + w, y - h / 4), (x + w, y + h / 4), (x, y + h / 2)]
        else:
            pts = [(x, y - h / 4), (x + w, y - h / 2), (x + w, y + h / 2), (x, y + h / 4)]
        self.polygon(pts, fill=self.cyl_h(color), stroke=darken(color, 0.45), sw=1.2)

    def pump(self, x, y, r, color=STEEL):
        """Centrifugal pump: a shaded casing with its motor on top."""
        self.rect(x - 0.6 * r, y - 2 * r, 1.2 * r, r, fill=self.cyl_v(GRAY), stroke=darken(GRAY, 0.4), sw=0.8, rx=2)
        self.circle(x, y, r, fill=self.sphere(color), stroke=darken(color, 0.5), sw=1.1)

    def valve(self, x, y, s, color=STEEL, vertical=False):
        """Gate valve: a bow tie with a stem and handwheel."""
        if not vertical:
            pts = [(x - s, y - s * 0.6), (x + s, y + s * 0.6), (x + s, y - s * 0.6), (x - s, y + s * 0.6)]
            self.polygon(pts, fill=self.cyl_h(color), stroke=darken(color, 0.5), sw=1)
            self.line(x, y, x, y - 1.3 * s, stroke=darken(color, 0.4), sw=2)
            self.line(x - 0.7 * s, y - 1.3 * s, x + 0.7 * s, y - 1.3 * s, stroke=darken(color, 0.4), sw=2.4)
        else:
            pts = [(x - s * 0.6, y - s), (x + s * 0.6, y + s), (x - s * 0.6, y + s), (x + s * 0.6, y - s)]
            self.polygon(pts, fill=self.cyl_v(color), stroke=darken(color, 0.5), sw=1)
            self.line(x, y, x + 1.3 * s, y, stroke=darken(color, 0.4), sw=2)
            self.line(x + 1.3 * s, y - 0.7 * s, x + 1.3 * s, y + 0.7 * s, stroke=darken(color, 0.4), sw=2.4)

    def vessel_v(self, x, y, w, h, color=STEEL, sw=1.1):
        """Vertical vessel with domed heads, shaded as a cylinder."""
        r = w / 2
        d = (f"M{_f(x)},{_f(y + r * 0.55)}A{_f(r)},{_f(r * 0.55)} 0 0 1 {_f(x + w)},{_f(y + r * 0.55)}"
             f"V{_f(y + h - r * 0.55)}A{_f(r)},{_f(r * 0.55)} 0 0 1 {_f(x)},{_f(y + h - r * 0.55)}Z")
        self.path(d, fill=self.cyl_v(color), stroke=darken(color, 0.45), sw=sw)

    def vessel_h(self, x, y, w, h, color=STEEL, sw=1.1):
        """Horizontal drum with domed ends."""
        r = h / 2
        d = (f"M{_f(x + r * 0.55)},{_f(y)}H{_f(x + w - r * 0.55)}A{_f(r * 0.55)},{_f(r)} 0 0 1 {_f(x + w - r * 0.55)},{_f(y + h)}"
             f"H{_f(x + r * 0.55)}A{_f(r * 0.55)},{_f(r)} 0 0 1 {_f(x + r * 0.55)},{_f(y)}Z")
        self.path(d, fill=self.cyl_h(color), stroke=darken(color, 0.45), sw=sw)

    def dim_h(self, x0, x1, y, label=None, color=GRAY, size=None, above=True, tick=5):
        """Horizontal dimension bracket with an optional label above (or below)."""
        self.line(x0, y, x1, y, stroke=color, sw=1.1)
        for x in (x0, x1):
            self.line(x, y - tick, x, y + tick, stroke=color, sw=1.1)
        if label:
            s = size or self.fs
            self.text(label, (x0 + x1) / 2, y - 0.85 * s if above else y + 0.95 * s, size=s)

    def dim_v(self, x, y0, y1, label=None, color=GRAY, size=None, side="right", tick=5):
        """Vertical dimension bracket with an optional label to the right (or left)."""
        self.line(x, y0, x, y1, stroke=color, sw=1.1)
        for y in (y0, y1):
            self.line(x - tick, y, x + tick, y, stroke=color, sw=1.1)
        if label:
            if side == "right":
                self.text(label, x + 9, (y0 + y1) / 2, size=size, anchor="start")
            else:
                self.text(label, x - 9, (y0 + y1) / 2, size=size, anchor="end")

    def scatter_points(self, x0, y0, x1, y1, n, rmin, seed=0, avoid=()):
        """n random points in a box, at least 2*rmin apart (and from avoid)."""
        rng = np.random.default_rng(seed)
        pts = list(avoid)
        out = []
        tries = 0
        while len(out) < n and tries < 20000:
            tries += 1
            p = np.array([rng.uniform(x0 + rmin, x1 - rmin), rng.uniform(y0 + rmin, y1 - rmin)])
            if all(np.hypot(*(p - q)) > 2 * rmin for q in pts):
                pts.append(p)
                out.append(p)
        return out

    # -- labels
    def text(self, s, x, y, size=None, color=TEXT, anchor="middle", valign="middle",
             weight="normal", style="normal", line_height=1.25, opacity=None, rotate=0):
        """Label drawn as outline paths. anchor: start/middle/end. valign:
        baseline/middle/top. Use \\n for line breaks and $...$ for math."""
        size = size or self.fs
        lines = s.split("\n")
        fp = FontProperties(family="sans-serif", weight=weight, style=style)
        lh = size * line_height
        if valign == "middle":
            y0 = y + 0.36 * size - (len(lines) - 1) * lh / 2
        elif valign == "top":
            y0 = y + 0.74 * size
        else:
            y0 = y
        ds = []
        for k, ln in enumerate(lines):
            if not ln:
                continue
            tp = TextPath((0, 0), ln, size=size, prop=fp)
            ext = tp.get_extents()
            if anchor == "middle":
                dx = x - (ext.x0 + ext.x1) / 2
            elif anchor == "end":
                dx = x - ext.x1
            else:
                dx = x - ext.x0
            dy = y0 + k * lh
            ds.append(_path_d(tp, dx, dy))
        op = f' opacity="{opacity}"' if opacity else ""
        rot = f' transform="rotate({_f(rotate)} {_f(x)} {_f(y)})"' if rotate else ""
        self.add(f'<path d="{" ".join(ds)}" fill="{color}"{op}{rot}/>')

    def leader(self, pts, color=GRAY, sw=1.0, dot=True):
        """Thin leader line from a label to an object, with a dot at the object end."""
        self.polyline(pts, stroke=color, sw=sw)
        if dot:
            self.circle(*pts[-1], 2.2, fill=color)

    # -- output
    def svg(self):
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" '
                f'width="{self.w}" height="{self.h}">')
        defs = f"<defs>{''.join(self.defs)}</defs>" if self.defs else ""
        return head + defs + "\n".join(self.items) + "</svg>\n"

    def save(self, name, teaching_only=False):
        outs = [OUT_TEACHING] if teaching_only else [OUT_READER, OUT_TEACHING]
        data = self.svg()
        for d in outs:
            d.mkdir(parents=True, exist_ok=True)
            (d / name).write_text(data)
            print("wrote", d / name)


def _path_d(tp, dx, dy):
    out = []
    for verts, code in tp.iter_segments(simplify=False, curves=True):
        xs = verts[0::2] + dx
        ys = dy - verts[1::2]
        coords = " ".join(f"{_f(a)},{_f(b)}" for a, b in zip(xs, ys))
        if code == MPath.MOVETO:
            out.append("M" + coords)
        elif code == MPath.LINETO:
            out.append("L" + coords)
        elif code == MPath.CURVE3:
            out.append("Q" + coords)
        elif code == MPath.CURVE4:
            out.append("C" + coords)
        elif code == MPath.CLOSEPOLY:
            out.append("Z")
    return "".join(out)


# ------------------------------------------------------------------ shapes --
def wavy(x0, x1, y, amp, seed, n=9):
    """Points along a gently wavy line (a rock layer boundary)."""
    rng = np.random.default_rng(seed)
    xs = np.linspace(x0, x1, n)
    ys = y + amp * rng.uniform(-1, 1, n)
    return np.stack([xs, ys], axis=1)


def band(dr, top, bot, fill, stroke=None, sw=1.0):
    """Fill the region between two smooth wavy lines running left to right."""
    rev = smooth_open_d(np.asarray(bot)[::-1])
    d = (smooth_open_d(top) + f"L{_f(bot[-1][0])},{_f(bot[-1][1])}"
         + rev[rev.index("C"):] + "Z")
    dr.path(d, fill=fill, stroke=stroke, sw=sw)


def pack(region, n, size_fn, seed, gap=3, tries=6000):
    """Random non-overlapping discs (approximate particle packing): [(center, r)]."""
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


def blob_d(cx, cy, rx, ry, rough=0.12, n=11, seed=0, rot=0.0):
    """Closed smooth irregular outline (a particle), as an SVG path string."""
    rng = np.random.default_rng(seed)
    th = np.linspace(0, 2 * np.pi, n, endpoint=False) + rng.uniform(-0.15, 0.15, n)
    rad = 1 + rough * rng.uniform(-1, 1, n)
    x = rx * rad * np.cos(th)
    y = ry * rad * np.sin(th)
    c, s = np.cos(rot), np.sin(rot)
    P = np.stack([cx + c * x - s * y, cy + s * x + c * y], axis=1)
    return smooth_closed_d(P)


def smooth_closed_d(P, tension=1.0):
    """Catmull-Rom spline through points P (closed), as cubic Beziers."""
    P = np.asarray(P, float)
    n = len(P)
    d = [f"M{_f(P[0][0])},{_f(P[0][1])}"]
    for i in range(n):
        p0, p1, p2, p3 = P[i - 1], P[i], P[(i + 1) % n], P[(i + 2) % n]
        c1 = p1 + (p2 - p0) * tension / 6
        c2 = p2 - (p3 - p1) * tension / 6
        d.append(f"C{_f(c1[0])},{_f(c1[1])} {_f(c2[0])},{_f(c2[1])} {_f(p2[0])},{_f(p2[1])}")
    return "".join(d) + "Z"


def smooth_open_d(P, tension=1.0):
    P = np.asarray(P, float)
    n = len(P)
    d = [f"M{_f(P[0][0])},{_f(P[0][1])}"]
    for i in range(n - 1):
        p0 = P[i - 1] if i > 0 else P[i]
        p1, p2 = P[i], P[i + 1]
        p3 = P[i + 2] if i + 2 < n else P[i + 1]
        c1 = p1 + (p2 - p0) * tension / 6
        c2 = p2 - (p3 - p1) * tension / 6
        d.append(f"C{_f(c1[0])},{_f(c1[1])} {_f(c2[0])},{_f(c2[1])} {_f(p2[0])},{_f(p2[1])}")
    return "".join(d)
