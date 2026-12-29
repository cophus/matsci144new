# The Carnot Theorem

The [previous page](carnot-cycle.md) found the efficiency of one engine, a reversible cycle of an ideal gas. This page shows that the result holds for every reversible engine, whatever its working substance, and that no engine running between two reservoirs can exceed it. The argument uses two statements of the second law that are older than entropy, due to Kelvin and Clausius, and a reversed Carnot engine. The entropy statement of the second law reaches the same result in a few lines. This page gives both routes.

## Kelvin and Clausius statements

The second law was first stated in terms of what engines and refrigerators cannot do ([](#fig-kelvin-clausius)) [@kelvin1848; @doi.org/10.1002/andp.18501550306]:

- **Kelvin-Planck statement.** No device operating in a cycle can absorb heat from a single reservoir and convert all of it into work.
- **Clausius statement.** No device operating in a cycle can transfer heat from a colder body to a hotter one with no other effect.

Both follow from the entropy statement on the [second law page](../entropy/second-law.md#entropy), $S_{\mathrm{gen}} \geq 0$. A device that runs in a cycle returns to its initial state, and its own entropy does not change over a cycle. For the Kelvin-Planck case, a device absorbs heat $Q > 0$ from one reservoir at $T$ and delivers work $W = Q$. The reservoir loses entropy $Q/T$ by Eq. [](#eq-reservoir-entropy), nothing else changes, and $S_{\mathrm{gen}} = -Q/T < 0$. For the Clausius case, heat $Q$ leaves a cold reservoir at $T_C$ and enters a hot one at $T_H$, and

$$
S_{\mathrm{gen}} = \frac{Q}{T_H} - \frac{Q}{T_C} < 0 \qquad \text{for } T_H > T_C .
$$

:::{figure} ../../assets/schematics/kelvin-clausius.svg
:label: fig-kelvin-clausius
:alt: two forbidden devices, crossed out: an engine turning all the heat from one reservoir into work, and a device moving heat from a cold to a hot reservoir with no work
:width: 100%

**The two forbidden devices.** Panel (a) shows the device that the Kelvin-Planck statement forbids: an engine that turns all of the heat $Q$ from one reservoir into work $W$. Panel (b) shows the device that the Clausius statement forbids: a device that moves heat from a cold reservoir to a hot one with no work input. Heat and the hot reservoirs are red, the cold reservoir is blue, and work is gold.
:::

Both devices would reduce the total entropy, which the second law forbids. Heat flowing the other way, from hot to cold, generates entropy and happens on its own. The two statements are equivalent to each other: a device that violated either one could be combined with a Carnot engine into a device that violated the other. Clausius later built the entropy function from these statements. The order in this reader, entropy first, reverses the history.

## The reversed Carnot cycle

Every step of the Carnot cycle is reversible. The whole cycle can therefore run backward, through states 1, 4, 3, 2, and back to 1. The gas first expands adiabatically from state 1 to state 4 and cools from $T_H$ to $T_C$. It then expands isothermally at $T_C$ from state 4 to state 3 and absorbs heat $Q_C$ from the cold reservoir. An adiabatic compression from state 3 to state 2 warms it back to $T_H$, and an isothermal compression at $T_H$ from state 2 to state 1 rejects heat $Q_H$ to the hot reservoir.

Every heat and work keeps its magnitude and changes sign. The reversed engine takes in work $W$, removes heat $Q_C$ from the cold reservoir, and delivers $Q_H = Q_C + W$ to the hot one, with the same ratio $Q_C/Q_H = T_C/T_H$. Run backward, the worked example of the previous page takes in 1152.6 J of work per cycle, removes 1728.9 J from the reservoir at 300 K, and delivers 2881.6 J to the reservoir at 500 K. A device that uses work to move heat from cold to hot is a refrigerator or a heat pump. The [heat pumps page](heat-pumps.md) develops it. The proof below needs only the fact that a reversible engine can run backward with the same magnitudes of heat and work.

## The Carnot theorem

The **Carnot theorem** has two parts [@doi.org/10.1093/oso/9780192895547.001.0001, chap. 4]:

1. No engine operating between two reservoirs is more efficient than a reversible engine operating between the same two reservoirs.
2. All reversible engines operating between the same two reservoirs have the same efficiency.

### Proof by stacking

Suppose an engine X, reversible or not, had a higher efficiency than a reversible engine R, $\eta_X > \eta_R$. Let X deliver work $W$ per cycle. It absorbs $Q_H' = W/\eta_X$ from the hot reservoir and rejects $Q_C' = Q_H' - W$ to the cold one. Use all of that work to drive R backward, as in [](#fig-carnot-stacking). R removes $Q_C = Q_H - W$ from the cold reservoir and delivers $Q_H = W/\eta_R$ to the hot one.

:::{figure} ../../assets/figures/carnot-stacking.svg
:label: fig-carnot-stacking
:alt: an engine X driving a reversed Carnot engine, and their net effect
:width: 100%

**The stacking proof of the Carnot theorem.** In panel (a), engine X takes heat $Q_H'$ from the hot reservoir, and its work $W$ drives a reversed Carnot engine R, which delivers heat $Q_H$ to the hot reservoir. Panel (b) shows the net effect of the pair: if X were more efficient than R, the pair would move heat $Q_H - Q_H'$ from the cold reservoir to the hot one with no work input, which the Clausius statement forbids. Red arrows are heat exchanged with the hot reservoir, blue arrows are heat exchanged with the cold reservoir, and work is gold.
:::

Because $\eta_X > \eta_R$ and both engines handle the same $W$, X needs less heat than R delivers, $Q_H' < Q_H$. Taken together, the two engines do no net work. The hot reservoir gains $Q_H - Q_H' > 0$, and the cold reservoir loses

$$
\begin{aligned}
Q_C - Q_C' &= (Q_H - W) - (Q_H' - W) \\
&= Q_H - Q_H' > 0 .
\end{aligned}
$$

The pair moves heat $Q_H - Q_H'$ from the cold reservoir to the hot one with no other effect, which the Clausius statement forbids. The assumption was wrong, and $\eta_X \leq \eta_R$, which proves part 1.

If X is also reversible, the same argument with the roles exchanged, X running backward and driven by R, gives $\eta_R \leq \eta_X$. Both inequalities hold only if $\eta_X = \eta_R$, which proves part 2. Every reversible engine between the two reservoirs has the efficiency of the ideal-gas Carnot engine, Eq. [](#eq-carnot-efficiency), whatever its working substance: a gas, steam, or anything else.

### Proof from entropy

The entropy statement gives the same result directly. It also measures how far a real engine falls short. Over one cycle the working substance returns to its initial state and its entropy does not change. The hot reservoir loses entropy $Q_H/T_H$, the cold reservoir gains $Q_C/T_C$, and the entropy generated per cycle is

$$
S_{\mathrm{gen}} = \frac{Q_C}{T_C} - \frac{Q_H}{T_H} \geq 0 .
$$ (eq-engine-sgen)

Rearranging gives $Q_C/Q_H \geq T_C/T_H$, and therefore $\eta = 1 - Q_C/Q_H \leq 1 - T_C/T_H$, with equality only when $S_{\mathrm{gen}} = 0$, for a reversible engine. Solving Eq. [](#eq-engine-sgen) for the heat rejected, $Q_C = T_C(Q_H/T_H + S_{\mathrm{gen}})$, and substituting into $W = Q_H - Q_C$ gives the work of any engine,

$$
W = Q_H\left(1 - \frac{T_C}{T_H}\right) - T_C S_{\mathrm{gen}} .
$$ (eq-engine-lost-work)

The first term is the Carnot work and the second is the lost work, the Gouy-Stodola result of Eq. [](#eq-lost-work) with the cold reservoir as the surroundings. Every joule per kelvin of entropy generated inside an engine, or in the heat transfer to and from it, costs $T_C$ joules of work. The [irreversibility page](irreversibility.md) finds where real engines generate entropy.

## The thermodynamic temperature scale

For any reversible engine, $Q_C/Q_H = T_C/T_H$, independent of the working substance. Kelvin proposed in 1848 to use this ratio to define temperature itself [@kelvin1848]: the ratio of two temperatures is the ratio of the heats that a reversible engine exchanges with reservoirs at those temperatures. The resulting **thermodynamic temperature** does not depend on the properties of any material. The previous page showed that a Carnot engine running on an ideal gas gives $Q_C/Q_H = T_C/T_H$ with $T$ the temperature in $PV = nRT$, and the ideal-gas temperature and the thermodynamic temperature are therefore the same scale.

A ratio fixes a scale only up to a constant factor. From 1954 to 2019, the kelvin was fixed by assigning exactly 273.16 K to the triple point of water, the state where ice, liquid water, and water vapor coexist, which the [phase equilibria page](phase-equilibria.md) describes. Since 2019 it has been fixed instead by assigning an exact value to the Boltzmann constant, $k_B = 1.380649 \times 10^{-23}$ J/K [@bipm2019].

## Second-law efficiency of an engine

The [separations page](../entropy/separations.md#heat-driven-separations) showed that heat $Q_H$ supplied at $T_H$, in surroundings at $T_0$, can provide at most $Q_H(1 - T_0/T_H)$ of work, the exergy of the heat. When the cold reservoir of an engine is the surroundings, $T_C = T_0$, this maximum is the Carnot work. An engine produces work. Its second-law efficiency is defined by Eq. [](#eq-second-law-efficiency-produce) as

$$
\eta_{\mathrm{II}} = \frac{W_{\mathrm{actual}}}{W_{\mathrm{max}}} = \frac{\eta\, Q_H}{\eta_{\mathrm{Carnot}}\, Q_H} = \frac{\eta}{\eta_{\mathrm{Carnot}}} ,
$$ (eq-engine-eta2)

where $\eta$ is the thermal efficiency of the engine. An engine running between 150 °C and 25 °C that converts 12% of its heat into work has $\eta_{\mathrm{II}} = 0.12/0.295 = 0.41$. It delivers 41% of the work that a reversible engine would deliver from the same heat. Eq. [](#eq-engine-eta2) assumes that the heat arrives at a single temperature $T_H$. The [geothermal page](geothermal.md) treats a heat source that cools as heat is drawn from it, which has a lower $W_{\mathrm{max}}$.

## Testing a claimed engine

Suppose a company claims a power unit that draws 2.5 MW of heat from geothermal water at 150 °C, delivers 1.0 MW of electrical power, and rejects 1.5 MW to the surroundings at 25 °C. The claimed efficiency is $1.0/2.5 = 0.40$. The Carnot efficiency between 423.15 K and 298.15 K is $1 - 298.15/423.15 = 0.295$, which means the claim is impossible. Eq. [](#eq-engine-sgen), applied to rates of heat flow, gives the same verdict:

$$
\begin{aligned}
\dot{S}_{\mathrm{gen}} &= \frac{1.5\ \text{MW}}{298.15\ \text{K}} - \frac{2.5\ \text{MW}}{423.15\ \text{K}} \\
&= (5.031 - 5.908)\ \text{kW/K} \\
&= -0.877\ \text{kW/K},
\end{aligned}
$$

where the dot marks a rate. A negative entropy generation violates the second law. The most power that 2.5 MW of heat at 150 °C can provide in surroundings at 25 °C is $(2.5\ \text{MW})(0.295) = 0.74$ MW, and even this assumes the water stays at 150 °C as it gives up its heat.

% TODO (Colin): check the historical references, Kelvin 1848 and Clausius 1850 (volume and page numbers).
