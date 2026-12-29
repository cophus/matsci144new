# Fuel Cells and Chemical Work

A fuel cell converts the chemical energy of a fuel into electrical work directly, without burning the fuel first. Burning hydrogen in air releases its energy as heat in a flame, and a heat engine can then turn only part of that heat into work, a limit that module 3 derives. A fuel cell runs the same overall reaction but splits it into two electrode reactions, and forces the electrons that the reaction transfers to travel through an external circuit, where they do work. This page describes how fuel cells work, shows how electrical work is counted, and uses the result of module 1 to find the maximum electrical work a fuel cell can deliver. The rest of the module develops the Gibbs free energy, chemical equilibrium, and the voltage and losses of real cells.

## Hydrogen as a fuel

Hydrogen reacts with oxygen to form water,

$$
\begin{gathered}
\mathrm{H_2(g)} + \tfrac{1}{2}\mathrm{O_2(g)} \rightarrow \mathrm{H_2O(l)}, \\
\Delta_r H^\circ = -285.83\ \text{kJ/mol},
\end{gathered}
$$

releasing 285.83 kJ of heat per mole of hydrogen burned at constant pressure when the water condenses to a liquid, and 241.83 kJ when it leaves as vapor [@doi.org/10.18434/T4D303]. One kilogram of hydrogen is $1000/2.016 = 496.1$ mol, so it releases 141.8 MJ, or 39.4 kWh, in the first case. Hydrogen holds about three times more energy per kilogram than gasoline, but it is a gas with a low density, and it is not found on Earth as a fuel. It must be made, today mostly from natural gas by the steam methane reforming reaction treated on the [chemical equilibrium page](chemical-equilibrium.md), and in a low-carbon energy system by electrolysis of water, treated on the [fuel cell voltage page](fuel-cell-voltage.md#electrolysis). Hydrogen is therefore an energy carrier, like electricity, and the efficiency with which a fuel cell converts it back to work matters for any energy system that uses it.

## Fuel cell structure

A fuel cell has two electrodes separated by an **electrolyte**, a material that conducts ions but not electrons. Fuel is fed to one electrode and oxygen, usually from air, to the other. The electrode where the fuel is oxidized (gives up electrons) is the **anode**, and the electrode where oxygen is reduced (gains electrons) is the **cathode**. Electrons released at the anode cannot cross the electrolyte and instead flow through an external circuit to the cathode, while ions cross the electrolyte to complete the circuit. [](#fig-fuel-cell-schematic) and [](#fig-sofc) show the two most developed designs.

:::{figure} ../../assets/schematics/pem-fuel-cell.svg
:label: fig-fuel-cell-schematic
:alt: a PEM fuel cell cut open, with bipolar plates and flow channels, gas diffusion layers, catalyst layers, and the membrane, and an inset of platinum on carbon particles
:width: 100%

**A PEM fuel cell.** Hydrogen feeds the anode and oxygen from air feeds the cathode. At the anode, hydrogen splits into H{sup}`+` ions, which cross the membrane, and electrons, which pass through the external load; the two meet with oxygen at the cathode to form water. Hydrogen is light gray, oxygen is blue, H{sup}`+` ions are red, the membrane is tan, and electrons are gold. The magnified circle shows the catalyst layer, made of carbon particles that carry platinum and are coated with ionomer.
:::

In a **proton exchange membrane (PEM) fuel cell**, the electrolyte is a polymer membrane that conducts protons when it is wet, and the cell runs at about 60 to 80 °C with platinum catalysts on both electrodes [@doi.org/10.1002/9781119191766, chaps. 1, 2, and 9]. The two electrode reactions are

$$
\begin{aligned}
\text{anode:}\quad & \mathrm{H_2} \rightarrow 2\mathrm{H^+} + 2e^-, \\
\text{cathode:}\quad & \tfrac{1}{2}\mathrm{O_2} + 2\mathrm{H^+} + 2e^- \rightarrow \mathrm{H_2O}.
\end{aligned}
$$

In a **solid oxide fuel cell (SOFC)**, the electrolyte is a ceramic, usually zirconia doped with yttria, that conducts oxide ions at high temperature, and the cell runs at about 600 to 1000 °C [@doi.org/10.1002/9781119191766, chaps. 1, 2, and 9]. The ions move the other way:

$$
\begin{aligned}
\text{cathode:}\quad & \tfrac{1}{2}\mathrm{O_2} + 2e^- \rightarrow \mathrm{O^{2-}}, \\
\text{anode:}\quad & \mathrm{H_2} + \mathrm{O^{2-}} \rightarrow \mathrm{H_2O} + 2e^-.
\end{aligned}
$$

:::{figure} ../../assets/schematics/sofc.svg
:label: fig-sofc
:alt: a solid oxide fuel cell cut open, with interconnects, a porous nickel and YSZ anode, a dense YSZ electrolyte, and a porous LSM cathode
:width: 100%

**A solid oxide fuel cell.** Hydrogen feeds the porous anode of nickel and YSZ, and oxygen from air feeds the porous LSM cathode. O{sup}`2−` ions cross the dense YSZ electrolyte from the cathode to the anode, where they react with hydrogen to form water, while electrons pass through the load. YSZ is zirconia doped with yttria, and LSM is lanthanum strontium manganite. Hydrogen is light gray, oxygen and O{sup}`2−` ions are blue, and electrons are gold.
:::

Adding the two electrode reactions of either cell cancels the ions and electrons and leaves the overall reaction $\mathrm{H_2} + \frac{1}{2}\mathrm{O_2} \rightarrow \mathrm{H_2O}$. Two electrons pass through the external circuit for every molecule of {chem}`H2` consumed. In a flame the same electrons move directly from hydrogen to oxygen as the molecules collide, and the energy appears as heat. In a fuel cell the electrolyte blocks that direct path, and the electrons can only reach the oxygen by doing work on the external load ([](#fig-flame-vs-fuel-cell)).

:::{figure} ../../assets/schematics/flame-vs-fuel-cell.svg
:label: fig-flame-vs-fuel-cell
:alt: hydrogen burning in a flame beside a fuel cell lighting a lamp
:width: 100%

**A flame and a fuel cell.** In a flame, shown in panel (a), electrons pass directly from {chem}`H2` to {chem}`O2`, and the energy leaves as heat $Q$. In a fuel cell, shown in panel (b), the electrolyte blocks that direct path, so the electrons travel through the external load and the energy leaves as work $W$. Hydrogen is light gray, oxygen is blue, heat is red, and electrons and work are gold.
:::

The high operating temperature of an SOFC speeds up the electrode reactions enough that no platinum is needed, and it lets the cell run on fuels other than hydrogen, such as carbon monoxide or methane, which a PEM cell cannot use directly. The low temperature of a PEM cell lets it start quickly, which suits vehicles. The [fuel cell voltage page](fuel-cell-voltage.md) shows that the operating temperature also changes the maximum voltage.

## Electrical work

Moving a charge $q$ through an electric potential difference $\mathsf{V}$ takes work $q\mathsf{V}$. If $n_e$ electrons pass through the external circuit for each reaction as written, one mole of reaction moves a charge of $n_e$ moles of electrons, which is

$$
q = n_e N_A e = n_e F ,
$$

where $N_A$ is the Avogadro constant, $e = 1.602 \times 10^{-19}$ C is the elementary charge, and $F = N_A e = 96{,}485$ C/mol is the **Faraday constant**, the charge of one mole of electrons. The electrical work delivered by the cell per mole of reaction, at cell voltage $\mathsf{V}$, is therefore

$$
W_{\mathrm{elec}} = n_e F \mathsf{V} ,
$$ (eq-electrical-work)

positive in our sign convention because the cell does work on its surroundings. For the hydrogen cell, $n_e = 2$ per mole of {chem}`H2`.

The same bookkeeping relates the current to the rate of reaction. A current $I$ carries charge at a rate of $I$ coulombs per second, and the reaction therefore proceeds at $I/(n_e F)$ moles per second. A current of 1 A therefore consumes hydrogen at $1/(2 \times 96{,}485) = 5.18 \times 10^{-6}$ mol/s, or 0.0376 g per hour, and the electrical power delivered is $P_{\mathrm{elec}} = I\mathsf{V}$.

## Maximum electrical work

The [minimum work page](../entropy/minimum-work.md#minimum-work-and-the-gibbs-free-energy) showed that for any process at constant temperature $T$ and pressure $P$, in contact with surroundings at $T$, the work other than expansion work that the system can deliver is bounded by the decrease in its Gibbs free energy,

$$
W_{\mathrm{other}} \leq -\Delta G ,
$$

with equality only for a reversible process. In a fuel cell the work other than expansion work is the electrical work. Applying the bound per mole of reaction, with $\Delta_r G$ the Gibbs free energy of reaction, gives

$$
\begin{aligned}
W_{\mathrm{elec}} = n_e F \mathsf{V} &\leq -\Delta_r G \\
\Rightarrow \qquad \mathsf{V} &\leq -\frac{\Delta_r G}{n_e F} .
\end{aligned}
$$ (eq-max-voltage)

The decrease in Gibbs free energy of the reaction is the maximum electrical work the cell can deliver, and it sets the maximum voltage. For the formation of liquid water at 298.15 K and 1 bar, $\Delta_r G^\circ = -237.14$ kJ/mol, as calculated from tabulated data on the [Gibbs free energy page](gibbs-energy.md#reaction-data-and-hesss-law). The maximum voltage is therefore

$$
\mathsf{V}^\circ = \frac{237{,}140\ \text{J/mol}}{2 \times 96{,}485\ \text{C/mol}} = 1.229\ \text{V}.
$$

This is the standard voltage of the hydrogen-oxygen cell, the value that every real hydrogen fuel cell is measured against. Per kilogram of hydrogen, the maximum electrical work is $(496.1\ \text{mol})(237.14\ \text{kJ/mol}) = 117.6$ MJ, or 32.7 kWh.

### Heat released by a reversible cell

The reaction releases 285.83 kJ/mol of enthalpy but can deliver at most 237.14 kJ/mol of work. The difference leaves the cell as heat even when the cell runs reversibly. At constant pressure the first law gives $\Delta_r H = Q - W_{\mathrm{elec}}$ per mole of reaction, where $Q$ is the heat absorbed by the cell, because the enthalpy accounts for the expansion work. For a reversible cell,

$$
\begin{aligned}
Q &= \Delta_r H + W_{\mathrm{elec}} = \Delta_r H - \Delta_r G \\
&= T\Delta_r S ,
\end{aligned}
$$

using $\Delta_r G = \Delta_r H - T\Delta_r S$ at constant temperature. For the hydrogen cell, $\Delta_r S^\circ = -163.31$ J/(mol K), so a reversible cell at 298.15 K releases $T\Delta_r S^\circ = -48.69$ kJ/mol of heat. This heat is not a loss in the sense of the [separations page](../entropy/separations.md#lost-work). The reaction lowers the entropy of the system, since 1.5 moles of gas become 1 mole of liquid, and the second law requires that this entropy be passed to the surroundings as heat. Real cells generate additional heat from their losses, as shown on the [fuel cell losses page](fuel-cell-losses.md).

## Chemical work

The decrease in Gibbs free energy, $-\Delta_r G$, is sometimes called the **chemical work** of a reaction, the work that its chemical driving force can supply. The [minimum work page](../entropy/minimum-work.md#chemical-potential-of-an-ideal-gas) introduced the chemical potential $\mu_i$ as the Gibbs free energy per mole of species $i$ in a mixture, and the Gibbs free energy of reaction is the sum of the chemical potentials of the products minus those of the reactants,

$$
\Delta_r G = \sum_i \nu_i \mu_i = \mu_{\mathrm{H_2O}} - \mu_{\mathrm{H_2}} - \tfrac{1}{2}\mu_{\mathrm{O_2}},
$$

with the stoichiometric coefficients $\nu_i$ positive for products and negative for reactants. Capturing {chem}`CO2` in module 1 required work equal to the rise in its chemical potential. A fuel cell runs the other way: hydrogen and oxygen at high chemical potential become water at low chemical potential, and the fall in chemical potential is delivered as work. The [Gibbs free energy page](gibbs-energy.md) defines the chemical potential formally and shows how $\Delta_r G$ is computed, and the [fuel cell voltage page](fuel-cell-voltage.md) shows how it changes with the partial pressures of the gases and with temperature.
