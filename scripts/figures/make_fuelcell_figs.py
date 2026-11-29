"""Module 2 figures: fuel cell schematics, Legendre transform, tangent
intercepts, G against extent of reaction, van 't Hoff plot, Ellingham diagram,
iron ore reduction, fuel utilization, fuel cell against Carnot, and the
polarization curve. Thermodynamic data come from thermo_data.py.

Run from the repo root:
  /Users/cophus/repos/quantem/.venv/bin/python scripts/figures/make_fuelcell_figs.py
Set FIGPREVIEW=<dir> to also write PNG previews there.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle
from scipy.optimize import brentq
import figstyle as st
import thermo_data as td

st.apply()
PREVIEW = os.environ.get("FIGPREVIEW")
R, F, T0 = td.R, td.F, td.T0


def save(fig, name):
    st.save(fig, name)
    if PREVIEW:
        fig.savefig(os.path.join(PREVIEW, name.replace(".svg", ".png")),
                    dpi=80, facecolor="white", bbox_inches="tight")
    plt.close(fig)


def arrow(ax, p0, p1, color, lw=1.8, ms=13):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=ms,
                                 color=color, lw=lw))


def rxn_g(nu, T):
    """Reaction dG (kJ/mol) at T with constant dH and dS from 298 K data."""
    dH, dS = td.reaction(nu)
    return dH - T * dS / 1000.0


# ---- 1. PEM and SOFC schematics --------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(12.0, 4.6))
for ax, kind in zip(axes, ["PEM", "SOFC"]):
    ax.axis("off")
    ax.set_xlim(-0.5, 10.5)
    ax.set_ylim(-2.0, 7.0)
    ax.add_patch(Rectangle((2.2, 0), 1.6, 4.4, color=st.GRAY, alpha=0.35))
    ax.add_patch(Rectangle((6.2, 0), 1.6, 4.4, color=st.GRAY, alpha=0.35))
    elec_c = st.ACCENT if kind == "PEM" else st.BLUE
    ax.add_patch(Rectangle((3.8, 0), 2.4, 4.4, color=elec_c, alpha=0.16))
    ax.text(3.0, -0.45, "anode", ha="center", fontsize=11)
    ax.text(7.0, -0.45, "cathode", ha="center", fontsize=11)
    ax.text(5.0, -0.45, "membrane" if kind == "PEM" else "oxide electrolyte",
            ha="center", fontsize=11)
    # external circuit with load
    ax.plot([3.0, 3.0, 4.2], [4.4, 6.2, 6.2], color=st.GRAY, lw=1.6)
    ax.plot([5.8, 7.0, 7.0], [6.2, 6.2, 4.4], color=st.GRAY, lw=1.6)
    ax.add_patch(Rectangle((4.2, 5.8), 1.6, 0.8, fill=False, ec=st.GRAY, lw=1.6))
    ax.text(5.0, 6.2, "load", ha="center", va="center", fontsize=11)
    arrow(ax, (3.0, 5.0), (3.0, 5.9), st.GOLD, lw=2.2)
    arrow(ax, (7.0, 5.9), (7.0, 5.0), st.GOLD, lw=2.2)
    ax.text(2.55, 5.4, "$e^-$", color=st.GOLD, fontsize=12, ha="right")
    ax.text(7.45, 5.4, "$e^-$", color=st.GOLD, fontsize=12)
    # gas feeds
    arrow(ax, (0.0, 3.2), (2.1, 3.2), st.GRAY)
    ax.text(0.0, 3.45, "H$_2$", fontsize=12)
    arrow(ax, (10.0, 3.2), (7.9, 3.2), st.GRAY)
    ax.text(9.6, 3.45, "O$_2$", fontsize=12)
    if kind == "PEM":
        for y in [1.0, 2.0, 3.0]:
            arrow(ax, (3.9, y), (6.1, y), st.ACCENT)
        ax.text(5.0, 3.55, "H$^+$", color=st.ACCENT, ha="center", fontsize=12)
        arrow(ax, (7.9, 1.0), (10.0, 1.0), st.GRAY)
        ax.text(9.3, 0.45, "H$_2$O", fontsize=12)
        ax.text(3.0, -1.25, r"H$_2 \rightarrow$ 2H$^+$ + 2$e^-$", ha="center",
                fontsize=10.5)
        ax.text(7.6, -1.25, r"$\frac{1}{2}$O$_2$ + 2H$^+$ + 2$e^- \rightarrow$ H$_2$O",
                ha="center", fontsize=10.5)
        ax.set_title("PEM fuel cell, 60 to 80 °C", fontsize=12)
    else:
        for y in [1.0, 2.0, 3.0]:
            arrow(ax, (6.1, y), (3.9, y), st.BLUE)
        ax.text(5.0, 3.55, "O$^{2-}$", color=st.BLUE, ha="center", fontsize=12)
        arrow(ax, (2.1, 1.0), (0.0, 1.0), st.GRAY)
        ax.text(0.0, 0.45, "H$_2$O", fontsize=12)
        ax.text(2.6, -1.25, r"H$_2$ + O$^{2-} \rightarrow$ H$_2$O + 2$e^-$",
                ha="center", fontsize=10.5)
        ax.text(7.4, -1.25, r"$\frac{1}{2}$O$_2$ + 2$e^- \rightarrow$ O$^{2-}$",
                ha="center", fontsize=10.5)
        ax.set_title("solid oxide fuel cell, 600 to 1000 °C", fontsize=12)
fig.tight_layout()
save(fig, "fuel-cell-schematic.svg")

# ---- 2. Legendre transform of U(S) -----------------------------------------
fig, ax = plt.subplots(figsize=(6.4, 4.4))
S = np.linspace(0, 3, 200)
U = 1 + 0.25 * S**2
S0 = 1.5
U0 = 1 + 0.25 * S0**2
Tslope = 0.5 * S0
A0 = U0 - Tslope * S0
ax.plot(S, U, color=st.ACCENT, lw=2.6, label="$U(S)$")
ax.plot(S, A0 + Tslope * S, color=st.BLUE, lw=2, ls="--",
        label="tangent, slope $T$")
ax.plot([S0], [U0], "o", color=st.ACCENT, ms=8)
ax.plot([0], [A0], "o", color=st.GOLD, ms=9, zorder=5)
ax.plot([S0, S0 + 0.8], [U0, U0], color=st.GRAY, lw=1.2)
ax.plot([S0 + 0.8, S0 + 0.8], [U0, U0 + 0.8 * Tslope], color=st.GRAY, lw=1.2)
ax.text(S0 + 0.85, U0 + 0.25, "$T$", fontsize=12)
ax.text(S0 + 0.35, U0 - 0.22, "1", fontsize=12)
ax.text(0.08, A0 - 0.12, "$A = U - TS$", color=st.GOLD, fontsize=12, va="top")
ax.axvline(0, color=st.GRAY, lw=1.0)
ax.set_xlim(-0.1, 3)
ax.set_ylim(0, 3.4)
ax.set_xticks([])
ax.set_yticks([])
ax.set_xlabel("entropy $S$")
ax.set_ylabel("internal energy $U$")
ax.legend(fontsize=10.5, loc="upper left")
fig.tight_layout()
save(fig, "legendre-tangent.svg")

# ---- 3. tangent-intercept construction --------------------------------------
fig, ax = plt.subplots(figsize=(6.6, 4.4))
muA0, muB0 = 0.0, -0.6
x = np.linspace(1e-4, 1 - 1e-4, 400)
G = (1 - x) * muA0 + x * muB0 + x * np.log(x) + (1 - x) * np.log(1 - x)
xt = 0.3
Gt = (1 - xt) * muA0 + xt * muB0 + xt * math.log(xt) + (1 - xt) * math.log(1 - xt)
dG = muB0 - muA0 + math.log(xt / (1 - xt))
muA, muB = Gt - xt * dG, Gt + (1 - xt) * dG
ax.plot([0, 1], [muA0, muB0], color=st.GRAY, lw=1.4)
ax.plot(x, G, color=st.ACCENT, lw=2.6, label=r"$\bar{G}(x_B)$")
xx = np.linspace(0, 1, 10)
ax.plot(xx, Gt + (xx - xt) * dG, color=st.BLUE, lw=2, ls="--",
        label=f"tangent at $x_B$ = {xt}")
ax.plot([xt], [Gt], "o", color=st.ACCENT, ms=8)
ax.plot([0, 1], [muA, muB], "o", color=st.GOLD, ms=9, zorder=5)
ax.text(0.08, -0.38, r"$\mu_A$", color=st.GOLD, fontsize=13, va="center")
ax.text(0.95, muB + 0.18, r"$\mu_B$", color=st.GOLD, fontsize=13, ha="right")
ax.text(0.02, muA0 + 0.05, r"$\mu_A^\circ$", color=st.GRAY, fontsize=12)
ax.text(0.98, muB0 + 0.05, r"$\mu_B^\circ$", color=st.GRAY, fontsize=12,
        ha="right")
ax.set_xlim(0, 1)
ax.set_xlabel("mole fraction $x_B$")
ax.set_ylabel(r"molar Gibbs free energy / $RT$")
ax.legend(fontsize=10.5, loc="lower left")
fig.tight_layout()
save(fig, "tangent-intercept.svg")

# ---- 4. G against extent for steam methane reforming at 900 K --------------
T = 900.0
species = {"CH4": -1, "H2O(g)": -1, "CO": 1, "H2": 3}
mu0 = {k: (td.H(k) - T * td.dSf(k) / 1000.0) if k in td.COMPOSITION else 0.0
       for k in species}
xi = np.linspace(1e-6, 1 - 1e-6, 20001)
n = {"CH4": 1 - xi, "H2O(g)": 1 - xi, "CO": xi, "H2": 3 * xi}
ntot = 2 + 2 * xi
Gpure = sum(n[k] * mu0[k] for k in species)
Gmix = R * T / 1000.0 * sum(n[k] * np.log(n[k] / ntot) for k in species)
Gtot = Gpure + Gmix
ref = Gpure[0]
k = np.argmin(Gtot)
fig, ax = plt.subplots(figsize=(6.8, 4.4))
ax.plot(xi, Gpure - ref, color=st.GRAY, lw=1.8, ls="--",
        label="pure species, $\\sum n_i\\mu_i^\\circ$")
ax.plot(xi, Gmix, color=st.BLUE, lw=2, label="mixing, $RT\\sum n_i \\ln x_i$")
ax.plot(xi, Gtot - ref, color=st.ACCENT, lw=2.6, label="total")
ax.plot([xi[k]], [Gtot[k] - ref], "o", color=st.GOLD, ms=9, zorder=5)
ax.text(xi[k], Gtot[k] - ref - 2.0, f"$\\xi$ = {xi[k]:.3f} mol", ha="center",
        va="top", color=st.GOLD, fontsize=11)
ax.set_xlabel(r"extent of reaction $\xi$ (mol)")
ax.set_ylabel(r"$G - G(\xi = 0)$, pure species (kJ)")
ax.set_xlim(0, 1)
ax.legend(fontsize=10.5, loc="upper left")
fig.tight_layout()
save(fig, "gibbs-extent.svg")

# ---- 5. van 't Hoff plot ------------------------------------------------------
fig, ax = plt.subplots(figsize=(6.8, 4.4))
Ts = np.linspace(500, 1300, 200)
for nu, c, lab in [
        ({"CH4": -1, "H2O(g)": -1, "CO": 1, "H2": 3}, st.ACCENT,
         "steam methane reforming"),
        ({"CO": -1, "H2O(g)": -1, "CO2": 1, "H2": 1}, st.BLUE,
         "water-gas shift"),
        ({"N2": -1, "H2": -3, "NH3": 2}, st.GOLD, "ammonia synthesis")]:
    lnK = [-rxn_g(nu, t) * 1000 / (R * t) for t in Ts]
    ax.plot(1000 / Ts, lnK, color=c, lw=2.4, label=lab)
ax.axhline(0, color=st.GRAY, lw=1.0, ls=":")
ax.set_xlabel("$1000/T$ (K$^{-1}$)")
ax.set_ylabel(r"$\ln K$")
sec = ax.secondary_xaxis("top", functions=(lambda u: 1000 / u,
                                           lambda t: 1000 / t))
sec.set_xticks([600, 800, 1000, 1200])
sec.set_xlabel("$T$ (K)")
sec.tick_params(colors=st.GRAY, labelcolor=st.TEXT)
ax.legend(fontsize=10.5, loc="lower left")
fig.tight_layout()
save(fig, "van-t-hoff.svg")

# ---- 6. Ellingham diagram ----------------------------------------------------


def ox(metal, oxide, a, b):
    return {metal: -a, "O2": -1, oxide: b}


lines = [
    ("4Ag + O$_2$ → 2Ag$_2$O", ox("Ag", "Ag2O", 4, 2), st.GRAY, None),
    ("4Cu + O$_2$ → 2Cu$_2$O", ox("Cu", "Cu2O", 4, 2), st.GRAY, None),
    ("2Ni + O$_2$ → 2NiO", ox("Ni", "NiO", 2, 2), st.GRAY, None),
    ("2Fe + O$_2$ → 2FeO", ox("Fe", "FeO", 2, 2), st.GOLD, None),
    ("2H$_2$ + O$_2$ → 2H$_2$O", {"H2": -2, "O2": -1, "H2O(g)": 2}, st.BLUE,
     None),
    ("C + O$_2$ → CO$_2$", {"C": -1, "O2": -1, "CO2": 1}, st.ACCENT, None),
    ("2C + O$_2$ → 2CO", {"C": -2, "O2": -1, "CO": 2}, st.ACCENT, None),
    ("$\\frac{4}{3}$Cr + O$_2$ → $\\frac{2}{3}$Cr$_2$O$_3$",
     ox("Cr", "Cr2O3", 4 / 3, 2 / 3), st.GRAY, None),
    ("Si + O$_2$ → SiO$_2$", ox("Si", "SiO2", 1, 1), st.GRAY, None),
    ("Ti + O$_2$ → TiO$_2$", ox("Ti", "TiO2", 1, 1), st.GRAY, None),
    ("$\\frac{4}{3}$Al + O$_2$ → $\\frac{2}{3}$Al$_2$O$_3$",
     ox("Al", "Al2O3", 4 / 3, 2 / 3), st.GRAY, None),
    ("2Mg + O$_2$ → 2MgO", ox("Mg", "MgO", 2, 2), st.GRAY, 1363.0),
    ("2Ca + O$_2$ → 2CaO", ox("Ca", "CaO", 2, 2), st.GRAY, None),
]
Tmin, Tmax = 300.0, 1700.0
fig, ax = plt.subplots(figsize=(10.5, 7.2))
Tcand = np.linspace(380, 1600, 300)
gl = np.array([[rxn_g(nu, t) for t in Tcand] for _, nu, _, _ in lines])
for p in [1e-10, 1e-20, 1e-30, 1e-40]:
    tt = np.linspace(0, Tmax, 50)
    ax.plot(tt, R * tt * math.log(p) / 1000, color=st.GRAY, lw=0.9, ls=":")
    yiso = R * Tcand * math.log(p) / 1000
    ok = yiso > -1200
    gap = np.min(np.abs(gl - (yiso + 18)), axis=0)
    gap[~ok] = -1
    j = int(np.argmax(gap))
    ax.text(Tcand[j], yiso[j] + 18, f"$10^{{{int(round(math.log10(p)))}}}$ bar",
            fontsize=9.5, color=st.GRAY, ha="center", va="center")
ends = []
for lab, nu, c, tcut in lines:
    tend = tcut or Tmax
    tt = np.linspace(Tmin, tend, 50)
    g = [rxn_g(nu, t) for t in tt]
    ax.plot(tt, g, color=c, lw=2.2 if c != st.GRAY else 1.8)
    ends.append([g[-1], lab, c, tend])
# spread right-hand labels so they do not overlap
ends.sort(key=lambda e: e[0])
ys = [e[0] for e in ends]
for i in range(1, len(ys)):
    ys[i] = max(ys[i], ys[i - 1] + 34)
for (y0, lab, c, tend), y in zip(ends, ys):
    ax.text(Tmax + 25, y, lab, fontsize=10, color=c if c != st.GRAY else st.TEXT,
            va="center")
    ax.plot([tend, Tmax + 18], [y0, y], color=c, lw=0.6, alpha=0.6)
ax.axhline(0, color=st.GRAY, lw=1.0)
ax.set_xlim(0, Tmax)
ax.set_ylim(-1250, 200)
ax.set_xlabel("temperature $T$ (K)")
ax.set_ylabel(r"$\Delta_r G^\circ$ (kJ per mol O$_2$)")
fig.tight_layout()
save(fig, "ellingham.svg")

# ---- 7. gas composition needed to reduce FeO ---------------------------------
Ts = np.linspace(700, 1400, 200)
fH2 = [1 / (1 + math.exp(-rxn_g({"FeO": -1, "H2": -1, "Fe": 1, "H2O(g)": 1},
                                 t) * 1000 / (R * t))) for t in Ts]
fCO = [1 / (1 + math.exp(-rxn_g({"FeO": -1, "CO": -1, "Fe": 1, "CO2": 1},
                                 t) * 1000 / (R * t))) for t in Ts]
fig, ax = plt.subplots(figsize=(6.8, 4.4))
ax.plot(Ts, np.array(fH2) * 100, color=st.BLUE, lw=2.4,
        label="H$_2$ in H$_2$-H$_2$O")
ax.plot(Ts, np.array(fCO) * 100, color=st.ACCENT, lw=2.4,
        label="CO in CO-CO$_2$")
Tx = 979.16
ax.axvline(Tx, color=st.GRAY, lw=1.0, ls=":")
ax.text(Tx + 8, 82, "979 K", fontsize=10.5)
ax.text(1250, 90, "FeO reduced", fontsize=11, ha="center")
ax.text(1250, 38, "Fe oxidized", fontsize=11, ha="center")
ax.set_ylim(30, 100)
ax.set_xlim(700, 1400)
ax.set_xlabel("temperature $T$ (K)")
ax.set_ylabel("minimum reducing gas fraction (%)")
ax.legend(fontsize=10.5, loc="lower left")
fig.tight_layout()
save(fig, "iron-reduction.svg")

# ---- 8. Nernst voltage against fuel utilization at 1073 K ---------------------
T = 1073.15
V0 = -rxn_g({"H2": -1, "O2": -0.5, "H2O(g)": 1}, T) * 1000 / (2 * F)
f = R * T / (2 * F)
U = np.linspace(0, 0.97, 300)
xH2, xH2O = 0.97 * (1 - U), 0.03 + 0.97 * U
V = V0 + f * np.log(xH2 * 0.21**0.5 / xH2O)
fig, ax = plt.subplots(figsize=(6.6, 4.2))
ax.plot(U * 100, V, color=st.ACCENT, lw=2.6)
ax.axhline(V0, color=st.GRAY, lw=1.4, ls="--")
ax.text(2, V0 + 0.008, r"$\mathsf{V}^\circ$ = " + f"{V0:.3f} V", fontsize=11)
for u in [0, 0.5, 0.9]:
    vv = V0 + f * math.log(0.97 * (1 - u) * 0.21**0.5 / (0.03 + 0.97 * u))
    ax.plot([u * 100], [vv], "o", color=st.ACCENT, ms=7)
    ax.text(u * 100 + 2, vv + 0.01, f"{vv:.3f} V", fontsize=10.5)
ax.set_xlim(0, 100)
ax.set_xlabel("fuel utilization (%)")
ax.set_ylabel(r"open-circuit voltage $\mathsf{V}$ (V)")
fig.tight_layout()
save(fig, "fuel-utilization.svg")

# ---- 9. fuel cell efficiency limit against Carnot -----------------------------
dH, dS = td.reaction({"H2": -1, "O2": -0.5, "H2O(g)": 1})
Ts = np.linspace(300, 1500, 300)
eta_fc = (dH - Ts * dS / 1000) / dH
eta_c = 1 - T0 / Ts
Tx = math.sqrt(T0 * dH / (dS / 1000))
fig, ax = plt.subplots(figsize=(6.8, 4.4))
ax.plot(Ts, eta_fc * 100, color=st.ACCENT, lw=2.6,
        label=r"fuel cell, $\Delta_r G^\circ/\Delta_r H^\circ$")
ax.plot(Ts, eta_c * 100, color=st.BLUE, lw=2.4,
        label=r"Carnot, $1 - T_C/T$")
ax.plot([Tx], [(1 - T0 / Tx) * 100], "o", color=st.GOLD, ms=9, zorder=5)
ax.text(Tx + 15, (1 - T0 / Tx) * 100 - 9, f"{Tx:.0f} K", ha="left",
        fontsize=11)
ax.set_xlim(300, 1500)
ax.set_ylim(0, 100)
ax.set_xlabel("temperature $T$ (K)")
ax.set_ylabel("maximum efficiency (%)")
sec = ax.secondary_yaxis("right", functions=(lambda e: e / 100 * -dH * 1000 / (2 * F),
                                             lambda v: v * 2 * F / (-dH * 1000) * 100))
sec.set_ylabel(r"fuel cell $\mathsf{V}^\circ$ (V)")
sec.tick_params(colors=st.GRAY, labelcolor=st.TEXT)
ax.legend(fontsize=10.5, loc="lower right")
fig.tight_layout()
save(fig, "fuel-cell-vs-carnot.svg")

# ---- 10. polarization curve of a model PEM cell -------------------------------
T = 353.15
Vrev = (-rxn_g({"H2": -1, "O2": -0.5, "H2O(l)": 1}, T) * 1000 / (2 * F)
        + R * T / (2 * F) * math.log(0.21**0.5))
i0, ASR, iL = 1e-3, 0.10, 2.0
i = np.linspace(1e-4, 1.995, 2000)
act = 2 * R * T / F * np.arcsinh(i / (2 * i0))
ohm = i * ASR
conc = R * T / (2 * F) * np.log(iL / (iL - i))
V = Vrev - act - ohm - conc
fig, axes = plt.subplots(1, 2, figsize=(12.0, 4.4))
ax = axes[0]
ax.axhline(Vrev, color=st.GRAY, lw=1.4, ls="--")
ax.fill_between(i, Vrev - act, Vrev, color=st.GOLD, alpha=0.35,
                label="activation")
ax.fill_between(i, Vrev - act - ohm, Vrev - act, color=st.BLUE, alpha=0.35,
                label="ohmic")
ax.fill_between(i, V, Vrev - act - ohm, color=st.ACCENT, alpha=0.45,
                label="concentration")
ax.plot(i, V, color=st.TEXT, lw=2.4)
ax.text(0.05, Vrev + 0.02, r"$\mathsf{V}_{\mathrm{rev}}$ = " + f"{Vrev:.3f} V",
        fontsize=11)
ax.set_xlim(0, 2.0)
ax.set_ylim(0, 1.3)
ax.set_xlabel("current density $i$ (A/cm$^2$)")
ax.set_ylabel(r"cell voltage $\mathsf{V}$ (V)")
ax.legend(fontsize=10.5, loc="lower left")
ax = axes[1]
P = i * V
k = np.argmax(P)
ax.plot(i, P, color=st.ACCENT, lw=2.6, label="power density")
ax.plot([i[k]], [P[k]], "o", color=st.GOLD, ms=9, zorder=5)
ax.text(i[k] - 0.05, P[k] + 0.03, f"{P[k]:.2f} W/cm$^2$", ha="right",
        fontsize=11)
ax.set_xlim(0, 2.0)
ax.set_ylim(0, 1.05)
ax.set_xlabel("current density $i$ (A/cm$^2$)")
ax.set_ylabel("power density (W/cm$^2$)")
ax2 = ax.twinx()
ax2.plot(i, V / Vrev * 100, color=st.BLUE, lw=2.2,
         label=r"$\eta_{\mathrm{II}} = \mathsf{V}/\mathsf{V}_{\mathrm{rev}}$")
ax2.set_ylim(0, 105)
ax2.set_ylabel(r"second-law efficiency (%)")
ax2.grid(False)
ax2.spines["right"].set_visible(True)
ax2.tick_params(colors=st.GRAY, labelcolor=st.TEXT)
h1, l1 = ax.get_legend_handles_labels()
h2, l2 = ax2.get_legend_handles_labels()
ax.legend(h1 + h2, l1 + l2, fontsize=10.5, loc="lower center")
fig.tight_layout()
save(fig, "polarization.svg")
