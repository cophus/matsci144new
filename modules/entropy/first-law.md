# The First Law

The first law of thermodynamics is the conservation of energy, written for systems that exchange energy with their surroundings as heat and as work. This page defines systems, states, work, and heat, states the first law, and introduces the two energy functions used in the rest of the course: the internal energy $U$ and the enthalpy $H$. It closes with the work needed to compress {chem}`CO2` at constant temperature, the first separation-related calculation of the module. The sign conventions used here are listed on the [notation and conventions](../../conventions.md) page.

## Systems and states

A **system** is the part of the world we choose to analyze, such as the gas inside a cylinder, an electrode, or a whole power plant. Everything else is the **surroundings**, and the two are separated by a **boundary**. Systems are classified by what can cross their boundary, as listed in the table and drawn in [](#fig-system-types):

| System | Energy crosses the boundary | Matter crosses the boundary | Example |
| --- | --- | --- | --- |
| isolated | no | no | an ideal sealed and insulated container |
| closed | yes | no | gas in a cylinder with a piston |
| open | yes | yes | a power plant turbine, a {chem}`CO2` absorber column |

:::{figure} ../../assets/schematics/system-types.svg
:label: fig-system-types
:alt: an insulated sealed flask, gas in a cylinder with a piston taking in heat and doing work, and a steam turbine with steam flowing through, each with a dashed boundary
:width: 100%

**Isolated, closed, and open systems.** An isolated system, such as a sealed vacuum flask, exchanges neither energy nor matter with its surroundings. A closed system, such as a gas under a piston, exchanges energy but not matter. An open system, such as a steam turbine, exchanges both. The system boundary is the green dashed line, heat $Q$ is red, and work $W$ and steam are gold.
:::

A system at **equilibrium** has properties that do not change with time and are uniform throughout each of its phases. Its **state** is then fixed by a small number of variables. For a fixed amount of a pure gas, two variables such as $T$ and $V$ fix the state, and every other property, including $P$, follows from the equation of state. Properties that depend only on the state are called **state functions**: temperature, pressure, volume, internal energy, enthalpy, and entropy are examples. The change in a state function between two states does not depend on how the system got from one to the other.

## Work

**Work** is energy transferred by a force acting through a distance, or by any process that could in principle be used to raise a weight. For a gas in a cylinder, the gas pushes on a piston of area $A$ with force $PA$. If the piston moves outward by a small distance $\dd x$ against an external pressure $P_{\mathrm{ext}}$ ([](#fig-piston-work)), the gas does work

$$
\delta W = P_{\mathrm{ext}} A\, \dd x = P_{\mathrm{ext}}\, \dd V,
$$

where $\dd V = A\, \dd x$ is the change in volume. In our sign convention, $W$ is the work done **by** the system: expansion ($\dd V > 0$) gives $\delta W > 0$ and compression gives $\delta W < 0$. If the piston moves slowly enough that the gas stays at equilibrium throughout, the external pressure equals the gas pressure at every step. Such a process is called **quasistatic**, and for it

$$
W = \int_{V_1}^{V_2} P\, \dd V ,
$$ (eq-pv-work)

the area under the curve $P(V)$ in a pressure-volume (P-V) diagram, from the initial volume $V_1$ to the final volume $V_2$. If instead the gas expands into a vacuum, $P_{\mathrm{ext}} = 0$ and the gas does no work at all, even though its volume grows.

:::{figure} ../../assets/schematics/piston-work.svg
:label: fig-piston-work
:alt: gas in a cylinder pushing a piston of area A a distance dx against an external pressure
:width: 100%

**Expansion work.** Gas at pressure $P$ pushes a piston of area $A$ a distance $\dd x$ against the external pressure $P_{\mathrm{ext}}$, and the piston sweeps out the volume $\dd V = A\,\dd x$. The gas molecules and the push of the gas are blue, the external pressure is shown by gray arrows, and the swept volume is shaded.
:::

### Path dependence of work

Equation [](#eq-pv-work) only has a value once the path $P(V)$ is specified. [](#fig-pv-work-paths) shows three quasistatic paths for 1 mol of ideal gas between the same two states: state 1 at $P_1 = 2$ bar and $V_1 = 12.39$ L, and state 2 at $P_2 = 1$ bar and $V_2 = 24.79$ L. Both states lie at 298.15 K, since $P_1 V_1 = P_2 V_2 = RT = 2479$ J.

:::{figure} ../../assets/figures/pv-work-paths.svg
:label: fig-pv-work-paths
:alt: three paths between the same two states on a P-V diagram, with the work shaded
:width: 100%

**Work along three paths.** One mole of ideal gas goes from state 1 to state 2 along three different paths, and the shaded area under each path is the work done by the gas. The red path is an isotherm at 298 K, the blue path runs first at constant pressure and then at constant volume, and the gold path runs first at constant volume and then at constant pressure.
:::

Along the isotherm, $P = nRT/V$ and the [integral of $1/V$](../review/math-review.md#integrals) gives

$$
\begin{aligned}
W_{\mathrm{red}} &= nRT \ln\!\left(\frac{V_2}{V_1}\right) \\
&= (2479\ \text{J}) \ln 2 = 1718\ \text{J}.
\end{aligned}
$$

On the blue path, the gas first expands at the constant pressure $P_1$, which requires heating it to 596 K, and is then cooled at constant volume to $P_2$. No work is done in the constant-volume step, so

$$
\begin{aligned}
W_{\mathrm{blue}} &= P_1 (V_2 - V_1) \\
&= (2 \times 10^5\ \text{Pa})(0.01239\ \text{m}^3) \\
&= 2479\ \text{J}.
\end{aligned}
$$

On the gold path, the gas is first cooled at constant volume to $P_2$, reaching 149 K, and then expands at $P_2$ while being heated back to 298 K, giving $W_{\mathrm{gold}} = P_2(V_2 - V_1) = 1239$ J. The three paths share their endpoints and give three different values of the work. Work is therefore not a state function, and a system does not "contain" work. This is why we write a small amount of work as $\delta W$ rather than $\dd W$; the [math review](../review/math-review.md#exact-and-inexact-differentials) shows that $P\, \dd V$ fails the test for an exact differential.

### Other forms of work

Expansion work is not the only kind. Moving a charge $q$ through an electric potential difference $\mathsf{V}$ takes electrical work $q\mathsf{V}$, the basis of fuel cells and batteries in modules 2 and 4. Stretching a surface of area $\mathcal{A}$ with surface energy $\gamma$ takes work $\gamma\, \dd \mathcal{A}$, which matters for small particles in module 4. Turning a shaft, as in a turbine, transfers shaft work. All of these enter the first law in the same way as expansion work.

## Heat

**Heat** is energy transferred because of a temperature difference. Like work, heat is a transfer of energy during a process, not a property of a state, so we write a small amount of heat as $\delta Q$ and count it positive when it flows **into** the system. Heat moves by three mechanisms: **conduction**, through collisions and vibrations within a material at rest; **convection**, carried by a moving fluid; and **radiation**, carried by electromagnetic waves, which needs no medium. In this course we care how much heat flows and at what temperature, not how fast it flows, and the mechanism rarely matters. Rates of heat flow return when finite temperature differences in real engines are discussed in module 3.

## The first law

The first law states that energy is conserved [@doi.org/10.1093/oso/9780192895547.001.0001, chap. 1; @callen1985, chaps. 1 and 2]. The energy of a system changes only through the heat and work that cross its boundary:

$$
\Delta U = Q - W, \qquad \dd U = \delta Q - \delta W,
$$ (eq-first-law)

where $U$ is the **internal energy**, the total kinetic and potential energy of all the particles in the system, $Q$ is the heat added to the system, and $W$ is the work done by the system. The internal energy is a state function, while $Q$ and $W$ are not. In each of the three paths of [](#fig-pv-work-paths), the gas starts and ends at 298.15 K, and the internal energy of an ideal gas depends only on its temperature, as shown on the [previous page](co2-problem.md#temperature). Therefore $\Delta U = 0$ on every path, and the first law requires $Q = W$: the gas absorbs 1718 J of heat along the isotherm, 2479 J along the blue path, and 1239 J along the gold path. Different paths divide the same $\Delta U$ differently between heat and work.

## Heat capacity

The **heat capacity** of a system is the heat needed to raise its temperature by one kelvin, $C = \delta Q / \dd T$. Because heat depends on the path, so does the heat capacity, and we must say what is held fixed. At constant volume no expansion work is done, so $\delta Q = \dd U$ and

$$
C_V = \left(\frac{\partial U}{\partial T}\right)_V ,
$$ (eq-cv)

where $C_V$ is the heat capacity at constant volume. We write $\bar{C}_V = C_V / n$ for the molar heat capacity.

For a monatomic ideal gas, Eq. [](#eq-monatomic-u) gives $U = \frac{3}{2}nRT$, so $\bar{C}_V = \frac{3}{2}R = 12.47$ J/(mol K). Molecules with more than one atom can also rotate. By the equipartition theorem, each independent way of storing kinetic energy adds $\frac{1}{2}k_B T$ per molecule. A linear molecule such as {chem}`N2`, {chem}`O2`, or {chem}`CO2` can rotate about two axes perpendicular to its length, which adds $\frac{2}{2}k_B T = k_B T$ and gives $\bar{C}_V = \frac{5}{2}R = 20.79$ J/(mol K). Molecules can also vibrate, but a vibration only absorbs energy once $k_B T$ approaches the energy of its first quantum level. For {chem}`N2` that level lies about 0.29 eV above the ground state, eleven times $k_B T$ at room temperature, and {chem}`N2` therefore barely vibrates at 298 K. The bending vibration of {chem}`CO2` lies at only 0.083 eV, about $3k_BT$, and is partly excited at room temperature, which is why the measured heat capacity of {chem}`CO2` exceeds the rigid linear-molecule value.

| Substance at 298 K | $\bar{C}_P$ measured, J/(mol K) [@doi.org/10.18434/T4D303] | ideal gas model |
| --- | --- | --- |
| Ar | 20.79 | $\frac{5}{2}R = 20.79$ (monatomic) |
| {chem}`N2` | 29.12 | $\frac{7}{2}R = 29.10$ (rigid linear molecule) |
| {chem}`O2` | 29.38 | $\frac{7}{2}R = 29.10$ (rigid linear molecule) |
| {chem}`CO2` | 37.12 | above $\frac{7}{2}R$ (bending vibration partly excited) |
| {chem}`H2O`, liquid | 75.38 | not an ideal gas |

The table lists the heat capacity at constant pressure, $\bar{C}_P$, which is the quantity usually measured, and which is related to $\bar{C}_V$ in the next section.

## Enthalpy

Most processes in this course, including chemical reactions in open vessels and gas flowing through capture equipment, occur at constant pressure rather than constant volume. At constant pressure the system does expansion work $P \Delta V$ as it heats, which diverts part of the heat away from the internal energy ([](#fig-heating-v-and-p)). If expansion work is the only work, the first law gives

$$
Q_P = \Delta U + P \Delta V = \Delta (U + PV),
$$

where $Q_P$ is the heat added at constant pressure $P$, and the last step uses the fact that $P$ is constant. This motivates the **enthalpy**,

$$
H = U + PV ,
$$ (eq-enthalpy)

a state function because $U$, $P$, and $V$ are. At constant pressure, with only expansion work, the heat added equals the change in enthalpy, $Q_P = \Delta H$, and the heat capacity at constant pressure is

$$
C_P = \left(\frac{\partial H}{\partial T}\right)_P .
$$ (eq-cp)

For an ideal gas, $PV = nRT$ gives $H = U + nRT$, which depends only on temperature. Differentiating with respect to $T$ and dividing by $n$,

$$
\bar{C}_P = \bar{C}_V + R ,
$$ (eq-cp-cv)

so $\bar{C}_P = \frac{5}{2}R$ for a monatomic gas and $\frac{7}{2}R$ for a rigid linear molecule, the values in the table. The difference $R$ is the expansion work done per mole per kelvin of heating at constant pressure.

:::{figure} ../../assets/schematics/heating-v-and-p.svg
:label: fig-heating-v-and-p
:alt: the same gas heated in a rigid container and under a free piston carrying a weight, which rises by Delta V
:width: 100%

**Heating at constant volume and at constant pressure.** The same gas is heated through the same temperature rise $\Delta T$ in two ways. In panel (a) the gas is held in a rigid container, so all of the heat $Q_V$ raises its internal energy. In panel (b) the gas lifts a weighted free piston, so part of the heat $Q_P$ goes into the work of lifting the weight, and $Q_P > Q_V$. Heat is red and work is gold.
:::

### Worked example: heating nitrogen

Heat 1 mol of {chem}`N2` from 298 K to 398 K, first at constant volume and then at constant pressure, using the rigid-molecule heat capacities. At constant volume,

$$
\begin{aligned}
Q_V &= n \bar{C}_V \Delta T \\
&= \tfrac{5}{2}(1\ \text{mol})(8.314\ \text{J/(mol K)})(100\ \text{K}) \\
&= 2079\ \text{J}.
\end{aligned}
$$

At constant pressure,

$$
\begin{aligned}
Q_P &= n \bar{C}_P \Delta T \\
&= \tfrac{7}{2}(1\ \text{mol})(8.314\ \text{J/(mol K)})(100\ \text{K}) \\
&= 2910\ \text{J}.
\end{aligned}
$$

The internal energy rises by 2079 J in both cases, because it depends only on temperature. The extra 831 J at constant pressure leaves the gas as expansion work, $P\Delta V = nR\Delta T = (1)(8.314)(100) = 831$ J, in agreement with Eq. [](#eq-cp-cv).

### Enthalpy of reaction

The enthalpy change of a chemical reaction at constant pressure, $\Delta_r H$, is the heat it releases or absorbs. Burning methane to {chem}`CO2` and liquid water at 298 K,

$$
\begin{gathered}
\mathrm{CH_4(g)} + 2\,\mathrm{O_2(g)} \rightarrow \mathrm{CO_2(g)} + 2\,\mathrm{H_2O(l)}, \\
\Delta_r H = -890\ \text{kJ/mol},
\end{gathered}
$$

releases 890 kJ of heat per mole of methane [@doi.org/10.18434/T4D303]; the negative sign means heat leaves the system. The corresponding change in internal energy differs by the expansion work. The reaction consumes 3 mol of gas and produces 1 mol, a change of $\Delta n_{\mathrm{gas}} = -2$ mol. At constant pressure the surroundings therefore push the volume down by $\Delta V = \Delta n_{\mathrm{gas}} RT/P$ and

$$
\begin{aligned}
\Delta_r U &= \Delta_r H - P\Delta V \\
&= \Delta_r H - \Delta n_{\mathrm{gas}} RT \\
&= [-890.3 + 2(2.479)]\ \text{kJ/mol} \\
&= -885.3\ \text{kJ/mol}.
\end{aligned}
$$

The difference is about 0.6%, which is typical for reactions: $U$ and $H$ differ by $RT$ per mole of gas, while reaction energies are hundreds of times larger. The same numbers set the carbon intensity of natural gas heat, one mole of {chem}`CO2` (44.01 g) per 890 kJ, or 49 g of {chem}`CO2` per megajoule. Module 2 shows how reaction enthalpies are computed from tabulated data.

### Kirchhoff's law

Reaction enthalpies are tabulated at 298.15 K, but fuel cells, furnaces, and geothermal plants run at other temperatures. Because enthalpy is a state function, the reaction enthalpy at a temperature $T_2$ can be found along any path from the reactants at $T_2$ to the products at $T_2$. Choose the path that cools the reactants to $T_1$, runs the reaction at $T_1$, and heats the products back to $T_2$. At constant pressure the enthalpy change of each heating or cooling step is $\int C_P\, \dd T$, so

$$
\begin{aligned}
\Delta_r H(T_2) &= \int_{T_2}^{T_1} C_{P,\mathrm{reactants}}\, \dd T \\
&\quad + \Delta_r H(T_1) \\
&\quad + \int_{T_1}^{T_2} C_{P,\mathrm{products}}\, \dd T \\
&= \Delta_r H(T_1) + \int_{T_1}^{T_2} \Delta_r C_P\, \dd T ,
\end{aligned}
$$ (eq-kirchhoff)

where $C_{P,\mathrm{reactants}}$ and $C_{P,\mathrm{products}}$ are the total heat capacities of the reactants and products, and $\Delta_r C_P = \sum_i \nu_i \bar{C}_{P,i}$ is their difference per mole of reaction, with the stoichiometric coefficients $\nu_i$ defined on the [conventions page](../../conventions.md#reactions). Equation [](#eq-kirchhoff) is **Kirchhoff's law**, and its differential form is $\dd(\Delta_r H)/\dd T = \Delta_r C_P$.

For the formation of water vapor, $\mathrm{H_2} + \frac{1}{2}\mathrm{O_2} \rightarrow \mathrm{H_2O(g)}$, the reaction enthalpy at 298.15 K is $-241.83$ kJ/mol [@doi.org/10.18434/T4D303]. With the heat capacities at 298 K of 33.58 J/(mol K) for {chem}`H2O`(g), 28.84 for {chem}`H2`, and 29.38 for {chem}`O2`,

$$
\begin{aligned}
\Delta_r C_P &= 33.58 - 28.84 - \tfrac{1}{2}(29.38) \\
&= -9.95\ \text{J/(mol K)}.
\end{aligned}
$$

Treating $\Delta_r C_P$ as constant, the reaction enthalpy at 1000 K is

$$
\begin{aligned}
\Delta_r H(1000\ \text{K}) &= -241.83\ \text{kJ/mol} \\
&\quad + (-9.95\ \text{J/(mol K)})(701.85\ \text{K}) \\
&= -248.81\ \text{kJ/mol}.
\end{aligned}
$$

The tabulated value at 1000 K is $-247.86$ kJ/mol [@chase1998]; the remaining difference of 0.4% comes from the temperature dependence of the heat capacities, which the constant-$\Delta_r C_P$ estimate ignores. Over 700 K the reaction enthalpy changes by less than 3%, because $\Delta_r C_P$ is a small difference between the heat capacities of products and reactants. Module 2 uses this to treat $\Delta_r H$ as roughly constant when drawing Ellingham diagrams, and module 3 uses heat capacities to follow a cooling geothermal brine.

## Isothermal compression of {chem}`CO2`

Captured {chem}`CO2` is compressed to around 100 bar for pipeline transport and underground storage. The least work this takes, for an ideal gas compressed quasistatically at constant temperature, follows from Eq. [](#eq-pv-work). With $P = nRT/V$ and $V_2/V_1 = P_1/P_2$ at constant temperature, the work done by the gas is

$$
W = nRT \ln\!\left(\frac{V_2}{V_1}\right) = nRT \ln\!\left(\frac{P_1}{P_2}\right).
$$

Compressing 1 mol of {chem}`CO2` from $P_1 = 1$ bar to $P_2 = 100$ bar at 298.15 K gives

$$
W = (2479\ \text{J}) \ln\!\left(\frac{1}{100}\right) = -11.4\ \text{kJ},
$$

so the compressor must supply a work input $W_{\mathrm{in}} = -W = 11.4$ kJ per mole of {chem}`CO2`, or $11.4/44.01 = 0.259$ GJ per tonne. Because the temperature is constant, $\Delta U = 0$ and the first law gives $Q = W = -11.4$ kJ: all of the work supplied leaves the gas as heat to the surroundings. The gas ends with the same internal energy it started with, and the quantity that the compression changed is its entropy, introduced on the [second law page](second-law.md). The ideal gas estimate is only approximate near 100 bar, where {chem}`CO2` is a supercritical fluid far from ideal (see the [phase equilibria page](../heat-engines/phase-equilibria.md)), and real compressors are not quasistatic, so this number is a lower bound for an ideal gas rather than a design value.

% TODO (Colin): verify the heat capacities and the methane combustion enthalpy
% against the NIST WebBook, and the water formation enthalpy at 1000 K against JANAF.
