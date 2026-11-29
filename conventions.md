# Notation and Conventions

Thermodynamics textbooks disagree on the signs of heat and work, on the symbols for molar quantities, and on the pressure of the standard state. Every result in this reader uses the conventions on this page. When you use a formula from another source, check its conventions against this page first, because a sign error in the first law propagates into every later result.

## Heat and work

This reader uses the **engineering sign convention**, and writes the first law of thermodynamics as

$$
\Delta U = Q - W,
$$ (eq-conv-first-law)

where $\Delta U$ is the change in the internal energy of the system, $Q$ is the heat added **to** the system, and $W$ is the work done **by** the system on its surroundings. Gaskell and Laughlin [1] and Çengel and Boles [2] use the same convention, as did earlier versions of this course. The signs work out as follows:

| Process | Sign |
| --- | --- |
| Heat flows into the system | $Q > 0$ |
| Heat flows out of the system | $Q < 0$ |
| The system expands against its surroundings, or drives a current through an external load | $W > 0$ |
| The surroundings compress the system, or drive a current through it | $W < 0$ |

Schroeder [3], Atkins [4], and the IUPAC recommendations [5] use the opposite sign for work. They write $\Delta U = Q + W_{\mathrm{on}}$, where $W_{\mathrm{on}}$ is the work done **on** the system, so that compressing a gas is positive work. The two conventions describe the same physics, with $W_{\mathrm{on}} = -W$, and any equation from those sources can be converted by replacing their $W$ with $-W$. Heat has the same sign in both conventions.

When a process needs work from the outside, such as separating CO2 or charging a battery, we often quote the **work input**

$$
W_{\mathrm{in}} = -W,
$$

which is positive when the surroundings do work on the system. The **minimum work** $W_{\mathrm{min}}$ of a separation is always quoted as a work input and is therefore a positive number.

Heat engines and heat pumps in module 3 exchange heat with a hot reservoir at $T_H$ and a cold reservoir at $T_C$. For these cycles $Q_H$ and $Q_C$ are the **magnitudes** of the heat exchanged with each reservoir per cycle, both positive. An engine absorbs $Q_H$, rejects $Q_C$, and does net work $W = Q_H - Q_C$; a heat pump or refrigerator absorbs $Q_C$, takes in work $W_{\mathrm{in}}$, and rejects $Q_H = Q_C + W_{\mathrm{in}}$. Devices that a fluid flows through, such as compressors and turbines, use the specific quantities $h$, $s$, $q$, and $w$ per unit mass of fluid, with $q$ the heat added to the fluid and $w$ the work done by it, the same signs as $Q$ and $W$.

## Differentials and changes

