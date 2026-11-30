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
