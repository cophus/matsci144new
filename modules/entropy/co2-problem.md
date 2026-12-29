# The {chem}`CO2` Problem and the Ideal Gas

Burning fossil fuels has raised the concentration of carbon dioxide in the atmosphere from about 280 ppm before the industrial revolution to about 420 ppm today [@noaagml], and fossil fuel combustion and cement production now emit about 37 billion tonnes of {chem}`CO2` per year [@doi.org/10.5194/essd-15-5301-2023]. One response is to capture {chem}`CO2` before or after it enters the atmosphere and store it underground. Capture can target the exhaust of power plants and factories, where {chem}`CO2` is relatively concentrated, or the air itself, where it is dilute. This module answers a thermodynamic question about both routes: the least amount of work needed to separate {chem}`CO2` from a gas mixture, and how that minimum depends on the {chem}`CO2` concentration. The answer needs the first and second laws of thermodynamics, entropy, and the entropy of mixing, and it starts with the gas itself.

## Carbon dioxide in the atmosphere

% TODO: figure of the Mauna Loa CO2 record from the NOAA GML monthly mean data
% file (public domain), showing the annual cycle and the long-term rise.

Atmospheric concentrations are quoted in parts per million (ppm) by mole: 420 ppm means that 420 of every million molecules in dry air are {chem}`CO2`. Converting a concentration into a mass of {chem}`CO2` shows how emissions and concentrations are connected. The dry atmosphere has a mass of about $5.13 \times 10^{18}$ kg [@doi.org/10.1175/JCLI-3299.1] and a mean molar mass of 28.96 g/mol, so it contains

$$
n_{\mathrm{atm}} = \frac{5.13 \times 10^{21}\ \text{g}}{28.96\ \text{g/mol}} = 1.77 \times 10^{20}\ \text{mol}
$$

of gas, where $n_{\mathrm{atm}}$ is the total amount of dry air. One ppm of {chem}`CO2` is therefore $1.77 \times 10^{14}$ mol, which at 44.01 g/mol is $7.8 \times 10^{15}$ g, or 7.8 billion tonnes of {chem}`CO2`. If all 37 billion tonnes emitted each year stayed in the atmosphere, the concentration would rise by $37/7.8 = 4.7$ ppm per year. The measured rise over the past decade has been about 2.5 ppm per year [@noaagml], because the oceans and the land biosphere take up roughly half of the emitted {chem}`CO2` [@doi.org/10.5194/essd-15-5301-2023].

## Sources of {chem}`CO2`

