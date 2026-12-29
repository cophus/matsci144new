# Separation Processes

The [minimum work page](minimum-work.md) found the least work that any process could use to capture {chem}`CO2`: about 6 to 7 kJ per mole from coal flue gas and about 20 kJ per mole from air. Those numbers assume a reversible process, which runs infinitely slowly and generates no entropy. Real capture plants must run at a finite rate, and they use several times the minimum. This page connects the extra work to the entropy generated inside the process, then compares the main separation strategies by the driving force each one uses and where each one generates entropy.

## Lost work

The derivation of the minimum work on the previous page used the Clausius inequality, $Q \leq T\Delta S$. Writing the inequality as an equality, with the entropy generated made explicit, gives the work of a real process. Consider again a system at constant temperature $T$ and pressure $P$, in contact with a reservoir at $T$. The reservoir loses entropy $Q/T$ when the system absorbs heat $Q$, and the entropy generated is therefore $S_{\mathrm{gen}} = \Delta S - Q/T$, where $\Delta S$ is the entropy change of the system. Solving for the heat, $Q = T\Delta S - TS_{\mathrm{gen}}$. Substituting this into the first law, $Q = \Delta U + P\Delta V + W_{\mathrm{other}}$, gives

$$
\begin{aligned}
W_{\mathrm{other}} &= -(\Delta U + P\Delta V - T\Delta S) - TS_{\mathrm{gen}} \\
&= -\Delta G - TS_{\mathrm{gen}},
\end{aligned}
$$

where $W_{\mathrm{other}}$ is the work other than expansion work done by the system and $\Delta G$ is the change in its Gibbs free energy. The work that must be supplied, $W_{\mathrm{in}} = -W_{\mathrm{other}}$, is therefore

$$
W_{\mathrm{in}} = \Delta G + T S_{\mathrm{gen}} = W_{\mathrm{min}} + T S_{\mathrm{gen}} .
$$ (eq-lost-work)

