# The Carnot Cycle

A heat engine converts heat into work. A geothermal power plant takes its heat from hot water pumped out of the ground, a coal or nuclear plant from burning fuel or splitting uranium, and each turns part of that heat into work and rejects the rest to the surroundings. Module 2 showed that a fuel cell converts the Gibbs free energy of a reaction into work directly. A heat engine instead converts heat. This page shows that it can convert only a fraction of it, set by the temperatures between which it runs. We analyze the simplest reversible engine, the Carnot cycle, with an ideal gas as the working substance. The [next page](carnot-theorem.md) shows that no engine running between the same two temperatures can do better.

## Heat engines

A **heat engine** is a device that runs in a cycle. In each cycle it absorbs heat from a hot body, delivers work, and rejects heat to a cold body, and its **working substance**, such as the gas in a cylinder or the water in a steam plant, returns to its initial state at the end. The hot and cold bodies are modeled as heat reservoirs at fixed temperatures $T_H$ and $T_C$, as defined on the [second law page](../entropy/second-law.md#entropy). [](#fig-heat-engine) shows the energy flows.

:::{figure} ../../assets/schematics/heat-engine.svg
:label: fig-heat-engine
:alt: a heat engine between a hot and a cold reservoir, with heat in, heat out, and work out
:width: 50%

**Energy flows in a heat engine.** The engine takes heat $Q_H$ from the hot reservoir, rejects heat $Q_C$ to the cold reservoir, and delivers the difference as work $W = Q_H - Q_C$. The heat from the hot reservoir is red, the heat to the cold reservoir is blue, and work is gold.
:::

A steam power plant is a heat engine of this kind ([](#fig-steam-power-plant)). Its boiler takes in $Q_H$ from burning fuel or from a hot fluid, its turbine drives a generator that delivers $W$, its condenser rejects $Q_C$ to cooling water, and a feed pump returns the condensed water to the boiler to begin the cycle again.

:::{figure} ../../assets/schematics/steam-power-plant.svg
:label: fig-steam-power-plant
:alt: a steam power plant with boiler, turbine and generator, condenser, feed pump, and cooling tower
:width: 100%

**A steam power plant as a heat engine.** The boiler takes in heat $Q_H$ from burning fuel, and the steam drives the turbine and generator to deliver work $W$. The condenser rejects heat $Q_C$ to cooling water from the cooling tower, and a pump returns the condensed water to the boiler with a small work input $W_{\mathrm{pump}}$. The heat into the boiler is red, steam and work are gold, and the heat rejected and the cooling water are blue.
:::

In this module $Q_H$ and $Q_C$ denote the **magnitudes** of the heat absorbed from the hot reservoir and the heat rejected to the cold reservoir in one cycle. Both are positive numbers. The net heat added to the working substance is $Q_H - Q_C$. The work $W$ is the net work done by the engine per cycle, with the sign convention of the [conventions page](../../conventions.md#heat-and-work). Internal energy is a state function, and the working substance returns to its initial state, which means $\Delta U = 0$ over a cycle. The first law, $\Delta U = Q - W$, then gives

$$
W = Q_H - Q_C .
$$ (eq-engine-work)

The **thermal efficiency** of the engine is the fraction of the heat absorbed that leaves as work,

$$
\eta = \frac{W}{Q_H} = 1 - \frac{Q_C}{Q_H}.
$$ (eq-thermal-efficiency)

The first law alone would allow $Q_C = 0$ and $\eta = 1$. The second law forbids it. The rest of this page and the next find how much heat an engine must reject.

## Reversible steps for an ideal gas

The Carnot cycle is built from two kinds of reversible step: isothermal steps, at constant temperature, and adiabatic steps, with no heat exchanged. For an ideal gas both can be worked out exactly.

### Isothermal steps

The internal energy of an ideal gas depends only on its temperature, as shown on the [{chem}`CO2` problem page](../entropy/co2-problem.md#temperature). At constant temperature $\Delta U = 0$, and the first law gives $Q = W$. The work of a quasistatic isothermal change from volume $V_1$ to $V_2$ was found on the [first law page](../entropy/first-law.md#isothermal-compression-of-co2),

$$
Q = W = nRT \ln\!\left(\frac{V_2}{V_1}\right),
$$ (eq-isothermal-work)

where $n$ is the amount of gas, $R = 8.314$ J/(mol K) is the gas constant, and $T$ is the temperature. An expanding gas absorbs heat and delivers the same amount of work. The entropy of the gas changes by $\Delta S = Q/T = nR\ln(V_2/V_1)$, the isothermal case of Eq. [](#eq-ideal-gas-entropy).

### Adiabatic steps

In an adiabatic step no heat crosses the boundary, $\delta Q = 0$, and the first law gives $\dd U = -\delta W = -P\,\dd V$. Any work the gas does comes out of its internal energy: the gas cools as it expands. With $\dd U = n\bar{C}_V\,\dd T$, where $\bar{C}_V$ is the molar heat capacity at constant volume, and $P = nRT/V$,

$$
\begin{aligned}
n\bar{C}_V\,\dd T &= -\frac{nRT}{V}\,\dd V \\
\Rightarrow \qquad \bar{C}_V \frac{\dd T}{T} &= -R\,\frac{\dd V}{V}.
\end{aligned}
$$

Integrating from $(T_1, V_1)$ to $(T_2, V_2)$ with $\bar{C}_V$ constant gives $\bar{C}_V \ln(T_2/T_1) = -R\ln(V_2/V_1)$, or $T_2 V_2^{R/\bar{C}_V} = T_1 V_1^{R/\bar{C}_V}$. The ratio of heat capacities $\gamma = \bar{C}_P/\bar{C}_V$ simplifies the exponent: with $\bar{C}_P = \bar{C}_V + R$ from Eq. [](#eq-cp-cv), $R/\bar{C}_V = \gamma - 1$. A reversible adiabatic step of an ideal gas therefore follows

$$
\begin{aligned}
T V^{\gamma - 1} &= \text{constant}, \\
P V^{\gamma} &= \text{constant},
\end{aligned}
$$ (eq-adiabat)

where the second form follows from substituting $T = PV/nR$ into the first. For a monatomic gas $\gamma = \frac{5}{2}R / \frac{3}{2}R = \frac{5}{3}$, and for a diatomic gas such as {chem}`N2` or air $\gamma = \frac{7}{2}R/\frac{5}{2}R = 1.4$. The work done by the gas equals its loss of internal energy,

$$
W = -\Delta U = n\bar{C}_V (T_1 - T_2).
$$ (eq-adiabatic-work)

A reversible adiabatic step exchanges no heat, and Eq. [](#eq-clausius-entropy) gives $\Delta S = 0$. Such a step is **isentropic**. On a P-V diagram an adiabat falls more steeply than an isotherm through the same point: differentiating the two curves gives $\dd P/\dd V = -\gamma P/V$ along the adiabat and $\dd P/\dd V = -P/V$ along the isotherm.

## The Carnot cycle

Sadi Carnot described this cycle in 1824 [@carnot1824]. Its four reversible steps, numbered by the states between them and drawn in [](#fig-carnot-steps), are [@doi.org/10.1093/oso/9780192895547.001.0001, chap. 4; @cengel, chaps. 6 and 7]:

1. **1 to 2, isothermal expansion at $T_H$.** The gas is in contact with the hot reservoir and absorbs heat $Q_H$ while it expands from $V_1$ to $V_2$.
2. **2 to 3, adiabatic expansion.** The gas is insulated and keeps expanding, from $V_2$ to $V_3$, and cools from $T_H$ to $T_C$.
3. **3 to 4, isothermal compression at $T_C$.** The gas is in contact with the cold reservoir and rejects heat $Q_C$ while it is compressed from $V_3$ to $V_4$.
4. **4 to 1, adiabatic compression.** The gas is insulated and is compressed from $V_4$ back to $V_1$, which warms it from $T_C$ back to $T_H$.

:::{figure} ../../assets/schematics/carnot-steps.svg
:label: fig-carnot-steps
:alt: the four steps of the Carnot cycle on a piston and cylinder, on the hot reservoir, an insulating stand, the cold reservoir, and the insulating stand again
:width: 100%

**The four steps of the Carnot cycle.** From state 1 to 2, the gas expands at $T_H$ on the hot reservoir and takes in heat $Q_H$. From 2 to 3, it expands adiabatically on an insulating stand and cools to $T_C$. From 3 to 4, it is compressed at $T_C$ on the cold reservoir and rejects heat $Q_C$, and from 4 to 1 it is compressed adiabatically back to $T_H$. The hot reservoir is red, the cold reservoir is blue, the insulating stand is tan, and work is gold.
:::

Every heat exchange happens at a temperature equal to that of the reservoir, which is what makes the cycle reversible. From Eq. [](#eq-isothermal-work), the heat absorbed in step 1 to 2 and the magnitude of the heat rejected in step 3 to 4 are

$$
\begin{aligned}
Q_H &= nRT_H \ln\!\left(\frac{V_2}{V_1}\right), \\
Q_C &= nRT_C \ln\!\left(\frac{V_3}{V_4}\right).
\end{aligned}
$$

The two adiabats connect the volumes. Applying Eq. [](#eq-adiabat) to step 2 to 3 and to step 4 to 1,

$$
\begin{aligned}
T_H V_2^{\gamma - 1} &= T_C V_3^{\gamma - 1}, \\
T_H V_1^{\gamma - 1} &= T_C V_4^{\gamma - 1}.
\end{aligned}
$$

Dividing the first equation by the second gives $(V_2/V_1)^{\gamma-1} = (V_3/V_4)^{\gamma-1}$, which means $V_3/V_4 = V_2/V_1$. The logarithms in $Q_H$ and $Q_C$ are therefore equal, and

$$
\frac{Q_C}{Q_H} = \frac{T_C}{T_H}.
$$

The two adiabatic steps do equal and opposite work, $\pm n\bar{C}_V(T_H - T_C)$ from Eq. [](#eq-adiabatic-work), which cancels over the cycle. The net work is $W = Q_H - Q_C = nR(T_H - T_C)\ln(V_2/V_1)$, and Eq. [](#eq-thermal-efficiency) gives the **Carnot efficiency**,

$$
\eta_{\mathrm{Carnot}} = 1 - \frac{T_C}{T_H}.
$$ (eq-carnot-efficiency)

The efficiency depends only on the two reservoir temperatures, in kelvin. It does not depend on the amount of gas, the volumes, or the heat capacity of the gas. It approaches one only as $T_C \to 0$ or $T_H \to \infty$, and it is zero when the two reservoirs are at the same temperature.

### Worked example

Take 1 mol of a diatomic ideal gas, with $\bar{C}_V = \frac{5}{2}R$ and $\gamma = 1.4$, running between $T_H = 500$ K and $T_C = 300$ K. It starts at $P_1 = 10$ bar and doubles its volume in the hot isothermal step, $V_2/V_1 = 2$.

The volume at state 1 is $V_1 = RT_H/P_1 = (8.314)(500)/(10^6\ \text{Pa}) = 4.157 \times 10^{-3}$ m$^3$, or 4.157 L, and $V_2 = 8.314$ L. Along the adiabat from state 2, Eq. [](#eq-adiabat) gives $V_3 = V_2 (T_H/T_C)^{1/(\gamma - 1)} = (8.314\ \text{L})(5/3)^{2.5} = (8.314\ \text{L})(3.586) = 29.82$ L. The same factor gives $V_4 = (4.157\ \text{L})(3.586) = 14.91$ L. The pressures follow from $P = RT/V$:

| State | $T$ (K) | $V$ (L) | $P$ (bar) |
| --- | --- | --- | --- |
| 1 | 500 | 4.157 | 10.00 |
| 2 | 500 | 8.314 | 5.000 |
| 3 | 300 | 29.82 | 0.8366 |
| 4 | 300 | 14.91 | 1.673 |

The heat absorbed at $T_H$ is $Q_H = (8.314)(500)\ln 2 = 2881.6$ J, and the heat rejected at $T_C$ is $Q_C = (8.314)(300)\ln 2 = 1728.9$ J. Each adiabatic step involves $\bar{C}_V(T_H - T_C) = \frac{5}{2}(8.314)(200) = 4157$ J of work. The table lists each step with the sign convention of the [conventions page](../../conventions.md#heat-and-work), $Q$ the heat added to the gas and $W$ the work done by it:

| Step | $Q$ (J) | $W$ (J) | $\Delta U$ (J) | $\Delta S$ (J/K) |
| --- | --- | --- | --- | --- |
| 1 to 2, isothermal at 500 K | 2881.6 | 2881.6 | 0 | 5.763 |
| 2 to 3, adiabatic | 0 | 4157.2 | −4157.2 | 0 |
| 3 to 4, isothermal at 300 K | −1728.9 | −1728.9 | 0 | −5.763 |
| 4 to 1, adiabatic | 0 | −4157.2 | 4157.2 | 0 |
| Cycle | 1152.6 | 1152.6 | 0 | 0 |

The efficiency is $1152.6/2881.6 = 0.400$, equal to $1 - 300/500$. The internal energy and entropy of the gas return to their starting values, as they must for state functions. The adiabatic steps move almost four times more work than the cycle delivers in net. The net work is a small difference between large terms. Any friction in those steps eats directly into it, a point the [irreversibility page](irreversibility.md) returns to.

## P-V and T-S diagrams

[](#fig-carnot-pv-ts) shows the worked example on two diagrams. On the pressure-volume (P-V) diagram, the work of each step is the area under its curve, from Eq. [](#eq-pv-work). The expansion steps run along the upper boundary and the compression steps along the lower one, and the net work of the cycle is the area enclosed. A cycle traversed clockwise on a P-V diagram does positive net work.

:::{figure} ../../assets/figures/carnot-pv-ts.svg
:label: fig-carnot-pv-ts
:alt: Carnot cycle on pressure-volume and temperature-entropy diagrams
:width: 100%

**The Carnot cycle of the worked example.** Panel (a) shows the cycle on a P-V diagram, where the shaded area enclosed by the cycle is the net work. The isotherm at $T_H$ is red, the isotherm at $T_C$ is blue, and the two adiabats are gold. Panel (b) shows the same cycle on a T-S diagram, where it is a rectangle. The gray area is the net work $W$, and the blue area below it is the heat rejected $Q_C$.
:::

On a temperature-entropy (T-S) diagram, the heat of each reversible step is the area under its curve, because $\delta Q_{\mathrm{rev}} = T\,\dd S$ from Eq. [](#eq-clausius-entropy). The fundamental relation $\dd U = T\,\dd S - P\,\dd V$ from the [Gibbs free energy page](../fuel-cells/gibbs-energy.md#the-fundamental-relation), integrated around a cycle, gives $\oint T\,\dd S = \oint P\,\dd V$, because $\oint \dd U = 0$ for any state function. The area enclosed on the T-S diagram therefore also equals the net work.

The Carnot cycle is a rectangle on a T-S diagram: the isotherms are horizontal lines and the reversible adiabats are vertical lines of constant entropy. With $\Delta S = S_2 - S_1 = nR\ln(V_2/V_1)$ the width of the rectangle, the diagram gives $Q_H = T_H\Delta S$ as the area under the top edge, $Q_C = T_C\Delta S$ as the area under the bottom edge, and $W = (T_H - T_C)\Delta S$ as the area between them. The Carnot efficiency, $W/Q_H = 1 - T_C/T_H$, can be read directly off the diagram.

The T-S diagram also shows why no other reversible cycle between the same two temperatures does better. Any reversible cycle that stays between $T_C$ and $T_H$ absorbs heat over some part of the cycle, where its entropy rises by $\Delta S$, and rejects heat over the rest, where its entropy falls by the same $\Delta S$. The heat absorbed is at most $T_H\Delta S$, because no heat is absorbed above $T_H$, and the heat rejected is at least $T_C\Delta S$, because none is rejected below $T_C$. Together, $Q_C/Q_H \geq T_C/T_H$, and the efficiency is at most the Carnot value. A cycle that absorbs any of its heat below $T_H$, or rejects any above $T_C$, falls short. The [next page](carnot-theorem.md) extends the result to every engine, reversible or not.

:::{anywidget} ../../widgets/carnot-cycle.js
:::

## Carnot efficiencies of real heat sources

The Carnot efficiency sets an upper bound on the work any heat source can provide. The cold reservoir of a power plant is the surroundings, usually a river, the sea, or the atmosphere through a cooling tower. Its temperature cannot be chosen. The table lists Eq. [](#eq-carnot-efficiency) with $T_C = 25$ °C $= 298.15$ K for heat sources across the range used in power generation. The temperatures must be converted to kelvin before they are divided.

| Heat source temperature | $T_H$ (K) | $\eta_{\mathrm{Carnot}}$ |
| --- | --- | --- |
| 100 °C | 373.15 | 0.201 |
| 150 °C | 423.15 | 0.295 |
| 250 °C | 523.15 | 0.430 |
| 350 °C | 623.15 | 0.522 |
| 600 °C | 873.15 | 0.659 |

Geothermal resources lie in the range of the first four rows. Even a reversible engine running on 150 °C water could turn only 30% of the heat it absorbs into work, and the [geothermal page](geothermal.md) shows that the real limit for a stream of hot water that cools as it gives up heat is lower still. Steam turbines in fossil-fuel plants run with steam at around 600 °C, which is one reason they convert a larger fraction of their heat.

% TODO (Colin): check the references and the edition of Çengel and Boles.
