# The Second Law and Entropy

The first law allows any process that conserves energy, including many that never happen. Heat flows from a hot cup of coffee into a cool room and never the other way, a gas released into an empty container fills it and never collects back into one corner, and two gases mixed together never unmix on their own. Each reversed process would conserve energy perfectly well. The second law of thermodynamics identifies the property that decides the direction of spontaneous change, the entropy, and this page develops entropy in two ways: from heat and temperature, following Clausius, and from counting molecular arrangements, following Boltzmann. The two definitions agree, and together they give the entropy of an ideal gas that the [minimum work page](minimum-work.md) uses to calculate the cost of separating {chem}`CO2`.

## Reversible and irreversible processes

A **reversible process** is one that can be run backward, returning both the system and its surroundings to their original states with no net change anywhere. Reversibility requires two things. The process must be quasistatic, so that the system passes through a sequence of equilibrium states, and it must involve no dissipation: no friction, no heat flow across a finite temperature difference, no unrestrained expansion, and no spontaneous mixing. Every real process violates these conditions to some degree and is **irreversible**. Reversible processes are therefore a limit that real processes approach as they are run more slowly and with smaller driving forces, and they are useful because they set the bounds on what real processes can achieve.

Two ways of doubling the volume of 1 mol of ideal gas at 298 K show the difference ([](#fig-free-vs-reversible-expansion)). In a **free expansion**, a partition is removed and the gas rushes into an evacuated space of equal volume. No external pressure resists it, which gives $W = 0$, and the container is insulated, which gives $Q = 0$. The first law then requires $\Delta U = 0$, and the temperature of the ideal gas does not change. In a **reversible isothermal expansion**, the gas pushes a piston slowly outward while in contact with a large body at 298 K. It does work $W = RT\ln 2 = 1718$ J, as computed on the [first law page](first-law.md#path-dependence-of-work), and absorbs the same 1718 J as heat. Both processes end in the same state. The reversible one can be undone by pushing the piston back with the 1718 J of work it delivered, returning the heat to the same body. The free expansion cannot be undone without spending work from somewhere else, and that work is lost for good.

:::{figure} ../../assets/schematics/free-vs-reversible-expansion.svg
:label: fig-free-vs-reversible-expansion
:alt: free expansion of a gas into vacuum in an insulated box, and reversible isothermal expansion under a piston loaded with sand on a reservoir at 298 K
:width: 100%

**Free and reversible expansion.** One mole of gas doubles its volume in two ways. In panel (a) the gas expands freely into a vacuum when the partition is removed, and it does no work and takes in no heat. In panel (b) the gas expands reversibly at 298 K as grains of sand are removed from the piston one at a time, and it does work $W = RT\ln 2$ while taking in the same amount of heat $Q$ from the reservoir. Heat is red and work is gold.
:::

## Entropy

Clausius defined the change in **entropy** $S$ of a system as the heat it absorbs along a reversible path, divided by the absolute temperature at which the heat is absorbed [@callen1985, chaps. 1 to 4; @doi.org/10.1201/9781420005851, chaps. 3 and 6]:

$$
\dd S = \frac{\delta Q_{\mathrm{rev}}}{T}, \qquad \Delta S = \int_1^2 \frac{\delta Q_{\mathrm{rev}}}{T}.
$$ (eq-clausius-entropy)

Here $\delta Q_{\mathrm{rev}}$ is a small amount of heat added reversibly and $T$ is the temperature of the system when it is added. Heat itself depends on the path, but the [math review](../review/math-review.md#work-heat-and-entropy) shows that dividing by $T$ turns $\delta Q_{\mathrm{rev}}$ into the exact differential of a state function. Entropy is therefore a property of the state, in units of J/K, and the change between two states is the same along any path, reversible or not. To calculate $\Delta S$ for an irreversible process, we find any reversible path between the same two states and evaluate Eq. [](#eq-clausius-entropy) along it.

The **second law** states that the total entropy of a system and its surroundings never decreases:

$$
S_{\mathrm{gen}} = \Delta S_{\mathrm{sys}} + \Delta S_{\mathrm{surr}} \geq 0 ,
$$ (eq-second-law)

where $S_{\mathrm{gen}}$ is the **entropy generated** by the process, $\Delta S_{\mathrm{sys}}$ is the entropy change of the system, and $\Delta S_{\mathrm{surr}}$ is that of the surroundings. The equality holds only for reversible processes. For an isolated system, nothing crosses the boundary, and its entropy can only increase until it reaches equilibrium, where the entropy is a maximum.

The surroundings are often a **heat reservoir**, a body so large that heat flowing into or out of it does not change its temperature $T_{\mathrm{res}}$. Any heat exchange with a reservoir is reversible from the reservoir's side. When the system absorbs heat $Q$ from a reservoir, the reservoir therefore loses entropy $Q/T_{\mathrm{res}}$:

$$
\Delta S_{\mathrm{res}} = -\frac{Q}{T_{\mathrm{res}}}.
$$ (eq-reservoir-entropy)

Combining this with Eq. [](#eq-second-law) for a system exchanging heat with one reservoir gives the **Clausius inequality**, $\Delta S_{\mathrm{sys}} \geq Q / T_{\mathrm{res}}$: a system cannot lose more entropy than the heat it rejects divided by the temperature it rejects it at.

## Entropy of an ideal gas

For a reversible change of an ideal gas, the first law gives $\delta Q_{\mathrm{rev}} = \dd U + P\, \dd V$. With $\dd U = n \bar{C}_V\, \dd T$ and $P = nRT/V$,

$$
\dd S = \frac{\delta Q_{\mathrm{rev}}}{T} = \frac{n \bar{C}_V}{T}\, \dd T + \frac{nR}{V}\, \dd V ,
$$

where $n$ is the amount of gas and $\bar{C}_V$ its molar heat capacity at constant volume. Integrating from $(T_1, V_1)$ to $(T_2, V_2)$, with $\bar{C}_V$ constant,

$$
\Delta S = n \bar{C}_V \ln\!\left(\frac{T_2}{T_1}\right) + nR \ln\!\left(\frac{V_2}{V_1}\right).
$$ (eq-ideal-gas-entropy)

Substituting $V = nRT/P$ gives $\ln(V_2/V_1) = \ln(T_2/T_1) - \ln(P_2/P_1)$, and using $\bar{C}_V + R = \bar{C}_P$,

$$
\Delta S = n \bar{C}_P \ln\!\left(\frac{T_2}{T_1}\right) - nR \ln\!\left(\frac{P_2}{P_1}\right).
$$ (eq-ideal-gas-entropy-p)

At constant temperature only the second term survives. Expanding a gas, or lowering its pressure, raises its entropy by $nR$ times the logarithm of the volume ratio; compressing it lowers its entropy. The isothermal compression of 1 mol of {chem}`CO2` from 1 to 100 bar on the [first law page](first-law.md#isothermal-compression-of-co2) therefore lowered the entropy of the gas by $R \ln 100 = 38.3$ J/K while leaving its internal energy unchanged. The 11.4 kJ of heat released to the surroundings at 298 K raised their entropy by $11{,}400/298.15 = 38.3$ J/K, and for that reversible compression $S_{\mathrm{gen}} = 0$.

Equation [](#eq-ideal-gas-entropy) gives only differences in entropy. The [third law](#third-law) below fixes the absolute value.

(third-law)=
## The third law and absolute entropies

The **third law** of thermodynamics states that the entropy of a perfect crystal approaches zero as the temperature approaches 0 K. In Boltzmann's terms, a perfect crystal at absolute zero has exactly one microstate, $\Omega = 1$, and $S = k_B \ln 1 = 0$. At any higher temperature the atoms vibrate and some sites are vacant, which opens many arrangements ([](#fig-third-law-crystal)). The third law gives every substance an absolute entropy. Heating a substance reversibly at constant pressure from 0 K adds $\dd S = \delta Q_{\mathrm{rev}}/T = C_P\, \dd T / T$, and each phase transition at constant temperature $T_{\mathrm{tr}}$ adds the latent heat divided by that temperature. The molar entropy at temperature $T$ is therefore

$$
\bar{S}(T) = \int_0^{T} \frac{\bar{C}_P(T')}{T'}\, \dd T' + \sum_{\mathrm{transitions}} \frac{\Delta \bar{H}_{\mathrm{tr}}}{T_{\mathrm{tr}}},
$$ (eq-absolute-entropy)

where $\bar{C}_P(T')$ is the molar heat capacity of whichever phase is stable at the integration temperature $T'$, and $\Delta \bar{H}_{\mathrm{tr}}$ is the molar enthalpy of each transition, such as melting or boiling. The integral stays finite at its lower limit because heat capacities fall to zero as $T \to 0$, which is itself a consequence of the third law. For water at 1 atm, melting at 273.15 K with $\Delta \bar{H}_{\mathrm{fus}} = 6.01$ kJ/mol adds $6010/273.15 = 22.0$ J/(mol K), and boiling at 373.15 K with $\Delta \bar{H}_{\mathrm{vap}} = 40.65$ kJ/mol adds $40{,}650/373.15 = 108.9$ J/(mol K). Gases have much larger entropies than solids and liquids because of these latent heat terms and because each molecule has a large volume to move in.

Measuring $\bar{C}_P$ from near 0 K and the latent heats gives the **standard molar entropies** $\bar{S}^\circ$ tabulated at 298.15 K and 1 bar, such as 130.68 J/(mol K) for {chem}`H2` gas, 69.95 for liquid water, and 5.74 for graphite [@doi.org/10.18434/T4D303]. Some solids keep a **residual entropy** at 0 K because they freeze into one of many equivalent disordered arrangements; ice, with its disordered hydrogen positions, keeps about $R\ln(3/2) = 3.4$ J/(mol K), as Pauling showed [@doi.org/10.1021/ja01315a102]. Module 2 combines tabulated absolute entropies into reaction entropies, $\Delta_r S^\circ = \sum_i \nu_i \bar{S}_i^\circ$.

:::{figure} ../../assets/schematics/third-law-crystal.svg
:label: fig-third-law-crystal
:alt: a perfect crystal at 0 K with every atom on its site, beside the same crystal at 298 K with vibrating atoms and a vacancy
:width: 100%

**A crystal at 0 K and at 298 K.** A perfect crystal at 0 K, on the left, has only one arrangement of its atoms, so its entropy is zero. At 298 K, on the right, the atoms vibrate about their sites and some sites are vacant, so the crystal has many arrangements and a positive entropy. The atoms on the right are drawn displaced from their sites to show the vibrations, and the dashed circle marks a vacancy.
:::

## Entropy generation

Equation [](#eq-second-law) can be applied to the irreversible processes of the previous sections to find how much entropy each one generates.

### Free expansion

The free expansion and the reversible isothermal expansion of 1 mol of gas to twice its volume ([](#fig-free-vs-reversible-expansion)) share their end states, so the gas gains the same entropy in both, $\Delta S_{\mathrm{sys}} = R \ln 2 = 5.76$ J/K from Eq. [](#eq-ideal-gas-entropy). In the reversible expansion the reservoir supplies 1718 J of heat at 298.15 K and loses $1718/298.15 = 5.76$ J/K, giving $S_{\mathrm{gen}} = 0$. In the free expansion nothing happens to the surroundings, and $S_{\mathrm{gen}} = 5.76$ J/K. The work the reversible process delivered and the free expansion did not, 1718 J, equals $T S_{\mathrm{gen}} = (298.15\ \text{K})(5.76\ \text{J/K})$. This connection between entropy generation and lost work is developed on the [separations page](separations.md#lost-work).

### Heat flow across a temperature difference

When heat $Q$ flows from a reservoir at $T_H$ to a reservoir at $T_C$ ([](#fig-heat-flow-sgen)), the hot one loses entropy $Q/T_H$ and the cold one gains $Q/T_C$, so

$$
S_{\mathrm{gen}} = Q\left(\frac{1}{T_C} - \frac{1}{T_H}\right).
$$ (eq-heat-flow-sgen)

This is positive only if $T_H > T_C$, which is the second law's explanation of why heat flows from hot to cold and never the reverse. For $Q = 1$ kJ flowing from 400 K to 300 K, $S_{\mathrm{gen}} = 1000\,(1/300 - 1/400) = 0.833$ J/K. The entropy generated goes to zero as $T_H - T_C$ goes to zero. Heat transfer is therefore reversible only in the limit of an infinitesimal temperature difference, which also makes it infinitely slow.

:::{figure} ../../assets/schematics/heat-flow-sgen.svg
:label: fig-heat-flow-sgen
:alt: heat Q flowing through an insulated copper bar from a hot block at T_H to a cold block at T_C
:width: 100%

**Heat flow across a temperature difference.** Heat $Q$ flows through an insulated copper bar from a hot block at $T_H$ to a cold block at $T_C$. The hot block loses entropy $Q/T_H$, the cold block gains the larger entropy $Q/T_C$, and the difference is the entropy generated. The hot block is red, the cold block is blue, and the red arrow is the heat flow.
:::

### Heating water

Heating 1 kg of water from 20 °C to 80 °C ($T_1 = 293.15$ K to $T_2 = 353.15$ K) shows how staging reduces entropy generation. Water has a heat capacity of $C = 4184$ J/K per kilogram, nearly independent of temperature. Its entropy change is fixed by its end states, and evaluating Eq. [](#eq-clausius-entropy) along a reversible path, with $\delta Q_{\mathrm{rev}} = C\, \dd T$, gives

$$
\begin{aligned}
\Delta S_{\mathrm{water}} &= \int_{T_1}^{T_2} \frac{C\, \dd T}{T} = C \ln\!\left(\frac{T_2}{T_1}\right) \\
&= (4184\ \text{J/K}) \ln\!\left(\frac{353.15}{293.15}\right) \\
&= 779.1\ \text{J/K}.
\end{aligned}
$$

If all of the heat, $Q = C(T_2 - T_1) = 251.0$ kJ, comes from a single reservoir at 80 °C, the reservoir loses $251{,}040/353.15 = 710.9$ J/K, and $S_{\mathrm{gen}} = 779.1 - 710.9 = 68.2$ J/K. If the water is instead heated in two stages, from a reservoir at 50 °C and then one at 80 °C, each supplying half the heat, the reservoirs lose $125{,}520/323.15 + 125{,}520/353.15 = 743.9$ J/K, and $S_{\mathrm{gen}} = 35.2$ J/K. [](#fig-heating-stages) extends this to $N$ equally spaced reservoirs. The entropy generated falls roughly as $1/N$, and it reaches zero only with infinitely many reservoirs, each a vanishingly small step hotter than the water. That limit is the reversible heating path that Eq. [](#eq-clausius-entropy) assumes.

:::{figure} ../../assets/figures/heating-stages.svg
:label: fig-heating-stages
:alt: reservoir temperatures for staged heating of water, and entropy generated against the number of stages
:width: 100%

**Staged heating of 1 kg of water from 20 °C to 80 °C.** The water is heated by placing it in contact with one, two, or four reservoirs in turn. The left panel shows the water temperature and the reservoir temperatures during heating. The water temperature is the gray dashed line, and the reservoir temperatures are red for one reservoir, blue for two, and gold for four. The right panel shows the entropy generated against the number of equally spaced reservoirs.
:::

% TODO: heat-exchange widget from S2 (entropy generated by heat flow across a
% finite temperature difference), if it ships.

## Entropy from counting

Boltzmann gave entropy a molecular meaning [@doi.org/10.1093/oso/9780192895547.001.0001, chaps. 2 and 3]. A macroscopic state, specified by quantities such as $U$, $V$, and $N$, can be realized by an enormous number $\Omega$ of microscopic arrangements of the molecules, called **microstates**. Boltzmann's entropy is

$$
S = k_B \ln \Omega ,
$$ (eq-boltzmann-entropy)

where $k_B = 1.381 \times 10^{-23}$ J/K is the Boltzmann constant. The logarithm makes entropy additive: two independent systems with $\Omega_1$ and $\Omega_2$ microstates together have $\Omega_1 \Omega_2$ microstates and entropy $k_B \ln \Omega_1 + k_B \ln \Omega_2$. The second law then becomes a statement about probability. If every microstate is equally likely, the system is overwhelmingly likely to be found in the macroscopic state with the most microstates, and a spontaneous change moves it toward that state.

### The lattice gas

The simplest model for counting the positions of gas molecules divides the volume $V$ into $J$ cells, each the size of one molecule, so that $J = V/v_0$ for a cell volume $v_0$. Each cell holds at most one molecule. The number of ways to place $N$ identical molecules on $J$ cells is the number of ways to choose which $N$ cells are occupied,

$$
\Omega = \frac{J!}{N!\,(J - N)!} .
$$ (eq-lattice-omega)

For $N = 2$ molecules on $J = 4$ cells, $\Omega = 4!/(2!\,2!) = 6$, the six arrangements drawn in [](#fig-lattice-microstates). For a macroscopic gas the factorials are enormous, and we use [Stirling's approximation](../review/math-review.md#stirlings-approximation), $\ln N! \approx N \ln N - N$, on each of the three factorials:

$$
\begin{aligned}
\ln \Omega &\approx \big(J \ln J - J\big) \\
&\quad - \big(N \ln N - N\big) \\
&\quad - \big[(J - N)\ln(J - N) - (J - N)\big] \\
&= J \ln J - N \ln N \\
&\quad - (J - N) \ln(J - N).
\end{aligned}
$$

The linear terms cancel. Writing $J \ln J = N \ln J + (J - N) \ln J$ and collecting terms gives $\ln \Omega = -N \ln(N/J) - (J - N) \ln((J - N)/J)$. With the occupancy $x = N/J$, the fraction of cells that hold a molecule,

$$
\begin{aligned}
S &= k_B \ln \Omega \\
&= -k_B J \left[x \ln x + (1 - x) \ln(1 - x)\right].
\end{aligned}
$$ (eq-lattice-entropy)

:::{figure} ../../assets/figures/lattice-microstates.svg
:label: fig-lattice-microstates
:alt: the six arrangements of two molecules on four lattice sites, and the lattice-gas entropy per site against occupancy
:width: 100%

**Counting microstates.** The left panel shows the six ways to place two molecules, drawn in red, on four lattice sites. The right panel shows the entropy per site of the lattice gas from Eq. [](#eq-lattice-entropy) as the red curve, and its dilute limit $x(1 - \ln x)$ as the blue dashed curve. The two agree for $x$ below about 0.1.
:::

A gas at 1 bar and 298 K is dilute, with about one cell in a thousand occupied, which means $x \ll 1$. Then $\ln(1 - x) \approx -x$ and $(1 - x)\ln(1 - x) \approx -x$, which reduces Eq. [](#eq-lattice-entropy) to

$$
\begin{aligned}
S &\approx k_B J (x - x \ln x) \\
&= N k_B \left[\ln\!\left(\frac{J}{N}\right) + 1\right] \\
&= N k_B \left[\ln\!\left(\frac{V}{N v_0}\right) + 1\right].
\end{aligned}
$$

When the gas expands at constant temperature from $V_1$ to $V_2$, the cell size and the number of molecules do not change, and the entropy rises by

$$
\Delta S = N k_B \ln\!\left(\frac{V_2}{V_1}\right) = nR \ln\!\left(\frac{V_2}{V_1}\right),
$$

using $N k_B = nR$. This is exactly the isothermal term of Eq. [](#eq-ideal-gas-entropy), obtained from heat and temperature. The lattice model counts only the positions of the molecules, not their velocities, and it cannot give the temperature term, which comes from counting the ways to share the internal energy among the molecules. At constant temperature that contribution does not change, and the counting and thermal definitions agree.

### Probability and the second law

Doubling the volume doubles the number of cells available to each molecule, and in the dilute limit it therefore multiplies $\Omega$ by $2^N$ and raises the entropy by $N k_B \ln 2$. Read in reverse, the probability that all $N$ molecules of a gas are found at the same moment in one half of their container is $(1/2)^N$. For $N = 100$ this is $8 \times 10^{-31}$, and for the $6 \times 10^{23}$ molecules in a mole it is so small that the event never occurs on any timescale. The second law is a statement about probabilities, but for macroscopic systems the probabilities are so lopsided that it holds without exception. The same counting applied to two different gases gives the entropy of mixing, which is the subject of the [minimum work page](minimum-work.md).

% TODO: mixing-box or expansion-paths widget from S2 (partition removal and
% microstate counting), if it ships.

% TODO (Colin): verify the water latent heats, the NIST WebBook values, and Pauling 1935.