The term $T S_{\mathrm{gen}}$ is the **lost work**, and Eq. [](#eq-lost-work) is known as the Gouy-Stodola theorem [@doi.org/10.1002/9781119245964, chap. 3]. Every joule per kelvin of entropy generated anywhere in a process at 298 K costs 298 J of additional work. The free expansion on the [second law page](second-law.md#free-expansion) is an example: it generated 5.76 J/K and lost the 1718 J that a reversible expansion would have delivered.

## Exergy and second-law efficiency

The minimum work of a separation and the lost work of a real one are both examples of a single quantity. The **exergy** of a system or a stream is the maximum work that can be obtained from it as it is brought into equilibrium with the environment, by reversible processes that exchange heat only with the environment. The environment here is the surroundings at temperature $T_0$, pressure $P_0$, and the composition of the atmosphere, called the **dead state** because nothing at that state can deliver work. A pure {chem}`CO2` stream has exergy because it could be mixed back into the air through a reversible device, such as the semipermeable pistons of the [previous page](minimum-work.md#a-reversible-separation) run backward, delivering work. The minimum work of a separation is therefore the exergy that the separation adds to the streams, and the lost work $T_0 S_{\mathrm{gen}}$ is exergy destroyed. Energy is conserved in every process; exergy is conserved only in reversible ones, and every irreversibility destroys some of it.

The performance of a real process is measured against its exergy limit with a **second-law efficiency**. Processes that consume work, such as separation, compression, heat pumps, and charging a battery, are compared with the minimum work they require,

$$
\eta_{\mathrm{II}} = \frac{W_{\mathrm{min}}}{W_{\mathrm{actual}}} = \frac{W_{\mathrm{min}}}{W_{\mathrm{min}} + T_0 S_{\mathrm{gen}}},
$$ (eq-second-law-efficiency)

where $W_{\mathrm{actual}}$ is the work the process consumes, $W_{\mathrm{in}}$ in Eq. [](#eq-lost-work). Processes that produce work, such as fuel cells, heat engines, geothermal plants, and discharging a battery, are compared with the maximum work available to them,

$$
\eta_{\mathrm{II}} = \frac{W_{\mathrm{actual}}}{W_{\mathrm{max}}} = \frac{W_{\mathrm{max}} - T_0 S_{\mathrm{gen}}}{W_{\mathrm{max}}},
$$ (eq-second-law-efficiency-produce)

where $W_{\mathrm{actual}}$ is now the work delivered. Both definitions equal one only for a reversible process. Each module of this course has its own exergy limit: the minimum separation work in this module, the Gibbs free energy of reaction $-\Delta G$ for a fuel cell in module 2, the Carnot limit and the finite-source limit of a cooling brine for a geothermal plant in module 3, and the free energy stored in a charged battery in module 4.

## Driving forces

Any process that runs at a finite rate needs a driving force: a difference in temperature to move heat, a difference in pressure to move a fluid, or a difference in chemical potential to move a species from one phase to another. Each of these generates entropy. For mass transfer the size of the loss follows from Eq. [](#eq-lost-work). When $\dd n$ moles of {chem}`CO2` move at constant $T$ and $P$ from a gas, where their chemical potential is $\mu_1$, into a sorbent, where it is $\mu_2$, the Gibbs free energy changes by $\dd G = (\mu_2 - \mu_1)\,\dd n$. No work is extracted, which sets $W_{\mathrm{in}} = 0$, and Eq. [](#eq-lost-work) gives

$$
T\,\dd S_{\mathrm{gen}} = -\dd G = (\mu_1 - \mu_2)\,\dd n .
$$ (eq-mass-transfer-sgen)

The transfer only happens if $\mu_1 > \mu_2$, as the second law requires, and the work lost per mole transferred equals the chemical potential difference that drives it. As an example, suppose a sorbent in contact with air takes up {chem}`CO2` only while the {chem}`CO2` partial pressure in equilibrium with the sorbent stays below half of its partial pressure in the air. From Eq. [](#eq-ideal-gas-mu) on the previous page, the chemical potential difference is then at least $RT\ln 2 = 1.72$ kJ/mol, which adds 9% to the 19.3 kJ/mol minimum for capture from air. A larger driving force moves {chem}`CO2` faster and requires smaller equipment, but loses more work. Every real separation balances rate against efficiency in this way.

## Heat-driven separations

Many capture processes release {chem}`CO2` from a sorbent by heating it, in a **temperature swing** cycle, so their energy input is heat rather than work. To compare heat with work we need the most work that heat can provide. Suppose a reversible device takes heat $Q_H$ from a source at temperature $T_H$, rejects heat $Q_0$ to the surroundings at $T_0$, and delivers the difference as work, $W = Q_H - Q_0$. The device returns to its initial state after each cycle, which means its own entropy does not change, and a reversible process generates no entropy. The entropy the source loses must therefore equal the entropy the surroundings gain, $Q_H/T_H = Q_0/T_0$, so $Q_0 = Q_H T_0/T_H$ and

$$
W = Q_H\left(1 - \frac{T_0}{T_H}\right).
$$ (eq-heat-work-equivalent)

This is the most work that heat $Q_H$ at $T_H$ can provide in surroundings at $T_0$. Module 3 develops it as the Carnot efficiency of a heat engine. Equation [](#eq-heat-work-equivalent) is the **exergy of heat**: heat supplied at $T_H$ is worth $(1 - T_0/T_H)$ times its amount in work, and heat at the temperature of the surroundings is worth nothing.

### Amine scrubbing

The most developed capture technology for flue gas is **amine scrubbing**. Flue gas flows up through an absorber column ([](#fig-amine-capture-plant)) against a falling stream of an aqueous amine solution, such as monoethanolamine, at about 40 °C, and the amine binds {chem}`CO2` chemically. The {chem}`CO2`-rich solution is pumped to a second column, the stripper, where it is heated to about 120 °C. The bound {chem}`CO2` is released along with steam, the steam is condensed, and the regenerated amine is cooled and returned to the absorber [@doi.org/10.1126/science.1176731]. Aqueous monoethanolamine processes need roughly 3.5 GJ of heat per tonne of {chem}`CO2` in the stripper [@doi.org/10.1126/science.1176731].

:::{figure} ../../assets/schematics/amine-capture-plant.svg
:label: fig-amine-capture-plant
:alt: an amine capture plant with absorber, cooler, pump, cross heat exchanger, stripper, reboiler, condenser, and CO2 compressor
:width: 100%

**An amine capture plant.** Flue gas enters the absorber, where a lean amine solution takes up {chem}`CO2`. The rich amine is pumped through a heat exchanger to the stripper, where steam from the power plant heats it in the reboiler and releases the {chem}`CO2`, which is then compressed for the pipeline. The lean amine is green, the rich amine is brown, steam is gold, {chem}`CO2` is red, and water and condensate are blue.
:::

Taking $T_H = 120$ °C $= 393.15$ K and $T_0 = 298.15$ K, Eq. [](#eq-heat-work-equivalent) gives the work equivalent of this heat as

$$
\begin{aligned}
&(3.5\ \text{GJ/t})\left(1 - \frac{298.15}{393.15}\right) \\
&\qquad = (3.5\ \text{GJ/t})(0.242) = 0.85\ \text{GJ/t}.
\end{aligned}
$$

The minimum work for capturing 90% of the {chem}`CO2` from coal flue gas at 13% is 0.153 GJ/t, so the second-law efficiency of the separation is about $0.153/0.85 = 18\%$, before counting the work of pumps and fans or of compressing the product. Most of the entropy is generated in four places. The solution is mostly water, and heating it to the stripper temperature and cooling it again moves large amounts of heat across finite temperature differences in the heat exchangers. Some of the heat goes into producing steam that leaves the stripper with the {chem}`CO2`. The chemical bond between {chem}`CO2` and the amine is much stronger than the 5 to 7 kJ/mol the separation strictly needs. The absorber therefore runs with a large chemical potential difference, and the heat released there, near 40 °C, is too cool to reuse. Finally, gas and liquid flow through both columns with pressure drops.

## Separation strategies

Capture technologies are distinguished by the property of {chem}`CO2` they exploit and the form of energy they use to reverse the binding or transport step. The main families are listed below. Each is judged against the same minimum work, and each falls short of it for reasons that Eq. [](#eq-lost-work) makes explicit.

### Absorption into a liquid

Absorption dissolves or chemically binds {chem}`CO2` in a liquid and releases it by heating, as in amine scrubbing above. Strong chemical binding lets the liquid take up {chem}`CO2` even at low partial pressure, which is why amines work for flue gas. The same strong binding means the release step needs a high temperature, and the energy cost is set by the heat duty and the temperature at which it is supplied.

### Adsorption on a solid

Adsorption holds {chem}`CO2` on the surface of a porous solid, such as a zeolite, a metal-organic framework, or a polymer carrying amine groups. The {chem}`CO2` is released by heating (temperature swing), by lowering the pressure (pressure or vacuum swing), or by both. Solids avoid heating a large mass of water, but the sorbent and its container must still be heated and cooled each cycle, and the gas must be pushed through a packed bed of the solid, which costs fan or compressor work. Solid sorbents are used for flue gas and for capture from air, as in the contactor of [](#fig-dac-contactor).

### Membranes

A membrane passes {chem}`CO2` faster than {chem}`N2` ([](#fig-membrane-capture)), and the driving force for {chem}`CO2` to cross it is the difference in {chem}`CO2` partial pressure between the feed side, at total pressure $P_F$, and the permeate side, at total pressure $P_P$. Even a perfectly selective membrane, which passes {chem}`CO2` and nothing else, can only produce a permeate of {chem}`CO2` mole fraction $x_P$ if {chem}`CO2` still flows from feed to permeate, which requires

$$
x_F P_F > x_P P_P \qquad \Rightarrow \qquad x_P < x_F \frac{P_F}{P_P},
$$

where $x_F$ is the {chem}`CO2` mole fraction of the feed. The **pressure ratio** $P_F/P_P$ therefore limits the purity of the product. Producing 95% {chem}`CO2` from coal flue gas at 13% needs a pressure ratio of at least $0.95/0.13 = 7.3$, which is achievable by compressing the feed or pulling a vacuum on the permeate. Producing it from air at 420 ppm needs a ratio of at least $0.95/(420 \times 10^{-6}) = 2{,}260$, applied to the entire air stream, which is not practical. Membranes are therefore suited to concentrated streams, and the work of compressing the feed sets their energy cost.

:::{figure} ../../assets/schematics/membrane-capture.svg
:label: fig-membrane-capture
:alt: a membrane module with a compressor on the feed, the membrane dividing feed and permeate sides, and a vacuum pump on the permeate
:width: 100%

**A membrane module.** A compressor raises the pressure of the feed gas, and {chem}`CO2` crosses the membrane faster than {chem}`N2` to the permeate side, which a vacuum pump holds at low pressure. The permeate leaves rich in {chem}`CO2`, and the retentate leaves depleted in it. {chem}`CO2` molecules are red and dark gray, {chem}`N2` molecules are blue, the feed pipe is purple, the permeate pipe is red, and the retentate pipe is blue.
:::

### Electrochemical capture

Electrochemical capture uses molecules or electrodes whose affinity for {chem}`CO2` changes with their oxidation state, so that an applied voltage switches the binding on and off. The work is supplied as electricity. If $n_e$ electrons pass through the cell for each {chem}`CO2` molecule moved from the feed to the product, the electrical work per mole of {chem}`CO2` is $n_e F \mathsf{V}$, where $F = 96{,}485$ C/mol is the Faraday constant and $\mathsf{V}$ is the cell voltage. Setting this equal to the minimum work gives the minimum voltage,

$$
\mathsf{V}_{\mathrm{min}} = \frac{\bar{w}_{\mathrm{min}}}{n_e F}.
$$

For capture from air in the small-capture limit, with $\bar{w}_{\mathrm{min}} = 19.3$ kJ/mol and $n_e = 2$, this is $19{,}300/(2 \times 96{,}485) = 0.10$ V. Real cells operate above this voltage, because driving a current through a cell generates entropy, and module 2 develops the voltage losses that set how far above.

### Comparison

| Strategy | Driving force | Energy supplied as | Main sources of entropy generation | Suited to |
| --- | --- | --- | --- | --- |
| absorption (amines) | chemical binding | heat at about 120 °C | heating and cooling the solvent, binding much stronger than needed, steam production | flue gas |
| adsorption on solids | surface binding | heat, vacuum, or both | heating and cooling the bed, pressure drop through the bed | flue gas and air |
| membranes | partial pressure difference | compression work | pressure ratio, imperfect selectivity | concentrated streams |
| electrochemical | voltage-switched binding | electricity | voltage losses under current | flue gas and air |

## Capture from air

Capture from air faces two costs beyond the higher minimum work. The first is the volume of gas. The [first page of this module](co2-problem.md#air-volume-per-tonne-of-co2) showed that a tonne of {chem}`CO2` is spread through $1.32 \times 10^6$ m$^3$ of air, and a process that captures half of the {chem}`CO2` passing through it must therefore move $2.65 \times 10^6$ m$^3$ of air per tonne. Pushing air through a contactor against a pressure drop $\Delta P$ takes fan work $V\Delta P$ for a volume $V$, and all of that work is lost, because the air leaves at atmospheric pressure. For an assumed pressure drop of 100 Pa, chosen here for illustration, the fan work is

$$
\begin{aligned}
&(2.65 \times 10^6\ \text{m}^3)(100\ \text{Pa}) \\
&\qquad = 2.65 \times 10^8\ \text{J} \\
&\qquad = 0.26\ \text{GJ per tonne},
\end{aligned}
$$

more than half the minimum work of the separation itself. The second cost is the sorbent ([](#fig-dac-contactor)). To take up {chem}`CO2` at a partial pressure of only 42.6 Pa, a sorbent must bind {chem}`CO2` strongly, which raises the temperature or the energy needed to release it.

:::{figure} ../../assets/schematics/dac-contactor.svg
:label: fig-dac-contactor
:alt: a direct air capture contactor with fans pulling air through a sorbent bed, then the bed sealed, heated, and evacuated to release pure CO2, with an inset of CO2 bound in the pores
:width: 100%

**A direct air capture contactor.** In panel (a), fans pull air through a solid sorbent that takes up {chem}`CO2`. In panel (b), the bed is sealed, heated, and evacuated to release pure {chem}`CO2`. The magnified circle shows {chem}`CO2` bound to amine groups on the pore walls, while {chem}`N2` passes through. {chem}`CO2` molecules are red and dark gray, {chem}`N2` molecules are blue, the heat $Q$ is the red arrow, and the pure {chem}`CO2` leaves through the red pipe.
:::

Published designs show how large the gap is in practice. Keith and coworkers reported an energy input of 8.81 GJ of natural gas per tonne of {chem}`CO2` for a direct air capture plant design based on an aqueous potassium hydroxide solution and a calcium carbonate cycle [@doi.org/10.1016/j.joule.2018.05.006]. Compared with the small-capture minimum of 0.438 GJ per tonne, this corresponds to a second-law efficiency of about $0.438/8.81 = 5\%$. The comparison is approximate, because the heating value of natural gas is not identical to its work equivalent and the reported energy covers steps beyond the separation itself, but it shows that real capture from air uses more than an order of magnitude more energy than the thermodynamic minimum. House and coworkers discuss in detail why mature gas separations operate far from their thermodynamic limits, and what that implies for capture from air [@doi.org/10.1073/pnas.1012253108].

% TODO (Colin): verify Rochelle 2009, Keith 2018, and House 2011, the 3.5 GJ/t stripper heat duty and
% the 40 and 120 °C column temperatures (ref 1), and the 8.81 GJ/t figure
% (ref 2). Consider adding a measured second-law efficiency range from ref 3.
