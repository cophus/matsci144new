# Ellingham Diagrams and Oxide Reduction

Most metals occur in nature as oxides. Producing a metal means removing the oxygen. The thermodynamics of that step decides which reducing agents can work, at what temperature, and with what gas composition. Iron and steel production is one of the largest industrial sources of {chem}`CO2`, because iron oxide is reduced with carbon in a blast furnace. Replacing the carbon with hydrogen is the basis of most plans for low-carbon steel. This page applies the law of mass action from the [previous page](chemical-equilibrium.md) to metal oxides, builds the Ellingham diagram that summarizes the stability of every oxide on one chart, and uses it to analyze the hydrogen reduction of iron ore.

## Oxidation per mole of oxygen

To compare oxides with different formulas, write each oxidation reaction per mole of {chem}`O2`. For a metal M forming the oxide $\mathrm{M}_a\mathrm{O}_b$,

$$
\tfrac{2a}{b}\,\mathrm{M} + \mathrm{O_2} \rightarrow \tfrac{2}{b}\,\mathrm{M}_a\mathrm{O}_b ,
$$

so that nickel is written as $2\mathrm{Ni} + \mathrm{O_2} \rightarrow 2\mathrm{NiO}$ and aluminum as $\frac{4}{3}\mathrm{Al} + \mathrm{O_2} \rightarrow \frac{2}{3}\mathrm{Al_2O_3}$. With $\Delta_r H^\circ$ and $\Delta_r S^\circ$ computed from the [data tables](../../appendix/data-tables.md) and treated as constant, as justified by [Kirchhoff's law](../entropy/first-law.md#kirchhoffs-law), the standard Gibbs energy of oxidation is a straight line in temperature,

$$
\Delta_r G^\circ(T) = \Delta_r H^\circ - T\,\Delta_r S^\circ .
$$ (eq-ellingham-line)

The metal and its oxide are pure solids with activity one, which leaves as the only activity in the equilibrium constant is that of oxygen, $a_{\mathrm{O_2}} = p_{\mathrm{O_2}}/P^\circ$. The reactant oxygen appears in the denominator of $Q$. Eq. [](#eq-equilibrium-constant) on the previous page then gives

$$
\begin{aligned}
K &= \frac{1}{p_{\mathrm{O_2,eq}}/P^\circ} \\
&= \exp\!\left(-\frac{\Delta_r G^\circ}{RT}\right) \\
\Rightarrow \qquad p_{\mathrm{O_2,eq}} &= P^\circ \exp\!\left(\frac{\Delta_r G^\circ}{RT}\right),
\end{aligned}
$$ (eq-equilibrium-po2)

where $p_{\mathrm{O_2,eq}}$ is the **equilibrium oxygen pressure** of the metal and its oxide at temperature $T$. If the oxygen partial pressure around the metal is higher than $p_{\mathrm{O_2,eq}}$, the metal oxidizes; if it is lower, the oxide decomposes to the metal. A more negative $\Delta_r G^\circ$ means a lower equilibrium oxygen pressure and a more stable oxide.

## The Ellingham diagram

Plotting Eq. [](#eq-ellingham-line) for many oxides on one set of axes gives the **Ellingham diagram**, [](#fig-ellingham), named after Harold Ellingham, who introduced it in 1944 [@doi.org/10.1002/jctb.5000630501; @doi.org/10.1201/9781315119038, chap. 12]. Because every line is written per mole of {chem}`O2`, lines can be compared directly: the oxide whose line lies lower is more stable, and the metal of a lower line can reduce the oxide of a higher line at that temperature.

:::{figure} ../../assets/figures/ellingham.svg
:label: fig-ellingham
:alt: Ellingham diagram of standard Gibbs energy of oxidation per mole of oxygen against temperature for metals, hydrogen, and carbon
:width: 100%

**Ellingham diagram.** Each line is the standard Gibbs free energy of an oxidation reaction, per mole of {chem}`O2`, against temperature, calculated with constant $\Delta_r H^\circ$ and $\Delta_r S^\circ$ from 298 K data. The metal oxide lines are gray and labeled, and the hydrogen line, $2\mathrm{H_2} + \mathrm{O_2} \rightarrow 2\mathrm{H_2O(g)}$, is blue. The carbon lines, $\mathrm{C} + \mathrm{O_2} \rightarrow \mathrm{CO_2}$ and $2\mathrm{C} + \mathrm{O_2} \rightarrow 2\mathrm{CO}$, are red, and the iron line, $2\mathrm{Fe} + \mathrm{O_2} \rightarrow 2\mathrm{FeO}$, is gold. The dotted lines are lines of constant oxygen pressure from $10^{-10}$ to $10^{-40}$ bar.
:::

:::{anywidget} ../../widgets/ellingham.js
:::

Four features of the diagram follow from Eq. [](#eq-ellingham-line).

**Most lines are nearly parallel.** The slope of each line is $-\Delta_r S^\circ$. In a metal oxidation, one mole of {chem}`O2` gas, with a standard entropy of 205 J/(mol K), is consumed, while the metal and the oxide are solids with small entropies. The reaction entropy is therefore close to $-200$ J/(mol K) for every metal. The lines rise with slopes of about 0.2 kJ/(mol K): 0.217 for MgO, 0.209 for {chem}`Al2O3`, 0.189 for NiO, and 0.151 for {chem}`Cu2O`. The vertical order of the lines, set mostly by $\Delta_r H^\circ$, then stays nearly the same at all temperatures. Aluminum, magnesium, calcium, and titanium form the most stable oxides near the bottom of the diagram, while silver, copper, and nickel form less stable oxides near the top.

**Lines that cross zero mark decomposition.** Where $\Delta_r G^\circ = 0$, the equilibrium oxygen pressure is 1 bar. Silver oxide has $\Delta_r H^\circ = -62.2$ kJ per mole of {chem}`O2` and $\Delta_r S^\circ = -132.75$ J/(mol K), and its line crosses zero at $62{,}200/132.75 = 469$ K. Above about 200 °C, silver oxide decomposes in pure oxygen at 1 bar. Silver is a noble metal at high temperature.

**The carbon lines slope the other way.** Burning carbon to {chem}`CO2` consumes one mole of gas and produces one, so $\Delta_r S^\circ = +2.9$ J/(mol K) and the line is nearly flat. Burning it to CO produces two moles of gas from one, giving $\Delta_r S^\circ = +178.7$ J/(mol K) and the line falls with temperature. Because of this, the CO line crosses below more and more metal oxide lines as the temperature rises. Carbon can reduce those oxides above the crossing. The CO line crosses the NiO line at 703 K and the FeO line at 1019 K, which is why iron ore can be smelted with carbon in a furnace at around 1000 °C, while aluminum and magnesium oxides, far below the carbon lines at any practical temperature, are reduced by electrolysis instead.

**Phase changes put kinks in the lines.** The straight lines ignore melting and boiling. When a metal boils, the reaction consumes a gas instead of a solid, $\Delta_r S^\circ$ becomes much more negative, and the line steepens. Magnesium boils at 1363 K; its line is drawn only below that temperature. For quantitative work above a few hundred kelvin from 298 K, the lines should be drawn from tabulated $\Delta_f G^\circ(T)$ data [@chase1998].

### Oxygen pressure lines

Equation [](#eq-equilibrium-po2) can be rearranged as $\Delta_r G^\circ = RT\ln(p_{\mathrm{O_2,eq}}/P^\circ)$. For a fixed oxygen pressure, this is a straight line through the origin of the diagram at $T = 0$, with slope $R\ln(p_{\mathrm{O_2}}/P^\circ)$. The dotted lines in [](#fig-ellingham) are these lines for oxygen pressures from $10^{-10}$ to $10^{-40}$ bar. The equilibrium oxygen pressure of an oxide at a given temperature is the label of the dotted line that passes through its line at that temperature. At 1000 K, the NiO line sits at $\Delta_r G^\circ = -479.4 + 1000(0.18891) = -290.5$ kJ/mol, and Eq. [](#eq-equilibrium-po2) gives

$$
\begin{aligned}
\frac{\Delta_r G^\circ}{RT} &= \frac{-290{,}500\ \text{J/mol}}{(8.314\ \text{J/(mol K)})(1000\ \text{K})} \\
&= -34.94, \\
p_{\mathrm{O_2,eq}} &= (1\ \text{bar})\, e^{-34.94} \\
&= 6.7 \times 10^{-16}\ \text{bar}.
\end{aligned}
$$

For FeO at the same temperature, $p_{\mathrm{O_2,eq}} = 6.4 \times 10^{-22}$ bar. These pressures are far below anything a vacuum pump can reach: residual oxygen in an ultrahigh vacuum chamber at $10^{-12}$ bar would still oxidize nickel at 1000 K. Oxides are instead reduced by gases that hold the oxygen pressure low through their own equilibrium.

## Reduction by hydrogen

A mixture of hydrogen and water vapor fixes an oxygen pressure through the reaction $2\mathrm{H_2} + \mathrm{O_2} \rightleftharpoons 2\mathrm{H_2O}$, the blue line in [](#fig-ellingham). Its equilibrium constant is

$$
\begin{aligned}
K_{\mathrm{H_2O}} &= \frac{(p_{\mathrm{H_2O}}/P^\circ)^2}{(p_{\mathrm{H_2}}/P^\circ)^2 (p_{\mathrm{O_2}}/P^\circ)} \\
&= \exp\!\left(-\frac{\Delta_r G^\circ_{\mathrm{H_2O}}}{RT}\right),
\end{aligned}
$$

so a gas with a given ratio $p_{\mathrm{H_2O}}/p_{\mathrm{H_2}}$ sets $p_{\mathrm{O_2}}/P^\circ = (p_{\mathrm{H_2O}}/p_{\mathrm{H_2}})^2 \exp(\Delta_r G^\circ_{\mathrm{H_2O}}/RT)$. An oxide is reduced when this oxygen pressure is below its own equilibrium value from Eq. [](#eq-equilibrium-po2). Equivalently, subtracting the oxide's oxidation reaction from the hydrogen reaction gives the reduction reaction directly. For nickel,

$$
\begin{gathered}
2\mathrm{NiO} + 2\mathrm{H_2} \rightleftharpoons 2\mathrm{Ni} + 2\mathrm{H_2O}, \\
\Delta_r G^\circ = \Delta_r G^\circ_{\mathrm{H_2O}} - \Delta_r G^\circ_{\mathrm{NiO}}, \\
K = \left(\frac{p_{\mathrm{H_2O}}}{p_{\mathrm{H_2}}}\right)^2 .
\end{gathered}
$$

At 1000 K the hydrogen line sits at $-394.8$ kJ/mol and the NiO line at $-290.5$ kJ/mol, so $\Delta_r G^\circ = -104.3$ kJ/mol, $K = 2.8 \times 10^5$, and the equilibrium ratio is $p_{\mathrm{H_2O}}/p_{\mathrm{H_2}} = \sqrt{K} = 530$. Hydrogen reduces nickel oxide even when it makes up only 0.2% of the gas, because the NiO line lies far above the hydrogen line. For FeO the two lines are close: $\Delta_r G^\circ = -394.8 - (-405.8) = +11.0$ kJ/mol, $K = 0.267$, and the ratio is $\sqrt{0.267} = 0.52$. The gas must be at least $1/(1 + 0.52) = 66\%$ hydrogen to reduce FeO at 1000 K. The water the reduction produces quickly pushes the gas above that ratio. The vertical distance between an oxide line and the hydrogen line, divided by $RT$, sets the gas composition needed.

## Hydrogen reduction of iron ore

A blast furnace ([](#fig-blast-furnace-vs-shaft), left) reduces iron ore with carbon monoxide made by burning coke, through the overall reaction $\mathrm{Fe_2O_3} + 3\mathrm{CO} \rightarrow 2\mathrm{Fe} + 3\mathrm{CO_2}$, so every tonne of iron carries the {chem}`CO2` from its reductant. **Direct reduction** with hydrogen instead produces water:

$$
\mathrm{Fe_2O_3} + 3\mathrm{H_2} \rightarrow 2\mathrm{Fe} + 3\mathrm{H_2O(g)} .
$$

From the data tables, this reaction has $\Delta_r H^\circ = 3(-241.83) - (-824.2) = +98.7$ kJ/mol and $\Delta_r S^\circ = 2(27.28) + 3(188.84) - 87.40 - 3(130.68) = +141.6$ J/(mol K). It is endothermic, unlike the CO route, for which the same sums give $\Delta_r H^\circ = -24.7$ kJ/mol. Hydrogen reduction therefore has to be supplied with heat. It is driven by its entropy: $\Delta_r G^\circ$ falls below zero above $98{,}700/141.6 = 697$ K.

:::{figure} ../../assets/schematics/blast-furnace-vs-shaft.svg
:label: fig-blast-furnace-vs-shaft
:alt: a blast furnace charged with iron ore and coke beside a hydrogen direct reduction shaft fed by an electrolyzer, with a condenser and recycle compressor on its top gas
:width: 100%

**A blast furnace and a hydrogen direct reduction shaft.** In the blast furnace on the left, hot air burns coke at the tuyeres to make the CO that reduces the iron ore. In the shaft on the right, hot {chem}`H2` reduces iron ore pellets to sponge iron as they move down. The {chem}`H2` comes from an electrolyzer driven by work $W$, and the water in the top gas is condensed before the unused {chem}`H2` is recycled. Hot air and hot {chem}`H2` are red, work is gold, water is blue, and the pellets change from red-brown ore at the top of the shaft to gray iron at the bottom.
:::

The overall reaction hides the hardest step. Iron ore is reduced in stages, from hematite ({chem}`Fe2O3`) to magnetite ({chem}`Fe3O4`) to wüstite (FeO) to iron, and in a pellet the stages form shells that move inward ([](#fig-pellet-reduction)). The last stage, $\mathrm{FeO} + \mathrm{H_2} \rightleftharpoons \mathrm{Fe} + \mathrm{H_2O}$, has the smallest driving force. Its equilibrium constant is $K = p_{\mathrm{H_2O}}/p_{\mathrm{H_2}}$, and the minimum hydrogen fraction of the gas is $1/(1 + K)$. [](#fig-iron-reduction) shows this fraction against temperature for hydrogen and for carbon monoxide. With $\Delta_r H^\circ = +30.2$ kJ/mol and $\Delta_r S^\circ = +24.7$ J/(mol K), the hydrogen step needs at least 77% {chem}`H2` at 873 K, 60% at 1073 K, and 47% at 1273 K. The CO step, $\mathrm{FeO} + \mathrm{CO} \rightleftharpoons \mathrm{Fe} + \mathrm{CO_2}$, is mildly exothermic, and its requirement grows with temperature instead, from 64% CO at 873 K to 74% at 1273 K. In this approximation the two curves cross at 979 K, the temperature at which the {chem}`H2O` and {chem}`CO2` lines from CO meet on the Ellingham diagram. Above it, hydrogen is the more effective reducing gas.

:::{figure} ../../assets/figures/iron-reduction.svg
:label: fig-iron-reduction
:alt: minimum fraction of hydrogen or carbon monoxide in the gas needed to reduce FeO to iron, against temperature
:width: 75%

**Gas composition needed to reduce wüstite to iron.** The plot shows the smallest fraction of reducing gas that reduces FeO to iron, against temperature, calculated with constant $\Delta_r H^\circ$ and $\Delta_r S^\circ$. The blue curve is the minimum {chem}`H2` fraction in a mixture of {chem}`H2` and {chem}`H2O`, and the red curve is the minimum CO fraction in a mixture of CO and {chem}`CO2`. Above each curve FeO is reduced, and below it iron oxidizes.
:::

Because most of the hydrogen fed to the last stage leaves unreacted, a direct reduction furnace circulates far more hydrogen than the stoichiometry requires, condensing the water out of the exhaust gas and recycling the rest ([](#fig-blast-furnace-vs-shaft), right). The stoichiometric amount is 3 mol of {chem}`H2` per 2 mol of Fe, or

$$
\begin{aligned}
&\frac{1.5 \times 2.016\ \text{g/mol}}{55.85\ \text{g/mol}} \\
&\qquad = 0.0541\ \text{kg H}_2 \text{ per kg Fe},
\end{aligned}
$$

which is 54.1 kg of hydrogen per tonne of iron. Making that hydrogen by electrolysis takes at least the Gibbs free energy of water splitting, 32.7 kWh per kg of hydrogen at 298 K, as shown on the [fuel cell voltage page](fuel-cell-voltage.md#electrolysis), and the minimum electrical work is therefore $54.1 \times 32.7 = 1770$ kWh, or 1.77 MWh, per tonne of iron, before counting the heat for the endothermic reduction and the losses of real electrolyzers.

This analysis has three limits. Wüstite is nonstoichiometric, close to $\mathrm{Fe_{0.95}O}$, and is stable only above about 570 °C; below that temperature magnetite reduces directly to iron. The constant-$\Delta_r H^\circ$ approximation shifts the crossing of nearly parallel lines, such as the {chem}`H2O` and {chem}`CO2` lines, by tens of kelvin or more, and crossing temperatures should be taken from tabulated $\Delta_f G^\circ(T)$ data for design work. Finally, thermodynamics sets the gas composition at which reduction can occur. The rate of reduction is set by diffusion of gas through the porous iron product, which the [kinetics appendix](../../appendix/kinetics.md#diffusion-limited-growth) treats.

:::{figure} ../../assets/schematics/pellet-reduction.svg
:label: fig-pellet-reduction
:alt: a cut iron ore pellet with shells of porous iron, wustite, and magnetite around a hematite core
:width: 75%

**A partly reduced iron ore pellet.** Reduction proceeds from the surface inward, so the pellet has a core of hematite, {chem}`Fe2O3`, surrounded by shells of magnetite, {chem}`Fe3O4`, wüstite, FeO, and porous iron. Hydrogen diffuses in through the porous iron, and the water it forms diffuses out. Hydrogen molecules are light gray and water molecules are blue.
:::

% TODO (Colin): verify Ellingham 1944, the 570 C wustite stability limit, and the
% 1363 K boiling point of Mg.
