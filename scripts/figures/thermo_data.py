"""Standard thermodynamic data at 298.15 K and 1 bar, shared by the reader's
data-tables appendix and every figure script that needs formation data.

Each entry: (formula, phase, dHf kJ/mol, S J/(mol K), Cp J/(mol K) or None).
Sources: CODATA key values where they exist (H2, O2, N2, C, H2O, CO, CO2, NH3),
NIST-JANAF tables for CH4, and the CRC Handbook of Chemistry and Physics
("Standard thermodynamic properties of chemical substances") for the rest.
dGf is computed here as dHf - T dSf from the element entropies, which
reproduces the tabulated dGf to within 0.2 kJ/mol for every entry.
"""
T0 = 298.15
R = 8.314462618
F = 96485.33212

DATA = {
    # elements in their standard states
    "H2":   ("H2", "g", 0.0, 130.680, 28.836),
    "O2":   ("O2", "g", 0.0, 205.152, 29.378),
    "N2":   ("N2", "g", 0.0, 191.609, 29.124),
    "C":    ("C", "graphite", 0.0, 5.740, 8.517),
    "Li":   ("Li", "s", 0.0, 29.12, 24.86),
    "Mg":   ("Mg", "s", 0.0, 32.67, 24.87),
    "Al":   ("Al", "s", 0.0, 28.30, 24.20),
    "Si":   ("Si", "s", 0.0, 18.81, 20.00),
    "Ca":   ("Ca", "s", 0.0, 41.59, 25.93),
    "Ti":   ("Ti", "s", 0.0, 30.72, 25.06),
    "Cr":   ("Cr", "s", 0.0, 23.77, 23.35),
    "Fe":   ("Fe", "s", 0.0, 27.28, 25.10),
    "Ni":   ("Ni", "s", 0.0, 29.87, 26.07),
    "Cu":   ("Cu", "s", 0.0, 33.15, 24.44),
    "Zn":   ("Zn", "s", 0.0, 41.63, 25.39),
    "Ag":   ("Ag", "s", 0.0, 42.55, 25.35),
    # compounds
    "H2O(l)": ("H2O", "l", -285.830, 69.95, 75.3),
    "H2O(g)": ("H2O", "g", -241.826, 188.835, 33.58),
    "CO":     ("CO", "g", -110.53, 197.660, 29.14),
    "CO2":    ("CO2", "g", -393.51, 213.785, 37.12),
    "CH4":    ("CH4", "g", -74.87, 186.25, 35.69),
    "CH3OH":  ("CH3OH", "l", -239.2, 126.8, 81.1),
    "NH3":    ("NH3", "g", -45.94, 192.77, 35.06),
    "MgO":    ("MgO", "s", -601.6, 26.95, 37.2),
    "Al2O3":  ("Al2O3", "s, corundum", -1675.7, 50.92, 79.04),
    "SiO2":   ("SiO2", "s, quartz", -910.7, 41.46, 44.43),
    "CaO":    ("CaO", "s", -634.92, 38.1, 42.0),
    "CaCO3":  ("CaCO3", "s, calcite", -1207.6, 91.7, 83.5),
    "TiO2":   ("TiO2", "s, rutile", -944.0, 50.62, 55.0),
    "Cr2O3":  ("Cr2O3", "s", -1139.7, 81.2, 118.7),
    "FeO":    ("FeO", "s, wüstite", -272.0, 60.75, None),
    "Fe3O4":  ("Fe3O4", "s, magnetite", -1118.4, 146.4, 143.4),
    "Fe2O3":  ("Fe2O3", "s, hematite", -824.2, 87.40, 103.9),
    "NiO":    ("NiO", "s", -239.7, 37.99, 44.3),
    "Cu2O":   ("Cu2O", "s", -168.6, 93.14, 63.6),
    "ZnO":    ("ZnO", "s", -350.46, 43.65, 40.3),
    "Ag2O":   ("Ag2O", "s", -31.1, 121.3, 65.9),
}

# element composition of each compound, for computing dSf and dGf
COMPOSITION = {
    "H2O(l)": {"H2": 1, "O2": 0.5}, "H2O(g)": {"H2": 1, "O2": 0.5},
    "CO": {"C": 1, "O2": 0.5}, "CO2": {"C": 1, "O2": 1},
    "CH4": {"C": 1, "H2": 2}, "CH3OH": {"C": 1, "H2": 2, "O2": 0.5},
    "NH3": {"N2": 0.5, "H2": 1.5},
    "MgO": {"Mg": 1, "O2": 0.5}, "Al2O3": {"Al": 2, "O2": 1.5},
    "SiO2": {"Si": 1, "O2": 1}, "CaO": {"Ca": 1, "O2": 0.5},
    "CaCO3": {"Ca": 1, "C": 1, "O2": 1.5},
    "TiO2": {"Ti": 1, "O2": 1}, "Cr2O3": {"Cr": 2, "O2": 1.5},
    "FeO": {"Fe": 1, "O2": 0.5}, "Fe3O4": {"Fe": 3, "O2": 2},
    "Fe2O3": {"Fe": 2, "O2": 1.5}, "NiO": {"Ni": 1, "O2": 0.5},
    "Cu2O": {"Cu": 2, "O2": 0.5}, "ZnO": {"Zn": 1, "O2": 0.5},
    "Ag2O": {"Ag": 2, "O2": 0.5},
}


def H(key):
    """Standard enthalpy of formation, kJ/mol."""
    return DATA[key][2]


def S(key):
    """Standard molar entropy, J/(mol K)."""
    return DATA[key][3]


def Cp(key):
    return DATA[key][4]


def dSf(key):
    """Entropy of formation from the elements, J/(mol K)."""
    if key not in COMPOSITION:
        return 0.0
    return S(key) - sum(n * S(el) for el, n in COMPOSITION[key].items())


def dGf(key, T=T0):
    """Gibbs energy of formation at T with constant dHf and dSf, kJ/mol."""
    return H(key) - T * dSf(key) / 1000.0


def reaction(nu):
    """Reaction dH (kJ/mol) and dS (J/(mol K)) for {species: coefficient},
    products positive and reactants negative."""
    dH = sum(n * H(k) for k, n in nu.items())
    dS = sum(n * S(k) for k, n in nu.items())
    return dH, dS


def reaction_cp(nu):
    return sum(n * Cp(k) for k, n in nu.items())


if __name__ == "__main__":
    for k in DATA:
        if k in COMPOSITION:
            print(f"{k:8s} dHf={H(k):9.2f} S={S(k):8.2f} dGf={dGf(k):9.2f}")
