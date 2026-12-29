# Battery Voltage

The voltage of a lithium-ion cell is set by how much more stable lithium is in one electrode than in the other. This page derives that result from the same constrained equilibrium that gave the fuel cell voltage in module 2, introduces potentials measured against lithium metal, and computes the voltage of two lithium cells from tabulated free energies. It closes with the negative electrodes in use. The next pages find how the voltage changes as an electrode fills with lithium.

## The lithium-ion cell

[](#fig-li-ion-cell) shows a lithium-ion cell during discharge. The negative electrode is usually graphite, which holds lithium between its carbon layers. The positive electrode is a compound that can take up lithium into its crystal structure, here iron phosphate, which becomes {chem}`LiFePO4`. Between them is an electrolyte, a lithium salt dissolved in an organic solvent, soaked into a porous polymer separator. The electrolyte conducts Li{sup}`+` ions but not electrons. Each electrode is a layer of particles on a metal foil current collector, copper for the graphite and aluminum for the positive electrode, and the {chem}`LiFePO4` particles are mixed with carbon because {chem}`LiFePO4` itself conducts electrons poorly.

:::{figure} ../../assets/schematics/li-ion-cell-particles.svg
:label: fig-li-ion-cell
:alt: lithium-ion cell during discharge with graphite particles on a copper collector, electrolyte, separator, and LiFePO4 particles with carbon additive on an aluminum collector, with insets of the two crystal structures
:width: 100%

**A lithium-ion cell during discharge.** Lithium ions leave the graphite particles of the negative electrode, cross the electrolyte and the separator, and enter the {chem}`LiFePO4` particles of the positive electrode, while electrons travel through the external circuit and the load. Lithium ions are red, graphite particles are gray, {chem}`LiFePO4` particles are blue, the electrolyte is cream, and electrons are gold. The two magnified circles show lithium stored between the carbon layers of graphite and in the channels of the phosphate framework.
:::

During discharge, lithium leaves the graphite as Li{sup}`+` and an electron, and the electron reaches the positive electrode through the external circuit while the ion crosses the electrolyte:

$$
\begin{aligned}
\text{negative:}\ & \mathrm{LiC_6} \rightarrow 6\mathrm{C} + \mathrm{Li^+} + e^-, \\
\text{positive:}\ & \mathrm{FePO_4} + \mathrm{Li^+} + e^- \rightarrow \mathrm{LiFePO_4}.
\end{aligned}
$$

The overall reaction moves one mole of lithium from graphite to iron phosphate per mole of electrons, $\mathrm{LiC_6} + \mathrm{FePO_4} \rightarrow 6\mathrm{C} + \mathrm{LiFePO_4}$. Charging reverses both reactions. Neither electrode dissolves or changes its framework: lithium moves in and out of host structures, a process called **intercalation**. Lithium-ion cells reached the market in 1991, and the 2019 Nobel Prize in Chemistry recognized Goodenough, Whittingham, and Yoshino for their development.

## Open-circuit voltage from chemical potentials

The derivation follows the fuel cell argument on the [fuel cell voltage page](../fuel-cells/fuel-cell-voltage.md#open-circuit-as-constrained-equilibrium). At open circuit, the reaction in each electrode is at equilibrium. Lithium in an electrode is in equilibrium with Li{sup}`+` and an electron, and with the electrochemical potentials $\tilde{\mu}$ of Eq. [](#eq-electrochemical-potential),

$$
\begin{aligned}
\mu_{\mathrm{Li}}^{-} &= \tilde{\mu}_{\mathrm{Li^+}}^{-} + \tilde{\mu}_{e}^{-}, \\
\mu_{\mathrm{Li}}^{+} &= \tilde{\mu}_{\mathrm{Li^+}}^{+} + \tilde{\mu}_{e}^{+},
\end{aligned}
$$

where the superscripts $-$ and $+$ label the negative and positive electrodes and $\mu_{\mathrm{Li}}$ is the chemical potential of lithium in each electrode. The electrolyte conducts Li{sup}`+`, which is therefore in equilibrium across it, $\tilde{\mu}_{\mathrm{Li^+}}^{-} = \tilde{\mu}_{\mathrm{Li^+}}^{+}$. Subtracting the two conditions,

$$
\mu_{\mathrm{Li}}^{-} - \mu_{\mathrm{Li}}^{+} = \tilde{\mu}_{e}^{-} - \tilde{\mu}_{e}^{+} .
$$

The electrons are not in equilibrium, because the electrolyte blocks them and the circuit is open. Both electrodes connect to the voltmeter through the same metal, and with $z = -1$ for the electron, $\tilde{\mu}_{e}^{-} - \tilde{\mu}_{e}^{+} = F(\phi^{+} - \phi^{-})$. The cell voltage is $\mathsf{V} = \phi^{+} - \phi^{-}$, and

$$
\mathsf{V} = \frac{\mu_{\mathrm{Li}}^{-} - \mu_{\mathrm{Li}}^{+}}{F} .
$$ (eq-battery-ocv)

The cell voltage is the drop in the chemical potential of lithium from the negative electrode to the positive electrode, per unit of charge ([](#fig-li-potential-levels)). It is Eq. [](#eq-ocv) for the reaction $\mathrm{Li}(-) \rightarrow \mathrm{Li}(+)$, with $\Delta_r G = \mu_{\mathrm{Li}}^{+} - \mu_{\mathrm{Li}}^{-}$ and $n_e = 1$. A positive voltage requires lithium to be more stable in the positive electrode than in the negative one. On discharge, lithium moves down this drop in chemical potential, and the external circuit collects the difference as work.

:::{figure} ../../assets/schematics/li-potential-levels.svg
:label: fig-li-potential-levels
:alt: chemical potential levels of lithium in lithium metal, LiC6, and LiFePO4, with lithium falling from LiC6 to LiFePO4 on discharge
:width: 85%

**Chemical potential of lithium in three materials.** Each bar marks the chemical potential of lithium, $\mu_{\mathrm{Li}}$, in lithium metal, in {chem}`LiC6` in the negative electrode, and in {chem}`LiFePO4` in the positive electrode. Lithium is less stable in {chem}`LiC6` than in {chem}`LiFePO4`, so on discharge it moves to the positive electrode, as the red arrow shows. The right axis gives the potential of each electrode against lithium metal, and the gap between the two electrodes is the cell voltage of about 3.3 V.
:::

## Potentials against lithium metal

The chemical potential of lithium in an electrode is measured against pure lithium metal. Lithium metal is a pure solid at unit activity, and its chemical potential is $\mu^\circ_{\mathrm{Li}}$. A cell with lithium metal as its negative electrode has, from Eq. [](#eq-battery-ocv),

$$
\mathsf{V}_{\mathrm{vs\,Li}} = \frac{\mu^\circ_{\mathrm{Li}} - \mu_{\mathrm{Li}}}{F} ,
$$ (eq-potential-vs-li)

the potential of the electrode against Li/Li{sup}`+`. Electrode potentials in the battery literature are almost always quoted this way, and the voltage of a cell is the difference between the potentials of its two electrodes against lithium, $\mathsf{V} = \mathsf{V}^{+}_{\mathrm{vs\,Li}} - \mathsf{V}^{-}_{\mathrm{vs\,Li}}$.

Writing the chemical potential of lithium in an electrode as $\mu_{\mathrm{Li}} = \mu^\circ_{\mathrm{Li}} + RT\ln a_{\mathrm{Li}}$, with the activity $a_{\mathrm{Li}}$ measured relative to lithium metal as on the [chemical equilibrium page](../fuel-cells/chemical-equilibrium.md#activities-and-the-reaction-quotient), Eq. [](#eq-potential-vs-li) becomes

$$
\begin{aligned}
\mathsf{V}_{\mathrm{vs\,Li}} &= -\frac{RT}{F}\ln a_{\mathrm{Li}}, \\
a_{\mathrm{Li}} &= \exp\!\left(-\frac{F\mathsf{V}_{\mathrm{vs\,Li}}}{RT}\right),
\end{aligned}
$$

with $RT/F = 25.69$ mV at 298.15 K. Lithiated graphite sits at about 0.1 V against lithium [@doi.org/10.1007/978-0-387-76424-5], which gives $\mu_{\mathrm{Li}} - \mu^\circ_{\mathrm{Li}} = -F\mathsf{V} = -(96{,}485)(0.1) = -9.6$ kJ/mol and $a_{\mathrm{Li}} = e^{-0.1/0.02569} = e^{-3.89} = 0.020$. Lithium in graphite is nearly as reactive as lithium metal, which is why graphite makes a good negative electrode. {chem}`LiFePO4` sits at about 3.43 V, which gives $\mu_{\mathrm{Li}} - \mu^\circ_{\mathrm{Li}} = -331$ kJ/mol and an activity of $10^{-58}$. A cell of the two runs at about $3.43 - 0.1 = 3.3$ V.

The table lists common electrodes with their approximate average potentials against lithium and their theoretical capacities from Eq. [](#eq-specific-capacity).

| Electrode | Approximate potential vs Li/Li{sup}`+` (V) | Theoretical capacity (mAh/g) |
| --- | --- | --- |
| graphite, {chem}`LiC6` | 0.1 | 372 |
| silicon, {chem}`Li15Si4` | 0.4 | 3579 |
| lithium titanate, {chem}`Li4Ti5O12` → {chem}`Li7Ti5O12` | 1.55 | 175 |
| lithium iron phosphate, {chem}`LiFePO4` | 3.4 | 170 |
| lithium cobalt oxide, {chem}`LiCoO2` | 3.9 | 274 |
| lithium manganese oxide spinel, {chem}`LiMn2O4` | 4.0 | 148 |

## Cell voltages from formation data

When the free energy of the cell reaction is tabulated, Eq. [](#eq-ocv) gives the voltage directly, as for the hydrogen fuel cell in module 2. The lithium-iodine cell, which has powered implanted cardiac pacemakers since the 1970s, runs the reaction $\mathrm{Li} + \frac{1}{2}\mathrm{I_2} \rightarrow \mathrm{LiI}$. The standard free energy of formation of solid LiI is $\Delta_f G^\circ = -270.3$ kJ/mol [@doi.org/10.1201/9781315380476], and with $n_e = 1$,

$$
\mathsf{V}^\circ = \frac{270{,}300\ \text{J/mol}}{96{,}485\ \text{C/mol}} = 2.80\ \text{V},
$$

the voltage at which these cells operate. In the same way, the reaction of lithium with oxygen to form {chem}`Li2O`, $2\mathrm{Li} + \frac{1}{2}\mathrm{O_2} \rightarrow \mathrm{Li_2O}$ with $\Delta_f G^\circ = -561.2$ kJ/mol [@doi.org/10.1201/9781315380476] and $n_e = 2$, gives $561{,}200/[(2)(96{,}485)] = 2.91$ V, the thermodynamic voltage of a lithium-air cell that forms {chem}`Li2O`.

## Temperature dependence of the voltage

The [fuel cell voltage page](../fuel-cells/fuel-cell-voltage.md#temperature-dependence) showed that $\dd\mathsf{V}/\dd T = \Delta_r S/(n_e F)$, Eq. [](#eq-dvdt). Measuring the open-circuit voltage of a battery at several temperatures therefore gives the entropy of the cell reaction, and battery researchers call $\dd\mathsf{V}/\dd T$ the **entropic coefficient**. A cell reaction with $\dd\mathsf{V}/\dd T = -0.1$ mV/K, an assumed value of a typical size, has $\Delta_r S = (96{,}485)(-1.0 \times 10^{-4}) = -9.6$ J/(mol K). A reversible discharge at 298 K then releases heat $T\Delta_r S = -2.9$ kJ per mole of Li, against 318 kJ of electrical work for a 3.3 V cell. In a battery, as in a fuel cell, the reversible heat is small next to the work, and most of the heat a working battery generates comes from its losses.

## Negative electrodes

The chemical potential of lithium is highest in lithium metal, which makes it the negative electrode with the highest cell voltage and, at 3861 mAh/g, the highest capacity. Lithium metal is difficult to recharge: it tends to plate back as needle-like dendrites that can short the cell, and its fresh surface reacts with the electrolyte. Graphite holds lithium between its carbon layers up to {chem}`LiC6`, at a potential only about 0.1 V above lithium metal, and it changes volume by only about 10% as it fills [@doi.org/10.1007/978-0-387-76424-5]. Its voltage falls in a series of steps as lithium fills the layers in stages ([](#fig-graphite-staging)), each step a two-phase region of the kind treated on the [two-phase electrodes page](two-phase.md).

At potentials this close to lithium metal, the organic electrolyte is not stable. On the first charge it is reduced at the graphite surface and forms a thin layer called the **solid electrolyte interphase** (SEI), which conducts lithium ions but blocks electrons and stops further reaction. Forming the SEI consumes some of the lithium in the cell. Silicon holds almost ten times more lithium per gram than graphite, but it expands to several times its original volume as it alloys with lithium [@doi.org/10.1007/978-0-387-76424-5], which cracks the particles and their SEI. Lithium titanate sits at 1.55 V, where the electrolyte is stable and no SEI forms, at the cost of a cell voltage about 1.45 V lower than with graphite.

:::{figure} ../../assets/schematics/graphite-staging.svg
:label: fig-graphite-staging
:alt: graphite layers filling with lithium from stage 4 to stage 1, LiC6, beside a graphite particle coated with the SEI
:width: 100%

**Staging of lithium in graphite.** As the cell charges, lithium fills the gaps between the carbon layers of graphite in stages: first every fourth gap (stage 4), then every third and every second gap, and finally every gap (stage 1, {chem}`LiC6`). The right side shows a graphite particle coated by the solid electrolyte interphase (SEI), which forms on the first charge. Carbon layers are gray, lithium is red, and the SEI is tan.
:::

% TODO (Colin): check the electrode potential table, the LiI and Li2O formation
% free energies, the graphite volume change, and the history in the first section.