- $\Delta X = X_{\mathrm{final}} - X_{\mathrm{initial}}$ for any quantity $X$.
- $\dd X$ is an infinitesimal change in a **state function** $X$, such as $U$, $H$, $S$, $G$, $V$, $T$, or $P$. Integrating $\dd X$ between two states gives $\Delta X$ regardless of the path.
- $\delta Q$ and $\delta W$ are infinitesimal amounts of heat and work. Heat and work are **path functions**: they describe how energy is transferred during a process, they are not properties of a state, and their integrals depend on the path. The [math review](modules/review/math-review.md#exact-and-inexact-differentials) explains the difference.
- $\partial X / \partial Y$ is a partial derivative. The variables held fixed are written as subscripts, for example $(\partial U/\partial T)_V$, because in thermodynamics the same derivative takes different values depending on what is held constant.

## Extensive, intensive, and molar quantities

**Extensive** quantities scale with the size of the system: the internal energy $U$, enthalpy $H$, entropy $S$, Helmholtz free energy $A$, Gibbs free energy $G$, volume $V$, and amount of substance $n$. **Intensive** quantities do not: temperature $T$, pressure $P$, mole fractions, and chemical potentials.

A bar denotes a quantity per mole:

$$
\bar{X} = \frac{X}{n},
$$

so that $\bar{G}$ is the molar Gibbs free energy in J/mol and $\bar{V}$ is the molar volume in m$^3$/mol. A bar with a species subscript denotes a **partial molar quantity**,

$$
\bar{X}_i = \left(\frac{\partial X}{\partial n_i}\right)_{T,\,P,\,n_{j \neq i}},
$$

the change in $X$ per mole of species $i$ added at fixed temperature, pressure, and amounts $n_j$ of every other species $j$. The partial molar Gibbs free energy is the chemical potential, $\mu_i = \bar{G}_i$. Areas are written $\mathcal{A}$, to keep them distinct from the Helmholtz free energy $A$. In module 4 a bar also denotes a quantity per mole of lattice sites in an electrode host, and the page that uses it says so. The symbol $\Omega$ means the number of microstates in the entropy counting of module 1 and the regular-solution interaction parameter, in J/mol, in module 4.

## Composition

| Symbol | Meaning | Units |
| --- | --- | --- |
| $n_i$ | amount of species $i$ | mol |
| $x_i = n_i / n$ | mole fraction of species $i$, with $n = \sum_i n_i$ | dimensionless |
| ppm | parts per million by mole; 420 ppm means $x_i = 420 \times 10^{-6}$ | dimensionless |
| $p_i = x_i P$ | partial pressure of species $i$ in an ideal gas mixture at total pressure $P$ | Pa |
| $c_i = n_i / V$ | molar concentration | mol/m$^3$ or mol/L |
| $X$ | fraction of host sites occupied by Li in a battery electrode (module 4) | dimensionless |

For ideal gases, the mole fraction, the volume fraction, and the fraction by number of molecules are all equal, so "ppm" for a gas means the same thing in all three senses.

## Standard states and activities

A superscript $\circ$ marks a quantity in its **standard state**. We use a standard pressure of

$$
P^\circ = 1\ \text{bar} = 10^5\ \text{Pa}.
$$

The standard state does not fix a temperature. A standard quantity is therefore always quoted at a stated temperature, usually 298.15 K for tabulated data. Some older tables use a standard pressure of 1 atm = 101,325 Pa; for an ideal gas this changes the molar Gibbs free energy by $RT \ln(1.01325) = 33$ J/mol at 298.15 K, which is negligible for this course.

The **activity** $a_i$ of species $i$ measures its chemical potential relative to its standard state, $\mu_i = \mu_i^\circ + RT \ln a_i$, where $R$ is the gas constant and $T$ the temperature. The cases used in this course are:

| Species | Activity |
| --- | --- |
| ideal gas | $a_i = p_i / P^\circ$ |
| pure solid or pure liquid | $a_i = 1$ |
| ideal dilute solute | $a_i = c_i / c^\circ$, with $c^\circ = 1$ mol/L |

## Reactions

A reaction is written as $\sum_i \nu_i A_i = 0$, where $A_i$ are the species and $\nu_i$ are the **stoichiometric coefficients**, positive for products and negative for reactants. For $2\mathrm{H}_2 + \mathrm{O}_2 \rightarrow 2\mathrm{H}_2\mathrm{O}$, the coefficients are $\nu_{\mathrm{H_2}} = -2$, $\nu_{\mathrm{O_2}} = -1$, and $\nu_{\mathrm{H_2O}} = +2$. The **extent of reaction** $\xi$ (in mol) tracks progress through $\dd n_i = \nu_i \, \dd \xi$.

A reaction quantity is written $\Delta_r X = \sum_i \nu_i \bar{X}_i$ and is quoted per mole of reaction as written, and doubling every coefficient doubles $\Delta_r X$. Always state the reaction alongside the number. A formation quantity $\Delta_f X$ refers to forming one mole of a compound from its elements in their standard states.

## Electrochemistry

| Symbol | Meaning |
| --- | --- |
| $\mathsf{V}$ | cell voltage, the electric potential of the positive electrode minus that of the negative electrode, in volts. Sans-serif to keep it distinct from the volume $V$. |
| $\mathsf{V}^\circ$ | standard cell voltage, with every species at unit activity |
| $\phi$ | electric potential of a phase, in volts |
| $F$ | Faraday constant, the charge of one mole of electrons |
| $n_e$ | number of electrons transferred per reaction as written |
| $z_i$ | charge number of species $i$, for example $z = +1$ for Li$^+$ and $z = -2$ for O$^{2-}$ |
| $\tilde{\mu}_i = \mu_i + z_i F \phi$ | electrochemical potential of a charged species $i$ |

A cell that delivers current to an external load at open-circuit voltage $\mathsf{V}$ does electrical work $W = n_e F \mathsf{V}$ per mole of reaction, positive in the sign convention above.

## Units

Temperatures in equations are always in kelvin. Celsius appears only in prose, with $T(\mathrm{K}) = T(^\circ\mathrm{C}) + 273.15$. We write $\ln$ for the natural logarithm and $\log_{10}$ for the base 10 logarithm.

| Quantity | Value |
| --- | --- |
| Avogadro constant $N_A$ | $6.02214076 \times 10^{23}$ mol$^{-1}$ (exact) |
| Boltzmann constant $k_B$ | $1.380649 \times 10^{-23}$ J/K (exact) |
| elementary charge $e$ | $1.602176634 \times 10^{-19}$ C (exact) |
| gas constant $R = N_A k_B$ | 8.314462618 J/(mol K) |
| Faraday constant $F = N_A e$ | 96,485.33212 C/mol |
| $RT$ at 298.15 K | 2.4790 kJ/mol |
| 1 bar | $10^5$ Pa |
| 1 atm | 101,325 Pa = 1.01325 bar |
| 1 eV per particle | 96.485 kJ/mol |
| 1 kWh | 3.6 MJ |
| 1 GJ per tonne of CO2 | 44.01 kJ per mole of CO2 |

The last row uses the molar mass of CO2, 44.01 g/mol. The values of $N_A$, $k_B$, and $e$ are exact by the definition of the SI units, so $R$ and $F$ are exact as well, and the digits shown are truncated.

## References

1. D. R. Gaskell and D. E. Laughlin, *Introduction to the Thermodynamics of Materials*, 6th ed., CRC Press (2017).
2. Y. A. Çengel and M. A. Boles, *Thermodynamics: An Engineering Approach*, McGraw-Hill.
3. D. V. Schroeder, *An Introduction to Thermal Physics*, Addison-Wesley (2000).
4. P. Atkins and J. de Paula, *Atkins' Physical Chemistry*, Oxford University Press.
5. E. R. Cohen et al., *Quantities, Units and Symbols in Physical Chemistry* (the IUPAC Green Book), 3rd ed., RSC Publishing (2007).

% TODO (Colin): confirm the editions of references 2 and 4.
