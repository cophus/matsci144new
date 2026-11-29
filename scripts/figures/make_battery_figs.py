"""Module 4 figures: closed fuel cell discharge, Li-ion cell schematic,
single-phase electrode solution models, activity with Raoult and Henry limits,
common tangent and voltage plateau, miscibility gap and T-X diagram, a model
eutectic diagram, and Kelvin and nucleation curves.

Run from the repo root:
  /Users/cophus/repos/quantem/.venv/bin/python scripts/figures/make_battery_figs.py
Set FIGPREVIEW=<dir> to also write PNG previews there.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle, Circle
from scipy.optimize import brentq
import figstyle as st

st.apply()
PREVIEW = os.environ.get("FIGPREVIEW")
R, F = 8.314462618, 96485.33212
T0 = 298.15
kB = 1.380649e-23


def save(fig, name):
    st.save(fig, name)
    if PREVIEW:
        fig.savefig(os.path.join(PREVIEW, name.replace(".svg", ".png")),
                    dpi=80, facecolor="white", bbox_inches="tight")
    plt.close(fig)


def arrow(ax, p0, p1, color, lw=1.8, ms=13):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=ms,
                                 color=color, lw=lw))


def smix(x):
    return x * np.log(x) + (1 - x) * np.log(1 - x)


# ---- 1. Closed hydrogen-oxygen cell ----------------------------------------
x = np.linspace(0, 0.9995, 2000)
V = 1.229 + R * T0 / (2 * F) * (1.5 * np.log(1 - x) + 0.5 * np.log(0.5))
fig, ax = plt.subplots(figsize=(7.0, 4.2))
ax.plot(x, V, color=st.BLUE, lw=2.6)
ax.axhline(1.229, color=st.GRAY, lw=1.0, ls="--")
ax.text(0.02, 1.233, r"$\mathsf{V}^\circ$ = 1.229 V", fontsize=10.5)
ax.set_xlabel(r"fraction of the H$_2$ consumed, $\xi$")
ax.set_ylabel(r"open-circuit voltage $\mathsf{V}$ (V)")
ax.set_xlim(0, 1)
ax.set_ylim(1.05, 1.25)
fig.tight_layout()
save(fig, "closed-fuel-cell.svg")


# ---- 2. Li-ion cell schematic -----------------------------------------------
fig, ax = plt.subplots(figsize=(8.6, 4.6))
ax.axis("off")
ax.set_xlim(0, 12)
ax.set_ylim(-1.6, 7.2)
ax.add_patch(Rectangle((1.2, 0), 2.8, 4.4, color=st.GRAY, alpha=0.30, lw=0))
ax.add_patch(Rectangle((8.0, 0), 2.8, 4.4, color=st.BLUE, alpha=0.20, lw=0))
ax.add_patch(Rectangle((4.0, 0), 4.0, 4.4, color=st.GOLD, alpha=0.08, lw=0))
ax.plot([6.0, 6.0], [0, 4.4], color=st.GRAY, lw=1.2, ls=":")
for yy in np.arange(0.4, 4.2, 0.55):           # graphene layers
    ax.plot([1.4, 3.8], [yy, yy], color=st.GRAY, lw=1.4)
for yy in np.arange(0.68, 4.1, 0.55):          # Li between layers
    for xx in (1.9, 2.9):
        ax.add_patch(Circle((xx, yy), 0.09, color=st.ACCENT, lw=0))
for xx in (8.6, 9.4, 10.2):                    # host framework of positive electrode
    for yy in np.arange(0.5, 4.2, 0.7):
        ax.add_patch(Rectangle((xx - 0.18, yy - 0.18), 0.36, 0.36, fc="none", ec=st.BLUE, lw=1.1))
ax.text(2.6, -0.45, "negative electrode\n(graphite, LiC$_6$)", ha="center", va="top", fontsize=10.5)
ax.text(9.4, -0.45, "positive electrode\n(FePO$_4$ / LiFePO$_4$)", ha="center", va="top", fontsize=10.5)
ax.text(6.0, -0.45, "electrolyte and\nseparator", ha="center", va="top", fontsize=10.5)
for yy in (1.2, 2.2, 3.2):
    arrow(ax, (4.3, yy), (7.7, yy), st.ACCENT, lw=1.8, ms=13)
ax.text(6.0, 3.55, r"Li$^+$", color=st.ACCENT, ha="center", fontsize=12)
ax.plot([2.6, 2.6, 9.4, 9.4], [4.4, 6.2, 6.2, 4.4], color=st.TEXT, lw=1.5)
ax.add_patch(Rectangle((5.3, 5.85), 1.4, 0.7, fc="none", ec=st.TEXT, lw=1.5))
ax.text(6.0, 6.2, "load", ha="center", va="center", fontsize=10.5)
arrow(ax, (3.2, 6.2), (4.6, 6.2), st.GOLD, lw=2.2, ms=15)
arrow(ax, (7.4, 6.2), (8.8, 6.2), st.GOLD, lw=2.2, ms=15)
ax.text(3.9, 6.45, r"$e^-$", color=st.GOLD, ha="center", fontsize=12)
ax.text(8.1, 6.45, r"$e^-$", color=st.GOLD, ha="center", fontsize=12)
ax.text(0.9, 2.2, "−", fontsize=18, ha="center", va="center")
ax.text(11.2, 2.2, "+", fontsize=18, ha="center", va="center")
save(fig, "li-ion-cell.svg")


# ---- 3. Single-phase electrode: ideal and regular solutions -----------------
X = np.linspace(1e-4, 1 - 1e-4, 2000)
cases = [(-10000.0, st.BLUE, r"$\Omega$ = −10 kJ/mol"), (0.0, st.TEXT, r"$\Omega$ = 0 (ideal)"),
         (4000.0, st.ACCENT, r"$\Omega$ = +4 kJ/mol")]
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.5, 4.4))
for Om, c, lab in cases:
    a1.plot(X, (Om * X * (1 - X) + R * T0 * smix(X)) / 1000, color=c, lw=2.4, label=lab)
    a2.plot(X, -(Om * (1 - 2 * X) + R * T0 * np.log(X / (1 - X))) / F * 1000, color=c, lw=2.4,
            label=lab)
a1.axhline(0, color=st.GRAY, lw=0.8)
a1.set_xlabel(r"Li site fraction $X$")
a1.set_ylabel(r"$\Delta\overline{G}_{\mathrm{mix}}$ (kJ per mol of sites)")
a1.set_xlim(0, 1)
a1.set_ylim(-4.5, 1.8)
a1.legend(loc="upper right", fontsize=10.5)
a1.set_title("(a) Gibbs free energy of mixing at 298 K", fontsize=12, loc="left")
a2.axhline(0, color=st.GRAY, lw=0.8)
a2.set_xlabel(r"Li site fraction $X$")
a2.set_ylabel(r"$\mathsf{V} - \mathsf{V}^\circ$ (mV)")
a2.set_xlim(0, 1)
a2.set_ylim(-300, 300)
a2.legend(loc="upper right", fontsize=10.5)
a2.set_title("(b) open-circuit voltage", fontsize=12, loc="left")
fig.tight_layout()
save(fig, "single-phase-voltage.svg")


# ---- 4. Activity of a regular solution with Raoult and Henry limits ---------
xa = np.linspace(1e-4, 1, 1000)
fig, ax = plt.subplots(figsize=(7.0, 4.6))
ax.plot([0, 1], [0, 1], color=st.GRAY, lw=1.4, ls="--")
ax.text(0.40, 0.45, "$\\Omega$ = 0: Raoult's law, $a_A = x_A$", fontsize=10.5, rotation=31,
        rotation_mode="anchor")
for Om, c in [(-4000.0, st.BLUE), (0.0, st.TEXT), (4000.0, st.ACCENT)]:
    a = xa * np.exp(Om * (1 - xa) ** 2 / (R * T0))
    ax.plot(xa, a, color=c, lw=2.4)
    if Om:
        k = math.exp(Om / (R * T0))
        xh = np.linspace(0, 0.35 if Om > 0 else 1, 50)
        ax.plot(xh, k * xh, color=c, lw=1.2, ls=":")
ax.text(0.12, 0.83, "Henry's law,\n$a_A = k_A x_A$", fontsize=10.5, color=st.ACCENT)
ax.text(0.80, 0.07, "Henry's law", fontsize=10.5, color=st.BLUE)
ax.set_xlabel(r"mole fraction $x_A$")
ax.set_ylabel(r"activity $a_A$")
ax.set_xlim(0, 1)
ax.set_ylim(0, 1.05)
ax.text(0.30, 0.74, r"$\Omega$ = +4 kJ/mol", fontsize=10.5, color=st.ACCENT)
ax.text(0.42, 0.14, r"$\Omega$ = −4 kJ/mol", fontsize=10.5, color=st.BLUE)
fig.tight_layout()
save(fig, "activity-regular-solution.svg")


# ---- 5. Common tangent and voltage plateau ----------------------------------
Om7 = 7500.0
g7 = lambda x_: Om7 * (1 - 2 * x_) + R * T0 * math.log(x_ / (1 - x_))
xb7 = brentq(g7, 1e-9, 0.45)
xs7 = 0.5 - 0.5 * math.sqrt(1 - 2 * R * T0 / Om7)
Gm = lambda x_: Om7 * x_ * (1 - x_) + R * T0 * smix(x_)
print("Omega 7.5 kJ/mol: binodal %.4f, spinodal %.4f, Tc %.1f K" % (xb7, xs7, Om7 / (2 * R)))
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.5, 4.5))
a1.plot(X, Gm(X), color=st.BLUE, lw=2.4)
a1.plot([0, 1], [Gm(xb7)] * 2, color=st.ACCENT, lw=1.6, ls="--")
for xx in (xb7, 1 - xb7):
    a1.plot(xx, Gm(xx), "o", color=st.ACCENT, ms=6)
for xx in (xs7, 1 - xs7):
    a1.plot(xx, Gm(xx), "s", color=st.GOLD, ms=6)
a1.text(xb7 + 0.02, Gm(xb7) - 70, r"$X_\alpha$", fontsize=12, color=st.ACCENT)
a1.text(1 - xb7 - 0.09, Gm(xb7) - 70, r"$X_\beta$", fontsize=12, color=st.ACCENT)
a1.text(0.5, Gm(xb7) + 25, "common tangent", fontsize=10.5, color=st.ACCENT, ha="center")
a1.set_xlabel(r"Li site fraction $X$")
a1.set_ylabel(r"$\Delta\overline{G}_{\mathrm{mix}}$ (J per mol of sites)")
a1.set_xlim(0, 1)
a1.set_ylim(-250, 250)
a1.set_title(r"(a) $\Omega$ = 7.5 kJ/mol at 298 K", fontsize=12, loc="left")
dV = -(Om7 * (1 - 2 * X) + R * T0 * np.log(X / (1 - X))) / F * 1000
a2.plot(X, dV, color=st.BLUE, lw=1.6, ls="--", label="single phase (unstable inside the gap)")
plat = np.where((X > xb7) & (X < 1 - xb7), 0.0, dV)
a2.plot(X, plat, color=st.ACCENT, lw=2.6, label="equilibrium: two-phase plateau")
m = (X > xb7) & (X < 1 - xb7)
a2.fill_between(X[m], dV[m], 0, color=st.ACCENT, alpha=0.15, lw=0)
for xx in (xs7, 1 - xs7):
    a2.plot(xx, -(Om7 * (1 - 2 * xx) + R * T0 * math.log(xx / (1 - xx))) / F * 1000, "s",
            color=st.GOLD, ms=6)
a2.axhline(0, color=st.GRAY, lw=0.6)
a2.set_xlabel(r"Li site fraction $X$")
a2.set_ylabel(r"$\mathsf{V} - \mathsf{V}^\circ$ (mV)")
a2.set_xlim(0, 1)
a2.set_ylim(-150, 150)
a2.legend(loc="lower left", fontsize=10)
a2.set_title("(b) open-circuit voltage", fontsize=12, loc="left")
fig.tight_layout()
save(fig, "common-tangent.svg")


# ---- 6. Miscibility gap swept in temperature --------------------------------
Om = 11000.0
Tc = Om / (2 * R)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.5, 4.5))
for frac, c in [(0.6, st.BLUE), (0.8, st.GREEN), (1.0, st.GOLD), (1.2, st.ACCENT)]:
    T = frac * Tc
    a1.plot(X, (Om * X * (1 - X) + R * T * smix(X)) / 1000, color=c, lw=2.4,
            label=r"$T = %.1f\,T_c$ = %.0f K" % (frac, T))
a1.axhline(0, color=st.GRAY, lw=0.8)
a1.set_xlabel(r"composition $X$")
a1.set_ylabel(r"$\Delta\overline{G}_{\mathrm{mix}}$ (kJ/mol)")
a1.set_xlim(0, 1)
a1.set_ylim(-2.2, 1.6)
a1.legend(loc="upper center", fontsize=9.5, ncol=2)
a1.set_title(r"(a) $\Omega$ = 11 kJ/mol", fontsize=12, loc="left")
xb = np.linspace(1e-6, 0.4999, 4000)
Tb = Om * (1 - 2 * xb) / (R * np.log((1 - xb) / xb))
xsp = np.linspace(0.0, 1.0, 400)
Tsp = 2 * Om * xsp * (1 - xsp) / R
a2.fill_between(np.r_[xb, 1 - xb[::-1]], np.r_[Tb, Tb[::-1]], 0, color=st.BLUE, alpha=0.10, lw=0)
a2.plot(np.r_[xb, 1 - xb[::-1]], np.r_[Tb, Tb[::-1]], color=st.BLUE, lw=2.6, label="binodal")
a2.plot(xsp, Tsp, color=st.GOLD, lw=1.8, ls="--", label="spinodal")
a2.plot(0.5, Tc, "o", color=st.TEXT, ms=6)
a2.text(0.52, Tc + 12, r"$T_c = \Omega/2R$ = %.0f K" % Tc, fontsize=10.5)
Tt = 500.0
xt = brentq(lambda x_: Om * (1 - 2 * x_) + R * Tt * math.log(x_ / (1 - x_)), 1e-9, 0.45)
a2.plot([xt, 1 - xt], [Tt, Tt], color=st.ACCENT, lw=1.6)
a2.plot(0.65, Tt, "o", color=st.ACCENT, ms=6)
a2.text(0.66, Tt + 12, "X = 0.65", fontsize=10, color=st.ACCENT)
a2.text(0.5, 150, "two phases", ha="center", fontsize=11)
a2.text(0.5, 735, "one phase", ha="center", fontsize=11)
a2.set_xlabel(r"composition $X$")
a2.set_ylabel("temperature T (K)")
a2.set_xlim(0, 1)
a2.set_ylim(0, 800)
a2.legend(loc="upper left", fontsize=10)
a2.set_title("(b) T-X phase diagram", fontsize=12, loc="left")
fig.tight_layout()
save(fig, "miscibility-gap.svg")
print("tie line at 500 K: X = %.4f and %.4f; lever f_beta(0.65) = %.3f" %
      (xt, 1 - xt, (0.65 - xt) / (1 - 2 * xt)))


# ---- 7. Model eutectic diagram ----------------------------------------------
TmA, TmB, dS = 900.0, 700.0, 10.0      # melting points (K), entropy of fusion J/(mol K)
OmS, OmL = 13000.0, 0.0                # solid and liquid interaction parameters (J/mol)
xs = np.linspace(1e-4, 1 - 1e-4, 1201)


def curves(T):
    gs = OmS * xs * (1 - xs) + R * T * smix(xs)
    gl = (1 - xs) * dS * (TmA - T) + xs * dS * (TmB - T) + OmL * xs * (1 - xs) + R * T * smix(xs)
    return gs, gl


def lower_hull(xv, yv):
    hull = []
    for i in range(len(xv)):
        while len(hull) >= 2:
            i1, i2 = hull[-2], hull[-1]
            if (yv[i2] - yv[i1]) * (xv[i] - xv[i1]) >= (yv[i] - yv[i1]) * (xv[i2] - xv[i1]):
                hull.pop()
            else:
                break
        hull.append(i)
    return hull


Ts = np.arange(300.0, 960.0, 1.0)
lab = np.zeros((len(Ts), len(xs)), int)    # 0 L, 1 alpha, 2 beta, 3 L+alpha, 4 L+beta, 5 alpha+beta
for k, T in enumerate(Ts):
    gs, gl = curves(T)
    liq = gl < gs
    gmin = np.where(liq, gl, gs)
    h = lower_hull(xs, gmin)
    ph = np.where(liq, 0, np.where(xs < 0.5, 1, 2))
    for i in range(len(xs)):
        lab[k, i] = ph[i]
    for i1, i2 in zip(h[:-1], h[1:]):
        if i2 - i1 > 1:
            p1, p2 = ph[i1], ph[i2]
            s = {p1, p2}
            code = 3 if s == {0, 1} else 4 if s == {0, 2} else 5 if s == {1, 2} else (p1 if p1 == p2 else 5)
            if p1 == p2 and p1 in (1, 2):
                code = 5
            lab[k, i1 + 1:i2] = code
# eutectic temperature: highest T with an alpha+beta region
TE = Ts[np.where((lab == 5).any(axis=1))[0].max()]
kE = list(Ts).index(TE)
xE = xs[(lab[kE + 1] == 0)].mean() if (lab[kE + 1] == 0).any() else float("nan")
print("model eutectic temperature ~ %.0f K, liquid at TE+1 near x = %.3f" % (TE, xE))
print("solid solubility at TE: alpha to x=%.3f, beta from x=%.3f" % (xs[lab[kE] == 1].max(), xs[lab[kE] == 2].min()))
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.5, 4.6))
Tg = 760.0
gs, gl = curves(Tg)
a1.plot(xs, gs / 1000, color=st.BLUE, lw=2.4, label="solid")
a1.plot(xs, gl / 1000, color=st.ACCENT, lw=2.4, label="liquid")
gmin = np.minimum(gs, gl)
h = lower_hull(xs, gmin)
for i1, i2 in zip(h[:-1], h[1:]):
    if i2 - i1 > 1:
        a1.plot([xs[i1], xs[i2]], [gmin[i1] / 1000, gmin[i2] / 1000], color=st.TEXT, lw=1.4, ls="--")
a1.set_xlabel(r"mole fraction of B, $x_B$")
a1.set_ylabel(r"$\overline{G}$ (kJ/mol)")
a1.set_xlim(0, 1)
a1.set_ylim(-5.0, 2.0)
a1.legend(loc="upper right", fontsize=10.5)
a1.set_title("(a) free energy curves at %.0f K" % Tg, fontsize=12, loc="left")
cols = {0: None, 1: st.BLUE, 2: st.GREEN, 3: st.BLUE, 4: st.GREEN, 5: st.GOLD}
for code, c, al in [(1, st.BLUE, 0.30), (2, st.GREEN, 0.30), (3, st.BLUE, 0.10), (4, st.GREEN, 0.10),
                    (5, st.GOLD, 0.15)]:
    a2.contourf(xs, Ts, (lab == code).astype(float), levels=[0.5, 1.5], colors=[c], alpha=al)
for code in (0, 1, 2, 3, 4, 5):
    a2.contour(xs, Ts, (lab == code).astype(float), levels=[0.5], colors=[st.TEXT], linewidths=1.4)
a2.axhline(Tg, color=st.GRAY, lw=0.8, ls=":")
a2.text(0.45, 900, "liquid (L)", fontsize=11, ha="center")
a2.text(0.03, 500, r"$\alpha$", fontsize=13)
a2.text(0.94, 500, r"$\beta$", fontsize=13)
a2.text(0.45, 450, r"$\alpha + \beta$", fontsize=12, ha="center")
a2.text(0.12, 620, r"L + $\alpha$", fontsize=11)
a2.text(0.83, 550, r"L + $\beta$", fontsize=11)
a2.set_xlabel(r"mole fraction of B, $x_B$")
a2.set_ylabel("temperature T (K)")
a2.set_xlim(0, 1)
a2.set_ylim(300, 950)
a2.set_title("(b) model eutectic phase diagram", fontsize=12, loc="left")
fig.tight_layout()
save(fig, "eutectic-model.svg")


# ---- 8. Kelvin equation and nucleation barrier ------------------------------
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.5, 4.3))
gam_w, Vw = 0.07197, 18.015e-3 / 997.05
r = np.geomspace(1e-9, 1e-6, 300)
a1.semilogx(r * 1e9, np.exp(2 * gam_w * Vw / (r * R * T0)), color=st.BLUE, lw=2.6)
a1.axhline(1, color=st.GRAY, lw=0.8, ls="--")
a1.set_xlabel("droplet radius r (nm)")
a1.set_ylabel(r"vapor pressure ratio $P_{\mathrm{sat}}(r)/P_{\mathrm{sat}}(\infty)$")
a1.set_ylim(0.9, 3.0)
a1.set_title("(a) Kelvin equation, water at 25 °C", fontsize=12, loc="left")
gam, Vm = 0.1, 43.9e-6
rr = np.linspace(0, 6e-9, 400)
for eta, c in [(0.03, st.BLUE), (0.05, st.GREEN), (0.10, st.ACCENT)]:
    dg = F * eta / Vm
    G = (-4 / 3 * np.pi * rr ** 3 * dg + 4 * np.pi * rr ** 2 * gam) / (kB * T0)
    a2.plot(rr * 1e9, G, color=c, lw=2.4, label="overpotential %d mV" % (eta * 1000))
    rs = 2 * gam / dg
    if rs < 6e-9:
        a2.plot(rs * 1e9, 16 * np.pi * gam ** 3 / (3 * dg ** 2) / (kB * T0), "o", color=c, ms=6)
a2.axhline(0, color=st.GRAY, lw=0.8)
a2.set_xlabel("nucleus radius r (nm)")
a2.set_ylabel(r"$\Delta G(r)$ in units of $k_B T$")
a2.set_xlim(0, 6)
a2.set_ylim(-400, 1200)
a2.legend(loc="upper left", fontsize=10)
a2.set_title("(b) nucleation barrier", fontsize=12, loc="left")
fig.tight_layout()
save(fig, "kelvin-nucleation.svg")
