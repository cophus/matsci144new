# Energy Storage and Batteries

Wind and solar power arrive when the wind blows and the sun shines, not when the power is needed. A low-carbon grid must store work when it is plentiful and return it later, and electric vehicles must carry their work with them. A battery stores work as the Gibbs free energy of a chemical reaction and returns it as electrical work, with no heat engine in between. This module applies the thermodynamics of the earlier modules to lithium-ion batteries. This page sets up the quantities used to describe any battery, shows that a battery is a fuel cell with its reactants sealed inside, and defines the second-law efficiencies of charging and discharging. The [next page](battery-voltage.md) derives the voltage of a lithium-ion cell from the chemical potential of lithium.

## Storing work

Work can be stored in many forms. Pumping water uphill stores gravitational potential energy, compressing air stores the free energy of a compressed gas, a spinning flywheel stores kinetic energy, and a battery or a tank of hydrogen stores chemical free energy. The amount stored per kilogram differs by orders of magnitude. Water raised by 300 m, the height difference of a large pumped hydroelectric plant, stores $gh = (9.81\ \text{m/s}^2)(300\ \text{m}) = 2.94$ kJ/kg, or 0.82 Wh/kg, where $g$ is the acceleration due to gravity and $h$ the height. Commercial lithium-ion cells, built in the cylindrical, prismatic, and pouch formats of [](#fig-cell-formats), store roughly 0.15 to 0.3 kWh/kg [@doi.org/10.1007/978-0-387-76424-5], two to three hundred times more. Hydrogen stores 39.4 kWh/kg as its enthalpy of combustion, from the [fuel cells page](../fuel-cells/fuel-cells.md#hydrogen-as-a-fuel), but it is a gas that must be compressed or liquefied and converted back to work in a fuel cell or an engine.

:::{figure} ../../assets/schematics/cell-formats.svg
:label: fig-cell-formats
:alt: cylindrical, prismatic, and pouch lithium-ion cells cut open to show wound or stacked electrode layers
:width: 100%

**Three formats of lithium-ion cell.** Panel (a) shows a cross-section of a cylindrical cell, in which the electrodes and separators are wound into a spiral. Panel (b) shows a prismatic cell, in which the winding is flattened into a rigid case, and panel (c) shows a pouch cell through a window in its laminated foil pouch, where flat sheets are stacked. The negative electrode on copper foil is dark gray, the separator is cream, and the positive electrode on aluminum foil is blue.
:::

Batteries hold their energy as Gibbs free energy, which is exergy: in principle all of it can be returned as work. Heat stored in a hot tank, by contrast, can be returned as work only up to the Carnot limit of [module 3](../heat-engines/carnot-cycle.md). The exergy limit of this module is therefore the free energy stored in a charged battery, and the second-law efficiencies below measure how much of it a real battery takes in and gives back.

## Current, voltage, and power

A battery delivers electrical power $P = I\mathsf{V}$, the product of the current $I$ and the cell voltage $\mathsf{V}$. One ampere through one volt is one watt, one joule per second. The electrical work delivered over a discharge is the integral of the power over time,

$$
W_{\mathrm{elec}} = \int I\,\mathsf{V}\,\dd t ,
$$ (eq-battery-work)

usually quoted in watt-hours, with 1 Wh $= 3600$ J. The charge passed is $q = \int I\,\dd t$, usually quoted in ampere-hours, with 1 Ah $= 3600$ C. The **capacity** of a battery is the charge it delivers from full charge to empty, and its **state of charge** is the fraction of the capacity that remains. A battery of capacity 3.0 Ah at 50% state of charge can deliver 1.5 Ah more. The **C-rate** expresses the current as a fraction of the capacity per hour: a rate of 1C empties the battery in one hour, $C/5$ in five hours, and 2C in half an hour.

## Capacity from Faraday's law

Each lithium ion that moves from one electrode to the other carries one electron through the external circuit. Moving one mole of Li moves a charge of $F = 96{,}485$ C, the Faraday constant introduced on the [fuel cells page](../fuel-cells/fuel-cells.md#electrical-work). An electrode material with molar mass $M$ that takes up $n_e$ moles of Li per mole of formula unit therefore holds a charge $n_e F/M$ per gram. Since 1 mAh $= 3.6$ C, its **specific capacity** is

$$
q_{\mathrm{sp}} = \frac{n_e F}{3.6\, M}\ \ \text{mAh/g},
$$ (eq-specific-capacity)

with $M$ in g/mol. For {chem}`LiFePO4`, with $M = 157.76$ g/mol and $n_e = 1$, $q_{\mathrm{sp}} = 96{,}485/[(3.6)(157.76)] = 169.9$ mAh/g. The table lists theoretical capacities from Eq. [](#eq-specific-capacity), per gram of the material named.

| Electrode material | Reaction per formula unit | $n_e$ | $M$ (g/mol) | $q_{\mathrm{sp}}$ (mAh/g) |
| --- | --- | --- | --- | --- |
| Li metal | Li | 1 | 6.94 | 3861 |
| graphite | 6C + Li → {chem}`LiC6` | 1 | 72.07 ({chem}`C6`) | 372 |
| silicon | 4Si + 15Li → {chem}`Li15Si4` | 3.75 | 28.09 (Si) | 3579 |
| {chem}`LiFePO4` | {chem}`FePO4` + Li → {chem}`LiFePO4` | 1 | 157.76 | 170 |
| {chem}`LiCoO2` | {chem}`CoO2` + Li → {chem}`LiCoO2` | 1 | 97.87 | 274 |

These are upper limits. {chem}`LiCoO2`, for example, is cycled only between about {chem}`LiCoO2` and $\mathrm{Li_{0.5}CoO_2}$ in practice, because removing more lithium damages its structure [@doi.org/10.1007/978-0-387-76424-5], and its usable capacity is about half the theoretical value.

The energy stored is the charge times the voltage at which it is delivered. A cell with a {chem}`LiFePO4` positive electrode and a graphite negative electrode runs at about 3.3 V. One mole of Li cycled through it delivers $(96{,}485\ \text{C})(3.3\ \text{V}) = 318$ kJ and needs 157.76 g of {chem}`LiFePO4` and 72.07 g of graphite, 229.8 g of active material in all. The specific energy of the active materials is $318\ \text{kJ}/0.2298\ \text{kg} = 1.38$ MJ/kg, or 385 Wh/kg. A packaged cell also contains electrolyte, separator, current collectors, and casing, and its specific energy is well below that of its active materials.

## A battery as a closed fuel cell

A fuel cell and a battery run on the same principle. Both split a reaction into two electrode reactions separated by an electrolyte, and both deliver the reaction's free energy as electrical work. The difference is that a fuel cell is an open system, fed continuously with fuel and oxygen, while a battery carries a fixed amount of its reactants inside ([](#fig-battery-closed-fuel-cell)).

:::{figure} ../../assets/schematics/battery-closed-fuel-cell.svg
:label: fig-battery-closed-fuel-cell
:alt: a fuel cell fed with hydrogen and air beside the same cell sealed in a case with its reactants inside
:width: 100%

**A fuel cell and a battery.** The fuel cell in panel (a) is open: it is fed {chem}`H2` and air continuously and releases water. The battery in panel (b) is closed: it holds its reactants inside a sealed case. Both deliver the free energy of their reaction as electrical work in the load. Hydrogen is light gray, air and water are blue, and electrons are gold.
:::

Consider a hydrogen fuel cell sealed with a fixed amount of gas: 1 bar of {chem}`H2` and 0.5 bar of {chem}`O2` at 298 K, in the ratio of the reaction, with the water product condensed as liquid at unit activity. As a fraction $\xi$ of the hydrogen reacts, the partial pressures at constant volume and temperature fall in proportion to the amounts that remain, $p_{\mathrm{H_2}} = (1 - \xi)$ bar and $p_{\mathrm{O_2}} = 0.5(1 - \xi)$ bar. The Nernst equation for the hydrogen cell, Eq. [](#eq-nernst-h2), gives the open-circuit voltage

$$
\begin{aligned}
\mathsf{V}(\xi) &= 1.229\ \text{V} + \frac{RT}{2F}\ln\!\left[(1 - \xi)\left(0.5(1 - \xi)\right)^{1/2}\right] \\
&= 1.229\ \text{V} + \frac{RT}{2F}\left[1.5\ln(1 - \xi) + 0.5\ln 0.5\right],
\end{aligned}
$$

with $RT/2F = 12.85$ mV at 298 K. The voltage starts at 1.2245 V, falls to 1.2112 V at $\xi = 0.5$ and 1.1802 V at $\xi = 0.9$, and drops steeply as the last of the hydrogen is consumed, as [](#fig-closed-fuel-cell) shows.

:::{figure} ../../assets/figures/closed-fuel-cell.svg
:label: fig-closed-fuel-cell
:alt: open-circuit voltage of a sealed hydrogen-oxygen cell against the fraction of hydrogen consumed
:width: 65%

**A fuel cell with its reactants sealed inside.** The plot shows the open-circuit voltage of a cell that starts with 1 bar of {chem}`H2` and 0.5 bar of {chem}`O2` at 298 K, against the fraction $\xi$ of the {chem}`H2` consumed, calculated from the Nernst equation. The blue curve is the open-circuit voltage and the dashed line is the standard voltage.
:::

Running the cell backward, as an electrolyzer, splits the water and restores the gases, and at a vanishing current it follows the same voltage curve in reverse. The sealed cell is a rechargeable battery. A lithium-ion battery works the same way, with lithium held in two solids instead of hydrogen and oxygen held as gases. Its voltage also changes as the reaction proceeds, because the chemical potential of lithium in each electrode depends on how much lithium the electrode holds. The rest of this module finds that dependence.

The difference in design has a practical consequence. A fuel cell's power is set by the size of its stack and its energy by the size of its tanks, and the two can be chosen separately. A battery's power and energy both scale with the size of its cells. Flow batteries, which store their reactants as dissolved species in external tanks, sit in between.

## Efficiency of charge and discharge

The reversible work stored in a battery is the free energy of its cell reaction, and it equals the charge times the open-circuit voltage, integrated over the state of charge:

$$
W_{\mathrm{rev}} = \int \mathsf{V}_{\mathrm{oc}}\,\dd q = -\Delta G_{\mathrm{cell}} ,
$$ (eq-battery-reversible-work)

where $\mathsf{V}_{\mathrm{oc}}$ is the open-circuit voltage and $\Delta G_{\mathrm{cell}}$ the Gibbs free energy change of the discharge reaction. A real cell must be charged at a voltage above $\mathsf{V}_{\mathrm{oc}}$ and discharges at a voltage below it, for the same reasons as the fuel cell on the [fuel cell losses page](../fuel-cells/fuel-cell-losses.md): electrode kinetics, ohmic resistance, and concentration gradients. The extra work taken in on charge and the work not delivered on discharge leave the cell as heat.

Charging consumes work, and its second-law efficiency is the minimum work over the actual work, Eq. [](#eq-second-law-efficiency). Discharging produces work, and its second-law efficiency is the actual work over the maximum work, Eq. [](#eq-second-law-efficiency-produce). The free energy stored is both the minimum work of charging and the maximum work of discharging:

$$
\begin{aligned}
\eta_{\mathrm{II,\,charge}} &= \frac{W_{\mathrm{rev}}}{W_{\mathrm{charge}}}, \\
\eta_{\mathrm{II,\,discharge}} &= \frac{W_{\mathrm{discharge}}}{W_{\mathrm{rev}}} .
\end{aligned}
$$ (eq-battery-eta2)

Their product is the **round-trip efficiency**, the work returned over the work put in,

$$
\eta_{\mathrm{rt}} = \frac{W_{\mathrm{discharge}}}{W_{\mathrm{charge}}} = \eta_{\mathrm{II,\,charge}}\,\eta_{\mathrm{II,\,discharge}} .
$$ (eq-round-trip)

As an example, suppose a {chem}`LiFePO4` and graphite cell has an average open-circuit voltage of 3.30 V, charges at an average of 3.40 V, and discharges at an average of 3.20 V, with the same charge passed each way. These voltages are assumed for the example. With the same charge in each integral, the efficiencies reduce to voltage ratios: $\eta_{\mathrm{II,\,charge}} = 3.30/3.40 = 0.971$, $\eta_{\mathrm{II,\,discharge}} = 3.20/3.30 = 0.970$, and $\eta_{\mathrm{rt}} = 3.20/3.40 = 0.941$. Delivering 1 kWh from this cell takes $1/0.941 = 1.063$ kWh of charging, and 63 Wh becomes heat. If side reactions consume some of the charge, so that less charge comes out than went in, the round-trip efficiency falls further by the ratio of the two charges, the **coulombic efficiency**.

% TODO (Colin): check the range of specific energies quoted for commercial
% lithium-ion cells and the LiCoO2 practical capacity statement against Huggins 2009.
