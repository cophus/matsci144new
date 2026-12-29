# Heat Pumps

A heat pump uses work to move heat from a cold place to a warm one. A refrigerator moves heat out of a cold box into the kitchen. A heat pump for a building moves heat from the outdoor air or the ground into the rooms. Heat delivered this way can exceed the electrical work that drives it several times over, which makes electric heat pumps a central technology for heating buildings without burning fuel. This page defines the coefficient of performance, derives its Carnot limit, and analyzes the vapor-compression cycle that nearly all heat pumps use, with real refrigerant data. It also introduces the energy balance for devices that a fluid flows through, which the [geothermal page](geothermal.md) uses again.

## Refrigerators and heat pumps

The [Carnot theorem page](carnot-theorem.md#the-reversed-carnot-cycle) showed that a reversible engine can run backward. A device that runs a cycle in this direction absorbs heat $Q_C$ from a cold body at $T_C$, takes in work $W_{\mathrm{in}}$, and rejects heat $Q_H$ to a hot body at $T_H$. As in the rest of this module, $Q_C$, $Q_H$, and $W_{\mathrm{in}}$ are magnitudes per cycle. The device returns to its initial state, and over a cycle the first law gives

$$
Q_H = Q_C + W_{\mathrm{in}} .
$$ (eq-heat-pump-first-law)

The same device is called a **refrigerator** when the purpose is to remove $Q_C$ from the cold side and a **heat pump** when the purpose is to deliver $Q_H$ to the hot side. [](#fig-heat-pump-house) shows an air-source heat pump heating a house, with $Q_C$ taken from the outdoor air and $W_{\mathrm{in}}$ from the electrical grid.

:::{figure} ../../assets/schematics/heat-pump-house.svg
:label: fig-heat-pump-house
:alt: an air-source heat pump with an outdoor unit, refrigerant lines, and an indoor condenser heating a house
:width: 100%

**An air-source heat pump heating a house.** The outdoor unit takes heat $Q_C$ from the outdoor air and work $W$ from the grid, and the indoor condenser delivers heat $Q_H$ to the rooms. The heat taken from the outdoor air is blue, work is gold, the heat delivered is red, and the refrigerant lines are green.
:::

## Coefficient of performance

The performance of these devices is measured by the ratio of the useful heat to the work input, the **coefficient of performance** (COP):

$$
\begin{aligned}
\mathrm{COP}_{\mathrm{R}} &= \frac{Q_C}{W_{\mathrm{in}}}, \\
\mathrm{COP}_{\mathrm{HP}} &= \frac{Q_H}{W_{\mathrm{in}}} = \mathrm{COP}_{\mathrm{R}} + 1 ,
\end{aligned}
$$ (eq-cop)

for a refrigerator and a heat pump respectively, where the second form of $\mathrm{COP}_{\mathrm{HP}}$ follows from Eq. [](#eq-heat-pump-first-law). A COP is not an efficiency and is usually larger than one. The work does not become the heat delivered; it moves heat that was already present at a lower temperature. An electric resistance heater turns each joule of electrical work into one joule of heat: its COP is exactly one.

## The Carnot COP

The second law limits the COP. Over one cycle the device's own entropy does not change, the cold body loses entropy $Q_C/T_C$, and the hot body gains $Q_H/T_H$. The entropy generated per cycle is

$$
S_{\mathrm{gen}} = \frac{Q_H}{T_H} - \frac{Q_C}{T_C} \geq 0 ,
$$ (eq-heat-pump-sgen)

which gives $Q_C/Q_H \leq T_C/T_H$. With $W_{\mathrm{in}} = Q_H - Q_C$, the heat pump COP is $Q_H/(Q_H - Q_C) = 1/(1 - Q_C/Q_H)$, and the bound on $Q_C/Q_H$ gives

$$
\begin{aligned}
\mathrm{COP}_{\mathrm{HP}} &\leq \frac{T_H}{T_H - T_C}, \\
\mathrm{COP}_{\mathrm{R}} &\leq \frac{T_C}{T_H - T_C} .
\end{aligned}
$$ (eq-carnot-cop)

These are the **Carnot COPs**, reached only by a reversible device such as the reversed Carnot cycle. The heat pump limit is the reciprocal of the Carnot efficiency, $1/\eta_{\mathrm{Carnot}}$. The engine that turns heat at $T_H$ into work most efficiently also turns work back into heat at $T_H$ most efficiently, by drawing on the cold reservoir.

The Carnot COP depends on the temperature lift, $T_H - T_C$, and grows without bound as the lift shrinks. For heating a house, the heat is delivered to water circulating through the floors or radiators, and the cold side is the outdoor air or the ground. The table lists Eq. [](#eq-carnot-cop) for several cases:

| Heat source | Heat delivered to | $T_C$ (K) | $T_H$ (K) | $\mathrm{COP}_{\mathrm{HP,\,Carnot}}$ |
| --- | --- | --- | --- | --- |
| ground at 10 °C | floor heating at 35 °C | 283.15 | 308.15 | 12.3 |
| outdoor air at 0 °C | floor heating at 35 °C | 273.15 | 308.15 | 8.80 |
| outdoor air at −10 °C | floor heating at 35 °C | 263.15 | 308.15 | 6.85 |
| outdoor air at 0 °C | radiators at 55 °C | 273.15 | 328.15 | 5.97 |

Solving Eq. [](#eq-heat-pump-sgen) for $Q_C$ and substituting into $W_{\mathrm{in}} = Q_H - Q_C$ gives the work of any heat pump,

$$
W_{\mathrm{in}} = Q_H\left(1 - \frac{T_C}{T_H}\right) + T_C S_{\mathrm{gen}} .
$$ (eq-heat-pump-lost-work)

The first term is the least work that can deliver $Q_H$ at $T_H$ when the surroundings are at $T_C$. It equals the exergy of the heat delivered, Eq. [](#eq-heat-work-equivalent), and the second term is the lost work.

## Second-law efficiency of a heat pump

A heat pump consumes work. Its second-law efficiency is Eq. [](#eq-second-law-efficiency), the minimum work over the actual work. With $W_{\mathrm{min}} = Q_H/\mathrm{COP}_{\mathrm{HP,\,Carnot}}$ and $W_{\mathrm{actual}} = Q_H/\mathrm{COP}_{\mathrm{HP}}$,

$$
\eta_{\mathrm{II}} = \frac{W_{\mathrm{min}}}{W_{\mathrm{actual}}} = \frac{\mathrm{COP}_{\mathrm{HP}}}{\mathrm{COP}_{\mathrm{HP,\,Carnot}}} .
$$ (eq-heat-pump-eta2)

The temperatures in the Carnot COP are those of the heat source and the heat sink, here the outdoor air and the water being heated, not the temperatures inside the device. An electric resistance heater delivering heat at 35 °C on a 0 °C day has $\eta_{\mathrm{II}} = 1/8.80 = 0.11$: it uses nine times the work that a reversible heat pump would need.

## Steady-flow devices

The parts of a real heat pump are devices that a fluid flows through: a compressor, heat exchangers, and a valve ([](#fig-steady-flow-devices)). Each runs at steady state, with fluid entering in one state and leaving in another. The first law must be written for this open system [@cengel, chaps. 5 and 11].

Consider a device at steady state with fluid entering at state 1 and leaving at state 2. While a mass $m$ passes through, the device absorbs heat $Q$ and does shaft work $W_s$, for example through a rotating shaft. The fluid behind the mass $m$ pushes it in at pressure $P_1$, doing work $P_1 V_1 = m P_1 v_1$ on it, where $v$ is the specific volume, the volume per unit mass. The mass in turn pushes the fluid ahead of it out at pressure $P_2$, doing work $m P_2 v_2$. These terms are called **flow work**. The device itself does not change at steady state. The energy balance for the mass $m$, neglecting changes in kinetic and potential energy, is $m(u_2 - u_1) = Q - W_s + m P_1 v_1 - m P_2 v_2$, where $u$ is the specific internal energy. With the specific enthalpy $h = u + Pv$ and dividing by $m$,

$$
q - w_s = h_2 - h_1 ,
$$ (eq-steady-flow)

where $q = Q/m$ and $w_s = W_s/m$ are the heat and shaft work per unit mass. The enthalpy of the [first law page](../entropy/first-law.md#enthalpy) appears because it includes the flow work. The entropy balance per unit mass is $s_2 - s_1 = \int \delta q/T + s_{\mathrm{gen}}$, where $s$ is the specific entropy. For an adiabatic device, this becomes

$$
s_{\mathrm{gen}} = s_2 - s_1 \geq 0 .
$$ (eq-steady-flow-entropy)

A real compressor is adiabatic but irreversible. It needs more work than a reversible, isentropic one between the same two pressures. Its **isentropic efficiency** is

$$
\eta_s = \frac{h_{2s} - h_1}{h_2 - h_1} ,
$$ (eq-isentropic-efficiency)

where $h_{2s}$ is the outlet enthalpy of an isentropic compressor, at the outlet pressure and the inlet entropy $s_1$, and $h_2$ is the actual outlet enthalpy. For a turbine, which produces work, the isentropic efficiency is defined the other way up, as the actual work over the isentropic work.

:::{figure} ../../assets/schematics/steady-flow-devices.svg
:label: fig-steady-flow-devices
:alt: control volumes around a compressor, a turbine, a heat exchanger, and a throttling valve, with the inlet and outlet enthalpies
:width: 100%

**Four steady-flow devices.** A compressor, a turbine, a heat exchanger, and a throttling valve are each drawn inside a dashed control volume, with the fluid entering at state 1 and leaving at state 2. Each panel gives the energy balance of its device per unit mass of fluid. The fluid is green, work is gold, and heat is red.
:::

## The vapor-compression cycle

[](#fig-vapor-compression-loop) shows the four parts of a vapor-compression heat pump. A refrigerant circulates through them in a closed loop.

:::{figure} ../../assets/schematics/vapor-compression-parts.svg
:label: fig-vapor-compression-loop
:alt: vapor-compression heat pump with evaporator, compressor, condenser, and expansion valve, with the refrigerant shaded by phase
:width: 100%

**The vapor-compression loop.** The refrigerant absorbs heat $Q_C$ in the evaporator, takes in work $W_{\mathrm{in}}$ in the compressor, rejects heat $Q_H$ in the condenser, and returns to the evaporator through the expansion valve, and the numbers 1 to 4 mark the four states of the cycle. The refrigerant is shaded by phase, from dark green for liquid, through the liquid-vapor mixture, to light green for vapor. The heat taken in is blue, work is gold, and the heat rejected is red.
:::

1. **Evaporator, 4 to 1.** A cold mixture of liquid and vapor at low pressure boils as it absorbs heat from the outdoor air or the ground, and leaves as saturated vapor. Eq. [](#eq-steady-flow) with no work gives $q_C = h_1 - h_4$.
2. **Compressor, 1 to 2.** The vapor is compressed to high pressure, which raises its temperature above that of the space being heated. With no heat exchanged, $w_{\mathrm{in}} = h_2 - h_1$.
3. **Condenser, 2 to 3.** The hot vapor cools and condenses at high pressure, rejecting heat to the water being heated, and leaves as saturated liquid. The heat delivered is $q_H = h_2 - h_3$.
4. **Expansion valve, 3 to 4.** The liquid passes through a narrow restriction into the low-pressure side. Some of it boils, which cools the mixture to the evaporator temperature. No work is done and no heat is exchanged, and Eq. [](#eq-steady-flow) gives $h_4 = h_3$: throttling conserves enthalpy.

The COP of the cycle is

$$
\mathrm{COP}_{\mathrm{HP}} = \frac{q_H}{w_{\mathrm{in}}} = \frac{h_2 - h_3}{h_2 - h_1} .
$$ (eq-vapor-compression-cop)

A boiling or condensing fluid suits a heat pump for two reasons. By the phase rule, two phases of a pure substance have one degree of freedom, as shown on the [phase equilibria page](phase-equilibria.md#the-phase-rule). Setting the pressure in the evaporator or the condenser sets the temperature at which the refrigerant absorbs or rejects heat. Heat is then exchanged at constant temperature, as in the Carnot cycle. The latent heat is also large, which keeps the flow of refrigerant small. The cycle departs from the reversed Carnot cycle in two places. The valve replaces an expansion that could have delivered some work back. The compressor also delivers vapor hotter than the condensing temperature, which must be cooled before it condenses.

### Worked example with R-134a

A heat pump delivers heat to water at 35 °C from outdoor air at 0 °C. Heat only flows across a temperature difference, so the refrigerant must be colder than the air in the evaporator and hotter than the water in the condenser. Take the refrigerant to evaporate at −10 °C and condense at 45 °C, 10 K beyond each reservoir, and take the compressor to have an isentropic efficiency of 0.75. These are assumed values for the example. The refrigerant is R-134a (1,1,1,2-tetrafluoroethane), with properties from the NIST reference data [@lemmonfluid]. The tabulated $h$ and $s$ are measured from an arbitrary reference state. Only their differences enter the analysis.

**State 1**, saturated vapor at −10 °C: $P_1 = 2.006$ bar, $h_1 = 392.67$ kJ/kg, $s_1 = 1.7334$ kJ/(kg K).

**State 2**, after compression to the saturation pressure at 45 °C, $P_2 = 11.60$ bar. An isentropic compressor would leave the vapor at $s_{2s} = s_1$, which the NIST table at 11.60 bar places at 51.7 °C with $h_{2s} = 429.27$ kJ/kg. The isentropic work is $429.27 - 392.67 = 36.60$ kJ/kg. From Eq. [](#eq-isentropic-efficiency) the actual work is $36.60/0.75 = 48.80$ kJ/kg, and $h_2 = 392.67 + 48.80 = 441.47$ kJ/kg. At 11.60 bar this enthalpy corresponds to 62.7 °C and $s_2 = 1.7703$ kJ/(kg K).

**State 3**, saturated liquid at 45 °C: $h_3 = 263.94$ kJ/kg, $s_3 = 1.2139$ kJ/(kg K).

**State 4**, after the valve, at −10 °C with $h_4 = h_3 = 263.94$ kJ/kg. Saturated liquid and vapor at −10 °C have $h_f = 186.70$ and $h_g = 392.67$ kJ/kg. The vapor fraction, or **quality**, is $x_4 = (h_4 - h_f)/(h_g - h_f) = 77.24/205.97 = 0.375$: 37.5% of the liquid flashes to vapor in the valve. With $s_f = 0.9506$ and $s_g = 1.7334$ kJ/(kg K), $s_4 = 0.9506 + 0.375(0.7828) = 1.2442$ kJ/(kg K).

Per kilogram of refrigerant, the heat absorbed is $q_C = 392.67 - 263.94 = 128.73$ kJ/kg, the work is $w_{\mathrm{in}} = 48.80$ kJ/kg, and the heat delivered is $q_H = 441.47 - 263.94 = 177.53$ kJ/kg, which equals $q_C + w_{\mathrm{in}}$. The COP is

$$
\mathrm{COP}_{\mathrm{HP}} = \frac{177.53}{48.80} = 3.64 .
$$

The heat pump delivers 3.64 J of heat for each joule of work. The Carnot COP between the outdoor air and the water is 8.80. Eq. [](#eq-heat-pump-eta2) gives $\eta_{\mathrm{II}} = 3.64/8.80 = 0.41$. With an isentropic compressor the work would be 36.60 kJ/kg and the COP 4.52, still below the Carnot COP of 5.78 between the refrigerant temperatures, $318.15/55$, because of the valve and the hot vapor leaving the compressor. [](#fig-vapor-compression-cycle) shows the cycle on T-s and P-h diagrams.

:::{figure} ../../assets/figures/vapor-compression-cycle.svg
:label: fig-vapor-compression-cycle
:alt: vapor-compression cycle of R-134a on temperature-entropy and pressure-enthalpy diagrams
:width: 100%

**The R-134a heat pump cycle of the worked example.** Panel (a) shows the cycle on a T-s diagram, with the outdoor air and house temperatures dotted and the isentropic compressor outlet state 2s marked. Panel (b) shows the same cycle on a P-h diagram. In both panels, evaporation is blue, compression is gold, cooling and condensation are red, throttling is dashed, and the gray curve is the saturation dome from NIST data [@lemmonfluid].
:::

On the P-h diagram, each device is a straight line. The evaporator and condenser are horizontal lines at constant pressure, the valve is a vertical line at constant enthalpy, and the lengths of the lines along the enthalpy axis are $q_C$, $q_H$, and $w_{\mathrm{in}}$. Engineers use this diagram to read a cycle off at a glance.

### Lost work by device

The lost work in each device follows from its entropy generation and Eq. [](#eq-lost-work), with the outdoor air at $T_0 = 273.15$ K as the surroundings. In the compressor and the valve, which are adiabatic, Eq. [](#eq-steady-flow-entropy) gives $s_{\mathrm{gen}}$ directly. In the condenser the refrigerant loses entropy $s_2 - s_3$ and the water at 308.15 K gains $q_H/308.15$; in the evaporator the refrigerant gains $s_1 - s_4$ and the air at 273.15 K loses $q_C/273.15$.

| Device | $s_{\mathrm{gen}}$ (kJ/(kg K)) | Lost work $T_0 s_{\mathrm{gen}}$ (kJ/kg) | Share of $w_{\mathrm{in}}$ |
| --- | --- | --- | --- |
| Compressor: $s_2 - s_1$ | 0.0370 | 10.09 | 21% |
| Valve: $s_4 - s_3$ | 0.0302 | 8.26 | 17% |
| Condenser: $(s_3 - s_2) + 177.53/308.15$ | 0.0198 | 5.40 | 11% |
| Evaporator: $(s_1 - s_4) - 128.73/273.15$ | 0.0179 | 4.89 | 10% |
| Total lost work | | 28.64 | 59% |
| Minimum work: $q_H(1 - 273.15/308.15)$ | | 20.16 | 41% |
| Work input | | 48.80 | 100% |

The minimum work plus the lost work in each device adds up to the work input, Eq. [](#eq-heat-pump-lost-work), and the minimum work is 41% of it, the second-law efficiency. The compressor loses the most, followed by the throttling valve, and the finite temperature differences in the two heat exchangers account for the rest. A better compressor, an expander in place of the valve, or larger heat exchangers would each raise the COP at a cost in equipment.

:::{anywidget} ../../widgets/heat-pump.js
:::

### Ground-source heat pumps and cold weather

The same calculation with the evaporating temperature 10 K below other heat sources, and the condenser unchanged, gives the table below. The NIST data for each case come from the same tables [@lemmonfluid].

| Heat source | Evaporating at | Pressure ratio | $\mathrm{COP}_{\mathrm{HP}}$ | $\mathrm{COP}_{\mathrm{HP,\,Carnot}}$ | $\eta_{\mathrm{II}}$ |
| --- | --- | --- | --- | --- | --- |
| ground at 10 °C | 0 °C | 3.96 | 4.53 | 12.3 | 0.37 |
| outdoor air at 0 °C | −10 °C | 5.78 | 3.64 | 8.80 | 0.41 |
| outdoor air at −10 °C | −20 °C | 8.74 | 3.03 | 6.85 | 0.44 |

The COP falls as the outdoor air gets colder, because the compressor must lift the refrigerant through a larger pressure ratio. The heat pump delivers the least heat per unit of work on the coldest days, when the building needs the most heat. The ground a few meters down stays near the annual mean air temperature all year. A ground-source heat pump, which circulates a fluid through a closed loop in boreholes or trenches in this ground ([](#fig-ground-source-loop)), has the highest COP of the three. Its second-law efficiency is the lowest, because the fixed 10 K differences in the heat exchangers are a larger fraction of its smaller temperature lift.

:::{figure} ../../assets/schematics/ground-source-loop.svg
:label: fig-ground-source-loop
:alt: a ground-source heat pump with a closed loop in two vertical boreholes beneath a house
:width: 100%

**A ground-source heat pump.** A fluid circulates in a closed loop through vertical boreholes and takes heat $Q_C$ from the ground, which stays near the annual mean air temperature all year. The heat pump uses work $W$ to deliver heat $Q_H$ to the house. The loop fluid and the heat from the ground are blue, work is gold, and the heat delivered is red.
:::

The COP also sets the fuel saved. If the electricity comes from a natural gas power plant that converts 50% of the fuel's heat of combustion into electricity, a heat pump with a COP of 3.64 delivers $0.50 \times 3.64 = 1.8$ J of heat per joule of fuel, against at most 1 J for a gas furnace. Both numbers are assumed for the comparison.

## Refrigerant choice

The same cycle with propane (R-290) in place of R-134a, evaporating at −10 °C and condensing at 45 °C with the same compressor efficiency, gives a COP of 3.59, almost the same [@lemmonfluid]. The COP depends mainly on the temperatures, as Eq. [](#eq-carnot-cop) suggests. A refrigerant is chosen for other properties. Its vapor pressure should stay above atmospheric pressure in the evaporator, which keeps air from leaking in, and not be so high in the condenser that the equipment becomes heavy. Its critical temperature should lie well above the condensing temperature. It should be stable, have a large latent heat, and be safe to handle, and it should do little harm to the atmosphere when it leaks.

The last requirement has changed the refrigerants in use twice. Chlorofluorocarbons such as R-12 destroy stratospheric ozone and were phased out under the Montreal Protocol of 1987. Their main replacements, hydrofluorocarbons (HFCs) such as R-134a and R-410A, a blend of R-32 and R-125, contain no chlorine and spare the ozone layer. HFCs are strong greenhouse gases, and the Kigali Amendment of 2016 commits countries to phase them down. The table compares common refrigerants by their normal boiling point (at 1 atm), critical temperature, global warming potential (GWP) over 100 years relative to {chem}`CO2`, and safety class, where A means lower toxicity and B higher toxicity, and 1, 2L, and 3 mean no flame spread, lower flammability, and higher flammability [@forster2007; @ashrae34].

| Refrigerant | Normal boiling point (°C) | Critical temperature (°C) | GWP (100 years) | Safety class |
| --- | --- | --- | --- | --- |
| R-134a, {chem}`CH2FCF3` | −26.1 | 101.1 | 1430 | A1 |
| R-32, {chem}`CH2F2` | −51.7 | 78.1 | 675 | A2L |
| R-290, propane | −42.1 | 96.7 | about 3 | A3 |
| R-717, ammonia | −33.3 | 132.3 | 0 | B2L |
| R-744, {chem}`CO2` | sublimes at −78.5 | 31.0 | 1 | A1 |

{chem}`CO2` has the lowest GWP of the nonflammable options, but its critical temperature of 31.0 °C lies below the temperature at which a heat pump must reject heat. A {chem}`CO2` heat pump cannot condense its refrigerant. It cools the supercritical gas instead, over a range of temperatures, in a device called a gas cooler. The cycle is called transcritical. A gas whose temperature falls as it gives up heat matches water being heated from cold to hot, which suits {chem}`CO2` heat pumps to water heating. The [geothermal page](geothermal.md#binary-plants) finds the same matching problem in the heat exchanger of a binary plant.

% TODO (Colin): check the refrigerant table (boiling and critical temperatures, GWP of propane, safety classes).
