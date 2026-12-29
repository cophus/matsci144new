"""Regenerate the tables in appendix/data-tables.md from thermo_data.py.

Each table sits between a '% BEGIN TABLE <name>' and a '% END TABLE <name>'
line in the page; everything outside the markers is left alone.
Run from the repo root:
  /Users/cophus/repos/quantem/.venv/bin/python scripts/figures/make_data_tables.py
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
import thermo_data as td

PAGE = "appendix/data-tables.md"
GROUPS = {
    "elements": ["H2", "O2", "N2", "C", "Li", "Mg", "Al", "Si", "Ca", "Ti",
                 "Cr", "Fe", "Ni", "Cu", "Zn", "Ag"],
    "fuels": ["H2O(l)", "H2O(g)", "CO", "CO2", "CH4", "CH3OH", "NH3"],
    "oxides": ["MgO", "CaO", "CaCO3", "Al2O3", "SiO2", "TiO2", "Cr2O3", "FeO",
               "Fe3O4", "Fe2O3", "NiO", "Cu2O", "ZnO", "Ag2O"],
}
HEADER = ("| Species | Phase | $\\Delta_f H^\\circ$ (kJ/mol) | "
          "$\\bar{S}^\\circ$ (J/(mol K)) | $\\Delta_f G^\\circ$ (kJ/mol) | "
          "$\\bar{C}_P^\\circ$ (J/(mol K)) |\n| --- | --- | --- | --- | --- | --- |")


def fmt(x):
    if x is None:
        return ""
    if x == 0:
        return "0"
    return f"{x:.2f}".replace("-", "−")


def row(key):
    formula, phase, h, s, cp = td.DATA[key]
    # MyST chemical formula role: the digits render as subscripts
    name = "{chem}`" + formula + "`" if re.search(r"\d", formula) else formula
    g = fmt(td.dGf(key)) if key in td.COMPOSITION else "0"
    return f"| {name} | {phase} | {fmt(h)} | {fmt(s)} | {g} | {fmt(cp)} |"


text = open(PAGE).read()
for name, keys in GROUPS.items():
    table = HEADER + "\n" + "\n".join(row(k) for k in keys)
    pattern = re.compile(rf"(% BEGIN TABLE {name}\n).*?(\n% END TABLE {name})",
                         re.S)
    assert pattern.search(text), f"missing markers for {name}"
    text = pattern.sub(lambda m: m.group(1) + table + m.group(2), text)
open(PAGE, "w").write(text)
print("wrote", PAGE)
