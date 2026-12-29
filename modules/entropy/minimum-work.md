# Minimum Work for Separating {chem}`CO2`

Mixing two gases is spontaneous and generates entropy. Separating them is the reverse process: it cannot happen on its own and requires work. This page calculates the least work that any separation process could use, first for separating a mixture completely, then for capturing part of the {chem}`CO2` from a stream, and compares the results for air and for flue gas. Along the way it introduces the Gibbs free energy and the chemical potential, which are developed fully in module 2. Throughout, the gases are ideal, everything happens at a constant temperature $T$ and total pressure $P$, and the surroundings are a reservoir at the same temperature $T$.

## Entropy of mixing

Consider $n_A$ moles of {chem}`CO2` and $n_B$ moles of {chem}`N2` at the same temperature and pressure, held in two compartments of a container by a partition. The total amount is $n = n_A + n_B$, the {chem}`CO2` mole fraction is $x = n_A/n$, and by the ideal gas law the compartments have volumes $V_A = xV$ and $V_B = (1-x)V$, where $V$ is the total volume. When the partition is removed, the gases mix. Because molecules of an ideal gas do not interact, each gas behaves as if the other were absent: the {chem}`CO2` expands isothermally from $V_A$ to $V$, and the {chem}`N2` from $V_B$ to $V$. The [entropy of an isothermal expansion](second-law.md#entropy-of-an-ideal-gas) is $nR\ln(V_2/V_1)$, so the two gases gain

$$
\begin{aligned}
\Delta S_A &= n_A R \ln\!\left(\frac{V}{xV}\right) = -n_A R \ln x, \\
\Delta S_B &= -n_B R \ln(1 - x),
\end{aligned}
$$

and the **entropy of mixing** is their sum,

$$
\begin{aligned}
\Delta S_{\mathrm{mix}} &= -R\left[n_A \ln x + n_B \ln(1-x)\right] \\
&= -nR\left[x \ln x + (1 - x) \ln(1 - x)\right].
\end{aligned}
$$ (eq-mixing-entropy)

Both logarithms are negative for $0 < x < 1$, which makes $\Delta S_{\mathrm{mix}} > 0$. The same expression follows from counting: placing $n_A N_A$ {chem}`CO2` molecules and $n_B N_A$ {chem}`N2` molecules on $n N_A$ lattice sites gives a count of the same form as Eq. [](#eq-lattice-omega) on the second law page, with the {chem}`CO2` fraction $x$ in place of the occupancy, and Stirling's approximation then gives Eq. [](#eq-mixing-entropy) directly. The [math review](../review/math-review.md#derivatives) shows that the bracket is largest at $x = 1/2$, where $\Delta S_{\mathrm{mix}} = nR \ln 2 = 5.76$ J/K per mole of mixture.

Mixing involves no heat and no work: the internal energy of each ideal gas depends only on its temperature, which does not change. Therefore $\Delta U = 0$, and nothing in the surroundings changes. All of $\Delta S_{\mathrm{mix}}$ is therefore entropy generated, and mixing is irreversible.

## Minimum work and the Gibbs free energy

To find the least work that separation requires, consider any process at constant temperature $T$ and constant pressure $P$, in contact with a reservoir at $T$. The system may do expansion work $P\Delta V$ against the surroundings and may also exchange other work $W_{\mathrm{other}}$, such as the work of a compressor, a pump, or an electric current. The first law gives

$$
Q = \Delta U + P \Delta V + W_{\mathrm{other}},
$$

where $Q$ is the heat the system absorbs from the reservoir. The second law, in the form of the Clausius inequality from the [second law page](second-law.md#entropy), requires $Q \leq T \Delta S$, where $\Delta S$ is the entropy change of the system. Substituting $Q$ from the first law and rearranging,

$$
\begin{aligned}
W_{\mathrm{other}} &\leq -\left(\Delta U + P\Delta V - T\Delta S\right) \\
&= -\Delta(U + PV - TS),
\end{aligned}
$$

where the last step uses the fact that $T$ and $P$ are constant [@doi.org/10.1093/oso/9780192895547.001.0001, chap. 5]. The combination in parentheses is the **Gibbs free energy**,

$$
G = U + PV - TS = H - TS,
$$ (eq-gibbs-definition)

a state function, with $H = U + PV$ the enthalpy. The inequality therefore reads $W_{\mathrm{other}} \leq -\Delta G$. A process with $\Delta G < 0$ can deliver up to $-\Delta G$ of useful work, and a process with $\Delta G > 0$ needs a work input of at least

$$
W_{\mathrm{min}} = \Delta G \qquad \text{(constant } T \text{ and } P\text{)},
$$ (eq-min-work-dg)

with equality only for a reversible process. Module 2 builds the Gibbs free energy up systematically and uses the same result for the electrical work of a fuel cell.

For separating ideal gases at constant temperature, $\Delta H = 0$, because the enthalpy of each ideal gas depends only on its temperature. Separation is mixing run backward: the entropy of the system falls by $\Delta S_{\mathrm{mix}}$, and

$$
\begin{aligned}
W_{\mathrm{min}} &= \Delta G = -T(-\Delta S_{\mathrm{mix}}) = T \Delta S_{\mathrm{mix}} \\
&= -nRT\left[x \ln x + (1-x) \ln(1-x)\right].
\end{aligned}
$$ (eq-min-work-complete)

Because $\Delta U = 0$, the work put in leaves the system as heat to the reservoir, $Q = -T\Delta S_{\mathrm{mix}}$. The separated gases hold no more energy than the mixture did. The work is the price of lowering their entropy, which the second law only allows if at least as much entropy is passed to the surroundings as heat.

## A reversible separation

Equation [](#eq-min-work-complete) is a lower bound, and a reversible process that reaches it shows that the bound can be achieved in principle. [](#fig-semipermeable-pistons) shows one, built from two idealized **semipermeable pistons**. One piston passes {chem}`N2` freely but blocks {chem}`CO2`; it starts at the right end of the container and moves left. The other passes {chem}`CO2` but blocks {chem}`N2`; it starts at the left end and moves right. The two meet at the position that divides the container into volumes $xV$ and $(1-x)V$.

:::{figure} ../../assets/schematics/reversible-separation.svg
:label: fig-semipermeable-pistons
:alt: a cylinder of mixed CO2 and N2 on a reservoir at T0, with a piston permeable only to CO2 and one permeable only to N2 pushed slowly together until the two gases are separated
:width: 100%

**Reversible separation with semipermeable pistons.** A cylinder holds a mixture of {chem}`CO2` and {chem}`N2` on a reservoir at $T_0$. One piston passes only {chem}`CO2` and the other passes only {chem}`N2`, and the two are pushed slowly together, with work inputs $W_B$ and $W_A$, until each gas is pure at pressure $P$. The heat $Q$ released during the compression flows to the reservoir. {chem}`CO2` molecules are red and dark gray, {chem}`N2` molecules are blue, the piston that passes {chem}`CO2` is red, the piston that passes {chem}`N2` is blue, and work is gold.
:::

The {chem}`N2` passes freely through the piston that blocks {chem}`CO2`, and that piston therefore feels only the {chem}`CO2` pressure, the partial pressure $p_A = n_A RT/V'$, where $V'$ is the volume the {chem}`CO2` is confined to at that moment. Pushed slowly at constant temperature, it compresses the {chem}`CO2` from $V$ to $xV$ with a work input

$$
\begin{aligned}
W_A &= -\int_{V}^{xV} \frac{n_A RT}{V'}\, \dd V' \\
&= n_A RT \ln\!\left(\frac{1}{x}\right).
\end{aligned}
$$

The other piston likewise compresses the {chem}`N2` from $V$ to $(1-x)V$ against the {chem}`N2` partial pressure, with work input $W_B = n_B RT \ln(1/(1-x))$. The total work input, $W_A + W_B = -nRT[x\ln x + (1-x)\ln(1-x)]$, equals Eq. [](#eq-min-work-complete). Each gas ends up pure at the original pressure $P$, and every step can be run backward, with the two gases pushing the pistons apart and delivering the same work. The calculation also shows where the minimum work comes from: each component must be compressed from its partial pressure in the mixture to the total pressure.

Real membranes are not perfectly selective and real processes are not reversible, so no actual device reaches this bound. The [next page](separations.md) examines the gap.

## Complete separation

Dividing Eq. [](#eq-min-work-complete) by the amount of {chem}`CO2`, $n_A = xn$, gives the minimum work per mole of {chem}`CO2` for separating a mixture completely into pure {chem}`CO2` and pure {chem}`N2`:

$$
\begin{aligned}
\bar{w}_{\mathrm{complete}} &= \frac{W_{\mathrm{min}}}{n_A} \\
&= -RT\left[\ln x + \frac{1-x}{x} \ln(1-x)\right].
\end{aligned}
$$ (eq-min-work-per-co2)

For air at $x = 420$ ppm and $T = 298.15$ K, $RT = 2.479$ kJ/mol, $\ln x = -7.775$, and $\frac{1-x}{x}\ln(1-x) = -1.000$ (from the [expansion](../review/math-review.md#logarithms-and-exponentials) $\ln(1-x) \approx -x$), so

$$
\begin{aligned}
\bar{w}_{\mathrm{complete}} &= -(2.479\ \text{kJ/mol}) \\
&\qquad \times (-7.775 - 1.000) \\
&= 21.8\ \text{kJ per mol CO}_2.
\end{aligned}
$$

The same calculation gives 10.4 kJ/mol for natural gas flue gas at 4% and 7.4 kJ/mol for coal flue gas at 13%. [](#fig-min-work-fraction) plots the minimum work over the whole range of {chem}`CO2` fractions. As $x$ falls, the work per mole of {chem}`CO2` rises logarithmically, gaining $RT\ln 10 = 5.7$ kJ/mol for every factor of ten in dilution. Air is 310 times more dilute than coal flue gas, yet its minimum work is only three times higher.

:::{figure} ../../assets/figures/min-work-fraction.svg
:label: fig-min-work-fraction
:alt: minimum work per mole of CO2 against the CO2 mole fraction of the feed, on a logarithmic axis
:width: 90%

**Minimum work of {chem}`CO2` separation at 298 K.** The minimum work per mole of {chem}`CO2` captured is plotted against the {chem}`CO2` mole fraction $x$ of the feed, for three cases. The red curve is complete separation of the feed into pure gases, the blue curve is capture of 90% of the {chem}`CO2` as a pure product, and the gold dashed curve is the small-capture limit $RT\ln(1/x)$. Dotted lines mark air, natural gas flue gas, and coal flue gas, and the right axis gives the same work per tonne of {chem}`CO2`.
:::

:::{anywidget} ../../widgets/min-work.js
:::

## Chemical potential of an ideal gas

Complete separation is not what a capture plant does. It removes some of the {chem}`CO2` from a gas stream and releases the rest of the stream, still containing some {chem}`CO2`, back to the atmosphere. To handle this case we need the Gibbs free energy of each component of a mixture.

Start with one mole of a pure ideal gas, with molar Gibbs free energy $\bar{G} = \bar{H} - T\bar{S}$. Changing its pressure from $P_1$ to $P_2$ at constant temperature leaves $\bar{H}$ unchanged and changes $\bar{S}$ by $-R\ln(P_2/P_1)$, from Eq. [](#eq-ideal-gas-entropy-p) on the second law page, so

$$
\Delta \bar{G} = -T \Delta \bar{S} = RT \ln\!\left(\frac{P_2}{P_1}\right).
$$

Measuring the pressure from the standard pressure $P^\circ = 1$ bar,

$$
\bar{G}(T, P) = \bar{G}^\circ(T) + RT \ln\!\left(\frac{P}{P^\circ}\right),
$$

where $\bar{G}^\circ(T)$ is the molar Gibbs free energy of the gas at $P^\circ$ and temperature $T$. In an ideal mixture each gas behaves as if it were alone at its own partial pressure $p_i = x_i P$, as the piston calculation above showed. The Gibbs free energy per mole of species $i$ in the mixture is therefore

$$
\begin{aligned}
\mu_i &= \mu_i^\circ(T) + RT \ln\!\left(\frac{p_i}{P^\circ}\right) \\
&= \mu_i^\circ(T) + RT \ln\!\left(\frac{x_i P}{P^\circ}\right),
\end{aligned}
$$ (eq-ideal-gas-mu)

where $\mu_i$ is the **chemical potential** of species $i$, and $\mu_i^\circ(T) = \bar{G}_i^\circ(T)$ is its value for the pure gas at $P^\circ$. The Gibbs free energy of the whole mixture is $G = \sum_i n_i \mu_i$. Module 2 defines the chemical potential formally, as a partial derivative of $G$, and shows that Eq. [](#eq-ideal-gas-mu) follows from that definition.

The chemical potential sets the minimum work for removing a small amount of {chem}`CO2` from a large stream, small enough that the composition of the stream does not change. Moving $\dd n$ moles of {chem}`CO2` from the mixture, where its partial pressure is $xP$, to a pure product at pressure $P$ changes the Gibbs free energy by $\dd n\, [\mu_{\mathrm{CO_2}}(P) - \mu_{\mathrm{CO_2}}(xP)]$, and by Eq. [](#eq-min-work-dg) the minimum work per mole is

$$
\begin{aligned}
\bar{w}_{\mathrm{min}} &= \mu_{\mathrm{CO_2}}^{\mathrm{product}} - \mu_{\mathrm{CO_2}}^{\mathrm{feed}} \\
&= RT \ln\!\left(\frac{P}{xP}\right) = RT\ln\!\left(\frac{1}{x}\right).
\end{aligned}
$$ (eq-min-work-small)

For air this is $(2.479\ \text{kJ/mol})(7.775) = 19.3$ kJ per mole of {chem}`CO2`, or 0.438 GJ per tonne, the gold dashed curve in [](#fig-min-work-fraction). It is lower than the complete-separation value of 21.8 kJ/mol, because complete separation must also purify the last traces of {chem}`CO2` out of the {chem}`N2`, which is where the {chem}`CO2` is most dilute and each mole is most expensive. {chem}`CO2`, like any species, moves spontaneously from high chemical potential to low, and separation must move it the other way, so the minimum work per mole is the rise in its chemical potential.

## Partial capture

A capture process takes a feed of mole fraction $x_F$ and recovers a fraction $f$ of its {chem}`CO2`, called the **capture fraction**, as a pure product. Per mole of feed, the product holds $f x_F$ moles of {chem}`CO2`, and the depleted stream, called the **lean stream**, holds $1 - f x_F$ moles with a {chem}`CO2` mole fraction

$$
x_L = \frac{(1-f)\,x_F}{1 - f x_F}.
$$ (eq-lean-fraction)

All streams are at the same $T$ and $P$, the enthalpy does not change, and the pure-component entropies cancel because each species is present in the same amount before and after. The minimum work is therefore $T$ times the mixing entropy that disappears: the mixing entropy of the feed minus that of the lean stream, with none for the pure product. Per mole of feed, using the bracket of Eq. [](#eq-mixing-entropy),

$$
\begin{aligned}
W_{\mathrm{min}} &= -RT\left[x_F \ln x_F + (1-x_F)\ln(1-x_F)\right] \\
&\quad + RT(1 - f x_F)\left[x_L \ln x_L + (1-x_L)\ln(1-x_L)\right],
\end{aligned}
$$ (eq-min-work-partial)

and dividing by $f x_F$ gives the work per mole of {chem}`CO2` captured.

For air with $x_F = 420$ ppm and $f = 0.9$, the product holds $0.9 \times 420 \times 10^{-6} = 3.78 \times 10^{-4}$ mol of {chem}`CO2` per mole of air, and Eq. [](#eq-lean-fraction) gives a lean stream at $x_L = 42.0$ ppm. The two brackets evaluate to $-0.003686$ for the feed and $-0.000465$ for the lean stream, giving $W_{\mathrm{min}} = (2479\ \text{J/mol})(0.003686 - 0.999622 \times 0.000465) = 7.98$ J per mole of air, and $7.98/(3.78 \times 10^{-4}) = 21.1$ kJ per mole of {chem}`CO2` captured [@doi.org/10.1140/epjst/e2009-01150-3]. The table collects the results for the three feeds.

| Feed | $x_F$ | $f \to 0$ | $f = 0.5$ | $f = 0.9$ | complete |
| --- | --- | --- | --- | --- | --- |
| air | 420 ppm | 19.3 (0.438) | 20.0 (0.455) | 21.1 (0.480) | 21.8 (0.494) |
| natural gas flue gas | 4% | 8.0 (0.181) | 8.7 (0.198) | 9.8 (0.222) | 10.4 (0.236) |
| coal flue gas | 13% | 5.1 (0.115) | 5.7 (0.130) | 6.8 (0.153) | 7.4 (0.167) |

Values are in kJ per mole of {chem}`CO2` captured, with GJ per tonne in parentheses, at 298.15 K, for a pure {chem}`CO2` product. The work per mole rises with the capture fraction, because the last {chem}`CO2` is removed from an ever more dilute stream, and it is bounded below by Eq. [](#eq-min-work-small) and above by Eq. [](#eq-min-work-per-co2).

## Scale

Three features of these numbers carry into every later comparison of capture technologies. First, the minimum work is proportional to the absolute temperature, so a separation at 273 K needs 8% less work than one at 298 K. Second, compressing the captured {chem}`CO2` from 1 bar to 100 bar for storage adds at least 11.4 kJ/mol, or 0.26 GJ per tonne, as calculated on the [first law page](first-law.md#isothermal-compression-of-co2); for coal flue gas this exceeds the minimum work of the separation itself. Third, the totals are significant on a global scale. Capturing all 37 billion tonnes of annual fossil {chem}`CO2` emissions from air at the small-capture minimum of 0.438 GJ per tonne would take $1.6 \times 10^{19}$ J, or 16 EJ, of work per year. World primary energy use was about 620 EJ in 2023 [@energyinstitute2024], so even a perfect process would need about 2.6% of it, and the [next page](separations.md) shows that real processes need several times more.

% TODO (Colin): verify the 620 EJ figure (Energy Institute 2024) and Lackner 2009.
