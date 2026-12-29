# Chemical Equilibrium

A reaction mixture left to itself at constant temperature and pressure moves toward the composition that minimizes its Gibbs free energy. This page turns that statement into a working tool. It defines the reaction Gibbs energy, introduces activities and the reaction quotient, derives the law of mass action and the equilibrium constant, and shows how the equilibrium constant changes with temperature. The examples are reactions that matter for a hydrogen economy: steam methane reforming, which makes most of today's hydrogen, the water-gas shift, ammonia synthesis, and the decomposition of limestone used in one route for capturing {chem}`CO2` from air.

## Reaction Gibbs energy

The [conventions page](../../conventions.md#reactions) writes a reaction as $\sum_i \nu_i A_i = 0$, with stoichiometric coefficients $\nu_i$ positive for products and negative for reactants, and tracks its progress by the extent of reaction $\xi$, defined so that the amount of each species changes by $\dd n_i = \nu_i\, \dd \xi$. At constant temperature and pressure, Eq. [](#eq-dg) on the [Gibbs free energy page](gibbs-energy.md#legendre-transforms) gives the change in the Gibbs free energy of the mixture as the reaction advances,

$$
\dd G = \sum_i \mu_i\, \dd n_i = \left(\sum_i \nu_i \mu_i\right) \dd \xi .
$$

The slope of $G$ against $\xi$ is the **reaction Gibbs energy**,

$$
\Delta_r G = \left(\frac{\partial G}{\partial \xi}\right)_{T,P} = \sum_i \nu_i \mu_i ,
$$ (eq-reaction-gibbs)

the change in Gibbs free energy per mole of reaction at the current composition of the mixture. Because $G$ can only fall at constant $T$ and $P$, the reaction runs forward if $\Delta_r G < 0$, runs backward if $\Delta_r G > 0$, and is at equilibrium when

$$
\Delta_r G = \sum_i \nu_i \mu_i = 0 .
$$ (eq-equilibrium-condition)

Because the chemical potentials depend on composition, $\Delta_r G$ changes as the reaction proceeds, and equilibrium is the composition at which it reaches zero.

## Activities and the reaction quotient

To use Eq. [](#eq-equilibrium-condition), we need each chemical potential as a function of composition. The [conventions page](../../conventions.md#standard-states-and-activities) writes every chemical potential in the same form,

$$
\mu_i = \mu_i^\circ + RT\ln a_i ,
$$ (eq-activity)

where $\mu_i^\circ$ is the chemical potential of species $i$ in its standard state at temperature $T$, $R$ is the gas constant, and $a_i$ is the **activity**, a dimensionless measure of how far the species is from its standard state. For an ideal gas, the [minimum work page](../entropy/minimum-work.md#chemical-potential-of-an-ideal-gas) derived $a_i = p_i/P^\circ$, the partial pressure divided by the standard pressure of 1 bar. For a pure solid or liquid, the [Gibbs free energy page](gibbs-energy.md#temperature-and-pressure-dependence-of-g) showed that pressure barely changes $\mu$, so $a_i = 1$. Module 4 treats activities in solid solutions.

Substituting Eq. [](#eq-activity) into Eq. [](#eq-reaction-gibbs), and using $\sum_i \nu_i \ln a_i = \ln \prod_i a_i^{\nu_i}$,

$$
\begin{aligned}
\Delta_r G &= \sum_i \nu_i \mu_i^\circ + RT \sum_i \nu_i \ln a_i \\
&= \Delta_r G^\circ + RT \ln Q ,
\end{aligned}
$$ (eq-reaction-quotient)

where $\Delta_r G^\circ = \sum_i \nu_i \mu_i^\circ$ is the standard reaction Gibbs energy, computed from tabulated data as on the [Gibbs free energy page](gibbs-energy.md#reaction-data-and-hesss-law), and

$$
Q = \prod_i a_i^{\nu_i}
$$

is the **reaction quotient**: the product of the activities of the products divided by the product of the activities of the reactants, each raised to the power of its stoichiometric coefficient. Equation [](#eq-reaction-quotient) separates the two contributions to the driving force of a reaction: $\Delta_r G^\circ$ depends only on the species and the temperature, and $RT\ln Q$ depends on the composition.

## The law of mass action

At equilibrium $\Delta_r G = 0$, and Eq. [](#eq-reaction-quotient) requires the reaction quotient to take a particular value, called the **equilibrium constant** $K$ [@doi.org/10.1201/9781315119038, chaps. 11 and 12; @doi.org/10.1093/oso/9780192895547.001.0001, chap. 5]:

$$
K = Q_{\mathrm{eq}} = \prod_i a_{i,\mathrm{eq}}^{\nu_i} = \exp\!\left(-\frac{\Delta_r G^\circ}{RT}\right).
$$ (eq-equilibrium-constant)

This is the **law of mass action**. The equilibrium constant depends only on temperature, through $\Delta_r G^\circ$, and not on the starting amounts or the total pressure. A reaction with $\Delta_r G^\circ$ several times $RT$ below zero has $K \gg 1$ and runs nearly to completion; one with $\Delta_r G^\circ$ several times $RT$ above zero has $K \ll 1$ and barely proceeds. At 298 K, where $RT = 2.48$ kJ/mol, a change of 5.7 kJ/mol in $\Delta_r G^\circ$ changes $K$ by a factor of ten. Comparing $Q$ with $K$ gives the direction of a reaction from Eq. [](#eq-reaction-quotient), since $\Delta_r G = RT\ln(Q/K)$: the reaction runs forward when $Q < K$ and backward when $Q > K$.

For a reaction among ideal gases, $a_i = p_i/P^\circ$, and writing each partial pressure as $p_i = x_i P$ with mole fraction $x_i$ and total pressure $P$,

$$
\begin{aligned}
K &= \prod_i \left(\frac{x_i P}{P^\circ}\right)^{\nu_i} \\
&= \left(\prod_i x_i^{\nu_i}\right)\left(\frac{P}{P^\circ}\right)^{\Delta\nu},
\end{aligned}
$$ (eq-k-pressure)

where $\Delta\nu = \sum_i \nu_i$ is the change in the number of moles of gas per mole of reaction. $K$ itself does not depend on pressure. If a reaction increases the number of gas molecules ($\Delta\nu > 0$), raising the pressure must lower the product of mole fractions: the equilibrium shifts toward the side with fewer gas molecules. This is Le Chatelier's principle, derived here rather than assumed.

## Mixing and the position of equilibrium

If the reaction Gibbs energy did not depend on composition, $G(\xi)$ would be a straight line and the reaction would run all the way to one end or the other. It does not, because of mixing. [](#fig-gibbs-extent) shows $G(\xi)$ for steam methane reforming at 900 K, split into two parts. The first is the Gibbs free energy the species would have if each were pure at 1 bar, $\sum_i n_i \mu_i^\circ$, which is a straight line in $\xi$ with slope $\Delta_r G^\circ$. The second is the mixing term $RT\sum_i n_i \ln x_i$, the same entropy of mixing calculated in module 1, which is negative and curves the total downward. Its slope becomes infinitely steep at the two ends, where one species is about to run out, and the minimum of $G$ therefore always lies between pure reactants and pure products.

:::{figure} ../../assets/figures/gibbs-extent.svg
:label: fig-gibbs-extent
:alt: Gibbs free energy of a steam methane reforming mixture against extent of reaction at 900 K
:width: 75%

**Gibbs free energy against extent of reaction.** The reacting mixture starts from 1 mol of {chem}`CH4` and 1 mol of {chem}`H2O` at 900 K and 1 bar. Its Gibbs free energy is the sum of the pure-species values and a mixing term, and the minimum of this total at $\xi = 0.373$ mol gives the equilibrium composition. The pure-species sum is the gray dashed line, the mixing term is blue, the total is red, and the gold dot marks the minimum.
:::

:::{anywidget} ../../widgets/reaction-gibbs.js
:::

## Steam methane reforming

Most hydrogen today is made by reacting methane with steam over a nickel catalyst, in tubes heated by a furnace ([](#fig-steam-reformer)),

$$
\mathrm{CH_4} + \mathrm{H_2O(g)} \rightleftharpoons \mathrm{CO} + 3\mathrm{H_2}.
$$

From the [data tables](../../appendix/data-tables.md), Eq. [](#eq-hess) gives $\Delta_r H^\circ = -110.53 + 3(0) - (-74.87) - (-241.83) = 206.17$ kJ/mol and $\Delta_r S^\circ = 197.66 + 3(130.68) - 186.25 - 188.84 = 214.62$ J/(mol K). At 298 K, $\Delta_r G^\circ = 142.18$ kJ/mol and $K = 1.2 \times 10^{-25}$: at room temperature the reaction does not proceed at all. It is strongly endothermic, and it is driven by its large entropy increase, since two gas molecules become four. Treating $\Delta_r H^\circ$ and $\Delta_r S^\circ$ as constant, $\Delta_r G^\circ$ crosses zero at $T = \Delta_r H^\circ/\Delta_r S^\circ = 961$ K.

:::{figure} ../../assets/schematics/steam-reformer.svg
:label: fig-steam-reformer
:alt: a steam methane reformer with catalyst-filled tubes in a fired furnace, methane and steam in at the top and the product gas out at the bottom
:width: 100%

**A steam methane reformer.** Methane and steam flow down tubes filled with nickel catalyst inside a furnace, where burners supply the heat $Q$ that the endothermic reaction needs. The product gas leaves at the bottom and the flue gas leaves at the side. The methane and steam feed is gold, the fuel and air for the burners are brown, heat is red, the product gas is blue, and the flue gas is gray.
:::

At 900 K, $\Delta_r G^\circ = 206.17 - (900)(0.21462) = 13.01$ kJ/mol, and

$$
\begin{aligned}
K &= \exp\!\left(-\frac{13{,}010\ \text{J/mol}}{(8.314\ \text{J/(mol K)})(900\ \text{K})}\right) \\
&= 0.176 .
\end{aligned}
$$

Starting from 1 mol of {chem}`CH4` and 1 mol of {chem}`H2O`, at extent $\xi$ the mixture holds $1-\xi$ mol each of {chem}`CH4` and {chem}`H2O`, $\xi$ mol of CO, and $3\xi$ mol of {chem}`H2`, for a total of $2 + 2\xi$ mol. With $\Delta\nu = +2$, Eq. [](#eq-k-pressure) at total pressure $P$ becomes

$$
\begin{aligned}
K &= \frac{x_{\mathrm{CO}}\, x_{\mathrm{H_2}}^3}{x_{\mathrm{CH_4}}\, x_{\mathrm{H_2O}}}\left(\frac{P}{P^\circ}\right)^2 \\
&= \frac{\xi\,(3\xi)^3}{(1-\xi)^2 (2+2\xi)^2}\left(\frac{P}{P^\circ}\right)^2 .
\end{aligned}
$$

Solving numerically at $P = 1$ bar gives $\xi = 0.373$ mol: 37% of the methane reacts, and the equilibrium gas is 41% {chem}`H2` and 23% {chem}`CH4` by mole. At 10 bar the same equation gives $\xi = 0.126$, because the reaction makes more gas molecules than it consumes and pressure pushes it back. At 1100 K, where $K = 26.3$, it gives $\xi = 0.815$ at 1 bar. Industrial reformers therefore run hot and use excess steam, and the CO is converted to more hydrogen by the water-gas shift reaction, $\mathrm{CO} + \mathrm{H_2O} \rightleftharpoons \mathrm{CO_2} + \mathrm{H_2}$, which is exothermic ($\Delta_r H^\circ = -41.15$ kJ/mol) and favored at lower temperature. The two reactions together give $\mathrm{CH_4} + 2\mathrm{H_2O} \rightarrow \mathrm{CO_2} + 4\mathrm{H_2}$, one mole of {chem}`CO2` for every four of {chem}`H2`, or $44.01/(4 \times 2.016) = 5.46$ kg of {chem}`CO2` per kg of hydrogen from the stoichiometry alone, before counting the methane burned to heat the reformer.

## Temperature dependence of K

Taking the logarithm of Eq. [](#eq-equilibrium-constant) gives $\ln K = -\Delta_r G^\circ/RT$. Differentiating with respect to temperature and applying the [Gibbs-Helmholtz equation](gibbs-energy.md#temperature-and-pressure-dependence-of-g), $\dd(\Delta_r G^\circ/T)/\dd T = -\Delta_r H^\circ/T^2$, gives the **van 't Hoff equation**,

$$
\frac{\dd \ln K}{\dd T} = \frac{\Delta_r H^\circ}{RT^2} .
$$ (eq-van-t-hoff)

An endothermic reaction ($\Delta_r H^\circ > 0$) has a $K$ that grows with temperature, and an exothermic one has a $K$ that shrinks. If $\Delta_r H^\circ$ is constant, integrating from $T_1$ to $T_2$ gives

$$
\ln\!\left(\frac{K_2}{K_1}\right) = -\frac{\Delta_r H^\circ}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right),
$$

so a plot of $\ln K$ against $1/T$ is a straight line with slope $-\Delta_r H^\circ/R$. The same line follows from writing $\ln K = -\Delta_r H^\circ/RT + \Delta_r S^\circ/R$, which shows that its intercept at $1/T = 0$ is $\Delta_r S^\circ/R$. [](#fig-van-t-hoff) shows three such lines. A measured $K(T)$ is often used the other way around, to extract the reaction enthalpy from the slope.

:::{figure} ../../assets/figures/van-t-hoff.svg
:label: fig-van-t-hoff
:alt: logarithm of the equilibrium constant against inverse temperature for three reactions
:width: 75%

**Van 't Hoff plot for three reactions.** The plot shows $\ln K$ against $1000/T$, calculated with constant $\Delta_r H^\circ$ and $\Delta_r S^\circ$ from 298 K data. The red line is steam methane reforming, which is endothermic. The blue line is the water-gas shift, which is mildly exothermic, and the gold line is ammonia synthesis, $\mathrm{N_2} + 3\mathrm{H_2} \rightleftharpoons 2\mathrm{NH_3}$, which is exothermic. The dotted line marks $K = 1$.
:::

### Ammonia synthesis

Ammonia, made from nitrogen and hydrogen, is the basis of nitrogen fertilizer and a candidate carrier for hydrogen. Its synthesis shows how temperature and pressure compete. For $\mathrm{N_2} + 3\mathrm{H_2} \rightleftharpoons 2\mathrm{NH_3}$, the data tables give $\Delta_r H^\circ = -91.88$ kJ/mol and $\Delta_r S^\circ = -198.11$ J/(mol K), and $K = 5.6 \times 10^5$ at 298 K. The equilibrium strongly favors ammonia at room temperature, but no catalyst makes the reaction fast there. At 700 K, where iron catalysts work, $K$ has fallen to $3.2 \times 10^{-4}$, and a stoichiometric 1:3 mixture of {chem}`N2` and {chem}`H2` at 1 bar reaches only 0.6% ammonia at equilibrium. The reaction consumes gas, $\Delta\nu = -2$, so Eq. [](#eq-k-pressure) says pressure helps: at 200 bar the same calculation gives 41% ammonia. This estimate treats the gases as ideal, which is only approximate at 200 bar, but it shows why ammonia plants run at high pressure and moderate temperature, a compromise between equilibrium and rate. Each pass through the converter turns only part of the gas into ammonia, so plants condense the ammonia out and recycle the unreacted {chem}`N2` and {chem}`H2` ([](#fig-ammonia-loop)).

:::{figure} ../../assets/schematics/ammonia-loop.svg
:label: fig-ammonia-loop
:alt: the ammonia synthesis loop with compressor, catalytic converter, condenser, separator, and recycle compressor
:width: 100%

**The ammonia synthesis loop.** Compressed {chem}`N2` and {chem}`H2` react over an iron catalyst in the converter, but only part of the gas reacts in one pass. The condenser and the separator remove liquid {chem}`NH3` from the outlet gas, and the recycle compressor returns the unreacted gas to the converter. The feed and recycle gas are blue, the converter outlet gas is teal, and the liquid ammonia is green.
:::

## Equilibria with pure solids

When pure solids or liquids take part in a reaction, their activities are one and they drop out of $Q$ and $K$. Heating limestone releases {chem}`CO2`,

$$
\begin{gathered}
\mathrm{CaCO_3(s)} \rightleftharpoons \mathrm{CaO(s)} + \mathrm{CO_2(g)}, \\
K = \frac{p_{\mathrm{CO_2}}}{P^\circ},
\end{gathered}
$$

so the equilibrium constant is the {chem}`CO2` pressure in equilibrium with the two solids. With $\Delta_r H^\circ = 179.17$ kJ/mol and $\Delta_r S^\circ = 160.19$ J/(mol K) from the data tables, the equilibrium {chem}`CO2` pressure reaches 1 bar at $T = 179{,}170/160.19 = 1119$ K, or 846 °C, in the constant-$\Delta_r H^\circ$ approximation. Below this temperature, CaO takes up {chem}`CO2` from any gas whose {chem}`CO2` partial pressure exceeds the equilibrium value, and above it, {chem}`CaCO3` releases pure {chem}`CO2`. Lime kilns run this reaction at industrial scale ([](#fig-lime-kiln)), and their {chem}`CO2` leaves mixed with the combustion gas of the fuel that heats the stone. This reaction is the calcium loop in the direct air capture process described on the [separations page](../entropy/separations.md#capture-from-air), where the calcination step needs heat at high temperature. The same kind of equilibrium between a metal, its oxide, and oxygen gas is the subject of the [next page](ellingham.md).

:::{figure} ../../assets/schematics/lime-kiln.svg
:label: fig-lime-kiln
:alt: a vertical lime kiln with limestone fed at the top, preheating, burning, and cooling zones, and CaO out at the bottom
:width: 75%

**A lime kiln.** Limestone enters at the top and is preheated, then decomposes into CaO and {chem}`CO2` in the zone where fuel burns with air, and is cooled before the CaO leaves at the bottom. The {chem}`CO2` leaves at the top with the combustion gas. The limestone is tan, the charge in the burning zone is orange, and the lime below it is off-white. Air is blue, and the pipe that carries the {chem}`CO2` and combustion gas is red.
:::

% TODO (Colin): the SMR, NH3, and CaCO3 numbers use constant dH and dS from
% 298 K data; consider replacing with JANAF dG(T) values for the high-T cases.
