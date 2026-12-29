# Single-Phase Electrodes

In many electrode materials, lithium enters the host as a solid solution. The host keeps a single crystal structure, and the lithium spreads over its sites at any concentration between empty and full. The voltage of such an electrode falls steadily as it fills. This page derives that voltage from two models of a solution, the ideal solution and the regular solution, and introduces the tools used for solutions in general: activity coefficients, Raoult's and Henry's laws, and the Gibbs-Duhem equation. The same tools describe metal alloys, molten salts, and gases dissolved in liquids.

## Composition of an intercalation electrode

Write an intercalation electrode as Li$_X$H, where H is the host and $X$ is the fraction of the lithium sites in the host that are occupied, between 0 and 1. For simplicity, take one lithium site per formula unit of host, as in $\mathrm{Li}_X\mathrm{FePO_4}$ and $\mathrm{Li}_X\mathrm{CoO_2}$. In the positive electrode, $X$ rises on discharge and falls on charge.

Let the electrode contain $N_s$ moles of sites, of which $n_{\mathrm{Li}} = XN_s$ are filled, and let $\bar{G}(X)$ be its Gibbs free energy per mole of sites, so that $G = N_s\bar{G}(X)$. The chemical potential of lithium is the change in $G$ when one mole of lithium is added with the host fixed, Eq. [](#eq-mu-definition):

$$
\begin{aligned}
\mu_{\mathrm{Li}} &= \left(\frac{\partial G}{\partial n_{\mathrm{Li}}}\right)_{T,P,N_s} \\
&= N_s\frac{\dd\bar{G}}{\dd X}\frac{\partial X}{\partial n_{\mathrm{Li}}} = \frac{\dd\bar{G}}{\dd X},
\end{aligned}
$$ (eq-mu-from-gbar)

using $\partial X/\partial n_{\mathrm{Li}} = 1/N_s$. The chemical potential of lithium is the slope of the free energy curve. Combined with Eq. [](#eq-potential-vs-li), the electrode potential against lithium metal is

$$
\mathsf{V}(X) = \frac{\mu^\circ_{\mathrm{Li}} - \dd\bar{G}/\dd X}{F} .
$$

Any model of $\bar{G}(X)$ therefore predicts a voltage curve.

## The ideal solution

The free energy per mole of sites has three parts. A filled host and an empty host have free energies $\bar{G}_{\mathrm{full}}$ and $\bar{G}_{\mathrm{empty}}$ per mole of sites. A mixture of the two at composition $X$, without mixing at the atomic scale, would have $X\bar{G}_{\mathrm{full}} + (1 - X)\bar{G}_{\mathrm{empty}}$. Spreading the lithium randomly over the sites ([](#fig-lattice-filling)a) adds a free energy of mixing, $\Delta\bar{G}_{\mathrm{mix}}$:

$$
\begin{aligned}
\bar{G}(X) &= X\bar{G}_{\mathrm{full}} + (1 - X)\bar{G}_{\mathrm{empty}} \\
&\quad + \Delta\bar{G}_{\mathrm{mix}} .
\end{aligned}
$$

In an **ideal solution**, the lithium atoms do not interact with each other, the enthalpy of mixing is zero, and the only contribution is the entropy of distributing the atoms over the sites. This is the lattice gas of the [second law page](../entropy/second-law.md#the-lattice-gas), with lithium atoms in place of gas molecules and host sites in place of cells. Eq. [](#eq-lattice-entropy), per mole of sites, gives the configurational entropy of mixing

$$
\Delta\bar{S}_{\mathrm{mix}} = -R\left[X\ln X + (1 - X)\ln(1 - X)\right],
$$

and $\Delta\bar{G}_{\mathrm{mix}} = -T\Delta\bar{S}_{\mathrm{mix}} = RT[X\ln X + (1 - X)\ln(1 - X)]$, which is negative at every composition. Differentiating, with $\dd[X\ln X + (1 - X)\ln(1 - X)]/\dd X = \ln X + 1 - \ln(1 - X) - 1 = \ln[X/(1 - X)]$, Eq. [](#eq-mu-from-gbar) gives

$$
\mu_{\mathrm{Li}} = \bar{G}_{\mathrm{full}} - \bar{G}_{\mathrm{empty}} + RT\ln\!\left(\frac{X}{1 - X}\right),
$$

and the electrode potential is

$$
\mathsf{V}(X) = \mathsf{V}^\circ - \frac{RT}{F}\ln\!\left(\frac{X}{1 - X}\right),
$$ (eq-ideal-electrode-voltage)

where $\mathsf{V}^\circ = (\mu^\circ_{\mathrm{Li}} - \bar{G}_{\mathrm{full}} + \bar{G}_{\mathrm{empty}})/F$ is the potential at $X = 1/2$. The equation has the same form as the Nernst equation of module 2. The ratio $X/(1 - X)$, filled sites over empty sites, plays the role that the ratio of partial pressures played for gases: adding lithium fills a site and removes a vacancy.

At 298.15 K, $RT/F = 25.69$ mV. At $X = 0.1$ the potential lies $-(25.69)\ln(0.1/0.9) = +56.5$ mV above $\mathsf{V}^\circ$, and at $X = 0.9$ it lies 56.5 mV below. Between 10% and 90% filling, an ideal solution electrode changes its potential by only 113 mV, with a slope at the midpoint of $\dd\mathsf{V}/\dd X = -4RT/F = -103$ mV per unit of $X$. Near the two ends the potential diverges: the last few empty sites are hard to fill, and the last few lithium atoms are hard to remove, because each changes the configurational entropy by a large amount. Most real single-phase electrodes change their potential by several hundred millivolts across their range [@doi.org/10.1007/978-0-387-76424-5], which the ideal solution cannot explain.

## The regular solution

The **regular solution** adds interactions between neighboring atoms while keeping the random arrangement of the ideal solution [@doi.org/10.1201/9781439883570, chap. 1; @doi.org/10.1201/9781315119038]. Let each site have $z$ nearest-neighbor sites, and let the energy of a pair of neighbors ([](#fig-pair-bonds)) be $\varepsilon_{\mathrm{LL}}$ for two lithium atoms, $\varepsilon_{\mathrm{VV}}$ for two vacancies, and $\varepsilon_{\mathrm{LV}}$ for a lithium atom next to a vacancy. One mole of sites has $zN_A/2$ neighbor pairs, where $N_A$ is the Avogadro constant. If the lithium is placed at random, a fraction $X^2$ of the pairs are lithium-lithium, $(1 - X)^2$ are vacancy-vacancy, and $2X(1 - X)$ are mixed. The energy per mole of sites is then

$$
\begin{aligned}
\bar{U}_{\mathrm{mixed}} &= \frac{zN_A}{2}\Big[X^2\varepsilon_{\mathrm{LL}} + (1 - X)^2\varepsilon_{\mathrm{VV}} \\
&\qquad + 2X(1 - X)\varepsilon_{\mathrm{LV}}\Big].
\end{aligned}
$$

:::{figure} ../../assets/schematics/pair-bonds.svg
:label: fig-pair-bonds
:alt: lithium atoms and vacancies on a square lattice with a lithium-lithium, a lithium-vacancy, and a vacancy-vacancy pair marked
:width: 85%

**Neighbor pairs on a lattice.** Each site of this square lattice holds a lithium atom or a vacancy, and each pair of neighboring sites adds an energy that depends on what the two sites hold: $\varepsilon_{\mathrm{LL}}$ for a lithium-lithium pair, $\varepsilon_{\mathrm{LV}}$ for a lithium-vacancy pair, and $\varepsilon_{\mathrm{VV}}$ for a vacancy-vacancy pair. Lithium atoms are red and empty sites are gray, and the thick bars mark one pair of each kind. The gold outline marks the $z = 4$ neighbors of one site.
:::

Separate regions of filled and empty host have $\bar{U}_{\mathrm{sep}} = (zN_A/2)[X\varepsilon_{\mathrm{LL}} + (1 - X)\varepsilon_{\mathrm{VV}}]$. With $X^2 - X = -X(1 - X)$ and $(1 - X)^2 - (1 - X) = -X(1 - X)$, the difference is

$$
\begin{aligned}
\Delta\bar{H}_{\mathrm{mix}} &\approx \bar{U}_{\mathrm{mixed}} - \bar{U}_{\mathrm{sep}} = \Omega X(1 - X), \\
\Omega &= zN_A\left(\varepsilon_{\mathrm{LV}} - \frac{\varepsilon_{\mathrm{LL}} + \varepsilon_{\mathrm{VV}}}{2}\right),
\end{aligned}
$$ (eq-regular-solution)

where the enthalpy and internal energy of mixing are taken as equal, because volume changes in a solid are small. The **interaction parameter** $\Omega$, in J/mol, measures how much a mixed pair costs relative to the average of two like pairs. (This $\Omega$ is unrelated to the number of microstates of the second law page.) When $\Omega > 0$, like neighbors are favored and the atoms tend to cluster ([](#fig-lattice-filling)b). When $\Omega < 0$, unlike neighbors are favored and the lithium atoms tend to spread apart, as charged ions in a host often do ([](#fig-lattice-filling)c). The regular solution keeps the random arrangement and counts only the energy of these tendencies.

:::{figure} ../../assets/schematics/lattice-filling.svg
:label: fig-lattice-filling
:alt: lithium on half the sites of a square lattice arranged at random, in clusters, and in an ordered pattern
:width: 100%

**Three ways to fill half the sites of a host with lithium.** All three lattices have $X = 0.5$. In panel (a) the lithium atoms sit on random sites, as in an ideal solution. In panel (b) they cluster together, which is favored when $\Omega > 0$ and lithium prefers lithium neighbors, and in panel (c) they order on alternating sites, which is favored when $\Omega < 0$ and lithium prefers vacancy neighbors. Lithium is red and empty sites are gray.
:::

The free energy of mixing is

$$
\begin{aligned}
\Delta\bar{G}_{\mathrm{mix}} &= \Omega X(1 - X) \\
&\quad + RT\left[X\ln X + (1 - X)\ln(1 - X)\right],
\end{aligned}
$$ (eq-regular-gmix)

and differentiating, with $\dd[X(1 - X)]/\dd X = 1 - 2X$, the electrode potential becomes

$$
\begin{aligned}
\mathsf{V}(X) &= \mathsf{V}^\circ - \frac{\Omega(1 - 2X)}{F} \\
&\quad - \frac{RT}{F}\ln\!\left(\frac{X}{1 - X}\right).
\end{aligned}
$$ (eq-regular-electrode-voltage)

The slope at the midpoint is $\dd\mathsf{V}/\dd X = (2\Omega - 4RT)/F$. A negative $\Omega$ steepens the curve. With $\Omega = -10$ kJ/mol, the slope at $X = 1/2$ is $[2(-10{,}000) - 4(2479)]/96{,}485 = -0.310$ V per unit of $X$, and the potential falls by 279 mV between $X = 0.1$ and $X = 0.9$, against 113 mV for the ideal solution. A positive $\Omega$ flattens the curve: with $\Omega = +4$ kJ/mol the drop is only 47 mV. [](#fig-single-phase-voltage) shows the three cases.

:::{figure} ../../assets/figures/single-phase-voltage.svg
:label: fig-single-phase-voltage
:alt: Gibbs free energy of mixing and open-circuit voltage of ideal and regular solution electrodes
:width: 100%

**Single-phase electrodes at 298 K.** Panel (a) shows the free energy of mixing per mole of sites, and panel (b) shows the electrode potential relative to $\mathsf{V}^\circ$, both against the lithium site fraction $X$. Each panel compares a regular solution with $\Omega = -10$ kJ/mol in blue, an ideal solution in gray, and a regular solution with $\Omega = +4$ kJ/mol in red.
:::

At $\Omega = 2RT$, 4.96 kJ/mol at 298 K, the slope at the midpoint reaches zero. For larger $\Omega$ the voltage curve develops a loop, and the electrode separates into two phases, the subject of the [next page](two-phase.md).

## Activity and activity coefficients

The rest of this page treats a general binary solution of two components A and B, such as two metals in an alloy, two liquids, or lithium and vacancies in a host. The [chemical equilibrium page](../fuel-cells/chemical-equilibrium.md#activities-and-the-reaction-quotient) defined the activity $a_A$ through $\mu_A = \mu_A^\circ + RT\ln a_A$, where $\mu_A^\circ$ is the chemical potential of pure A. For a component of a solution, the activity is written as the mole fraction $x_A$ times an **activity coefficient** $\gamma_A$,

$$
a_A = \gamma_A x_A ,
$$ (eq-activity-coefficient)

and $\gamma_A$ measures how far the solution departs from ideal behavior. In an ideal solution, $\gamma_A = 1$.

For a regular solution of A and B with interaction parameter $\Omega$, the Gibbs free energy of $n_A$ moles of A and $n_B$ moles of B is $G = n_A\mu_A^\circ + n_B\mu_B^\circ + RT(n_A\ln x_A + n_B\ln x_B) + \Omega n_A n_B/(n_A + n_B)$, where the last term is Eq. [](#eq-regular-solution) multiplied by the total amount $n_A + n_B$. Differentiating the last term with respect to $n_A$ gives $\Omega[n_B(n_A + n_B) - n_A n_B]/(n_A + n_B)^2 = \Omega x_B^2$, and the ideal terms give $RT\ln x_A$, which means

$$
\begin{aligned}
RT\ln\gamma_A &= \Omega x_B^2 = \Omega(1 - x_A)^2, \\
RT\ln\gamma_B &= \Omega x_A^2 .
\end{aligned}
$$ (eq-regular-activity)

A positive $\Omega$ raises the activity of each component above its mole fraction, and a negative $\Omega$ lowers it. The lattice of an electrode is a special case: there the two components are lithium and vacancies, and the voltage depends on the difference between their chemical potentials, which is why Eq. [](#eq-regular-electrode-voltage) contains the ratio $X/(1 - X)$.

### Raoult's and Henry's laws

Two limits hold for any solution, not only for regular solutions. When A is nearly pure, $x_A \to 1$, each A atom is surrounded by other A atoms as in pure A, and $\gamma_A \to 1$. The activity of the solvent then equals its mole fraction,

$$
a_A \approx x_A \qquad (x_A \to 1),
$$ (eq-raoult)

which is **Raoult's law**. When A is dilute, $x_A \to 0$, each A atom is surrounded by B atoms, and its activity coefficient approaches a constant $\gamma_A^\infty$ that depends on the A-B interaction. The activity of the solute is then proportional to its mole fraction,

$$
a_A \approx k_A x_A \qquad (x_A \to 0),
$$ (eq-henry)

which is **Henry's law**, with Henry's constant $k_A = \gamma_A^\infty$. For a regular solution, Eq. [](#eq-regular-activity) gives $k_A = e^{\Omega/RT}$. With $\Omega = +4$ kJ/mol at 298 K, $k_A = e^{4000/2479} = e^{1.614} = 5.0$, and with $\Omega = -4$ kJ/mol, $k_A = 0.20$. [](#fig-activity) shows both limits.

:::{figure} ../../assets/figures/activity-regular-solution.svg
:label: fig-activity
:alt: activity against mole fraction for regular solutions, with Raoult's and Henry's laws
:width: 65%

**Activity of component A in a regular solution at 298 K.** The plot shows the activity of A against its mole fraction $x_A$ for three values of $\Omega$. The red curve has $\Omega = +4$ kJ/mol, the gray line is the ideal solution with $\Omega = 0$, which follows Raoult's law, and the blue curve has $\Omega = -4$ kJ/mol. The dotted lines are Henry's law for the two nonideal solutions: each curve follows its Henry's law line as $x_A \to 0$, and all curves approach Raoult's law as $x_A \to 1$.
:::

The two laws were first stated for vapor pressures. If the vapor above a solution is an ideal gas, equal chemical potentials in the liquid and the vapor give $p_A = a_A p_A^*$, where $p_A^*$ is the vapor pressure of pure A. Raoult's law then says that the vapor pressure of a solvent falls in proportion to its mole fraction, and Henry's law that the amount of a gas dissolved in a liquid is proportional to its partial pressure above it. Henry's law governs how much {chem}`CO2` a solvent takes up in the absorption processes of the [separations page](../entropy/separations.md#absorption-into-a-liquid).

## The Gibbs-Duhem equation

The chemical potentials of the components of a solution are not independent. The [Gibbs free energy page](../fuel-cells/gibbs-energy.md#chemical-potential) showed that $G = \sum_i n_i\mu_i$, Eq. [](#eq-euler-g). Differentiating this gives $\dd G = \sum_i \mu_i\,\dd n_i + \sum_i n_i\,\dd\mu_i$. The fundamental relation for an open system gives $\dd G = -S\,\dd T + V\,\dd P + \sum_i \mu_i\,\dd n_i$. Subtracting one from the other,

$$
\sum_i n_i\,\dd\mu_i = -S\,\dd T + V\,\dd P ,
$$

and at constant temperature and pressure, dividing by the total amount, for a binary solution,

$$
x_A\,\dd\mu_A + x_B\,\dd\mu_B = 0 ,
$$ (eq-gibbs-duhem)

the **Gibbs-Duhem equation**. When the composition changes, the chemical potentials of the two components must change in opposite directions, weighted by their mole fractions. With $\dd\mu_i = RT\,\dd\ln a_i$ and $x_A\,\dd\ln x_A + x_B\,\dd\ln x_B = \dd x_A + \dd x_B = 0$, the same relation holds for the activity coefficients, $x_A\,\dd\ln\gamma_A + x_B\,\dd\ln\gamma_B = 0$.

The regular solution satisfies it. From Eq. [](#eq-regular-activity), $RT\,\dd\ln\gamma_A = 2\Omega x_B\,\dd x_B$ and $RT\,\dd\ln\gamma_B = 2\Omega x_A\,\dd x_A = -2\Omega x_A\,\dd x_B$. Then $x_A(2\Omega x_B\,\dd x_B) + x_B(-2\Omega x_A\,\dd x_B) = 0$.

The Gibbs-Duhem equation is how the chemical potential of one component is found from measurements on the other. A cell with pure lithium as one electrode and a lithium alloy as the other has an open-circuit voltage that gives the activity of lithium in the alloy at each composition, $a_{\mathrm{Li}} = \exp(-F\mathsf{V}/RT)$. Integrating Eq. [](#eq-gibbs-duhem) then gives the activity of the other metal, which is much harder to measure directly. Liquid metal batteries, in which a molten alkali or alkaline earth metal alloys with a molten heavier metal on discharge, are characterized this way.

% TODO (Colin): check the liquid metal battery statement.
