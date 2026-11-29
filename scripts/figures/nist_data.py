"""Fluid property tables from the NIST Chemistry WebBook (SRD 69,
Thermophysical Properties of Fluid Systems), trimmed into scripts/figures/nist/.

Saturation tables: T_K, P_MPa, rho_l, h_l, s_l, rho_v, h_v, s_v.
Isotherm and isobar tables: T_K, P_MPa, rho, h, s, phase.
Units: K, MPa, kg/m3, kJ/kg, kJ/(kg K), default WebBook reference states.
"""
import os
import numpy as np

HERE = os.path.join(os.path.dirname(__file__), "nist")

# Triple and critical points (WebBook values for the same equations of state).
WATER_TRIPLE = (273.16, 611.657e-6)      # K, MPa (IAPWS R14-08)
WATER_CRIT = (647.096, 22.064)
CO2_TRIPLE = (216.592, 0.51795)
CO2_CRIT = (304.1282, 7.3773)
M = {"water": 18.015, "co2": 44.010, "r134a": 102.03, "r290": 44.096}  # g/mol


def load(name):
    """Return a dict of columns (numpy arrays; 'phase' stays a list)."""
    path = os.path.join(HERE, name)
    rows = [ln.rstrip("\n").split("\t") for ln in open(path) if not ln.startswith("#")]
    head, data = rows[0], rows[1:]
    out = {}
    for j, k in enumerate(head):
        col = [r[j] for r in data]
        out[k] = col if k == "phase" else np.array(col, dtype=float)
    return out


def sat(fluid):
    """Saturation table sorted by temperature (near-critical rows are appended)."""
    d = load(fluid + "_sat.tsv")
    T, i = np.unique(d["T_K"], return_index=True)
    return {k: v[i] for k, v in d.items()}


def sat_at(fluid, T, table=None):
    """Saturation properties at temperature T (K), linear in T, ln P in 1/T."""
    d = table or sat(fluid)
    o = {k: float(np.interp(T, d["T_K"], d[k])) for k in d if k != "T_K"}
    o["P_MPa"] = float(np.exp(np.interp(-1.0 / T, -1.0 / d["T_K"], np.log(d["P_MPa"]))))
    o["T_K"] = T
    return o


def tsat_at(fluid, P):
    """Saturation temperature (K) at pressure P (MPa)."""
    d = sat(fluid)
    return float(-1.0 / np.interp(np.log(P), np.log(d["P_MPa"]), -1.0 / d["T_K"]))


def single_phase(d, phase_drop=("liquid", "vapor")):
    """Drop the duplicated saturation rows an isotherm carries at a phase change."""
    keep = np.ones(len(d["T_K"]), bool)
    for i in range(1, len(keep)):
        if d["P_MPa"][i] == d["P_MPa"][i - 1] and d["T_K"][i] == d["T_K"][i - 1]:
            keep[i] = False
    return {k: (np.array(v)[keep] if k != "phase" else [p for p, q in zip(v, keep) if q])
            for k, v in d.items()}


# ---- Melting and sublimation curves (not in the WebBook fluid tables) -------
# Water: IAPWS R14-08(2011), Revised Release on the Pressure along the Melting
# and Sublimation Curves of Ordinary Water Substance (ice Ih).
# CO2: R. Span and W. Wagner, J. Phys. Chem. Ref. Data 25, 1509 (1996).

def water_melting_P(T):
    """Ice Ih melting pressure (MPa), 251.165 K <= T <= 273.16 K."""
    th = np.asarray(T) / WATER_TRIPLE[0]
    a = (0.119539337e7, 0.808183159e5, 0.333826860e4)
    b = (0.300000e1, 0.257500e2, 0.103750e3)
    return WATER_TRIPLE[1] * (1 + sum(ai * (1 - th ** bi) for ai, bi in zip(a, b)))


def water_sublimation_P(T):
    """Ice Ih sublimation pressure (MPa), 50 K <= T <= 273.16 K."""
    th = np.asarray(T) / WATER_TRIPLE[0]
    a = (-0.212144006e2, 0.273203819e2, -0.610598130e1)
    b = (0.333333333e-2, 0.120666667e1, 0.170333333e1)
    return WATER_TRIPLE[1] * np.exp(sum(ai * th ** bi for ai, bi in zip(a, b)) / th)


def co2_melting_P(T):
    """CO2 melting pressure (MPa), T >= 216.592 K."""
    x = np.asarray(T) / CO2_TRIPLE[0] - 1
    return CO2_TRIPLE[1] * (1 + 1955.5390 * x + 2055.4593 * x ** 2)


def co2_sublimation_P(T):
    """CO2 sublimation pressure (MPa), T <= 216.592 K."""
    y = 1 - np.asarray(T) / CO2_TRIPLE[0]
    return CO2_TRIPLE[1] * np.exp(CO2_TRIPLE[0] / np.asarray(T) *
                                  (-14.740846 * y + 2.4327015 * y ** 1.9 - 5.3061778 * y ** 2.9))
