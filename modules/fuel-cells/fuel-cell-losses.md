# Fuel Cell Losses

A fuel cell delivers its reversible voltage only when no current flows, when it delivers no power. Drawing current requires driving the electrode reactions, moving ions through the electrolyte, and supplying reactant gas to the electrodes, all at a finite rate. Each of these steps generates entropy and costs voltage. This page models the three main losses, combines them into the polarization curve that characterizes every real fuel cell, and uses it to show the trade-off between efficiency and power. It also shows where the lost work goes: into heat, which a fuel cell system must remove.

## The polarization curve

The voltage of a cell delivering a current density $i$, the current per unit electrode area in A/cm$^2$, is the reversible voltage minus the losses,

$$
\begin{aligned}
\mathsf{V}(i) &= \mathsf{V}_{\mathrm{rev}} - \Delta\mathsf{V}_{\mathrm{act}}(i) \\
&\quad - \Delta\mathsf{V}_{\mathrm{ohm}}(i) - \Delta\mathsf{V}_{\mathrm{conc}}(i),
\end{aligned}
$$ (eq-polarization)

where $\mathsf{V}_{\mathrm{rev}}$ is the Nernst voltage from the [fuel cell voltage page](fuel-cell-voltage.md#the-nernst-equation). The three terms are the activation, ohmic, and concentration losses, each a positive voltage that grows with current, and each arises in a different part of the cell ([](#fig-fuel-cell-loss-sites)). Electrochemists call these losses **overpotentials**. The plot of $\mathsf{V}$ against $i$ is the **polarization curve**. Every loss is a voltage and also a lost work per unit charge: a loss $\Delta\mathsf{V}$ at current density $i$ destroys exergy at a rate $i\Delta\mathsf{V}$ per unit area, which by the [Gouy-Stodola theorem](../entropy/separations.md#lost-work) corresponds to entropy generated at a rate $i\Delta\mathsf{V}/T$.

:::{figure} ../../assets/schematics/fuel-cell-loss-sites.svg
:label: fig-fuel-cell-loss-sites
:alt: a PEM fuel cell cross-section with the catalyst layers, membrane, and gas diffusion layers marked as the sites of the activation, ohmic, and concentration losses
:width: 100%

**Where the losses arise in a PEM fuel cell.** The activation loss comes from slow electrode reactions in the catalyst layers. The ohmic loss comes from the resistance of the membrane to ions and of the plates and contacts to electrons, and the concentration loss comes from reactants that are depleted near the catalyst. The catalyst layers are outlined in red, the ohmic loss is labeled in orange, and the concentration losses are labeled in blue.
:::

## Activation loss

An electrode reaction, such as the reduction of oxygen at a PEM cathode, has to cross an energy barrier, like any chemical reaction. At open circuit the reaction runs forward and backward at equal rates. The current each direction would carry per unit area is the **exchange current density** $i_0$. To get a net current, part of the cell voltage, $\Delta\mathsf{V}_{\mathrm{act}}$, is spent lowering the barrier in the forward direction.

The size of this loss follows from the rate of a thermally activated process, which is proportional to $\exp(-\Delta G^\ddagger/RT)$ for a molar activation energy $\Delta G^\ddagger$ (the [kinetics appendix](../../appendix/kinetics.md#thermally-activated-rates) develops this form). Spending a voltage $\Delta\mathsf{V}_{\mathrm{act}}$ changes the energy of the transferred electrons by $F\Delta\mathsf{V}_{\mathrm{act}}$ per mole. A fraction $\alpha$ of this, called the **transfer coefficient** and usually between 0.3 and 0.7, lowers the forward barrier, and the remaining $1 - \alpha$ raises the backward barrier. The forward rate is multiplied by $\exp(\alpha F\Delta\mathsf{V}_{\mathrm{act}}/RT)$ and the backward rate by $\exp(-(1-\alpha)F\Delta\mathsf{V}_{\mathrm{act}}/RT)$, and the net current density is the difference,

$$
\begin{aligned}
i &= i_0\Bigg[\exp\!\left(\frac{\alpha F\Delta\mathsf{V}_{\mathrm{act}}}{RT}\right) \\
&\qquad - \exp\!\left(-\frac{(1-\alpha)F\Delta\mathsf{V}_{\mathrm{act}}}{RT}\right)\Bigg],
\end{aligned}
$$ (eq-butler-volmer)

which is the **Butler-Volmer equation**, written here for a reaction that transfers one electron in its rate-limiting step [@bard2001, chap. 3]. When $\Delta\mathsf{V}_{\mathrm{act}}$ is more than about $3RT/F$, around 0.1 V at 353 K, the backward term is negligible. Solving for the loss then gives the **Tafel equation**,

$$
\begin{aligned}
\Delta\mathsf{V}_{\mathrm{act}} &= \frac{RT}{\alpha F}\ln\!\left(\frac{i}{i_0}\right) = b\log_{10}\!\left(\frac{i}{i_0}\right), \\
b &= \frac{2.303\,RT}{\alpha F},
\end{aligned}
$$ (eq-tafel)

where $b$ is the **Tafel slope**, the extra voltage needed for each tenfold increase in current. For $\alpha = 0.5$ at 353 K, $b = 2.303 \times (8.314)(353.15)/(0.5 \times 96{,}485) = 0.140$ V per decade. The activation loss grows only logarithmically with current, but it is large from the start: a cell running at a thousand times its exchange current density loses three Tafel slopes, 0.42 V, to activation alone. Catalysts such as platinum raise $i_0$, which shifts the whole loss down without changing its slope. The oxygen reduction reaction at the cathode has a much smaller exchange current density than hydrogen oxidation at the anode, and the cathode therefore dominates the activation loss of a PEM cell. Raising the temperature raises $i_0$ exponentially, which is the main reason solid oxide cells need no platinum.

For $\alpha = 0.5$, Eq. [](#eq-butler-volmer) becomes $i = 2i_0\sinh(F\Delta\mathsf{V}_{\mathrm{act}}/2RT)$, which can be inverted exactly:

$$
\Delta\mathsf{V}_{\mathrm{act}} = \frac{2RT}{F}\,\sinh^{-1}\!\left(\frac{i}{2i_0}\right).
$$

This form is linear at small current and matches the Tafel equation at large current. The model below uses it.

## Ohmic loss

Ions move through the electrolyte, and electrons through the electrodes and contacts, against a resistance. The voltage lost is proportional to the current,

$$
\begin{aligned}
\Delta\mathsf{V}_{\mathrm{ohm}} &= i\, R_{\mathrm{ASR}} , \\
R_{\mathrm{ASR}} &= \frac{L}{\sigma} + R_{\mathrm{contact}} ,
\end{aligned}
$$ (eq-ohmic)

where $R_{\mathrm{ASR}}$ is the **area-specific resistance** in $\Omega\,\mathrm{cm}^2$, $L$ the electrolyte thickness, $\sigma$ its ionic conductivity, and $R_{\mathrm{contact}}$ the remaining resistance of the electrodes and contacts per unit area. A hydrated PEM membrane has a conductivity of roughly 0.1 S/cm [@doi.org/10.1002/9781119191766, chaps. 3 to 6 and 8], so a 50 μm membrane contributes $0.005\ \text{cm}/(0.1\ \text{S/cm}) = 0.05\ \Omega\,\text{cm}^2$. Thinner electrolytes lower the ohmic loss, which is why PEM membranes and SOFC electrolytes are made as thin as mechanical strength and gas tightness allow. The ionic conductivity of the zirconia in an SOFC rises steeply with temperature, which sets its high operating temperature.

## Concentration loss

The electrode reactions consume hydrogen and oxygen, which must diffuse to the reaction sites through porous electrode layers. At high current the reactant is used faster than it arrives. Its concentration at the electrode surface then falls below the concentration $c_0$ in the gas channel. If the supply is limited by diffusion, the flux, and therefore the current, is proportional to the concentration difference, $i \propto c_0 - c_s$, where $c_s$ is the concentration at the surface. The largest possible current, the **limiting current density** $i_L$, is reached when $c_s = 0$, which gives $c_s/c_0 = 1 - i/i_L$. The Nernst equation then gives the voltage lost because the electrode sees less reactant than the channel,

$$
\begin{aligned}
\Delta\mathsf{V}_{\mathrm{conc}} &= \frac{RT}{n_e F}\ln\!\left(\frac{c_0}{c_s}\right) \\
&= \frac{RT}{n_e F}\ln\!\left(\frac{i_L}{i_L - i}\right),
\end{aligned}
$$ (eq-concentration)

with $n_e$ the electrons per molecule of reactant. This loss is small until the current approaches $i_L$, where it rises without bound. Measured concentration losses are usually larger than Eq. [](#eq-concentration), because reduced reactant concentration also slows the electrode kinetics. Many models multiply it by an empirical factor [@doi.org/10.1002/9781119191766, chaps. 3 to 6 and 8].

## A model cell

[](#fig-polarization) combines the three losses for a PEM cell at 353 K running on pure hydrogen and air, with parameters chosen to resemble a typical PEM cell rather than to describe a particular one: reversible voltage $\mathsf{V}_{\mathrm{rev}} = 1.170$ V, $\alpha = 0.5$, $i_0 = 10^{-3}$ A/cm$^2$ for the effective electrode area, $R_{\mathrm{ASR}} = 0.10\ \Omega\,\text{cm}^2$, $i_L = 2.0$ A/cm$^2$, and $n_e = 2$. The reversible voltage is the [Nernst voltage](fuel-cell-voltage.md#the-nernst-equation) for liquid water at 353 K and an oxygen pressure of 0.21 bar.

:::{figure} ../../assets/figures/polarization.svg
:label: fig-polarization
:alt: polarization curve of a model PEM fuel cell with its losses, and power density and second-law efficiency against current density
:width: 100%

**Polarization of a model PEM cell at 353 K.** The left panel shows the cell voltage against current density, found by subtracting the activation, ohmic, and concentration losses from the reversible voltage. The reversible voltage is the gray dashed line, the activation loss is gold, the ohmic loss is blue, the concentration loss is red, and the cell voltage is black. The right panel shows the power density in red and the second-law efficiency $\mathsf{V}/\mathsf{V}_{\mathrm{rev}}$ in blue, and the gold dot marks the maximum power point.
:::

% TODO: polarization widget from S2 (i0, ASR, iL, and T sliders), if it ships.

The table lists the losses at a few current densities.

| $i$ (A/cm$^2$) | $\Delta\mathsf{V}_{\mathrm{act}}$ (V) | $\Delta\mathsf{V}_{\mathrm{ohm}}$ (V) | $\Delta\mathsf{V}_{\mathrm{conc}}$ (V) | $\mathsf{V}$ (V) | power (W/cm$^2$) | $\mathsf{V}/\mathsf{V}_{\mathrm{rev}}$ |
| --- | --- | --- | --- | --- | --- | --- |
| 0.01 | 0.141 | 0.001 | 0.000 | 1.029 | 0.010 | 0.88 |
| 0.1 | 0.280 | 0.010 | 0.001 | 0.879 | 0.088 | 0.75 |
| 0.5 | 0.378 | 0.050 | 0.004 | 0.738 | 0.369 | 0.63 |
| 1.0 | 0.420 | 0.100 | 0.011 | 0.639 | 0.639 | 0.55 |
| 1.5 | 0.445 | 0.150 | 0.021 | 0.554 | 0.831 | 0.47 |

The activation loss dominates at every current density in this model. It takes most of its share at small currents: 0.14 V is already gone at 1% of the maximum current. In the middle of the curve the voltage falls nearly linearly, mostly because of the ohmic loss. Near $i_L$ the concentration loss makes it plunge.

## Efficiency and power

The power density delivered is $P = i\mathsf{V}(i)$. It is zero at open circuit, where no current flows, and zero again at the limiting current, where the voltage collapses, so it has a maximum in between. For the model cell the maximum is 0.90 W/cm$^2$ at 1.88 A/cm$^2$ and 0.48 V. At that point the [second-law efficiency](fuel-cell-voltage.md#efficiency) at full fuel utilization, $\eta_{\mathrm{II}} = \mathsf{V}/\mathsf{V}_{\mathrm{rev}}$, is only 41%. Running at 0.5 A/cm$^2$ instead raises it to 63% but delivers only 0.37 W/cm$^2$, and the same power then needs 2.5 times more cell area, and more platinum. The design of a fuel cell system is therefore a choice of operating point between efficiency, which saves fuel, and power density, which saves capital cost. Vehicles, where weight and cost dominate, run nearer the power maximum than stationary systems.

## Waste heat

Every loss turns exergy into heat. At constant pressure the energy released by the reaction, $-\Delta_r H$ per mole, leaves the cell as electrical work $n_e F\mathsf{V}$ and heat, so the heat released per unit area per unit time is

$$
\dot{q} = i\left(\mathsf{V}_{\mathrm{tn}} - \mathsf{V}\right), \qquad \mathsf{V}_{\mathrm{tn}} = \frac{-\Delta_r H}{n_e F} ,
$$ (eq-fuel-cell-heat)

where $\mathsf{V}_{\mathrm{tn}} = 1.481$ V is the thermoneutral voltage from the [electrolysis section](fuel-cell-voltage.md#electrolysis), here counted with liquid water as the product. Even a reversible cell releases heat, $i(\mathsf{V}_{\mathrm{tn}} - \mathsf{V}_{\mathrm{rev}})$, the $T\Delta_r S$ term of the [fuel cells page](fuel-cells.md#heat-released-by-a-reversible-cell), and the losses add $i(\mathsf{V}_{\mathrm{rev}} - \mathsf{V})$ on top. At 1 A/cm$^2$ the model cell delivers 0.64 W/cm$^2$ of electrical power and releases $1.0 \times (1.481 - 0.639) = 0.84$ W/cm$^2$ of heat, more heat than electricity. A 100 kW fuel cell stack at this operating point must reject about 130 kW of heat at only about 80 °C, a small temperature difference to the surroundings, which makes the radiator of a fuel cell vehicle large. Solid oxide cells reject their heat at a high temperature, where it has more exergy and can drive a heat engine or a steam reformer, as module 3 explains.

% TODO (Colin): the model parameters are illustrative. Verify the 0.1 S/cm
% membrane conductivity against O'Hayre 2016, or replace the model with a
% measured polarization curve if you have one you can share.
