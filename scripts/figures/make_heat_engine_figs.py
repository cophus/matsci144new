"""Module 3 figures: heat engine schematic, Carnot cycle on P-V and T-S,
Carnot stacking proof, G(T) of water, water and CO2 phase diagrams, van der
Waals isotherms, CO2 compressibility and storage density, vapor-compression
heat pump loop and cycle, endoreversible power, geothermal plant schematics,
the finite-source limit, the single-flash plant, and the binary heat exchanger.
Fluid data come from nist_data.py (NIST WebBook tables in scripts/figures/nist).

Run from the repo root:
  /Users/cophus/repos/quantem/.venv/bin/python scripts/figures/make_heat_engine_figs.py
Set FIGPREVIEW=<dir> to also write PNG previews there.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle, Circle, FancyBboxPatch
from scipy.optimize import brentq
import figstyle as st
import nist_data as nd

st.apply()
PREVIEW = os.environ.get("FIGPREVIEW")
R = 8.314462618
T0 = 298.15


def save(fig, name):
    st.save(fig, name)
    if PREVIEW:
        fig.savefig(os.path.join(PREVIEW, name.replace(".svg", ".png")),
                    dpi=80, facecolor="white", bbox_inches="tight")
    plt.close(fig)


def arrow(ax, p0, p1, color, lw=1.8, ms=13, style="-|>", ls="-"):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle=style, mutation_scale=ms,
                                 color=color, lw=lw, linestyle=ls))


def box(ax, x, y, w, h, color, label, alpha=0.16, fs=11, tc=None):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12",
                                fc=color, ec=color, alpha=alpha, lw=0))
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12",
                                fc="none", ec=color, lw=1.4))
    ax.text(x + w / 2, y + h / 2, label, ha="center", va="center", fontsize=fs,
            color=tc or st.TEXT)


def mid_arrow(ax, x, y, color, n=None, frac=0.5, ms=14):
    """Arrowhead at a fraction along a polyline."""
    i = int(frac * (len(x) - 1))
    j = min(i + 1, len(x) - 1)
    arrow(ax, (x[i], y[i]), (x[j], y[j]), color, lw=0, ms=ms)


# ---- 1. Heat engine schematic ----------------------------------------------
fig, ax = plt.subplots(figsize=(5.6, 4.6))
ax.axis("off")
ax.set_xlim(0, 10)
ax.set_ylim(0, 8.4)
box(ax, 1.0, 6.6, 8.0, 1.4, st.ACCENT, r"hot reservoir at $T_H$")
box(ax, 1.0, 0.4, 8.0, 1.4, st.BLUE, r"cold reservoir at $T_C$")
ax.add_patch(Circle((4.0, 4.2), 1.05, fc=st.GRAY, alpha=0.18, ec=st.GRAY, lw=1.4))
ax.text(4.0, 4.2, "engine", ha="center", va="center", fontsize=11)
arrow(ax, (4.0, 6.55), (4.0, 5.3), st.ACCENT, lw=3, ms=20)
ax.text(4.3, 5.9, r"$Q_H$", fontsize=13, color=st.ACCENT, va="center")
arrow(ax, (4.0, 3.1), (4.0, 1.85), st.BLUE, lw=3, ms=20)
ax.text(4.3, 2.5, r"$Q_C$", fontsize=13, color=st.BLUE, va="center")
arrow(ax, (5.1, 4.2), (7.6, 4.2), st.GOLD, lw=3, ms=20)
ax.text(6.35, 4.55, r"$W = Q_H - Q_C$", fontsize=13, color=st.GOLD, ha="center")
save(fig, "heat-engine-schematic.svg")


# ---- 2. Carnot cycle on P-V and T-S ----------------------------------------
TH, TC, Cv = 500.0, 300.0, 2.5 * R
V1 = R * TH / 1e6
V2 = 2 * V1
f = (TH / TC) ** (Cv / R)
V3, V4 = V2 * f, V1 * f
P = lambda V, T: R * T / V / 1e5          # bar
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.5, 4.4))
seg = [(np.linspace(V1, V2, 200), "iso", TH, st.ACCENT),
       (np.linspace(V2, V3, 200), "ad", None, st.GOLD),
       (np.linspace(V3, V4, 200), "iso", TC, st.BLUE),
       (np.linspace(V4, V1, 200), "ad", None, st.GOLD)]
xs, ys = [], []
for V, kind, T, c in seg:
    if kind == "iso":
        p = P(V, T)
    else:
        Tv = TH * (V2 / V) ** (R / Cv) if V[0] == V2 else TC * (V4 / V) ** (R / Cv)
        p = R * Tv / V / 1e5
    a1.plot(V * 1e3, p, color=c, lw=2.4)
    mid_arrow(a1, V * 1e3, p, c)
    xs += list(V * 1e3)
    ys += list(p)
a1.fill(xs, ys, color=st.GRAY, alpha=0.15, lw=0)
for lab, V, T, dx, dy in [("1", V1, TH, -0.9, 0.25), ("2", V2, TH, 0.4, 0.25),
                          ("3", V3, TC, 0.3, 0.2), ("4", V4, TC, -0.5, -0.75)]:
    a1.plot(V * 1e3, P(V, T), "o", color=st.TEXT, ms=5)
    a1.text(V * 1e3 + dx, P(V, T) + dy, lab, fontsize=13)
a1.text(6.2, 8.0, r"isotherm at $T_H$ = 500 K", color=st.ACCENT, fontsize=11)
a1.text(17.5, 1.95, r"isotherm at $T_C$ = 300 K", color=st.BLUE, fontsize=11)
a1.text(11.5, 4.4, "adiabats", color=st.GOLD, fontsize=11)
a1.text(9.0, 3.42, "W", color=st.TEXT, fontsize=12)
a1.set_xlabel("volume V (L)")
a1.set_ylabel("pressure P (bar)")
a1.set_xlim(0, 32)
a1.set_ylim(0, 11)
a1.set_title("(a) P-V diagram", fontsize=12, loc="left")
dS = R * math.log(2)
a2.add_patch(Rectangle((0, 0), dS, TC, color=st.BLUE, alpha=0.13, lw=0))
a2.add_patch(Rectangle((0, TC), dS, TH - TC, color=st.GRAY, alpha=0.22, lw=0))
for (x0, y0), (x1, y1), c in [((0, TH), (dS, TH), st.ACCENT), ((dS, TH), (dS, TC), st.GOLD),
                              ((dS, TC), (0, TC), st.BLUE), ((0, TC), (0, TH), st.GOLD)]:
    a2.plot([x0, x1], [y0, y1], color=c, lw=2.4)
    arrow(a2, (x0 + 0.45 * (x1 - x0), y0 + 0.45 * (y1 - y0)),
          (x0 + 0.55 * (x1 - x0), y0 + 0.55 * (y1 - y0)), c, lw=0, ms=14)
for lab, x, y, dx, dy in [("1", 0, TH, -0.45, 8), ("2", dS, TH, 0.15, 8),
                          ("3", dS, TC, 0.15, -25), ("4", 0, TC, -0.45, -25)]:
    a2.plot(x, y, "o", color=st.TEXT, ms=5)
    a2.text(x + dx, y + dy, lab, fontsize=13)
a2.text(dS / 2, (TH + TC) / 2, r"$W = (T_H - T_C)\,\Delta S$" + "\n= 1.15 kJ", ha="center",
        va="center", fontsize=11)
a2.text(dS / 2, TC / 2, r"$Q_C = T_C\,\Delta S$" + "\n= 1.73 kJ", ha="center", va="center",
        fontsize=11, color=st.BLUE)
a2.set_xlim(-1.2, dS + 1.4)
a2.set_ylim(0, 580)
a2.set_xlabel(r"entropy $S - S_1$ (J/K)")
a2.set_ylabel("temperature T (K)")
a2.set_title("(b) T-S diagram", fontsize=12, loc="left")
fig.tight_layout()
save(fig, "carnot-pv-ts.svg")


# ---- 3. Carnot stacking proof ----------------------------------------------
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.5, 4.6), gridspec_kw={"width_ratios": [1.45, 1]})
for ax in (a1, a2):
    ax.axis("off")
    ax.set_ylim(0, 8.4)
a1.set_xlim(0, 14)
box(a1, 0.5, 6.6, 13.0, 1.4, st.ACCENT, r"hot reservoir at $T_H$")
box(a1, 0.5, 0.4, 13.0, 1.4, st.BLUE, r"cold reservoir at $T_C$")
for x, lab in [(4.0, "engine X"), (10.0, "Carnot\nreversed")]:
    a1.add_patch(Circle((x, 4.2), 1.05, fc=st.GRAY, alpha=0.18, ec=st.GRAY, lw=1.4))
    a1.text(x, 4.2, lab, ha="center", va="center", fontsize=10.5)
arrow(a1, (4.0, 6.55), (4.0, 5.3), st.ACCENT, lw=2.4, ms=18)
a1.text(4.3, 5.9, r"$Q_H'$", fontsize=13, color=st.ACCENT, va="center")
arrow(a1, (4.0, 3.1), (4.0, 1.85), st.BLUE, lw=2.4, ms=18)
a1.text(4.3, 2.5, r"$Q_C' = Q_H' - W$", fontsize=12, color=st.BLUE, va="center")
arrow(a1, (10.0, 5.3), (10.0, 6.55), st.ACCENT, lw=3.2, ms=20)
a1.text(10.3, 5.9, r"$Q_H$", fontsize=13, color=st.ACCENT, va="center")
arrow(a1, (10.0, 1.85), (10.0, 3.1), st.BLUE, lw=3.2, ms=20)
a1.text(10.3, 2.5, r"$Q_C = Q_H - W$", fontsize=12, color=st.BLUE, va="center")
arrow(a1, (5.1, 4.2), (8.9, 4.2), st.GOLD, lw=2.6, ms=18)
a1.text(7.0, 4.5, r"$W$", fontsize=13, color=st.GOLD, ha="center")
a1.set_title("(a) engine X drives a reversed Carnot engine", fontsize=12, loc="left")
a2.set_xlim(0, 10)
box(a2, 0.5, 6.6, 9.0, 1.4, st.ACCENT, r"hot reservoir at $T_H$")
box(a2, 0.5, 0.4, 9.0, 1.4, st.BLUE, r"cold reservoir at $T_C$")
a2.add_patch(Circle((5.0, 4.2), 1.05, fc=st.GRAY, alpha=0.18, ec=st.GRAY, lw=1.4))
a2.text(5.0, 4.2, "X + R", ha="center", va="center", fontsize=10.5)
arrow(a2, (5.0, 1.85), (5.0, 3.1), st.BLUE, lw=2.4, ms=18)
arrow(a2, (5.0, 5.3), (5.0, 6.55), st.ACCENT, lw=2.4, ms=18)
a2.text(5.3, 2.5, r"$Q_H - Q_H'$", fontsize=12, color=st.BLUE, va="center")
a2.text(5.3, 5.9, r"$Q_H - Q_H'$", fontsize=12, color=st.ACCENT, va="center")
a2.text(7.2, 4.2, "no work", fontsize=11, va="center")
a2.set_title("(b) net effect of the pair", fontsize=12, loc="left")
fig.tight_layout()
save(fig, "carnot-stacking.svg")


# ---- 4. G(T) of ice, liquid water, and steam at 1 bar ----------------------
# Constant heat capacities per phase, anchored to standard data at 298.15 K
# (liquid, ideal-gas steam) and to the enthalpy and entropy of fusion at 273.15 K.
Hl0, Sl0, Cl = -285.83e3, 69.95, 75.3
Hv0, Sv0, Cgv = -241.83e3, 188.84, 33.6
Cs, Tm, dHf = 38.0, 273.15, 6.01e3
Hl = lambda T: Hl0 + Cl * (T - 298.15)
Sl = lambda T: Sl0 + Cl * np.log(T / 298.15)
Hv = lambda T: Hv0 + Cgv * (T - 298.15)
Sv = lambda T: Sv0 + Cgv * np.log(T / 298.15)
Hs = lambda T: Hl(Tm) - dHf + Cs * (T - Tm)
Ss = lambda T: Sl(Tm) - dHf / Tm + Cs * np.log(T / Tm)
G = {"ice": lambda T: Hs(T) - T * Ss(T), "liquid": lambda T: Hl(T) - T * Sl(T),
     "steam": lambda T: Hv(T) - T * Sv(T)}
Tb = brentq(lambda T: G["steam"](T) - G["liquid"](T), 350, 400)
print("model boiling point at 1 bar: %.2f K" % Tb)
T = np.linspace(230, 430, 600)
ref = G["liquid"](Tm)
col = {"ice": st.BLUE, "liquid": st.GREEN, "steam": st.ACCENT}
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.5, 4.4))
stable = np.argmin(np.vstack([G[k](T) for k in G]), axis=0)
for i, k in enumerate(G):
    g = (G[k](T) - ref) / 1e3
    a1.plot(T, g, color=col[k], lw=1.2, ls="--", alpha=0.8)
    m = stable == i
    a1.plot(T[m], g[m], color=col[k], lw=3.0, label=k)
a1.axvline(Tm, color=st.GRAY, lw=0.8, ls=":")
a1.axvline(Tb, color=st.GRAY, lw=0.8, ls=":")
a1.text(Tm + 2, 3.5, r"$T_m$", fontsize=12)
a1.text(Tb + 2, 3.5, r"$T_b$", fontsize=12)
a1.set_xlabel("temperature T (K)")
a1.set_ylabel(r"$G - G_{\mathrm{liquid}}(273.15\ \mathrm{K})$ (kJ/mol)")
a1.set_ylim(-15, 11)
a1.legend(loc="lower left", fontsize=11)
a1.set_title("(a) molar Gibbs free energy", fontsize=12, loc="left")
for k in ("ice", "steam"):
    a2.plot(T, (G[k](T) - G["liquid"](T)) / 1e3, color=col[k], lw=2.4,
            label=k + " minus liquid")
a2.axhline(0, color=st.GREEN, lw=2.0)
a2.text(236, 0.25, "liquid", color=st.GREEN, fontsize=11)
a2.axvline(Tm, color=st.GRAY, lw=0.8, ls=":")
a2.axvline(Tb, color=st.GRAY, lw=0.8, ls=":")
a2.set_xlabel("temperature T (K)")
a2.set_ylabel(r"$G - G_{\mathrm{liquid}}$ (kJ/mol)")
a2.set_ylim(-4, 11)
a2.legend(loc="upper right", fontsize=11)
a2.set_title("(b) difference from the liquid", fontsize=12, loc="left")
fig.tight_layout()
save(fig, "water-g-of-t.svg")


# ---- 5. Water and CO2 phase diagrams ---------------------------------------
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.5, 4.8))
w = nd.sat("water")
Tt, Pt = nd.WATER_TRIPLE
Tcw, Pcw = nd.WATER_CRIT
Tsub = np.linspace(200, Tt, 200)
Tmel = np.linspace(251.165, Tt, 200)
a1.semilogy(Tsub - 273.15, nd.water_sublimation_P(Tsub) * 10, color=st.BLUE, lw=2.2)
a1.semilogy(Tmel - 273.15, nd.water_melting_P(Tmel) * 10, color=st.GREEN, lw=2.2)
a1.semilogy(np.r_[Tt, w["T_K"]] - 273.15, np.r_[Pt, w["P_MPa"]] * 10, color=st.ACCENT, lw=2.2)
a1.plot(Tt - 273.15, Pt * 10, "o", color=st.TEXT, ms=6)
a1.plot(Tcw - 273.15, Pcw * 10, "o", color=st.TEXT, ms=6)
a1.axhline(1.01325, color=st.GRAY, lw=0.9, ls="--")
a1.text(-68, 1.4, "1 atm", fontsize=10)
a1.text(12, 4e-4, "triple point\n0.01 °C, 0.0061 bar", fontsize=10)
a1.text(Tcw - 273.15 - 5, 400, "critical point\n374 °C, 221 bar", fontsize=10, ha="right")
a1.text(-45, 30, "ice", fontsize=13)
a1.text(150, 300, "liquid", fontsize=13)
a1.text(200, 0.05, "vapor", fontsize=13)
a1.set_xlim(-75, 420)
a1.set_ylim(1e-5, 1e4)
a1.set_xlabel("temperature (°C)")
a1.set_ylabel("pressure (bar)")
a1.set_title(r"(a) water", fontsize=12, loc="left")
c = nd.sat("co2")
Tt, Pt = nd.CO2_TRIPLE
Tcc, Pcc = nd.CO2_CRIT
Tsub = np.linspace(150, Tt, 200)
Tmel = np.linspace(Tt, 330, 200)
a2.add_patch(Rectangle((Tcc - 273.15, Pcc * 10), 80, 1e4, color=st.GOLD, alpha=0.12, lw=0))
a2.semilogy(Tsub - 273.15, nd.co2_sublimation_P(Tsub) * 10, color=st.BLUE, lw=2.2)
a2.semilogy(Tmel - 273.15, nd.co2_melting_P(Tmel) * 10, color=st.GREEN, lw=2.2)
a2.semilogy(c["T_K"] - 273.15, c["P_MPa"] * 10, color=st.ACCENT, lw=2.2)
a2.plot(Tt - 273.15, Pt * 10, "o", color=st.TEXT, ms=6)
a2.plot(Tcc - 273.15, Pcc * 10, "o", color=st.TEXT, ms=6)
a2.axhline(1.01325, color=st.GRAY, lw=0.9, ls="--")
a2.text(-118, 1.3, "1 atm", fontsize=10)
# storage geotherm: 15 C + 25 C/km, hydrostatic pressure
z = np.linspace(0, 3000, 200)
a2.semilogy(15 + 0.025 * z, (0.101325 + 9.81e-3 * z) * 10, color=st.GOLD, lw=2.2, ls="--")
for zz in (1000, 2000, 3000):
    a2.plot(15 + 0.025 * zz, (0.101325 + 9.81e-3 * zz) * 10, "o", color=st.GOLD, ms=5)
    a2.text(15 + 0.025 * zz + 2, (0.101325 + 9.81e-3 * zz) * 10 * 0.62, "%d km" % (zz // 1000),
            fontsize=10, color=st.GOLD)
a2.text(-50, 1.4, "triple point\n−56.6 °C, 5.18 bar", fontsize=10)
a2.text(25, 150, "critical point\n31.0 °C, 73.8 bar", fontsize=10, ha="right")
a2.text(37, 3000, "supercritical", fontsize=10.5, color=st.GOLD)
a2.text(-110, 300, "solid", fontsize=13)
a2.text(-30, 1000, "liquid", fontsize=13)
a2.text(-20, 0.08, "vapor", fontsize=13)
a2.set_xlim(-120, 95)
a2.set_ylim(1e-2, 1e4)
a2.set_xlabel("temperature (°C)")
a2.set_ylabel("pressure (bar)")
a2.set_title(r"(b) carbon dioxide", fontsize=12, loc="left")
fig.tight_layout()
save(fig, "phase-diagrams.svg")


# ---- 6. van der Waals isotherms of CO2 -------------------------------------
Tcc, Pcc = nd.CO2_CRIT
Pcc *= 1e6
a_w = 27 * R ** 2 * Tcc ** 2 / (64 * Pcc)
b_w = R * Tcc / (8 * Pcc)
vdw = lambda V, T: R * T / (V - b_w) - a_w / V ** 2


def vdw_roots(T, P):
    r = np.roots([P, -(P * b_w + R * T), a_w, -a_w * b_w])
    return np.sort(r[np.abs(r.imag) < 1e-9].real)


def equal_area(T):
    Ps = np.linspace(0.3e6, Pcc, 3000)
    three = [p for p in Ps if len(vdw_roots(T, p)) == 3]

    def area(P):
        r = vdw_roots(T, P)
        return R * T * math.log((r[-1] - b_w) / (r[0] - b_w)) + a_w * (1 / r[-1] - 1 / r[0]) \
            - P * (r[-1] - r[0])
    P0 = brentq(area, three[0] * 1.0001, three[-1] * 0.9999)
    return P0, vdw_roots(T, P0)


fig, ax = plt.subplots(figsize=(7.4, 4.8))
Mc = 44.01e-3
ax.fill(np.r_[Mc / c["rho_l"], (Mc / c["rho_v"])[::-1]] * 1e6,
        np.r_[c["P_MPa"], c["P_MPa"][::-1]], color=st.GRAY, alpha=0.18, lw=0)
ax.text(300, 3.0, "two phases\n(NIST data)", fontsize=10, ha="center")
V = np.geomspace(b_w * 1.08, 3e-3, 800)
for T, col_ in [(260.0, st.BLUE), (280.0, st.GREEN), (Tcc, st.GOLD), (330.0, st.ACCENT)]:
    ax.plot(V * 1e6, vdw(V, T) / 1e6, color=col_, lw=2.0,
            label="%.0f K" % T + (" ($T_c$)" if T == Tcc else ""))
P0, r = equal_area(280.0)
ax.plot([r[0] * 1e6, r[-1] * 1e6], [P0 / 1e6] * 2, color=st.GREEN, lw=1.4, ls="--")
Vf = np.geomspace(r[0], r[-1], 400)
pf = vdw(Vf, 280.0) / 1e6
ax.fill_between(Vf * 1e6, pf, P0 / 1e6, where=pf < P0 / 1e6, color=st.GREEN, alpha=0.25, lw=0)
ax.fill_between(Vf * 1e6, pf, P0 / 1e6, where=pf > P0 / 1e6, color=st.GREEN, alpha=0.25, lw=0)
ax.plot(3 * b_w * 1e6, Pcc / 1e6, "o", color=st.GOLD, ms=6)
ax.set_xscale("log")
ax.set_xlim(45, 3000)
ax.set_ylim(0, 10)
ax.set_xlabel(r"molar volume $\overline{V}$ (cm$^3$/mol)")
ax.set_ylabel("pressure P (MPa)")
ax.legend(loc="upper right", fontsize=10.5, title="van der Waals", title_fontsize=10.5)
fig.tight_layout()
save(fig, "vdw-isotherms.svg")
print("vdW 280 K coexistence: %.3f MPa" % (P0 / 1e6))


# ---- 7. CO2 compressibility and storage density -----------------------------
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.5, 4.5))
for T, col_ in [(310, st.ACCENT), (350, st.BLUE)]:
    d = nd.single_phase(nd.load("co2_isotherm_%dK.tsv" % T))
    Z = d["P_MPa"] * 1e6 * Mc / (d["rho"] * R * T)
    a1.plot(d["P_MPa"], Z, color=col_, lw=2.4, label="%d K, NIST" % T)
    Pv = np.linspace(0.1, 30, 300)
    Zv = [p * 1e6 * vdw_roots(T, p * 1e6)[-1] / (R * T) for p in Pv]
    a1.plot(Pv, Zv, color=col_, lw=1.6, ls="--", label="%d K, van der Waals" % T)
a1.axhline(1, color=st.GRAY, lw=1.2, ls=":")
a1.text(22, 1.02, "ideal gas", fontsize=10.5)
a1.set_xlabel("pressure P (MPa)")
a1.set_ylabel(r"compressibility factor $Z = P\overline{V}/RT$")
a1.set_xlim(0, 30)
a1.set_ylim(0, 1.1)
a1.legend(loc="lower right", fontsize=10)
a1.set_title(r"(a) CO$_2$ compressibility", fontsize=12, loc="left")
geo = nd.load("co2_geotherm.tsv")
a2.plot(geo["rho"], geo["z_m"] / 1000, color=st.ACCENT, lw=2.4, label=r"CO$_2$, NIST")
a2.plot(geo["P_MPa"] * 1e6 * Mc / (R * geo["T_K"]), geo["z_m"] / 1000, color=st.GRAY, lw=1.8,
        ls="--", label="ideal gas")
zc = (nd.CO2_CRIT[1] - 0.101325) / 9.81e-3
a2.axhline(zc / 1000, color=st.GOLD, lw=1.2, ls=":")
a2.text(760, zc / 1000 - 0.06, "P = $P_c$", fontsize=10.5, color=st.GOLD, ha="right")
a2.set_ylim(3, 0)
a2.set_xlim(0, 800)
a2.set_xlabel(r"density (kg/m$^3$)")
a2.set_ylabel("depth (km)")
a2.legend(loc="lower left", fontsize=10)
a2.set_title("(b) density along a geotherm", fontsize=12, loc="left")
fig.tight_layout()
save(fig, "co2-compressibility.svg")


# ---- 8. Vapor-compression loop ---------------------------------------------
fig, ax = plt.subplots(figsize=(7.6, 5.0))
ax.axis("off")
ax.set_xlim(0, 12)
ax.set_ylim(0, 8.6)
box(ax, 3.0, 6.0, 6.0, 1.1, st.ACCENT, "condenser")
box(ax, 3.0, 1.4, 6.0, 1.1, st.BLUE, "evaporator")
box(ax, 9.6, 3.4, 1.8, 1.6, st.GOLD, "com-\npressor", fs=10)
box(ax, 0.6, 3.6, 1.8, 1.2, st.GRAY, "expansion\nvalve", fs=9.5)
lc = st.TEXT
for p0, p1 in [((9.0, 1.95), (10.5, 1.95)), ((10.5, 1.95), (10.5, 3.35)),
               ((10.5, 5.05), (10.5, 6.55)), ((10.5, 6.55), (9.05, 6.55)),
               ((3.0, 6.55), (1.5, 6.55)), ((1.5, 6.55), (1.5, 4.85)),
               ((1.5, 3.55), (1.5, 1.95)), ((1.5, 1.95), (2.95, 1.95))]:
    ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=lc, lw=1.6)
for p0, p1 in [((10.5, 2.4), (10.5, 2.9)), ((9.9, 6.55), (9.4, 6.55)),
               ((1.5, 6.0), (1.5, 5.5)), ((2.2, 1.95), (2.7, 1.95))]:
    arrow(ax, p0, p1, lc, lw=1.6, ms=14)
for lab, x, y in [("1", 10.75, 2.3), ("2", 10.75, 5.6), ("3", 1.0, 5.6), ("4", 1.0, 2.3)]:
    ax.text(x, y, lab, fontsize=13, fontweight="bold")
arrow(ax, (6.0, 7.2), (6.0, 8.3), st.ACCENT, lw=3, ms=20)
ax.text(6.3, 7.75, r"$Q_H$ to the house", fontsize=12, color=st.ACCENT, va="center")
arrow(ax, (6.0, 0.2), (6.0, 1.3), st.BLUE, lw=3, ms=20)
ax.text(6.3, 0.75, r"$Q_C$ from outdoor air or ground", fontsize=12, color=st.BLUE, va="center")
arrow(ax, (11.95, 4.2), (11.45, 4.2), st.GOLD, lw=3, ms=18)
ax.text(11.9, 4.75, r"$W_{\mathrm{in}}$", fontsize=12, color=st.GOLD, ha="center")
ax.text(6.0, 4.85, "high pressure", fontsize=10.5, ha="center")
ax.text(6.0, 3.55, "low pressure", fontsize=10.5, ha="center")
ax.plot([3.0, 9.0], [4.2, 4.2], color=st.GRAY, lw=0.8, ls=":")
save(fig, "vapor-compression-loop.svg")


# ---- 9. Vapor-compression cycle of R-134a on T-s and P-h -------------------
r = nd.sat("r134a")
pts = nd.load("r134a_sat_points.tsv")
ib = nd.load("r134a_isobar_1p15992MPa.tsv")
sp = lambda T: {k: pts[k][int(np.argmin(abs(pts["T_K"] - T)))] for k in pts}
e, cnd = sp(263.15), sp(318.15)
h1, s1 = e["h_v"], e["s_v"]
h3, s3 = cnd["h_l"], cnd["s_l"]
h2s = float(np.interp(s1, ib["s"], ib["h"]))
h2 = h1 + (h2s - h1) / 0.75
s2 = float(np.interp(h2, ib["h"], ib["s"]))
T2 = float(np.interp(h2, ib["h"], ib["T_K"]))
T2s = float(np.interp(s1, ib["s"], ib["T_K"]))
h4 = h3
x4 = (h4 - e["h_l"]) / (e["h_v"] - e["h_l"])
s4 = e["s_l"] + x4 * (e["s_v"] - e["s_l"])
print("R-134a cycle: T2s %.1f C, T2 %.1f C, x4 %.3f, COP %.3f" % (T2s - 273.15, T2 - 273.15, x4,
                                                                 (h2 - h3) / (h2 - h1)))
m = ib["h"] <= h2 + 0.01
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.5, 4.6))
dome_s = np.r_[r["s_l"], r["s_v"][::-1]]
dome_T = np.r_[r["T_K"], r["T_K"][::-1]] - 273.15
dome_h = np.r_[r["h_l"], r["h_v"][::-1]]
dome_P = np.r_[r["P_MPa"], r["P_MPa"][::-1]]
a1.plot(dome_s, dome_T, color=st.GRAY, lw=1.4)
a2.semilogy(dome_h, dome_P, color=st.GRAY, lw=1.4)
Te, Tc_ = -10.0, 45.0
# T-s path
a1.plot([s4, s1], [Te, Te], color=st.BLUE, lw=2.6)
a1.plot([s1, s2], [Te, T2 - 273.15], color=st.GOLD, lw=2.6)
a1.plot([s1, s1], [Te, T2s - 273.15], color=st.GOLD, lw=1.2, ls=":")
iso_s, iso_T = ib["s"][m], ib["T_K"][m] - 273.15
a1.plot(np.r_[s3, cnd["s_v"], iso_s[::-1]], np.r_[Tc_, Tc_, iso_T[::-1]], color=st.ACCENT, lw=2.6)
a1.plot([s3, s4], [Tc_, Te], color=st.TEXT, lw=1.6, ls="--")
a1.axhline(0, color=st.BLUE, lw=0.9, ls=":")
a1.axhline(35, color=st.ACCENT, lw=0.9, ls=":")
a1.text(1.40, 1.5, "outdoor air 0 °C", fontsize=10, color=st.BLUE)
a1.text(1.40, 36.5, "house 35 °C", fontsize=10, color=st.ACCENT)
for lab, x, y, dx, dy in [("1", s1, Te, 0.012, -6), ("2s", s1, T2s - 273.15, -0.06, 2),
                          ("2", s2, T2 - 273.15, 0.012, 1), ("3", s3, Tc_, -0.04, 2),
                          ("4", s4, Te, -0.01, -7)]:
    a1.plot(x, y, "o", color=st.TEXT, ms=5)
    a1.text(x + dx, y + dy, lab, fontsize=12)
a1.set_xlabel(r"specific entropy s (kJ/(kg K))")
a1.set_ylabel("temperature (°C)")
a1.set_xlim(0.85, 1.9)
a1.set_ylim(-40, 105)
a1.set_title("(a) T-s diagram", fontsize=12, loc="left")
Plo, Phi = e["P_MPa"], cnd["P_MPa"]
a2.semilogy([h4, h1], [Plo, Plo], color=st.BLUE, lw=2.6)
a2.semilogy([h1, h2], [Plo, Phi], color=st.GOLD, lw=2.6)
a2.semilogy([h2, h3], [Phi, Phi], color=st.ACCENT, lw=2.6)
a2.semilogy([h3, h4], [Phi, Plo], color=st.TEXT, lw=1.6, ls="--")
for lab, x, y, dx, dy in [("1", h1, Plo, 3, 0.86), ("2", h2, Phi, 3, 1.06), ("3", h3, Phi, -12, 1.06),
                          ("4", h4, Plo, -12, 0.86)]:
    a2.plot(x, y, "o", color=st.TEXT, ms=5)
    a2.text(x + dx, y * dy, lab, fontsize=12)
a2.text((h4 + h1) / 2, Plo * 0.78, "evaporator", fontsize=10, color=st.BLUE, ha="center")
a2.text((h2 + h3) / 2, Phi * 1.12, "condenser", fontsize=10, color=st.ACCENT, ha="center")
a2.text(h2 - 4, 0.52, "compressor", fontsize=10, color=st.GOLD, ha="right")
a2.text(h3 - 6, 0.5, "valve", fontsize=10, color=st.TEXT, ha="right")
a2.set_xlabel("specific enthalpy h (kJ/kg)")
a2.set_ylabel("pressure P (MPa)")
a2.set_xlim(150, 470)
a2.set_ylim(0.05, 5)
a2.set_title("(b) P-h diagram", fontsize=12, loc="left")
fig.tight_layout()
save(fig, "vapor-compression-cycle.svg")


# ---- 10. Endoreversible engine: T-S and power against efficiency -----------
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.5, 4.3))
dS = R * math.log(2)
a1.axhline(500, color=st.ACCENT, lw=1.4, ls=":")
a1.axhline(300, color=st.BLUE, lw=1.4, ls=":")
a1.text(dS + 0.3, 505, r"hot reservoir $T_H$ = 500 K", fontsize=10.5, color=st.ACCENT)
a1.text(dS + 0.3, 278, r"cold reservoir $T_C$ = 300 K", fontsize=10.5, color=st.BLUE)
a1.add_patch(Rectangle((0, 320), dS, 160, color=st.GRAY, alpha=0.22, lw=0))
for (x0, y0), (x1, y1), c_ in [((0, 480), (dS, 480), st.ACCENT), ((dS, 480), (dS, 320), st.GOLD),
                               ((dS, 320), (0, 320), st.BLUE), ((0, 320), (0, 480), st.GOLD)]:
    a1.plot([x0, x1], [y0, y1], color=c_, lw=2.4)
a1.annotate("", xy=(dS / 2, 500), xytext=(dS / 2, 480),
            arrowprops=dict(arrowstyle="<->", color=st.TEXT, lw=1.0))
a1.annotate("", xy=(dS / 2, 300), xytext=(dS / 2, 320),
            arrowprops=dict(arrowstyle="<->", color=st.TEXT, lw=1.0))
a1.text(dS / 2 + 0.2, 455, "20 K", fontsize=10)
a1.text(dS / 2 + 0.2, 330, "20 K", fontsize=10)
a1.text(dS / 2, 400, "W", fontsize=13, ha="center")
a1.set_xlim(-0.8, dS + 6.5)
a1.set_ylim(250, 560)
a1.set_xlabel(r"entropy of the gas $S - S_1$ (J/K)")
a1.set_ylabel("temperature T (K)")
a1.set_title("(a) cycle with finite temperature drops", fontsize=12, loc="left")
tr = 0.6
rr_ = np.linspace(tr, 1, 400)
Pw = (1 - rr_) * (1 - tr / rr_)
a2.plot(1 - rr_, Pw, color=st.GOLD, lw=2.6)
eca = 1 - math.sqrt(tr)
a2.plot(eca, (1 - math.sqrt(tr)) ** 2, "o", color=st.ACCENT, ms=7)
a2.text(eca, (1 - math.sqrt(tr)) ** 2 + 0.003,
        r"maximum power, $\eta = 1 - \sqrt{T_C/T_H}$ = 0.225", fontsize=10.5, color=st.ACCENT, ha="center")
a2.plot(1 - tr, 0, "o", color=st.BLUE, ms=7)
a2.text(1 - tr - 0.01, 0.004, r"$\eta_{\mathrm{Carnot}}$ = 0.40" + "\nzero power", fontsize=10.5,
        color=st.BLUE, ha="right")
a2.set_xlabel(r"efficiency $\eta$")
a2.set_ylabel(r"power $\dot{W} / (K T_H)$")
a2.set_xlim(0, 0.45)
a2.set_ylim(0, 0.065)
a2.set_title(r"(b) power against efficiency, $T_C/T_H$ = 0.6", fontsize=12, loc="left")
fig.tight_layout()
save(fig, "endoreversible-power.svg")


# ---- 11. Geothermal plant schematics ---------------------------------------
fig, axes = plt.subplots(1, 3, figsize=(13.5, 4.8))
HOT, COLD, STEAM, ORC = st.ACCENT, st.BLUE, st.GOLD, st.GREEN


def well(ax, x, color, up=True):
    ax.add_patch(Rectangle((x - 0.12, 0.3), 0.24, 2.4, color=color, alpha=0.6, lw=0))
    if up:
        arrow(ax, (x, 1.0), (x, 2.2), color, lw=2, ms=13)
    else:
        arrow(ax, (x, 2.2), (x, 1.0), color, lw=2, ms=13)


def turbine(ax, x, y, label="turbine"):
    ax.fill([x - 0.5, x + 0.5, x + 0.5, x - 0.5], [y - 0.3, y - 0.65, y + 0.65, y + 0.3],
            color=st.GRAY, alpha=0.3, lw=0)
    ax.plot([x - 0.5, x + 0.5, x + 0.5, x - 0.5, x - 0.5], [y - 0.3, y - 0.65, y + 0.65, y + 0.3, y - 0.3],
            color=st.GRAY, lw=1.3)
    ax.text(x, y - 1.0, label, ha="center", fontsize=9.5)
    arrow(ax, (x + 0.5, y), (x + 1.3, y), st.GOLD, lw=2.4, ms=15)
    ax.text(x + 0.9, y + 0.15, "W", fontsize=11, color=st.GOLD, ha="center")


for ax, title in zip(axes, ["(a) dry steam", "(b) single flash", "(c) binary"]):
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 8.2)
    ax.add_patch(Rectangle((0, 0), 10, 0.3, color=st.GRAY, alpha=0.25, lw=0))
    ax.plot([0, 10], [2.7, 2.7], color=st.GRAY, lw=1.0)
    ax.text(9.9, 2.85, "surface", fontsize=9, ha="right")
    ax.text(5, 0.6, "reservoir", fontsize=9.5, ha="center")
    ax.set_title(title, fontsize=12, loc="left")
ax = axes[0]
well(ax, 1.5, STEAM)
ax.plot([1.5, 1.5, 3.2], [2.7, 6.0, 6.0], color=STEAM, lw=2.2)
turbine(ax, 3.7, 6.0)
box(ax, 5.6, 3.6, 2.0, 1.0, COLD, "condenser", fs=9.5)
ax.plot([4.2, 4.2, 6.6, 6.6], [5.7, 5.2, 5.2, 4.65], color=STEAM, lw=2.2)
ax.plot([6.6, 6.6, 8.5, 8.5], [3.55, 3.1, 3.1, 2.7], color=COLD, lw=2.2)
well(ax, 8.5, COLD, up=False)
ax.text(1.75, 4.3, "steam", fontsize=9.5, color=STEAM)
ax.text(7.0, 3.25, "condensate", fontsize=9.5, color=COLD)
ax = axes[1]
well(ax, 1.5, HOT)
ax.plot([1.5, 1.5], [2.7, 3.9], color=HOT, lw=2.2)
ax.add_patch(Rectangle((1.0, 3.9), 1.0, 1.6, fc=st.GRAY, alpha=0.25, ec=st.GRAY, lw=1.3))
ax.text(1.5, 4.7, "sepa-\nrator", fontsize=9, ha="center", va="center")
ax.text(1.75, 3.1, "brine", fontsize=9.5, color=HOT)
ax.plot([1.5, 1.5, 3.2], [5.5, 6.4, 6.4], color=STEAM, lw=2.2)
turbine(ax, 3.7, 6.4)
box(ax, 5.6, 4.0, 2.0, 1.0, COLD, "condenser", fs=9.5)
ax.plot([4.2, 4.2, 6.6, 6.6], [6.1, 5.6, 5.6, 5.05], color=STEAM, lw=2.2)
ax.plot([2.0, 3.0, 3.0, 8.5, 8.5], [4.1, 4.1, 3.2, 3.2, 2.7], color=COLD, lw=2.2)
ax.plot([6.6, 6.6], [3.95, 3.2], color=COLD, lw=2.2)
well(ax, 8.5, COLD, up=False)
ax.text(3.15, 3.55, "separated brine", fontsize=9, color=COLD)
ax.text(1.75, 6.65, "steam", fontsize=9.5, color=STEAM)
ax = axes[2]
well(ax, 1.5, HOT)
box(ax, 1.0, 3.5, 2.4, 1.0, HOT, "heat\nexchanger", fs=9.5)
ax.plot([1.5, 1.5], [2.7, 3.45], color=HOT, lw=2.2)
ax.plot([2.9, 2.9, 8.5, 8.5], [3.45, 3.1, 3.1, 2.7], color=COLD, lw=2.2)
well(ax, 8.5, COLD, up=False)
ax.plot([2.2, 2.2, 4.2], [4.55, 6.6, 6.6], color=ORC, lw=2.2)
turbine(ax, 4.7, 6.6)
box(ax, 6.4, 4.7, 2.0, 1.0, COLD, "condenser", fs=9.5)
ax.plot([5.2, 5.2, 7.4, 7.4], [6.3, 6.0, 6.0, 5.75], color=ORC, lw=2.2)
ax.plot([7.4, 7.4, 3.2, 3.2], [4.65, 4.2, 4.2, 4.5], color=ORC, lw=2.2)
ax.add_patch(Circle((5.3, 4.2), 0.28, fc=st.GRAY, alpha=0.3, ec=st.GRAY, lw=1.2))
ax.text(5.3, 3.65, "pump", fontsize=9, ha="center")
ax.text(2.4, 7.0, "working fluid", fontsize=9.5, color=ORC)
for p0, p1 in [((2.2, 5.4), (2.2, 5.8)), ((6.3, 6.0), (6.7, 6.0)), ((6.6, 4.2), (6.2, 4.2))]:
    arrow(ax, p0, p1, ORC, lw=0, ms=13)
ax.text(1.75, 3.0, "brine", fontsize=9.5, color=HOT)
fig.tight_layout()
save(fig, "geothermal-plants.svg")


# ---- 12. Finite-source limit -----------------------------------------------
w = nd.sat("water")
S_ = lambda T: nd.sat_at("water", T, w)
d0 = S_(T0)
h0, s0 = d0["h_l"], d0["s_l"]
Tb_ = np.linspace(323.15, 623.15, 200)
q = np.array([S_(t)["h_l"] - h0 for t in Tb_])
ex = np.array([S_(t)["h_l"] - h0 - T0 * (S_(t)["s_l"] - s0) for t in Tb_])
fig, ax = plt.subplots(figsize=(7.2, 4.5))
ax.plot(Tb_ - 273.15, 1 - T0 / Tb_, color=st.ACCENT, lw=2.4,
        label=r"Carnot at fixed $T_b$: $1 - T_0/T_b$")
ax.plot(Tb_ - 273.15, ex / q, color=st.BLUE, lw=2.4,
        label=r"cooling brine: $w_{\max}/q$ (NIST)")
ax.plot(Tb_ - 273.15, 1 - T0 * np.log(Tb_ / T0) / (Tb_ - T0), color=st.BLUE, lw=1.4, ls="--",
        label="cooling brine, constant heat capacity")
ax.set_xlabel(r"brine temperature $T_b$ (°C)")
ax.set_ylabel("maximum fraction of heat converted to work")
ax.set_xlim(50, 350)
ax.set_ylim(0, 0.55)
ax.legend(loc="upper left", fontsize=10)
fig.tight_layout()
save(fig, "finite-source.svg")


# ---- 13. Single-flash plant on T-s and work against separator temperature --
Tr = 523.15
dr = S_(Tr)
hr, sr = dr["h_l"], dr["s_l"]
dc = S_(323.15)


def flash(Ts, eta_t):
    ds = S_(Ts)
    x = (hr - ds["h_l"]) / (ds["h_v"] - ds["h_l"])
    xo = (ds["s_v"] - dc["s_l"]) / (dc["s_v"] - dc["s_l"])
    hos = dc["h_l"] + xo * (dc["h_v"] - dc["h_l"])
    ho = ds["h_v"] - eta_t * (ds["h_v"] - hos)
    return x, ds, ho, x * (ds["h_v"] - ho)


fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.5, 4.6))
a1.plot(np.r_[w["s_l"], w["s_v"][::-1]], np.r_[w["T_K"], w["T_K"][::-1]] - 273.15,
        color=st.GRAY, lw=1.4)
x, ds, ho, _ = flash(423.15, 0.85)
smix = ds["s_l"] + x * (ds["s_v"] - ds["s_l"])
xa = (ho - dc["h_l"]) / (dc["h_v"] - dc["h_l"])
so = dc["s_l"] + xa * (dc["s_v"] - dc["s_l"])
a1.plot([sr, smix], [250, 150], color=HOT, lw=2.2, ls="--")
a1.plot([ds["s_l"], ds["s_v"]], [150, 150], color=st.GRAY, lw=1.2, ls=":")
a1.plot([ds["s_v"], so], [150, 50], color=STEAM, lw=2.4)
a1.plot([ds["s_v"], ds["s_v"]], [150, 50], color=STEAM, lw=1.2, ls=":")
a1.plot([so, dc["s_l"]], [50, 50], color=COLD, lw=2.4)
for lab, xx, yy, dx, dy in [("1", sr, 250, -0.55, 3), ("2", smix, 150, 0.1, 5), ("3", ds["s_l"], 150, -0.55, 3),
                            ("4", ds["s_v"], 150, 0.12, 3), ("5", so, 50, 0.1, 4), ("6", dc["s_l"], 50, -0.5, 4)]:
    a1.plot(xx, yy, "o", color=st.TEXT, ms=5)
    a1.text(xx + dx, yy + dy, lab, fontsize=12)
a1.text(sr + 0.35, 215, "flash", fontsize=10, color=HOT)
a1.text(ds["s_v"] + 0.15, 100, "turbine", fontsize=10, color=STEAM)
a1.text(4.5, 33, "condenser", fontsize=10, color=COLD)
a1.set_xlabel(r"specific entropy s (kJ/(kg K))")
a1.set_ylabel("temperature (°C)")
a1.set_xlim(0, 9.5)
a1.set_ylim(0, 400)
a1.set_title("(a) states of the geofluid", fontsize=12, loc="left")
Tsv = np.linspace(333.15, 513.15, 200)
for eta_t, c_, ls in [(1.0, st.GRAY, "--"), (0.85, st.ACCENT, "-")]:
    wv = np.array([flash(t, eta_t)[3] for t in Tsv])
    a2.plot(Tsv - 273.15, wv, color=c_, lw=2.4, ls=ls,
            label="turbine efficiency %.2f" % eta_t)
    i = int(np.argmax(wv))
    a2.plot(Tsv[i] - 273.15, wv[i], "o", color=c_, ms=6)
a2.axvline(150, color=st.GRAY, lw=0.8, ls=":")
a2.text(152, 124, "mean of 250 °C and 50 °C", fontsize=10)
a2.set_xlabel(r"separator temperature $T_s$ (°C)")
a2.set_ylabel("work per kg of geofluid (kJ/kg)")
a2.set_xlim(60, 240)
a2.set_ylim(0, 140)
a2.legend(loc="lower center", fontsize=10)
a2.set_title("(b) choice of separator temperature", fontsize=12, loc="left")
fig.tight_layout()
save(fig, "flash-plant.svg")


# ---- 14. Binary plant heat exchanger ----------------------------------------
bi, bo = S_(423.15), S_(343.15)
qb = bi["h_l"] - bo["h_l"]
qq = np.linspace(0, qb, 100)
Tbrine = np.array([float(np.interp(bo["h_l"] + qv, w["h_l"], w["T_K"])) for qv in qq]) - 273.15
fig, ax = plt.subplots(figsize=(7.2, 4.5))
ax.plot(qq, Tbrine, color=HOT, lw=2.6, label="brine, 150 °C to 70 °C")
ax.plot([0, qb], [65, 65], color=COLD, lw=2.4, label="working fluid boiling at 65 °C")
ax.plot([0, qb], [65, 145], color=ORC, lw=2.4, label="working fluid heated from 65 °C to 145 °C")
ax.fill_between(qq, Tbrine, 65, color=COLD, alpha=0.12, lw=0)
ax.fill_between(qq, Tbrine, 65 + 80 * qq / qb, color=ORC, alpha=0.25, lw=0)
ax.set_xlabel("heat transferred (kJ per kg of brine)")
ax.set_ylabel("temperature (°C)")
ax.set_xlim(0, qb)
ax.set_ylim(50, 160)
ax.legend(loc="upper left", fontsize=10)
fig.tight_layout()
save(fig, "binary-heat-exchanger.svg")
