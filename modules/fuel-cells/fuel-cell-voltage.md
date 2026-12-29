# Fuel Cell Voltage

The [fuel cells page](fuel-cells.md) used the bound $W_{\mathrm{other}} \leq -\Delta G$ to show that a hydrogen fuel cell can deliver at most 1.229 V under standard conditions. This page derives the open-circuit voltage directly from the equilibrium of ions and electrons in the cell, which gives the Nernst equation for how the voltage depends on gas composition. It then finds how the voltage changes with temperature and with the choice of fuel, defines the efficiency of a fuel cell and compares it with a heat engine, and runs the cell backward as an electrolyzer to make hydrogen.

## Open circuit as constrained equilibrium

A fuel cell at open circuit, with no current flowing, is in a special kind of equilibrium [@bard2001, chap. 2; @doi.org/10.1201/9781315119038, chap. 15]. Each electrode reaction is at equilibrium, and the ions that the electrolyte conducts are in equilibrium across it, but the electrons are not, because the electrolyte blocks them and the external circuit is open ([](#fig-open-circuit-cell)). This **constrained equilibrium** is what produces a voltage.

:::{figure} ../../assets/schematics/open-circuit-cell.svg
:label: fig-open-circuit-cell
:alt: a solid oxide fuel cell at open circuit with a voltmeter across it, hydrogen and water on the anode side and oxygen on the cathode side
:width: 100%

**A fuel cell at open circuit.** With no current flowing, O{sup}`2−` ions can cross the electrolyte but electrons cannot. Excess electrons therefore collect in the anode and positive charge is left in the cathode, and the voltmeter between them reads the reversible voltage. The O{sup}`2−` ions are blue, electrons are gold, and the positive charge is red.
:::

Charged species carry electrical as well as chemical energy. Moving one mole of a species with charge number $z_i$ (for example $z = -2$ for O{sup}`2−`, $z = -1$ for an electron) into a phase at electric potential $\phi$ takes the chemical work $\mu_i$ plus the electrical work $z_i F\phi$, where $F$ is the Faraday constant. The quantity that must be equal between two phases at equilibrium is therefore the **electrochemical potential**

$$
\tilde{\mu}_i = \mu_i + z_i F \phi ,
$$ (eq-electrochemical-potential)

which reduces to the chemical potential for neutral species. With this replacement, the equilibrium conditions of the [Gibbs free energy page](gibbs-energy.md#chemical-potential) hold for charged species as well.

Consider the solid oxide fuel cell of [](#fig-sofc) on the fuel cells page, written for two moles of hydrogen so that the electrode reactions involve whole numbers of {chem}`O2` molecules. The cathode reaction and the anode reaction are each at equilibrium:

$$
\begin{aligned}
\text{cathode:}\ & \mathrm{O_2} + 4e^-_{\mathrm{c}} \rightleftharpoons 2\mathrm{O}^{2-}_{\mathrm{c}}, \\
& \mu_{\mathrm{O_2}} + 4\tilde{\mu}_{e,\mathrm{c}} = 2\tilde{\mu}_{\mathrm{O^{2-}},\mathrm{c}} , \\
\text{anode:}\ & 2\mathrm{H_2} + 2\mathrm{O}^{2-}_{\mathrm{a}} \rightleftharpoons 2\mathrm{H_2O} + 4e^-_{\mathrm{a}}, \\
& 2\mu_{\mathrm{H_2}} + 2\tilde{\mu}_{\mathrm{O^{2-}},\mathrm{a}} = 2\mu_{\mathrm{H_2O}} + 4\tilde{\mu}_{e,\mathrm{a}} ,
\end{aligned}
$$

where the subscripts c and a label the cathode and anode sides. The electrolyte conducts oxide ions, which are therefore in equilibrium across it, $\tilde{\mu}_{\mathrm{O^{2-}},\mathrm{a}} = \tilde{\mu}_{\mathrm{O^{2-}},\mathrm{c}}$. Adding the two reaction conditions, the oxide ion terms cancel, and

$$
2\mu_{\mathrm{H_2}} + \mu_{\mathrm{O_2}} - 2\mu_{\mathrm{H_2O}} = 4\left(\tilde{\mu}_{e,\mathrm{a}} - \tilde{\mu}_{e,\mathrm{c}}\right).
$$

The left side is $-\Delta_r G$ for $2\mathrm{H_2} + \mathrm{O_2} \rightarrow 2\mathrm{H_2O}$. On the right, both electrodes connect to the external circuit through the same metal, so the chemical potential of the electrons is the same on both sides, and Eq. [](#eq-electrochemical-potential) with $z = -1$ gives $\tilde{\mu}_{e,\mathrm{a}} - \tilde{\mu}_{e,\mathrm{c}} = -F(\phi_{\mathrm{a}} - \phi_{\mathrm{c}}) = F(\phi_{\mathrm{c}} - \phi_{\mathrm{a}})$. The cathode is the positive electrode, which makes $\phi_{\mathrm{c}} - \phi_{\mathrm{a}}$ the cell voltage $\mathsf{V}$, and

$$
\mathsf{V} = -\frac{\Delta_r G}{n_e F} ,
$$ (eq-ocv)

with $n_e = 4$ electrons for the reaction as written, or $n_e = 2$ per mole of {chem}`H2`, which gives the same voltage. The open-circuit voltage is the reversible voltage of the fuel cells page, now derived from equilibrium rather than from a bound on work. The same argument applied to a PEM cell, with protons in place of oxide ions, gives the same result, because the voltage depends only on the overall reaction.

## The Nernst equation

Substituting the [reaction quotient form](chemical-equilibrium.md#activities-and-the-reaction-quotient) of the reaction Gibbs energy, $\Delta_r G = \Delta_r G^\circ + RT\ln Q$, into Eq. [](#eq-ocv) gives the **Nernst equation** [@doi.org/10.1002/9781119191766, chap. 2],

$$
\begin{aligned}
\mathsf{V} &= \mathsf{V}^\circ - \frac{RT}{n_e F}\ln Q, \\
\mathsf{V}^\circ &= -\frac{\Delta_r G^\circ}{n_e F},
\end{aligned}
$$ (eq-nernst)

where $\mathsf{V}^\circ$ is the standard cell voltage, with every species at unit activity, and $Q = \prod_i a_i^{\nu_i}$ is the reaction quotient. For the hydrogen cell, $\mathrm{H_2} + \frac{1}{2}\mathrm{O_2} \rightarrow \mathrm{H_2O}$ with $n_e = 2$ and ideal gases,

$$
\mathsf{V} = \mathsf{V}^\circ + \frac{RT}{2F}\ln\!\left(\frac{(p_{\mathrm{H_2}}/P^\circ)(p_{\mathrm{O_2}}/P^\circ)^{1/2}}{a_{\mathrm{H_2O}}}\right),
$$ (eq-nernst-h2)

where $a_{\mathrm{H_2O}} = 1$ if the water forms as a liquid and $a_{\mathrm{H_2O}} = p_{\mathrm{H_2O}}/P^\circ$ if it forms as vapor. Raising the reactant pressures raises the voltage, and accumulating product lowers it.

The dependence is logarithmic and weak. At 298.15 K, $RT/2F = 12.85$ mV, so a tenfold change in the hydrogen pressure changes the voltage by $12.85 \times \ln 10 = 29.6$ mV. A PEM cell at 298 K fed pure hydrogen at 1 bar and air with $p_{\mathrm{O_2}} = 0.21$ bar, producing liquid water, has

$$
\begin{aligned}
\mathsf{V} &= 1.229\ \text{V} + (0.01285\ \text{V})\ln\!\left(0.21^{1/2}\right) \\
&= 1.229\ \text{V} - 0.010\ \text{V} = 1.219\ \text{V}.
\end{aligned}
$$

Using air instead of pure oxygen costs only 10 mV.

### Fuel utilization

The Nernst equation matters more in a solid oxide fuel cell, where the water leaves as vapor in the fuel stream. As hydrogen flows along the anode it is converted to water, the ratio $p_{\mathrm{H_2}}/p_{\mathrm{H_2O}}$ falls, and so does the local voltage. At 1073 K, the standard voltage for water vapor is $\mathsf{V}^\circ = 1.006$ V (from the temperature dependence below) and $RT/2F = 46.2$ mV. With air on the cathode, a fuel of 97% {chem}`H2` and 3% {chem}`H2O` at the inlet gives

$$
\begin{aligned}
\mathsf{V} &= 1.006 + 0.0462\ln\!\left(\frac{0.97 \times 0.21^{1/2}}{0.03}\right) \\
&= 1.006 + 0.0462 \times 2.696 = 1.131\ \text{V}.
\end{aligned}
$$

Where half the hydrogen has been used, the gas is 48.5% {chem}`H2` and 51.5% {chem}`H2O` and $\mathsf{V} = 0.967$ V, and at 90% **fuel utilization** it is 9.7% {chem}`H2` and 90.3% {chem}`H2O` and $\mathsf{V} = 0.867$ V. [](#fig-fuel-utilization) shows the full curve. Because the electrode is a single conductor, the whole cell runs at one voltage, which can be no higher than the lowest local open-circuit voltage, the one at the fuel exit. A cell that uses more of its fuel therefore runs at a lower voltage, and real systems balance fuel utilization against voltage.

:::{figure} ../../assets/figures/fuel-utilization.svg
:label: fig-fuel-utilization
:alt: open-circuit voltage of a solid oxide fuel cell against the fraction of hydrogen converted to water
:width: 70%

**Nernst voltage against fuel utilization.** The cell is a solid oxide fuel cell at 1073 K with air on the cathode and a fuel that enters as 97% {chem}`H2` and 3% {chem}`H2O`. As the fuel is used, its {chem}`H2` fraction falls, and the Nernst voltage, the red curve, falls with it. The dashed line marks the standard voltage $\mathsf{V}^\circ$, which holds at equal {chem}`H2` and {chem}`H2O` pressures with pure {chem}`O2`.
:::

:::{anywidget} ../../widgets/nernst.js
:::

## Temperature dependence

The [Gibbs free energy page](gibbs-energy.md#temperature-and-pressure-dependence-of-g) showed that $(\partial G/\partial T)_P = -S$, and for a reaction $(\partial \Delta_r G/\partial T)_P = -\Delta_r S$. Differentiating Eq. [](#eq-ocv) at constant pressure and composition gives the **temperature coefficient** of the cell voltage,

$$
\left(\frac{\partial \mathsf{V}}{\partial T}\right)_P = \frac{\Delta_r S}{n_e F} .
$$ (eq-dvdt)

Because the hydrogen reaction lowers the entropy, its voltage falls as the temperature rises: $\Delta_r S^\circ = -163.31$ J/(mol K) with liquid water gives $-163.31/(2 \times 96{,}485) = -0.846$ mV/K, and $\Delta_r S^\circ = -44.42$ J/(mol K) with water vapor gives $-0.230$ mV/K. Integrating with constant $\Delta_r S^\circ$ from 298 K, the standard voltage with water vapor falls from 1.185 V at 298 K to 1.098 V at 673 K and 1.006 V at 1073 K, which is why a solid oxide fuel cell has a lower open-circuit voltage than a PEM cell. Measuring $\mathsf{V}$ against $T$ is also a practical way to measure a reaction entropy, and Eq. [](#eq-dvdt) reappears in module 4 for battery electrodes.

### Other fuels

Equation [](#eq-ocv) applies to any fuel that a cell can oxidize. Using the data tables at 298.15 K:

| Overall reaction | $n_e$ | $\Delta_r H^\circ$ (kJ/mol) | $\Delta_r G^\circ$ (kJ/mol) | $\mathsf{V}^\circ$ (V) | $\Delta_r G^\circ/\Delta_r H^\circ$ |
| --- | --- | --- | --- | --- | --- |
| $\mathrm{H_2} + \frac{1}{2}\mathrm{O_2} \rightarrow \mathrm{H_2O(l)}$ | 2 | $-285.83$ | $-237.14$ | 1.229 | 0.830 |
| $\mathrm{H_2} + \frac{1}{2}\mathrm{O_2} \rightarrow \mathrm{H_2O(g)}$ | 2 | $-241.83$ | $-228.58$ | 1.185 | 0.945 |
| $\mathrm{CO} + \frac{1}{2}\mathrm{O_2} \rightarrow \mathrm{CO_2}$ | 2 | $-282.98$ | $-257.20$ | 1.333 | 0.909 |
| $\mathrm{CH_4} + 2\mathrm{O_2} \rightarrow \mathrm{CO_2} + 2\mathrm{H_2O(g)}$ | 8 | $-802.29$ | $-800.77$ | 1.037 | 0.998 |
| $\mathrm{CH_3OH(l)} + \frac{3}{2}\mathrm{O_2} \rightarrow \mathrm{CO_2} + 2\mathrm{H_2O(l)}$ | 6 | $-725.97$ | $-701.87$ | 1.212 | 0.967 |

The number of electrons per reaction is the number needed to oxidize the fuel: each hydrogen atom gives up one electron and each carbon atom going to {chem}`CO2` gives up four, minus two for each oxygen atom the fuel already contains. Methane oxidation has almost no entropy change, because three molecules of gas become three, so nearly all of its enthalpy is available as work.

## Efficiency

The **thermal efficiency** of a fuel cell compares its electrical work with the enthalpy released by the reaction, the heat that burning the same fuel would give:

$$
\eta_{\mathrm{th}} = \frac{W_{\mathrm{elec}}}{-\Delta_r H} \leq \frac{\Delta_r G}{\Delta_r H} = 1 - \frac{T\Delta_r S}{\Delta_r H} .
$$ (eq-fuel-cell-efficiency)

The bound is the last column of the table above: 83% for hydrogen at 298 K with liquid water, and 94.5% when the enthalpy is counted with water vapor. It falls with temperature for the hydrogen reaction because $\Delta_r S < 0$, from 93% at 373 K to 80% at 1073 K with water vapor.

A real cell is measured against its own limit by the [second-law efficiency](../entropy/separations.md#exergy-and-second-law-efficiency) for a process that produces work, $\eta_{\mathrm{II}} = W_{\mathrm{actual}}/W_{\mathrm{max}}$, where the maximum work is the Gibbs free energy of the reaction, $W_{\mathrm{max}} = -\Delta_r G$. A cell that converts a fraction $U_f$ of its fuel and delivers it at voltage $\mathsf{V}$ produces $U_f n_e F\mathsf{V}$ of work per mole of fuel supplied, so

$$
\eta_{\mathrm{II}} = U_f \frac{\mathsf{V}}{\mathsf{V}_{\mathrm{rev}}} ,
$$ (eq-fuel-cell-eta2)

where $\mathsf{V}_{\mathrm{rev}} = -\Delta_r G/(n_e F)$ is the reversible voltage at the operating conditions and $U_f$ is the fuel utilization. The ratio $\mathsf{V}/\mathsf{V}_{\mathrm{rev}}$ is the **voltage efficiency**, and the [fuel cell losses page](fuel-cell-losses.md) shows what sets it.

### Comparison with a heat engine

A heat engine burning hydrogen converts the heat of combustion to work, and module 3 shows that its efficiency is at most the Carnot efficiency, $1 - T_C/T_H$, between a hot source at $T_H$ and a cold sink at $T_C$. [](#fig-fuel-cell-vs-carnot) compares this limit, with $T_C = 298$ K, against the thermal efficiency limit of a hydrogen fuel cell, both as functions of the operating temperature. At low temperature the fuel cell limit is far higher: at 373 K it is 93%, against 20% for a Carnot engine. The two limits cross where $1 - T\Delta_r S^\circ/\Delta_r H^\circ = 1 - T_C/T$, which with water vapor and constant $\Delta_r H^\circ$ and $\Delta_r S^\circ$ gives $T = \sqrt{T_C \Delta_r H^\circ/\Delta_r S^\circ} = 1274$ K, where both are 77%.

:::{figure} ../../assets/figures/fuel-cell-vs-carnot.svg
:label: fig-fuel-cell-vs-carnot
:alt: maximum efficiency of a hydrogen fuel cell and of a Carnot engine against temperature
:width: 75%

**Efficiency limits against temperature.** The plot compares the efficiency limit of a hydrogen fuel cell with the Carnot limit of a heat engine. The red curve is the fuel cell limit $\Delta_r G^\circ/\Delta_r H^\circ$ with water vapor as the product, and the blue curve is the Carnot limit $1 - T_C/T$ with $T_C = 298$ K. The two cross at 1274 K, marked by the gold dot, and the right axis gives the standard voltage of the fuel cell.
:::

The fuel cell is not bound by the Carnot limit because it never turns the chemical energy into heat first. The heat it does release, $T\Delta_r S$ per mole for a reversible cell, is the heat the second law requires to carry the entropy decrease of the reaction away to the surroundings. A heat engine and a fuel cell are both bounded by the same exergy, $-\Delta_r G$, and they differ in how much of it they can reach in practice: a heat engine destroys a large part of it in the combustion step, where the fuel's chemical energy becomes heat at the flame temperature.

## Electrolysis

Running a hydrogen fuel cell backward, by applying a voltage larger than its open-circuit voltage, splits water into hydrogen and oxygen. This is **electrolysis** ([](#fig-electrolyzer)), the route to hydrogen without fossil carbon. The electrolyzer consumes work, and its minimum electrical work per mole of hydrogen is $\Delta_r G$ for the splitting reaction, and its minimum voltage is the same reversible voltage, 1.229 V for liquid water at 298 K.

:::{figure} ../../assets/schematics/electrolyzer.svg
:label: fig-electrolyzer
:alt: a PEM electrolyzer cut open, with water fed to the anode, oxygen out, protons across the membrane, and hydrogen out at the cathode, driven by a power supply
:width: 100%

**A PEM electrolyzer.** A power supply does work $W$ to drive electrons from the anode to the cathode. At the anode, water is split into {chem}`O2`, H{sup}`+` ions, and electrons. The H{sup}`+` ions cross the membrane, and at the cathode they combine with the electrons to form {chem}`H2`. Work and electrons are gold, water is blue, H{sup}`+` ions are red, and hydrogen is light gray.
:::

The electrolyzer also exchanges heat. At constant pressure, with the electrical work $W_{\mathrm{in}} = n_e F\mathsf{V}$ done on the cell, the first law gives the heat absorbed per mole of {chem}`H2` as $Q = \Delta_r H - n_e F\mathsf{V}$, where $\Delta_r H = +285.83$ kJ/mol for splitting liquid water. The heat is zero at the **thermoneutral voltage**

$$
\begin{aligned}
\mathsf{V}_{\mathrm{tn}} &= \frac{\Delta_r H}{n_e F} = \frac{285{,}830\ \text{J/mol}}{2 \times 96{,}485\ \text{C/mol}} \\
&= 1.481\ \text{V}.
\end{aligned}
$$

Between 1.229 V and 1.481 V the cell absorbs heat from its surroundings, and above 1.481 V it releases heat. Practical electrolyzers run above the thermoneutral voltage because of the losses described on the next page.

Per kilogram of hydrogen (496.1 mol), the minimum electrical work is $(496.1)(237.14\ \text{kJ}) = 117.6$ MJ, or 32.7 kWh, and operating at the thermoneutral voltage takes 39.4 kWh. An electrolyzer cell operating at an assumed 1.8 V would use $1.8\ \text{V} \times 2 \times 96{,}485\ \text{C/mol} \times 496.1\ \text{mol} = 172$ MJ, or 47.9 kWh per kilogram, for a second-law efficiency of $\eta_{\mathrm{II}} = W_{\mathrm{min}}/W_{\mathrm{actual}} = 1.229/1.8 = 68\%$.

High-temperature steam electrolysis, in a solid oxide cell run backward, takes advantage of Eq. [](#eq-dvdt). At 1073 K the reversible voltage for steam is 1.006 V, so less electricity is needed per mole of hydrogen, and the difference, $-T\Delta_r S = 47.7$ kJ/mol, is supplied as heat. That heat is not free: its exergy at 1073 K is $47.7 \times (1 - 298/1073) = 34.4$ kJ/mol by the [exergy of heat](../entropy/separations.md#heat-driven-separations). Steam electrolysis therefore saves the most when the heat is a byproduct of another process that would otherwise be wasted.

% TODO (Colin): consider citing a measured electrolyzer cell voltage or energy
% use per kg H2 in place of the assumed 1.8 V example.
