# Phase Equilibria and Real Gases

Most heat engines and heat pumps run on a fluid that boils and condenses. A steam turbine expands water vapor that was boiled from liquid, and a heat pump moves heat by evaporating a refrigerant at low pressure and condensing it at high pressure. Captured {chem}`CO2` is stored underground as a dense fluid at a pressure where the ideal gas law fails by a factor of four. This page develops the thermodynamics of phase changes in a pure substance: why phases coexist along lines in the pressure-temperature plane, the Clapeyron and Clausius-Clapeyron equations for the slopes of those lines, the phase rule, and the phase diagrams of water and {chem}`CO2`. It then treats real gases with the compressibility factor and the van der Waals equation, applies them to {chem}`CO2` storage, and closes with vapor pressure and humidity.

## Phase stability

The [Gibbs free energy page](../fuel-cells/gibbs-energy.md#equilibrium-at-constant-temperature-and-pressure) showed that a system held at constant temperature $T$ and pressure $P$ goes to the state of lowest Gibbs free energy $G$. For a pure substance, $G = n\bar{G}$, where $n$ is the amount and $\bar{G}$ is the molar Gibbs free energy, which for a pure substance equals its chemical potential $\mu$. Each phase, solid, liquid, or gas, has its own function $\bar{G}(T, P)$, and the stable phase at a given $T$ and $P$ is the one with the lowest $\bar{G}$.

The derivatives of $\bar{G}$ come from Eq. [](#eq-g-derivatives):

$$
\left(\frac{\partial \bar{G}}{\partial T}\right)_P = -\bar{S}, \qquad
\left(\frac{\partial \bar{G}}{\partial P}\right)_T = \bar{V},
$$

where $\bar{S}$ is the molar entropy and $\bar{V}$ the molar volume of the phase. The molar entropy of a gas is larger than that of its liquid, which is larger than that of its solid. As temperature rises, $\bar{G}$ falls fastest for the gas and slowest for the solid: the solid has the lowest $\bar{G}$ at low temperature, the liquid takes over at the melting point, and the gas at the boiling point. Each curve also bends downward, because $(\partial^2 \bar{G}/\partial T^2)_P = -(\partial \bar{S}/\partial T)_P = -\bar{C}_P/T < 0$, with $\bar{C}_P$ the molar heat capacity at constant pressure.

[](#fig-water-g) shows the three curves for water at 1 bar. Each phase is modeled with a constant heat capacity: liquid water with $\bar{H} = -285.83$ kJ/mol, $\bar{S} = 69.95$ J/(mol K), and $\bar{C}_P = 75.3$ J/(mol K) at 298.15 K; steam as an ideal gas with $-241.83$ kJ/mol, 188.84 J/(mol K), and 33.6 J/(mol K); and ice with $\bar{C}_P = 38.0$ J/(mol K) and an enthalpy and entropy of fusion of 6.01 kJ/mol and $6010/273.15 = 22.0$ J/(mol K) at 273.15 K [@doi.org/10.1201/9781315380476]. The enthalpies and entropies at other temperatures follow from $\bar{H}(T) = \bar{H}(T_1) + \bar{C}_P(T - T_1)$ and $\bar{S}(T) = \bar{S}(T_1) + \bar{C}_P\ln(T/T_1)$, and $\bar{G} = \bar{H} - T\bar{S}$.

:::{figure} ../../assets/figures/water-g-of-t.svg
:label: fig-water-g
:alt: molar Gibbs free energy of ice, liquid water, and steam against temperature
:width: 100%

**Molar Gibbs free energy of water at 1 bar.** Panel (a) shows $\bar{G}$ of ice, liquid water, and steam against temperature, relative to liquid water at 273.15 K. Ice is blue, liquid water is green, and steam is red, and the thick segments mark the stable phase while the dashed segments mark metastable ones. Panel (b) shows the same curves minus the liquid curve, so that they cross zero at the melting point $T_m$ and the boiling point $T_b$.
:::

The liquid and steam curves cross at 373.2 K, within 0.4 K of the measured boiling point of water at 1 bar, 372.76 K (99.61 °C) [@lemmonfluid]. The steam curve falls with a slope of $-\bar{S}_{\mathrm{gas}}$, about $-196$ J/(mol K) near the boiling point, while the liquid curve falls with a slope of about $-87$ J/(mol K). Above the crossing, steam has the lower Gibbs free energy and the liquid boils.

Pressure moves the curves by different amounts. Raising the pressure by $\Delta P$ raises $\bar{G}$ by about $\bar{V}\Delta P$, which is large for a gas and small for a condensed phase. The gas curve rises more than the liquid curve, and the crossing moves to a higher temperature: water boils at a higher temperature under pressure, as in a pressure cooker. Ice is less dense than liquid water, and its $\bar{V}$ is larger. Pressure raises the ice curve more than the liquid curve, and the melting point of ice falls as the pressure rises.

## Two-phase coexistence

Two phases $\alpha$ and $\beta$ of a pure substance coexist in equilibrium when their chemical potentials are equal, Eq. [](#eq-phase-equilibrium):

$$
\mu_\alpha(T, P) = \mu_\beta(T, P).
$$

This is one equation in two variables. Its solutions form a line in the P-T plane, the **coexistence line**, and two phases can coexist at any point on it but nowhere else. Water heated under a weighted piston at a fixed pressure ([](#fig-boiling-cylinder)) warms until it reaches the boiling temperature at that pressure, stays at that temperature while liquid and vapor coexist, and warms again once it is all vapor.

:::{figure} ../../assets/schematics/boiling-cylinder.svg
:label: fig-boiling-cylinder
:alt: water heated under the same weighted piston as compressed liquid, as boiling liquid and vapor, and as superheated vapor
:width: 100%

**Boiling at constant pressure.** Water sits under the same weighted piston in all three panels, so it stays at the same pressure while it is heated by $Q$. In panel (a) it is a compressed liquid below the boiling temperature $T_{\mathrm{sat}}$. In panel (b) liquid and vapor coexist at $T_{\mathrm{sat}}$ while the water boils and the piston rises, and in panel (c) all of the water is superheated vapor above $T_{\mathrm{sat}}$. Liquid is blue, the vapor space is cream with blue molecules, and heat is red.
:::

### The Clapeyron equation

Moving along the coexistence line by $\dd T$ and $\dd P$, the two chemical potentials must change by the same amount to stay equal, $\dd\mu_\alpha = \dd\mu_\beta$. For a pure substance $\dd\mu = -\bar{S}\,\dd T + \bar{V}\,\dd P$, and

$$
\begin{aligned}
-\bar{S}_\alpha\,\dd T + \bar{V}_\alpha\,\dd P &= -\bar{S}_\beta\,\dd T + \bar{V}_\beta\,\dd P \\
\Rightarrow \qquad \frac{\dd P}{\dd T} &= \frac{\bar{S}_\beta - \bar{S}_\alpha}{\bar{V}_\beta - \bar{V}_\alpha} = \frac{\Delta\bar{S}}{\Delta\bar{V}} .
\end{aligned}
$$

On the line, $\Delta\bar{G} = \Delta\bar{H} - T\Delta\bar{S} = 0$, which gives $\Delta\bar{S} = \Delta\bar{H}/T$. Substituting this gives the **Clapeyron equation**,

$$
\frac{\dd P}{\dd T} = \frac{\Delta\bar{H}}{T\,\Delta\bar{V}} ,
$$ (eq-clapeyron)

where $\Delta\bar{H}$ is the molar enthalpy of the transition, the latent heat, and $\Delta\bar{V}$ is the change in molar volume, both taken from phase $\alpha$ to phase $\beta$. The equation is exact. It relates the slope of a coexistence line, which can be measured, to the latent heat and the volume change.

### Melting of ice

Take $\alpha$ as ice and $\beta$ as liquid water at 0 °C. The latent heat of fusion is 333.6 kJ/kg, and the densities are 916.7 kg/m$^3$ for ice and 999.84 kg/m$^3$ for water [@doi.org/10.1201/9781315380476]. Working per kilogram, the volume change on melting is

$$
\begin{aligned}
\Delta v &= \frac{1}{999.84} - \frac{1}{916.7} \\
&= (1.000160 - 1.090869) \times 10^{-3} \\
&= -9.071 \times 10^{-5}\ \text{m}^3/\text{kg},
\end{aligned}
$$

and Eq. [](#eq-clapeyron) gives

$$
\begin{aligned}
\frac{\dd P}{\dd T} &= \frac{333{,}600\ \text{J/kg}}{(273.15\ \text{K})(-9.071 \times 10^{-5}\ \text{m}^3/\text{kg})} \\
&= -1.346 \times 10^7\ \text{Pa/K} = -135\ \text{bar/K}.
\end{aligned}
$$

The melting line of ice slopes backward. Raising the pressure by 135 bar lowers the melting point by 1 K. Water is unusual in this respect. Most solids, {chem}`CO2` among them, are denser than their liquids, and their melting lines slope forward.

### The Clausius-Clapeyron equation

For vaporization, and for sublimation, the gas occupies a far larger volume than the condensed phase. At 100 °C and 1 atm, 1 mol of steam occupies about 30 L and 1 mol of liquid water 0.019 L. Neglecting the liquid volume and treating the vapor as an ideal gas, $\Delta\bar{V} \approx \bar{V}_{\mathrm{gas}} = RT/P$, and Eq. [](#eq-clapeyron) becomes

$$
\begin{aligned}
\frac{\dd P}{\dd T} &= \frac{\Delta\bar{H}_{\mathrm{vap}}\, P}{RT^2} \\
\Rightarrow \qquad \frac{\dd \ln P}{\dd T} &= \frac{\Delta\bar{H}_{\mathrm{vap}}}{RT^2} ,
\end{aligned}
$$ (eq-clausius-clapeyron)

the **Clausius-Clapeyron equation**, where $\Delta\bar{H}_{\mathrm{vap}}$ is the molar enthalpy of vaporization. It has the same form as the van 't Hoff equation of the [chemical equilibrium page](../fuel-cells/chemical-equilibrium.md#temperature-dependence-of-k): evaporation is a reaction whose equilibrium constant is the vapor pressure in bar. With $\Delta\bar{H}_{\mathrm{vap}}$ taken as constant, integrating from $(T_1, P_1)$ to $(T_2, P_2)$ gives

$$
\ln\!\left(\frac{P_2}{P_1}\right) = -\frac{\Delta\bar{H}_{\mathrm{vap}}}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right).
$$ (eq-clausius-clapeyron-integrated)

A plot of $\ln P$ against $1/T$ is a straight line with slope $-\Delta\bar{H}_{\mathrm{vap}}/R$.

As an example, water boils at 373.12 K at 1 atm $= 1.01325$ bar, where $\Delta\bar{H}_{\mathrm{vap}} = 40.65$ kJ/mol [@lemmonfluid]. The vapor pressure at 25 °C follows from Eq. [](#eq-clausius-clapeyron-integrated):

$$
\begin{aligned}
&\ln\!\left(\frac{P}{1.01325\ \text{bar}}\right) \\
&\quad = -\frac{40{,}650}{8.314}\left(\frac{1}{298.15} - \frac{1}{373.12}\right) \\
&\quad = -(4889)(6.739 \times 10^{-4}) = -3.295,
\end{aligned}
$$

which gives $P = (1.01325\ \text{bar})\,e^{-3.295} = 0.0376$ bar, or 3.76 kPa. The measured value is 3.17 kPa [@lemmonfluid], and the estimate is 19% high. The error comes from holding $\Delta\bar{H}_{\mathrm{vap}}$ constant: it rises from 40.65 kJ/mol at 100 °C to 43.99 kJ/mol at 25 °C, because the liquid and the vapor have different heat capacities, Eq. [](#eq-kirchhoff). With the mean value over the range, 42.3 kJ/mol, the same calculation gives 3.29 kPa, 4% high. Over a smaller range the equation does better. Inverting Eq. [](#eq-clausius-clapeyron-integrated) for the temperature at which water boils at 2 bar, as in a pressure cooker,

$$
\begin{aligned}
\frac{1}{T_2} &= \frac{1}{373.12\ \text{K}} - \frac{8.314}{40{,}650}\ln\!\left(\frac{2}{1.01325}\right) \\
&= (2.6801 - 0.1391) \times 10^{-3}\ \text{K}^{-1},
\end{aligned}
$$

which gives $T_2 = 393.5$ K, or 120.4 °C. The measured value is 120.2 °C [@lemmonfluid].

## The phase rule

The number of variables that can be changed independently while a given set of phases stays in equilibrium is called the number of **degrees of freedom** $F$. Consider $C$ components distributed among $\Pi$ phases. The intensive state of each phase is fixed by $T$, $P$, and $C - 1$ independent mole fractions, the last fraction being set by $\sum_i x_i = 1$. With $T$ and $P$ shared by all phases at equilibrium, there are $\Pi(C - 1) + 2$ variables. Equilibrium requires the chemical potential of each component to be the same in every phase, which gives $\Pi - 1$ equations per component, or $C(\Pi - 1)$ in total. The degrees of freedom are the variables minus the equations,

$$
\begin{aligned}
F &= \Pi(C - 1) + 2 - C(\Pi - 1) \\
&= C - \Pi + 2 ,
\end{aligned}
$$ (eq-phase-rule)

the **Gibbs phase rule**. For a pure substance, $C = 1$ and $F = 3 - \Pi$. A single phase has $F = 2$ and fills an area of the P-T plane, where $T$ and $P$ can both be varied. Two phases have $F = 1$ and lie on a line: choosing the temperature fixes the pressure. Three phases have $F = 0$ and coexist only at a single **triple point**. Four phases of a pure substance cannot coexist at equilibrium. The $F = 1$ case is the reason a heat pump can set the temperature at which its refrigerant boils by setting its pressure, as the [heat pumps page](heat-pumps.md) shows. Module 4 applies the phase rule to binary mixtures, with $C = 2$.

## Phase diagrams of water and {chem}`CO2`

A **phase diagram** maps the stable phase over the P-T plane. The interactive figure below shows the diagrams of water and {chem}`CO2` on two tabs, with pressure on a logarithmic axis. Three coexistence lines meet at the triple point: the **sublimation line** between solid and vapor, the **melting line** between solid and liquid, and the **vaporization line** between liquid and vapor. The vaporization lines come from NIST data [@lemmonfluid], the melting and sublimation lines of water from the IAPWS equations [@iapws2011], and those of {chem}`CO2` from Span and Wagner [@doi.org/10.1063/1.555991].

:::{anywidget} ../../widgets/water-phase.js
:::

For water, the triple point lies at 273.16 K (0.01 °C) and 611.66 Pa (0.006117 bar). At 1 atm, ice melts at 0.00 °C and water boils at 99.97 °C. The vaporization line ends at the **critical point**, 647.10 K (373.95 °C) and 220.64 bar [@lemmonfluid; @iapws2011]. The melting line rises almost vertically on the logarithmic axis and leans slightly to the left, with the slope of $-135$ bar/K found above.

The {chem}`CO2` tab shows the same three lines in a different place. Its triple point lies at 216.59 K (−56.56 °C) and 5.18 bar, above atmospheric pressure, which means liquid {chem}`CO2` cannot exist at 1 atm. Solid {chem}`CO2`, dry ice, sublimes directly to vapor at 194.69 K (−78.46 °C) at 1 atm [@doi.org/10.1063/1.555991]. Liquid {chem}`CO2` needs a pressure of at least 5.18 bar, and at 25 °C a cylinder of {chem}`CO2` holds liquid in equilibrium with its vapor at 64.3 bar [@lemmonfluid]. The melting line of {chem}`CO2` slopes forward, because solid {chem}`CO2` is denser than the liquid. The critical point lies at 304.13 K (30.98 °C) and 73.77 bar [@doi.org/10.1063/1.555991].

The triple point and the normal sublimation point give a worked example of Eq. [](#eq-clausius-clapeyron-integrated) for sublimation. With $P_1 = 1.01325$ bar at $T_1 = 194.69$ K and $P_2 = 5.1795$ bar at $T_2 = 216.59$ K, solving for the enthalpy of sublimation gives

$$
\begin{aligned}
\Delta\bar{H}_{\mathrm{sub}} &= \frac{R\ln(P_2/P_1)}{1/T_1 - 1/T_2} \\
&= \frac{8.314\ln 5.1118}{(5.1364 - 4.6170) \times 10^{-3}} \\
&= \frac{(8.314)(1.6316)}{5.194 \times 10^{-4}} \\
&= 26.1\ \text{kJ/mol}.
\end{aligned}
$$

At the critical point the liquid and the vapor become identical: their densities converge, and the latent heat and $\Delta\bar{V}$ both go to zero. Above the critical temperature, no pressure can condense the gas into a separate liquid. A fluid above both its critical temperature and its critical pressure is called **supercritical**. It can be as dense as a liquid, but it fills its container like a gas, and its properties change continuously with $T$ and $P$ with no boiling.

## Real gases

Module 1 treated every gas as ideal, and the [{chem}`CO2` problem page](../entropy/co2-problem.md#validity-of-the-ideal-gas-law) showed that the error for {chem}`CO2` at 1 bar and 298 K is about 0.5%. Near the critical point and at the pressures used to store {chem}`CO2`, the ideal gas law fails badly.

### The compressibility factor

The deviation from ideal behavior is measured by the **compressibility factor**

$$
Z = \frac{P\bar{V}}{RT} ,
$$ (eq-compressibility)

which equals one for an ideal gas. Attractions between molecules pull them closer than an ideal gas would be at the same $T$ and $P$, giving $Z < 1$. The finite size of the molecules keeps them apart, giving $Z > 1$ at high density. [](#fig-co2-compressibility)a shows $Z$ for {chem}`CO2` from the NIST reference data [@lemmonfluid]. At 310 K, slightly above the critical temperature, $Z$ falls from 1 to 0.25 near 10 MPa, where attractions dominate, and then rises as the molecules are packed against each other. At 350 K the dip is shallower.

:::{figure} ../../assets/figures/co2-compressibility.svg
:label: fig-co2-compressibility
:alt: compressibility factor of CO2 against pressure, and CO2 density against depth
:width: 100%

**{chem}`CO2` as a real gas.** Panel (a) shows the compressibility factor $Z$ of {chem}`CO2` against pressure, red at 310 K and blue at 350 K. Solid curves are NIST data, dashed curves are the van der Waals equation, and the dotted line is the ideal gas value $Z = 1$. Panel (b) shows the density of {chem}`CO2` against depth along an assumed geotherm, from NIST data in red and from the ideal gas law as the gray dashed line. The dotted gold line marks the depth where the pressure reaches the critical pressure.
:::

### The van der Waals equation

Johannes van der Waals proposed in 1873 the simplest equation of state that captures both effects, drawn in [](#fig-vdw-molecules) [@vanderwaals1873]. Each mole of molecules excludes a volume $b$ from the others, and the volume available to move in is $\bar{V} - b$ rather than $\bar{V}$. Molecules near a wall are pulled back toward the bulk by their neighbors, which lowers the pressure they exert. The number of pairs of interacting molecules scales with the square of the density, and the reduction in pressure is written $a/\bar{V}^2$. The **van der Waals equation** is

$$
P = \frac{RT}{\bar{V} - b} - \frac{a}{\bar{V}^2} ,
$$ (eq-van-der-waals)

where $a$ measures the strength of the attractions and $b$ the excluded volume per mole. For large $\bar{V}$, both corrections vanish and the ideal gas law returns.

:::{figure} ../../assets/schematics/vdw-molecules.svg
:label: fig-vdw-molecules
:alt: molecules with excluded-volume halos, and a molecule near a wall pulled back by its neighbors
:width: 100%

**The two van der Waals corrections.** The van der Waals equation corrects the ideal gas law for the size of the molecules and for the attraction between them. Panel (a) shows the size correction: the centers of two molecules cannot come closer than one molecular diameter $\sigma$, so each molecule keeps the others out of the gray region around it, and the volume left for the molecules to move in is $\bar{V} - b$ per mole. Panel (b) shows the attraction correction: a molecule inside the gas is pulled equally in all directions by its neighbors, but a molecule about to hit the wall has neighbors on one side only, so it is pulled back and pushes less on the wall. Molecules are blue and the pulls of the neighbors are red arrows.
:::

The constants can be fixed from the critical point. On the critical isotherm, the critical point is an inflection point with zero slope, $(\partial P/\partial \bar{V})_T = 0$ and $(\partial^2 P/\partial \bar{V}^2)_T = 0$. Differentiating Eq. [](#eq-van-der-waals),

$$
\begin{aligned}
-\frac{RT}{(\bar{V} - b)^2} + \frac{2a}{\bar{V}^3} &= 0, \\
\frac{2RT}{(\bar{V} - b)^3} - \frac{6a}{\bar{V}^4} &= 0 .
\end{aligned}
$$

The first condition gives $RT = 2a(\bar{V} - b)^2/\bar{V}^3$. Substituting it into the second gives $4a/[\bar{V}^3(\bar{V} - b)] = 6a/\bar{V}^4$, or $4\bar{V} = 6(\bar{V} - b)$, which means $\bar{V}_c = 3b$. Then $RT_c = 2a(2b)^2/(3b)^3 = 8a/(27b)$, and Eq. [](#eq-van-der-waals) gives $P_c = RT_c/(2b) - a/(9b^2) = a/(27b^2)$. Solving these for the constants,

$$
a = \frac{27 R^2 T_c^2}{64 P_c}, \qquad b = \frac{R T_c}{8 P_c} .
$$ (eq-vdw-constants)

For {chem}`CO2`, with $T_c = 304.13$ K and $P_c = 7.3773 \times 10^6$ Pa,

$$
\begin{aligned}
a &= \frac{27 (8.314)^2 (304.13)^2}{64 (7.3773 \times 10^6)} \\
&= 0.3657\ \text{Pa m}^6/\text{mol}^2, \\
b &= \frac{(8.314)(304.13)}{8 (7.3773 \times 10^6)} \\
&= 4.284 \times 10^{-5}\ \text{m}^3/\text{mol}.
\end{aligned}
$$

The model predicts a critical compressibility factor $Z_c = P_c\bar{V}_c/RT_c = (a/27b^2)(3b)/(8a/27b) = 3/8 = 0.375$ for every gas. The measured critical density of {chem}`CO2`, 467.6 kg/m$^3$ [@doi.org/10.1063/1.555991], gives $\bar{V}_c = 94.1$ cm$^3$/mol and $Z_c = 0.275$, against the model's $\bar{V}_c = 3b = 128.5$ cm$^3$/mol. The van der Waals equation gets the form of real-gas behavior right and the numbers only roughly. In [](#fig-co2-compressibility)a it follows the NIST data to within a few percent up to about 5 MPa and overestimates $Z$ at higher pressures. At 10 MPa and 310 K, the NIST density of {chem}`CO2` is 686 kg/m$^3$, the van der Waals equation gives 504 kg/m$^3$, and the ideal gas law gives 171 kg/m$^3$.

### Condensation in the van der Waals model

Below the critical temperature, a van der Waals isotherm develops a loop, shown in [](#fig-vdw-isotherms). Along part of the loop, the pressure rises as the volume grows, $(\partial P/\partial\bar{V})_T > 0$. A fluid in that state would be mechanically unstable: a small expansion would raise its pressure and drive further expansion. The real fluid separates into a liquid and a vapor that coexist at a single pressure, the vapor pressure, shown by the horizontal tie line.

:::{figure} ../../assets/figures/vdw-isotherms.svg
:label: fig-vdw-isotherms
:alt: van der Waals isotherms of CO2 with the equal-area construction
:width: 75%

**Van der Waals isotherms of {chem}`CO2`.** The plot shows pressure against molar volume from the van der Waals equation at four temperatures: 260 K in blue, 280 K in green, the critical temperature of 304.13 K in gold with the critical point marked, and 330 K in red. The dashed green tie line at 280 K is placed so that the two shaded areas between it and the loop are equal. The gray region is where liquid and vapor coexist according to NIST data.
:::

The pressure of the tie line follows from the equality of chemical potentials. At constant temperature $\dd\mu = \bar{V}\,\dd P$, and integrating along the isotherm from the liquid end to the vapor end gives $\mu_{\mathrm{gas}} - \mu_{\mathrm{liq}} = \int \bar{V}\,\dd P$. Coexistence requires this integral to vanish. Integrating by parts, $\int \bar{V}\,\dd P = P_{\mathrm{sat}}(\bar{V}_{\mathrm{gas}} - \bar{V}_{\mathrm{liq}}) - \int P\,\dd\bar{V}$, and the condition becomes

$$
P_{\mathrm{sat}}\left(\bar{V}_{\mathrm{gas}} - \bar{V}_{\mathrm{liq}}\right) = \int_{\bar{V}_{\mathrm{liq}}}^{\bar{V}_{\mathrm{gas}}} P\,\dd\bar{V} ,
$$ (eq-equal-area)

where $P_{\mathrm{sat}}$ is the vapor pressure. The rectangle under the tie line must have the same area as the region under the loop, which places the tie line where the two shaded areas in [](#fig-vdw-isotherms) are equal. This is the **Maxwell construction** [@doi.org/10.1093/oso/9780192895547.001.0001, sec. 5.3]. For {chem}`CO2` at 280 K it gives a vapor pressure of 5.26 MPa from the van der Waals equation, against a measured 4.16 MPa [@lemmonfluid].

## Supercritical {chem}`CO2` for transport and storage

Captured {chem}`CO2` is compressed to above its critical pressure for transport by pipeline and for storage in deep rock formations [@ipcc2005]. A dense single phase flows without forming separate liquid and gas, and a dense fluid takes up far less pore space underground.

The conditions underground depend on depth. Assume a surface temperature of 15 °C, a geothermal gradient of 25 °C per km, and a pressure set by a column of water of density 1000 kg/m$^3$, $P = 1.013\ \text{bar} + \rho_w g z$, where $g = 9.81$ m/s$^2$ and $z$ is the depth. The pressure exceeds the critical pressure below $z = (73.77 - 1.01)\ \text{bar}/(0.0981\ \text{bar/m}) = 742$ m, and the temperature exceeds the critical temperature below $(30.98 - 15)/(0.025\ \text{K/m}) = 639$ m. Below about 740 m, {chem}`CO2` in this formation is supercritical, consistent with the depth of about 800 m usually given for storage [@ipcc2005]. [](#fig-co2-compressibility)b and the table give the density along this geotherm from the NIST data [@lemmonfluid]:

| Depth (m) | $T$ (°C) | $P$ (bar) | Density, NIST (kg/m$^3$) | Density, ideal gas (kg/m$^3$) | $Z$ | Volume per tonne (m$^3$) |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 15.0 | 1.0 | 1.87 | 1.86 | 0.994 | 534 |
| 500 | 27.5 | 50.1 | 128 | 88 | 0.690 | 7.83 |
| 1000 | 40.0 | 99.1 | 622 | 168 | 0.269 | 1.61 |
| 2000 | 65.0 | 197.2 | 687 | 309 | 0.450 | 1.46 |
| 3000 | 90.0 | 295.3 | 698 | 430 | 0.617 | 1.43 |

The density rises steeply between 700 and 900 m, where the geotherm passes close to the critical point, and changes little below 1.5 km. One tonne of {chem}`CO2` that fills 534 m$^3$ at the surface fills 1.61 m$^3$ at 1 km, a reduction by a factor of 330 ([](#fig-co2-storage-depth)). The [{chem}`CO2` problem page](../entropy/co2-problem.md#air-volume-per-tonne-of-co2) found that the same tonne is spread through $1.32 \times 10^6$ m$^3$ of air. The ideal gas law underestimates the density at 1 km by a factor of 3.7. Even at 3 km the stored {chem}`CO2` is about 30% less dense than the surrounding water, which means it is buoyant and must be held beneath an impermeable cap rock [@ipcc2005].

:::{figure} ../../assets/schematics/co2-storage-depth.svg
:label: fig-co2-storage-depth
:alt: a cross-section to 3 km depth with an injection well, a cap rock, a saline aquifer holding supercritical CO2, and cubes showing the volume of one tonne of CO2 at each depth
:width: 85%

**Storing a tonne of {chem}`CO2`.** {chem}`CO2` from a capture plant is injected down a well, beneath the cap rock, into a saline aquifer, where the temperature and pressure make it supercritical. Each square is the face of a cube that holds one tonne of {chem}`CO2` at that depth along the assumed geotherm, and the labeled volume falls from 534 m$^3$ at the surface to about 1.5 m$^3$ at 1 to 3 km. The injected {chem}`CO2` and the squares are red.
:::

## Vapor pressure and humidity

The vaporization line also governs evaporation into air. In contact with air, a liquid evaporates until the partial pressure of its vapor reaches the vapor pressure $P_{\mathrm{sat}}(T)$. At that point the chemical potential of the vapor, $\mu = \mu^\circ + RT\ln(p/P^\circ)$ from Eq. [](#eq-ideal-gas-mu), equals that of the liquid. The liquid **boils** when its vapor pressure reaches the total pressure, because bubbles of pure vapor can then form inside the liquid and grow.

The water content of air is described by its **relative humidity**,

$$
\phi = \frac{p_{\mathrm{H_2O}}}{P_{\mathrm{sat}}(T)} ,
$$ (eq-relative-humidity)

the ratio of the partial pressure of water vapor to the vapor pressure at the air temperature. Air at 25 °C and 50% relative humidity holds water vapor at $p_{\mathrm{H_2O}} = 0.50 \times 3.170 = 1.585$ kPa, a mole fraction of $1.585/101.325 = 1.56\%$ at 1 atm. Cooling this air without changing its composition raises $\phi$, and at the **dew point**, where $P_{\mathrm{sat}}(T) = 1.585$ kPa, water starts to condense. From the NIST data the dew point is 13.9 °C [@lemmonfluid]. The same physics explains why module 1 quoted flue gas compositions on a dry basis: cooling a flue gas below its dew point condenses most of its water and raises the {chem}`CO2` fraction of the gas that remains.

Evaporation absorbs the latent heat, 2442 kJ per kg of water at 25 °C [@lemmonfluid], from the liquid and its surroundings. Cooling towers at power plants, geothermal plants included, reject heat this way, and the [geothermal page](geothermal.md) returns to the cold side of a plant.

% TODO (Colin): check the references, the CRC edition used for the ice and water data, and the geotherm assumptions (15 °C surface, 25 °C/km, hydrostatic pressure).
