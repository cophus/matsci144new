"""Kinetics appendix figures: activation barrier and net rate, diffusion and
the chemical diffusion coefficient of a regular solution, and nucleation,
growth, and ripening.

Run from the repo root:
  /Users/cophus/repos/quantem/.venv/bin/python scripts/figures/make_kinetics_figs.py
Set FIGPREVIEW=<dir> to also write PNG previews there.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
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


def darrow(ax, x, y0, y1, color):
    ax.add_patch(FancyArrowPatch((x, y0), (x, y1), arrowstyle="<|-|>",
                                 mutation_scale=12, color=color, lw=1.6))


# ---- 1. Activation barrier and net rate --------------------------------------
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.5, 4.3))
s = np.linspace(0, 1, 600)
G1, G2, Gb = 0.0, -1.2, 3.0          # state 1, state 2, barrier top (units of RT)
# smooth path: cosine wells joined through a barrier at s = 0.5
g = np.where(s < 0.5,
             G1 + (Gb - G1) * (1 - np.cos(2 * np.pi * s)) / 2,
             G2 + (Gb - G2) * (1 - np.cos(2 * np.pi * s)) / 2)
a1.plot(s, g, color=st.BLUE, lw=2.6)
a1.axhline(G1, xmin=0.02, xmax=0.62, color=st.GRAY, lw=0.8, ls="--")
a1.axhline(G2, xmin=0.38, xmax=0.98, color=st.GRAY, lw=0.8, ls="--")
a1.axhline(Gb, xmin=0.30, xmax=0.70, color=st.GRAY, lw=0.8, ls="--")
darrow(a1, 0.30, G1, Gb, st.ACCENT)
a1.text(0.285, 2.45, r"$\Delta G^\ddagger$", color=st.ACCENT, ha="right", fontsize=12)
darrow(a1, 0.70, G2, Gb, st.GOLD)
a1.text(0.715, 2.4, r"$\Delta G^\ddagger - \Delta G$", color=st.GOLD, ha="left", fontsize=12)
darrow(a1, 0.90, G2, G1, st.GREEN)
a1.text(0.915, -0.6, r"$-\Delta G$", color=st.GREEN, ha="left", fontsize=12)
a1.text(0.0, -0.45, "state 1", fontsize=11)
a1.text(0.85, -1.55, "state 2", fontsize=11)
a1.set_xlim(-0.02, 1.12)
a1.set_ylim(-1.9, 3.6)
a1.set_xticks([])
a1.set_yticks([])
a1.set_xlabel("reaction path")
a1.set_ylabel("molar Gibbs free energy")
a1.set_title("(a) forward and backward barriers", fontsize=12, loc="left")

d = np.linspace(-2.5, 6, 400)                   # driving force -dG/RT
a2.plot(d, 1 - np.exp(-d), color=st.BLUE, lw=2.6, label="net rate")
a2.plot(d, d, color=st.GRAY, lw=1.2, ls="--", label="linear, near equilibrium")
a2.axhline(1, color=st.GRAY, lw=0.8, ls=":")
a2.axhline(0, color=st.GRAY, lw=0.8)
a2.axvline(0, color=st.GRAY, lw=0.8)
a2.set_xlim(-2.5, 6)
a2.set_ylim(-3, 2)
a2.set_xlabel(r"driving force $-\Delta G/RT$")
a2.set_ylabel(r"net rate / forward rate at equilibrium")
a2.legend(loc="lower right", fontsize=10)
a2.set_title("(b) net rate against driving force", fontsize=12, loc="left")
fig.tight_layout()
save(fig, "kinetics-barrier.svg")


# ---- 2. Diffusion: spreading and the chemical diffusion coefficient ----------
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.5, 4.3))
x = np.linspace(-6, 6, 600)
for Dt, c in [(0.25, st.BLUE), (1.0, st.GREEN), (4.0, st.ACCENT)]:
    a1.plot(x, np.exp(-x ** 2 / (4 * Dt)) / np.sqrt(4 * np.pi * Dt), color=c, lw=2.4,
            label=r"$Dt/L^2$ = %g" % Dt)
a1.set_xlabel(r"position $x/L$")
a1.set_ylabel(r"concentration $c\,L/N$")
a1.set_xlim(-6, 6)
a1.set_ylim(0, 0.6)
a1.legend(loc="upper right", fontsize=10)
a1.set_title("(a) spreading of a thin layer", fontsize=12, loc="left")

X = np.linspace(0.001, 0.95, 600)
for Om, c in [(0.0, st.BLUE), (4000.0, st.GREEN), (7500.0, st.ACCENT)]:
    a2.plot(X, 1 / (1 - X) - 2 * Om * X / (R * T0), color=c, lw=2.4,
            label=r"$\Omega$ = %g kJ/mol" % (Om / 1000))
Om = 7500.0
xs = 0.5 * (1 - np.sqrt(1 - 2 * R * T0 / Om))
a2.axvspan(xs, 1 - xs, color=st.ACCENT, alpha=0.10, lw=0)
a2.text(0.5, 4.3, "spinodal region\nfor 7.5 kJ/mol", ha="center", fontsize=10, color=st.ACCENT)
a2.axhline(0, color=st.GRAY, lw=0.8)
a2.set_xlim(0, 0.95)
a2.set_ylim(-3, 6)
a2.set_xlabel(r"site fraction $X$")
a2.set_ylabel(r"$D/(BRT)$")
a2.legend(loc="upper left", fontsize=10)
a2.set_title("(b) chemical diffusion coefficient at 298 K", fontsize=12, loc="left")
fig.tight_layout()
save(fig, "kinetics-diffusion.svg")


# ---- 3. Nucleation on a substrate, growth laws, and ripening ------------------
fig, (a1, a2, a3) = plt.subplots(1, 3, figsize=(14.5, 4.3))
gam, Vm, eta = 0.1, 43.9e-6, 0.10
dg = F * eta / Vm
rr = np.linspace(0, 2.5e-9, 400)
Ghom = (-4 / 3 * np.pi * rr ** 3 * dg + 4 * np.pi * rr ** 2 * gam) / (kB * T0)
rs = 2 * gam / dg
Gs = 16 * np.pi * gam ** 3 / (3 * dg ** 2) / (kB * T0)


def S(theta):
    c = np.cos(np.radians(theta))
    return (2 + c) * (1 - c) ** 2 / 4


for lab, fac, c in [("homogeneous", 1.0, st.BLUE),
                    (r"substrate, $\theta$ = 90°", S(90), st.GREEN),
                    (r"substrate, $\theta$ = 60°", S(60), st.ACCENT)]:
    a1.plot(rr * 1e9, fac * Ghom, color=c, lw=2.4, label=lab)
    a1.plot(rs * 1e9, fac * Gs, "o", color=c, ms=6)
a1.axhline(0, color=st.GRAY, lw=0.8)
a1.set_xlim(0, 2.5)
a1.set_ylim(-40, 110)
a1.set_xlabel("nucleus radius r (nm)")
a1.set_ylabel(r"$\Delta G(r)$ in units of $k_B T$")
a1.legend(loc="upper right", fontsize=9.5)
a1.set_title("(a) nucleation at 100 mV", fontsize=12, loc="left")

t = np.linspace(0, 4, 400)
a2.plot(t, t, color=st.BLUE, lw=2.4, label=r"attachment-limited, $r \propto t$")
a2.plot(t, np.sqrt(t), color=st.ACCENT, lw=2.4, label=r"diffusion-limited, $r \propto \sqrt{t}$")
a2.set_xlim(0, 4)
a2.set_ylim(0, 4)
a2.set_xlabel(r"time $t/t_1$")
a2.set_ylabel(r"radius $r/r_1$")
a2.legend(loc="upper left", fontsize=9.5)
a2.set_title("(b) growth laws", fontsize=12, loc="left")

u = np.linspace(0.45, 6, 400)
a3.plot(u, (1 / u) * (1 - 1 / u), color=st.BLUE, lw=2.4)
a3.plot(2, 0.25, "o", color=st.ACCENT, ms=6)
a3.text(2.15, 0.262, "fastest growth\nat $r = 2r^*$", fontsize=10, color=st.ACCENT, va="bottom")
a3.axhline(0, color=st.GRAY, lw=0.8)
a3.axvline(1, color=st.GRAY, lw=0.8, ls="--")
a3.text(0.95, -1.18, "shrink", ha="right", fontsize=10)
a3.text(1.08, -1.18, "grow", ha="left", fontsize=10)
a3.set_xlim(0.45, 6)
a3.set_ylim(-1.3, 0.45)
a3.set_xlabel(r"particle radius $r/r^*$")
a3.set_ylabel(r"growth rate $dr/dt$ (scaled)")
a3.set_title("(c) diffusion-limited ripening", fontsize=12, loc="left")
fig.tight_layout()
save(fig, "kinetics-nucleation-growth.svg")