The concentration of {chem}`CO2` in a gas stream depends on where the stream comes from. The table lists the streams used as examples throughout this module, and [](#fig-co2-sources) draws each one at its source.

| Gas stream | {chem}`CO2` mole fraction |
| --- | --- |
| ambient air | about 420 ppm, or 0.042% |
| flue gas from a natural gas combined cycle power plant | about 3 to 4% |
| flue gas from a coal-fired power plant | about 12 to 15% |
| {chem}`CO2` ready for pipeline transport and storage | above 95% |

The flue gas values come from the IPCC special report on carbon capture [@ipcc2005]. The [math review](../review/math-review.md#moles-mass-and-composition) shows where numbers like these come from: burning methane with exactly enough air gives 11.7% {chem}`CO2` once the water is condensed, and a gas turbine runs with several times more air than that, which dilutes the {chem}`CO2` to a few percent. Coal contains more carbon per unit of energy than natural gas and is burned with less excess air, which makes its flue gas more concentrated.

:::{figure} ../../assets/schematics/co2-sources.svg
:label: fig-co2-sources
:alt: ambient air, a natural gas combined cycle plant, a coal-fired power plant, and a CO2 pipeline, each with a magnified circle of its gas and its CO2 mole fraction
:width: 100%

**Sources of {chem}`CO2`.** The drawing shows four gas streams: ambient air, the exhaust of a natural gas combined cycle plant, the exhaust of a coal-fired power plant, and a {chem}`CO2` pipeline. Each magnified circle shows the gas in that stream and is labeled with its {chem}`CO2` mole fraction. {chem}`N2` and the other gases are blue, and {chem}`CO2` molecules are red and dark gray.
:::

## Mole fraction and partial pressure

A gas mixture is described by the amount $n_i$ of each species $i$, in moles, and the total amount $n = \sum_i n_i$. The **mole fraction** of species $i$ is

$$
x_i = \frac{n_i}{n},
$$

so the mole fractions of all species sum to one. In an ideal gas mixture at total pressure $P$, each species contributes a **partial pressure**

$$
p_i = x_i P,
$$ (eq-partial-pressure)

and the partial pressures sum to the total pressure, $\sum_i p_i = P$ (Dalton's law), as drawn in [](#fig-partial-pressure-box). Equation [](#eq-partial-pressure) is derived from kinetic theory below. For {chem}`CO2` in air at a total pressure of 1 atm = 101,325 Pa, the partial pressure is

$$
\begin{aligned}
p_{\mathrm{CO_2}} &= (420 \times 10^{-6})(101{,}325\ \text{Pa}) \\
&= 42.6\ \text{Pa},
\end{aligned}
$$

while in coal flue gas at 13% and the same total pressure it is 13,200 Pa, about 300 times higher. The partial pressure measures how strongly a species pushes against a boundary that only it can cross, such as a membrane permeable to {chem}`CO2` alone, and it sets the minimum work of separation on the [minimum work page](minimum-work.md).

:::{figure} ../../assets/schematics/partial-pressure-box.svg
:label: fig-partial-pressure-box
:alt: a box of mixed N2 and CO2 at total pressure P beside the N2 alone at 0.75 P and the CO2 alone at 0.25 P, in the same volume and at the same temperature
:width: 100%

**Partial pressures.** The left box holds a mixture of {chem}`N2` and {chem}`CO2` at total pressure $P$, with a {chem}`CO2` mole fraction of $x_{\mathrm{CO_2}} = 0.25$. The middle and right boxes hold the {chem}`N2` alone and the {chem}`CO2` alone, each in the same volume and at the same temperature as the mixture, where they exert their partial pressures of $0.75\,P$ and $0.25\,P$. {chem}`N2` molecules are blue and {chem}`CO2` molecules are red and dark gray.
:::

## The ideal gas law

An **ideal gas** is a collection of molecules that move freely, occupy negligible volume, and exert no forces on each other except during brief elastic collisions. Its pressure $P$, volume $V$, temperature $T$, and amount $n$ are related by the ideal gas law,

$$
PV = nRT = N k_B T,
$$ (eq-ideal-gas-law)

where $R = 8.314$ J/(mol K) is the gas constant, $N = n N_A$ is the number of molecules, $N_A = 6.022 \times 10^{23}$ mol$^{-1}$ is the Avogadro constant, and $k_B = R/N_A = 1.381 \times 10^{-23}$ J/K is the Boltzmann constant. Equation [](#eq-ideal-gas-law) was first found by experiment, from the laws of Boyle, Charles, and Gay-Lussac. We derive it here from the motion of molecules, because the derivation shows what pressure and temperature mean at the molecular scale.

### Pressure from molecular collisions

Consider $N$ molecules, each of mass $m$, in a cubic box of side length $L$ and volume $V = L^3$, as shown in [](#fig-kinetic-box). Take one molecule with velocity components $(v_x, v_y, v_z)$. When it strikes the wall at $x = L$ and bounces elastically, $v_x$ reverses sign while $v_y$ and $v_z$ do not change. The molecule's momentum along $x$ therefore changes from $+m v_x$ to $-m v_x$. The wall receives the opposite change, an impulse of $2 m v_x$. The molecule then crosses the box and back, a distance $2L$, before it strikes the same wall again, which takes a time $2L/v_x$. The average force this one molecule exerts on the wall is the impulse divided by the time between impacts,

$$
f_1 = \frac{2 m v_x}{2L / v_x} = \frac{m v_x^2}{L}.
$$

:::{figure} ../../assets/figures/kinetic-box.svg
:label: fig-kinetic-box
:alt: a gas molecule bouncing off the wall of a box, and the resulting force on the wall against time
:width: 100%

**Pressure from molecular impacts.** The left panel shows one molecule bouncing off a wall: it arrives with velocity $(+v_x, v_y)$ and leaves with $(-v_x, v_y)$. The right panel shows the force this molecule exerts on the wall over time, a series of impulses of $2mv_x$ that average to the steady force $mv_x^2/L$. On the left, the tracked molecule and its incoming velocity are red, its outgoing velocity is blue, and the other molecules are gray. On the right, the impulses are red and their average is the blue dashed line.
:::

Adding the forces of all $N$ molecules, and writing $\langle v_x^2 \rangle$ for the average of $v_x^2$ over the molecules, the total force is $N m \langle v_x^2 \rangle / L$. Dividing by the wall area $L^2$ gives the pressure,

$$
P = \frac{N m \langle v_x^2 \rangle}{L^3} = \frac{N m \langle v_x^2 \rangle}{V}.
$$

Collisions between molecules do not change this result: they exchange momentum between molecules but conserve the total, and in a gas at equilibrium the distribution of velocities does not change with time. Because no direction in the box is special, the three velocity components have the same average square, and the mean square speed is $\langle v^2 \rangle = \langle v_x^2 \rangle + \langle v_y^2 \rangle + \langle v_z^2 \rangle = 3 \langle v_x^2 \rangle$. Substituting $\langle v_x^2 \rangle = \langle v^2 \rangle / 3$,

$$
PV = \frac{1}{3} N m \langle v^2 \rangle = \frac{2}{3} N \langle \varepsilon_{\mathrm{tr}} \rangle,
$$ (eq-kinetic-pressure)

where $\langle \varepsilon_{\mathrm{tr}} \rangle = \frac{1}{2} m \langle v^2 \rangle$ is the average translational kinetic energy of one molecule. The product $PV$ is therefore two thirds of the total translational kinetic energy of the gas [@doi.org/10.1093/oso/9780192895547.001.0001, chap. 1].

### Temperature

Statistical mechanics shows that in a gas at equilibrium at absolute temperature $T$, the average kinetic energy associated with each direction of motion is $\frac{1}{2} k_B T$, a result called the **equipartition theorem**. We take it as the molecular meaning of temperature without deriving it here. A molecule moves in three directions, so

$$
\langle \varepsilon_{\mathrm{tr}} \rangle = \frac{3}{2} k_B T.
$$ (eq-equipartition)

Substituting Eq. [](#eq-equipartition) into Eq. [](#eq-kinetic-pressure) gives $PV = N k_B T$, which is the ideal gas law, Eq. [](#eq-ideal-gas-law). The two equations together also give the typical molecular speed. Setting $\frac{1}{2} m \langle v^2 \rangle = \frac{3}{2} k_B T$ and multiplying the numerator and denominator by $N_A$,

$$
v_{\mathrm{rms}} = \sqrt{\langle v^2 \rangle} = \sqrt{\frac{3 k_B T}{m}} = \sqrt{\frac{3 R T}{M}},
$$

where $v_{\mathrm{rms}}$ is the root mean square speed and $M = N_A m$ is the molar mass in kg/mol. At 298 K this is $\sqrt{3 (8.314)(298.15) / 0.02801} = 515$ m/s for {chem}`N2` and $\sqrt{3 (8.314)(298.15)/0.04401} = 411$ m/s for {chem}`CO2`. The heavier molecule moves more slowly at the same temperature, but both carry the same average kinetic energy, $\frac{3}{2} k_B T$.

For a monatomic gas such as argon, translational kinetic energy is the only energy the molecules carry, so the **internal energy** of the gas, the total energy of its molecules, is

$$
U = N \langle \varepsilon_{\mathrm{tr}} \rangle = \frac{3}{2} N k_B T = \frac{3}{2} n R T .
$$ (eq-monatomic-u)

The internal energy of an ideal gas depends on its temperature and amount, and not on its volume or pressure. Molecules with more than one atom also rotate and vibrate, which adds terms to $U$ that are developed on the [first law page](first-law.md#heat-capacity), but the internal energy of any ideal gas still depends only on $T$.

### Mixtures and partial pressures

The kinetic derivation never used the mass of the molecules in the final result, and molecules of an ideal gas do not interact. The derivation therefore applies to each species in a mixture separately. The $N_i$ molecules of species $i$ in volume $V$ exert a pressure $p_i = N_i k_B T / V$ on the walls, as if no other gas were present, and the total pressure is the sum $P = \sum_i p_i = N k_B T / V$. Dividing the two expressions gives $p_i / P = N_i / N = x_i$, which is Eq. [](#eq-partial-pressure).

### Validity of the ideal gas law

The ideal gas law neglects the volume of the molecules and the attractions between them. Both are small when the molecules are far apart compared with their size. At 1 bar and 298 K, each molecule has a volume $V/N = k_B T / P = 4.12 \times 10^{-26}$ m$^3$ to itself, a cube $3.45$ nm on a side, roughly ten times the diameter of an {chem}`N2` or {chem}`CO2` molecule. The deviation from ideality is measured by the compressibility factor $Z = PV/nRT$, which equals one for an ideal gas. For {chem}`CO2` at 1 bar and 298 K, $Z \approx 0.995$ [@lemmonfluid], which means the ideal gas law is accurate to about 0.5%, and for {chem}`N2` and {chem}`O2` the error is smaller still. Every gas in this module is treated as ideal. The approximation fails at the high pressures used to transport and store {chem}`CO2`, around 100 bar. Above its critical point of 31.0 °C and 73.8 bar, {chem}`CO2` becomes a dense supercritical fluid, and the [phase equilibria page](../heat-engines/phase-equilibria.md) in module 3 treats real gases and the {chem}`CO2` phase diagram.

## Air volume per tonne of {chem}`CO2`

The ideal gas law turns a concentration into an amount per volume. At 1 atm and 25 °C, a cubic meter of air contains

$$
\begin{aligned}
\frac{n}{V} &= \frac{P}{RT} \\
&= \frac{101{,}325\ \text{Pa}}{(8.314\ \text{J/(mol K)})(298.15\ \text{K})} \\
&= 40.9\ \text{mol/m}^3
\end{aligned}
$$

of gas molecules. At 420 ppm, the {chem}`CO2` content is

$$
\begin{aligned}
&(40.9\ \text{mol/m}^3)(420 \times 10^{-6}) \\
&\qquad = 0.0172\ \text{mol/m}^3,
\end{aligned}
$$

which at 44.01 g/mol is 0.756 g of {chem}`CO2` per cubic meter of air. Capturing one tonne of {chem}`CO2`, $10^6$ g, therefore requires processing at least

$$
\frac{10^6\ \text{g}}{0.756\ \text{g/m}^3} = 1.32 \times 10^6\ \text{m}^3
$$

of air, a cube 110 m on a side, and more than that in practice because no capture process removes every {chem}`CO2` molecule from the air that passes through it. Coal flue gas at 13% carries 310 times more {chem}`CO2` per cubic meter, so the same tonne passes through a volume about 300 times smaller. The large volume of air and the low partial pressure of {chem}`CO2` in it are the two features that make capture from air harder than capture from flue gas, and the [minimum work page](minimum-work.md) puts a number on the second.

% TODO (Colin): verify NOAA, Friedlingstein 2023, Trenberth and Smith 2005, IPCC 2005, and the NIST fluid data, and the numbers drawn from them
% (280 and 420 ppm, 37 Gt/yr, 2.5 ppm/yr, 5.13e18 kg, flue gas ranges, Z = 0.995).
