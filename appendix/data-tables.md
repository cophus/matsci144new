# Data Tables

This appendix collects the standard thermodynamic data used on the pages of this reader, at 298.15 K and the standard pressure $P^\circ = 1$ bar defined on the [notation and conventions](../conventions.md#standard-states-and-activities) page. Physical constants and unit conversions are listed on that page as well. The columns are the standard enthalpy of formation $\Delta_f H^\circ$, the standard molar entropy $\bar{S}^\circ$, the standard Gibbs free energy of formation $\Delta_f G^\circ$, and the molar heat capacity at constant pressure $\bar{C}_P^\circ$.

## Using the tables

The enthalpy, entropy, and Gibbs free energy of a reaction follow from the tables by summing over the species with their stoichiometric coefficients $\nu_i$, positive for products and negative for reactants:

$$
\Delta_r H^\circ = \sum_i \nu_i \Delta_f H_i^\circ, \qquad
\Delta_r S^\circ = \sum_i \nu_i \bar{S}_i^\circ, \qquad
\Delta_r G^\circ = \Delta_r H^\circ - T \Delta_r S^\circ .
$$

Note that the reaction entropy uses the absolute entropies $\bar{S}^\circ$ of the species, set by the [third law](../modules/entropy/second-law.md#third-law), and not an entropy of formation. Elements in their standard states have $\Delta_f H^\circ = \Delta_f G^\circ = 0$ by definition, but nonzero entropies. The [Gibbs free energy page](../modules/fuel-cells/gibbs-energy.md) works through examples.

The tables are for 298.15 K. At other temperatures, the simplest approximation treats $\Delta_r H^\circ$ and $\Delta_r S^\circ$ as constant, so that $\Delta_r G^\circ(T) = \Delta_r H^\circ - T\Delta_r S^\circ$ is a straight line in $T$. [Kirchhoff's law](../modules/entropy/first-law.md#kirchhoffs-law) estimates the error, which for most reactions is a few percent of $\Delta_r H^\circ$ over several hundred kelvin. It ignores phase changes, such as the melting or boiling of a metal, which add kinks to $\Delta_r G^\circ(T)$. For accurate work at high temperature, use tabulated values of $\Delta_f G^\circ(T)$ from the NIST-JANAF tables [2].

The $\Delta_f G^\circ$ column is computed as $\Delta_f H^\circ - T\Delta_f S^\circ$ at 298.15 K, where $\Delta_f S^\circ$ is the entropy of the compound minus the entropies of its elements. It agrees with the tabulated $\Delta_f G^\circ$ to within 0.2 kJ/mol for every entry.

## Elements

% BEGIN TABLE elements
| Species | Phase | $\Delta_f H^\circ$ (kJ/mol) | $\bar{S}^\circ$ (J/(mol K)) | $\Delta_f G^\circ$ (kJ/mol) | $\bar{C}_P^\circ$ (J/(mol K)) |
| --- | --- | --- | --- | --- | --- |
| H$_{2}$ | g | 0 | 130.68 | 0 | 28.84 |
| O$_{2}$ | g | 0 | 205.15 | 0 | 29.38 |
| N$_{2}$ | g | 0 | 191.61 | 0 | 29.12 |
| C | graphite | 0 | 5.74 | 0 | 8.52 |
| Li | s | 0 | 29.12 | 0 | 24.86 |
| Mg | s | 0 | 32.67 | 0 | 24.87 |
| Al | s | 0 | 28.30 | 0 | 24.20 |
| Si | s | 0 | 18.81 | 0 | 20.00 |
| Ca | s | 0 | 41.59 | 0 | 25.93 |
| Ti | s | 0 | 30.72 | 0 | 25.06 |
| Cr | s | 0 | 23.77 | 0 | 23.35 |
| Fe | s | 0 | 27.28 | 0 | 25.10 |
| Ni | s | 0 | 29.87 | 0 | 26.07 |
| Cu | s | 0 | 33.15 | 0 | 24.44 |
| Zn | s | 0 | 41.63 | 0 | 25.39 |
| Ag | s | 0 | 42.55 | 0 | 25.35 |
% END TABLE elements

## Water, fuels, and carbon oxides

% BEGIN TABLE fuels
| Species | Phase | $\Delta_f H^\circ$ (kJ/mol) | $\bar{S}^\circ$ (J/(mol K)) | $\Delta_f G^\circ$ (kJ/mol) | $\bar{C}_P^\circ$ (J/(mol K)) |
| --- | --- | --- | --- | --- | --- |
| H$_{2}$O | l | −285.83 | 69.95 | −237.14 | 75.30 |
| H$_{2}$O | g | −241.83 | 188.84 | −228.58 | 33.58 |
| CO | g | −110.53 | 197.66 | −137.17 | 29.14 |
| CO$_{2}$ | g | −393.51 | 213.78 | −394.37 | 37.12 |
| CH$_{4}$ | g | −74.87 | 186.25 | −50.76 | 35.69 |
| CH$_{3}$OH | l | −239.20 | 126.80 | −166.79 | 81.10 |
| NH$_{3}$ | g | −45.94 | 192.77 | −16.41 | 35.06 |
% END TABLE fuels

## Oxides and carbonates

% BEGIN TABLE oxides
| Species | Phase | $\Delta_f H^\circ$ (kJ/mol) | $\bar{S}^\circ$ (J/(mol K)) | $\Delta_f G^\circ$ (kJ/mol) | $\bar{C}_P^\circ$ (J/(mol K)) |
| --- | --- | --- | --- | --- | --- |
| MgO | s | −601.60 | 26.95 | −569.31 | 37.20 |
| CaO | s | −634.92 | 38.10 | −603.30 | 42.00 |
| CaCO$_{3}$ | s, calcite | −1207.60 | 91.70 | −1129.08 | 83.50 |
| Al$_{2}$O$_{3}$ | s, corundum | −1675.70 | 50.92 | −1582.26 | 79.04 |
| SiO$_{2}$ | s, quartz | −910.70 | 41.46 | −856.29 | 44.43 |
| TiO$_{2}$ | s, rutile | −944.00 | 50.62 | −888.77 | 55.00 |
| Cr$_{2}$O$_{3}$ | s | −1139.70 | 81.20 | −1057.99 | 118.70 |
| FeO | s, wüstite | −272.00 | 60.75 | −251.40 |  |
| Fe$_{3}$O$_{4}$ | s, magnetite | −1118.40 | 146.40 | −1015.32 | 143.40 |
| Fe$_{2}$O$_{3}$ | s, hematite | −824.20 | 87.40 | −742.24 | 103.90 |
| NiO | s | −239.70 | 37.99 | −211.54 | 44.30 |
| Cu$_{2}$O | s | −168.60 | 93.14 | −146.02 | 63.60 |
| ZnO | s | −350.46 | 43.65 | −320.48 | 40.30 |
| Ag$_{2}$O | s | −31.10 | 121.30 | −11.31 | 65.90 |
% END TABLE oxides

Wüstite is nonstoichiometric, close to Fe$_{0.95}$O, and it is stable only above about 570 °C; the FeO entry is an approximation for the stoichiometric compound.

## Phase changes of water

| Transition | Temperature | $\Delta \bar{H}$ (kJ/mol) | $\Delta \bar{S} = \Delta\bar{H}/T$ (J/(mol K)) |
| --- | --- | --- | --- |
| melting at 1 atm | 273.15 K | 6.01 | 22.0 |
| vaporization at 1 atm | 373.15 K | 40.65 | 108.9 |
| vaporization at 298.15 K | 298.15 K | 44.0 | |

## References

1. CODATA key values for thermodynamics: J. D. Cox, D. D. Wagman, and V. A. Medvedev, *CODATA Key Values for Thermodynamics*, Hemisphere (1989). Source for H$_2$, O$_2$, N$_2$, C, H$_2$O, CO, CO$_2$, and NH$_3$.
2. M. W. Chase Jr., *NIST-JANAF Thermochemical Tables*, 4th ed., Journal of Physical and Chemical Reference Data Monograph 9 (1998). Source for CH$_4$, and for high-temperature data.
3. J. R. Rumble (ed.), *CRC Handbook of Chemistry and Physics*, CRC Press, section 5, "Standard thermodynamic properties of chemical substances." Source for the remaining entries.
4. NIST Chemistry WebBook, NIST Standard Reference Database 69, https://webbook.nist.gov/chemistry/.

% The tables between BEGIN/END markers are generated by
% scripts/figures/make_data_tables.py from scripts/figures/thermo_data.py,
% which the figure scripts also read. Edit the data there, not here.
% TODO (Colin): verify every row against references 1 to 3, especially the
% metal and oxide entropies, before students rely on the table.
