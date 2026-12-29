# Geothermal Power

A geothermal power plant converts the heat of hot water and steam drawn from underground into electricity. It burns no fuel and, unlike wind and solar power, it delivers steady output day and night. Its heat source is also cool by the standards of power generation, between about 100 and 350 °C, and the [Carnot cycle page](carnot-cycle.md#carnot-efficiencies-of-real-heat-sources) showed that even a reversible engine converts only 20 to 50% of heat at these temperatures into work. This page describes geothermal resources and the three main types of plant, introduces the Rankine cycle, and derives the limit that applies when the heat source is a stream of hot water that cools as it gives up its heat. It then evaluates a flash plant and the heat exchanger of a binary plant by their second-law efficiencies.

## Earth's heat

Heat flows out of Earth's interior at a total rate of about 44 to 47 TW [@doi.org/10.1029/93RG01249; @doi.org/10.5194/se-1-5-2010]. It comes partly from the decay of radioactive isotopes of uranium, thorium, and potassium in the crust and mantle, and partly from heat left over from Earth's formation. Spread over Earth's surface area of $5.10 \times 10^{14}$ m$^2$, 47 TW is an average flux of $47 \times 10^{12}/5.10 \times 10^{14} = 0.092$ W/m$^2$. The total is about 2.4 times the world's primary energy use of 620 EJ per year, or $620 \times 10^{18}\ \text{J}/(3.156 \times 10^7\ \text{s}) = 19.6$ TW, from the [minimum work page](../entropy/minimum-work.md#scale), but it is far too diffuse to collect over most of the surface.

Temperature rises with depth, typically by 25 to 30 °C per km in continental crust [@doi.org/10.1016/C2014-0-02885-7]. Geothermal power plants use places where the heat is concentrated near the surface, mostly near plate boundaries and volcanic regions. There, water circulating through permeable rock is heated by hot rock or magma at depth and trapped beneath an impermeable cap rock, forming a **hydrothermal reservoir** ([](#fig-hydrothermal-reservoir)) at temperatures of about 150 to 350 °C and depths of 1 to 3 km [@doi.org/10.1016/C2014-0-02885-7]. Wells bring the hot fluid to the surface. A plant mines heat stored in the rock faster than the conductive flux replaces it, and a reservoir is managed by returning the cooled fluid underground.

:::{figure} ../../assets/schematics/hydrothermal-reservoir.svg
:label: fig-hydrothermal-reservoir
:alt: a geothermal field in cross-section with hot rock at depth, a permeable reservoir under an impermeable cap rock, recharge along faults, and production and injection wells
:width: 100%

**A hydrothermal reservoir.** Rain soaks into the ground and recharges the reservoir along faults, and the water is heated by hot rock beneath an impermeable cap rock. A production well brings the hot water up to the power plant, and an injection well returns it to the reservoir. The recharge is shown by blue arrows, the production well is red, and the injection well is purple.
:::

## Types of geothermal plant

[](#fig-geothermal-plants) shows the three main designs [@doi.org/10.1016/C2014-0-02885-7].

:::{figure} ../../assets/figures/geothermal-plants.svg
:label: fig-geothermal-plants
:alt: schematics of dry steam, single flash, and binary geothermal power plants
:width: 100%

**Three types of geothermal power plant.** Panel (a) is a dry-steam plant, in which steam from the well drives the turbine directly and the condensate is reinjected. Panel (b) is a single-flash plant, in which hot liquid brine partly boils, a separator sends the steam to the turbine, and the separated brine and the condensate are reinjected. Panel (c) is a binary plant, in which the brine heats a separate working fluid in a heat exchanger, and the working fluid runs a closed cycle through a turbine, a condenser, and a pump. Steam is gold, condensate is blue, brine is red, and the working fluid is green.
:::

- **Dry steam plants** use reservoirs that produce steam with little liquid. The steam is piped from the wells to the turbine. Such reservoirs are rare. The Larderello field in Italy, where geothermal steam first generated electricity in 1904, and The Geysers in California are the main examples [@doi.org/10.1016/C2014-0-02885-7].
- **Flash plants** use the more common reservoirs that hold hot liquid water under pressure. As the liquid rises in the well and its pressure falls below the vapor pressure, part of it boils, or **flashes**, to steam. A separator at the surface sends the steam to the turbine and the remaining liquid, the separated brine, back underground.
- **Binary plants** use moderate-temperature resources, below about 150 °C, where flashing would yield little steam. The brine passes through a heat exchanger and boils a second working fluid with a lower boiling point, such as isobutane or isopentane, which drives the turbine in a closed loop. The brine never reaches the turbine and is reinjected.

In all three types the spent fluid is returned to the reservoir through injection wells. Reinjection maintains the reservoir pressure and disposes of the dissolved minerals and gases that the fluid carries.

## The Rankine cycle

The working fluid of a binary plant runs the **Rankine cycle**, the cycle of nearly every steam power plant. It is the vapor-compression cycle of the [heat pumps page](heat-pumps.md#the-vapor-compression-cycle) run the other way, with a pump in place of the valve:

1. A **pump** raises the pressure of the liquid working fluid.
2. A **boiler**, here the heat exchanger with the brine, heats the liquid at high pressure until it boils and leaves as vapor.
3. A **turbine** expands the vapor to low pressure and delivers work.
4. A **condenser** rejects heat to the surroundings and condenses the vapor back to liquid at low pressure.

Each device follows the steady-flow energy balance, Eq. [](#eq-steady-flow). The thermal efficiency is the net work over the heat absorbed, $\eta = (w_{\mathrm{turbine}} - w_{\mathrm{pump}})/q_{\mathrm{in}}$. The pump work is small, because a liquid has a small specific volume. For a reversible adiabatic pump, $\dd h = T\,\dd s + v\,\dd P = v\,\dd P$, and the work is $w_{\mathrm{pump}} = \int v\,\dd P \approx v\Delta P$. Raising the pressure of water, with $v = 0.001$ m$^3$/kg, by 20 bar takes $(0.001)(2 \times 10^6) = 2$ kJ/kg, against hundreds of kJ/kg delivered by the turbine. Condensing the fluid before compressing it avoids the large compression work of a gas cycle, which the [irreversibility page](irreversibility.md#friction) showed makes a cycle sensitive to friction. A flash plant runs an open version of the same cycle, with the reservoir as the boiler and reinjection in place of the pump.

## The finite-source limit

A geothermal plant does not draw its heat from a reservoir at fixed temperature. Each kilogram of brine arrives hot and cools as it gives up heat, and the heat it supplies last is available only at a low temperature. The Carnot limit at the inlet temperature overestimates the work that the brine can provide.

Consider a mass $m$ of brine at temperature $T_b$ with constant specific heat capacity $c$, in surroundings at $T_0$. As the brine cools by $\dd T$ it releases heat $\delta Q = -mc\,\dd T$ at temperature $T$, and a reversible engine running between $T$ and $T_0$ can turn this heat into work $\delta W = \delta Q(1 - T_0/T)$. Cooling the brine all the way to $T_0$ gives the maximum work

$$
\begin{aligned}
W_{\mathrm{max}} &= \int_{T_0}^{T_b} mc\left(1 - \frac{T_0}{T}\right)\dd T \\
&= mc\left[(T_b - T_0) - T_0\ln\!\left(\frac{T_b}{T_0}\right)\right],
\end{aligned}
$$ (eq-finite-source)

from heat $Q = mc(T_b - T_0)$. The maximum fraction of the heat that can become work is

$$
\frac{W_{\mathrm{max}}}{Q} = 1 - \frac{T_0\ln(T_b/T_0)}{T_b - T_0} .
$$ (eq-finite-source-ratio)

The second term is $T_0/\bar{T}$, where $\bar{T} = (T_b - T_0)/\ln(T_b/T_0)$ is the logarithmic mean of $T_b$ and $T_0$. The brine behaves like a reservoir at its mean temperature, not at its inlet temperature.

### Exergy of a flowing stream

The same limit follows for any stream from the energy and entropy balances of a steady-flow device, without assuming a constant heat capacity. Suppose a stream enters a device with specific enthalpy $h$ and specific entropy $s$ and leaves at the dead state, in equilibrium with the surroundings, with $h_0$ and $s_0$. The device exchanges heat $q$ only with the surroundings at $T_0$ and delivers work $w$. Eq. [](#eq-steady-flow) gives $q - w = h_0 - h$, and the entropy balance gives $s_0 - s = q/T_0 + s_{\mathrm{gen}}$. Eliminating $q$,

$$
\begin{aligned}
w &= (h - h_0) - T_0(s - s_0) - T_0 s_{\mathrm{gen}} \\
&\leq (h - h_0) - T_0(s - s_0) \equiv e .
\end{aligned}
$$ (eq-flow-exergy)

The quantity $e$ is the **flow exergy** of the stream, the most work it can deliver as it comes to equilibrium with the surroundings, neglecting its kinetic and potential energy and any difference in composition from the surroundings. For a liquid with constant $c$, $h - h_0 = c(T - T_0)$ and $s - s_0 = c\ln(T/T_0)$, and Eq. [](#eq-flow-exergy) reduces to Eq. [](#eq-finite-source) per unit mass.

For water at 150 °C, with the dead state at $T_0 = 25$ °C, the NIST data give $h - h_0 = 632.18 - 104.83 = 527.35$ kJ/kg and $s - s_0 = 1.8418 - 0.3672 = 1.4746$ kJ/(kg K) [@lemmonfluid]. The flow exergy is

$$
\begin{aligned}
e &= 527.35 - (298.15)(1.4746) \\
&= 527.35 - 439.65 = 87.7\ \text{kJ/kg},
\end{aligned}
$$

which is 16.6% of the heat released in cooling to 25 °C. A reversible engine that received all of the heat at 150 °C could convert 29.5% of it, almost twice as much. [](#fig-finite-source) compares the two limits across the range of geothermal temperatures.

:::{figure} ../../assets/figures/finite-source.svg
:label: fig-finite-source
:alt: Carnot efficiency and the finite-source limit against brine temperature
:width: 70%

**The finite-source limit.** The plot shows the largest fraction of the heat released by brine, as it cools to 25 °C, that can be turned into work, against the brine inlet temperature. The red curve is the Carnot efficiency at the brine inlet temperature. The blue curve is the flow exergy of the brine divided by the heat it releases, from NIST water data, and the blue dashed curve is Eq. [](#eq-finite-source-ratio) with a constant heat capacity.
:::

### Second-law efficiency of a geothermal plant

A geothermal plant produces work, and its second-law efficiency is the work it delivers per unit mass of geofluid over the flow exergy of the geofluid as it leaves the well,

$$
\eta_{\mathrm{II}} = \frac{w_{\mathrm{net}}}{e} ,
$$ (eq-geothermal-eta2)

Eq. [](#eq-second-law-efficiency-produce) with $W_{\mathrm{max}} = e$. In the geothermal literature this ratio is called the **utilization efficiency** [@doi.org/10.1016/C2014-0-02885-7]. Using the flow exergy instead of the Carnot work credits the plant only with the work that the cooling brine could provide.

## A single-flash plant

[](#fig-geothermal-flash-plant) shows a single-flash plant with its wells and reservoir.

:::{figure} ../../assets/schematics/geothermal-flash-plant.svg
:label: fig-geothermal-flash-plant
:alt: a single-flash geothermal plant with production well, separator, turbine and generator, condenser, cooling tower, and injection well above the reservoir
:width: 100%

**A single-flash plant.** Hot brine flashes, or partly boils, as it rises in the production well. The separator sends the steam to the turbine and generator, the condenser rejects heat to cooling water from the cooling tower, and the separated brine and the condensate return down the injection well. Brine is red, steam is gold, cooling water is blue, and the injection well is purple.
:::

Take a reservoir whose fluid reaches the surface as saturated liquid at 250 °C. The separator runs at 150 °C, the condenser at 50 °C, and the turbine has an isentropic efficiency of 0.85. These are assumed values for the example, and the states are numbered as in [](#fig-flash-plant)a. All properties are from the NIST water data [@lemmonfluid].

**State 1**, saturated liquid at 250 °C: $h_1 = 1085.77$ kJ/kg, $s_1 = 2.7935$ kJ/(kg K).

**State 2**, after flashing to the separator pressure, the saturation pressure at 150 °C, 4.76 bar. Flashing is a throttling process, and $h_2 = h_1$. At 150 °C, saturated liquid and vapor have $h_f = 632.18$ and $h_g = 2745.93$ kJ/kg, and the steam fraction is

$$
\begin{aligned}
x_2 &= \frac{h_2 - h_f}{h_g - h_f} = \frac{1085.77 - 632.18}{2745.93 - 632.18} \\
&= \frac{453.59}{2113.75} = 0.2146 .
\end{aligned}
$$

Only 21.5% of the geofluid becomes steam. The separator sends the saturated steam, **state 4**, with $h_4 = 2745.93$ kJ/kg and $s_4 = 6.8371$ kJ/(kg K), to the turbine, and the saturated liquid, **state 3**, back underground.

**State 5**, at the turbine outlet at 50 °C, 0.124 bar. At 50 °C, $h_f = 209.34$ and $h_g = 2591.29$ kJ/kg, and $s_f = 0.7038$ and $s_g = 8.0748$ kJ/(kg K). An isentropic turbine would leave the steam at $s_4$, with quality $(6.8371 - 0.7038)/(8.0748 - 0.7038) = 0.83209$ and enthalpy $209.34 + (0.83209)(2381.95) = 2191.3$ kJ/kg. The isentropic work is $2745.93 - 2191.3 = 554.6$ kJ/kg of steam, and the actual work is $(0.85)(554.6) = 471.4$ kJ/kg of steam, leaving $h_5 = 2274.5$ kJ/kg. The steam condenses to **state 6**, saturated liquid at 50 °C, and is reinjected.

Per kilogram of geofluid from the well, the plant delivers

$$
\begin{aligned}
w &= x_2 (h_4 - h_5) = (0.2146)(471.4) \\
&= 101.2\ \text{kJ/kg}.
\end{aligned}
$$

The flow exergy of the geofluid at state 1, with the dead state at 25 °C, is $e_1 = (1085.77 - 104.83) - (298.15)(2.7935 - 0.3672) = 980.94 - 723.40 = 257.5$ kJ/kg, and Eq. [](#eq-geothermal-eta2) gives $\eta_{\mathrm{II}} = 101.2/257.5 = 0.39$. Measured against the heat released in cooling the geofluid to 25 °C, the plant converts $101.2/980.9 = 10.3\%$. A 50 MW plant of this design needs $50{,}000\ \text{kW}/(101.2\ \text{kJ/kg}) = 494$ kg of geofluid per second.

:::{figure} ../../assets/figures/flash-plant.svg
:label: fig-flash-plant
:alt: single-flash plant on a temperature-entropy diagram, and work against separator temperature
:width: 100%

**A single-flash plant from a 250 °C resource.** Panel (a) follows the geofluid on the T-s diagram of water. It flashes from the reservoir liquid at state 1 to the liquid-vapor mixture at state 2, which separates into brine at state 3 and steam at state 4, and the steam expands in the turbine to state 5 and condenses to state 6. Flashing is the red dashed line, the turbine expansion is gold, condensation is blue, and the gray curve is the saturation dome. Panel (b) shows the work per kilogram of geofluid against the separator temperature. The gray dashed curve is for an isentropic turbine and the red curve is for a turbine efficiency of 0.85, with the maxima marked, and the dotted line is the mean of the resource and condenser temperatures.
:::

### Choosing the separator temperature

The separator temperature trades the amount of steam against the work each kilogram of steam can do. A lower separator temperature flashes more of the geofluid to steam, but the steam starts its expansion at a lower temperature and pressure. [](#fig-flash-plant)b repeats the calculation for separator temperatures from 60 to 240 °C. The work peaks at a separator temperature of 147 °C, close to the mean of the resource and condenser temperatures, 150 °C, and the peak is flat: separator temperatures between 130 and 170 °C all give within 5% of the maximum.

### Exergy balance of the plant

The exergy entering the plant leaves in five ways, each computed per kilogram of geofluid with $T_0 = 298.15$ K. The separated brine carries away the flow exergy of saturated liquid at 150 °C, 87.7 kJ/kg, on 78.5% of the flow. Flashing generates entropy $s_2 - s_1$, with $s_2 = s_f + x_2(s_g - s_f) = 2.9137$ kJ/(kg K) at 150 °C. The turbine generates entropy $s_5 - s_4$ on the steam fraction, with $s_5 = 7.0945$ kJ/(kg K) from the quality at state 5, 0.8670. The steam leaving the turbine still holds flow exergy, $(2274.5 - 104.83) - (298.15)(7.0945 - 0.3672) = 163.9$ kJ/kg of steam, and the condenser and cooling tower reject it to the surroundings.

| Destination | Calculation | kJ/kg of geofluid | Share |
| --- | --- | --- | --- |
| Net work | $x_2(h_4 - h_5)$ | 101.2 | 39% |
| Separated brine, reinjected | $(1 - x_2)(87.7)$ | 68.9 | 27% |
| Flashing | $T_0(s_2 - s_1)$ | 35.8 | 14% |
| Condenser and cooling tower | $x_2(163.9)$ | 35.2 | 14% |
| Turbine | $x_2 T_0(s_5 - s_4)$ | 16.5 | 6% |
| Flow exergy of the geofluid | $e_1$ | 257.5 | 100% |

The largest single loss is the hot brine sent back underground. A **double-flash** plant flashes the separated brine a second time at a lower pressure and sends the extra steam to a low-pressure stage of the turbine, and some plants recover heat from the brine with a binary unit [@doi.org/10.1016/C2014-0-02885-7]. The flashing loss is the throttling loss of the [irreversibility page](irreversibility.md#unrestrained-expansion-and-throttling) in another form: the geofluid drops from 39.8 bar to 4.76 bar without doing work.

## Binary plants

The heat exchanger of a binary plant ([](#fig-geothermal-binary-plant)) raises a separate problem. The brine cools as it gives up heat, while a pure working fluid boils at a single temperature. To keep heat flowing from the brine to the working fluid everywhere in the exchanger, the working fluid must stay colder than the brine at every point.

:::{figure} ../../assets/schematics/geothermal-binary-plant.svg
:label: fig-geothermal-binary-plant
:alt: a binary geothermal plant with brine passing through a heat exchanger and a working fluid loop through turbine, air-cooled condenser, and pump
:width: 100%

**A binary plant.** Brine from the production well heats a separate working fluid in the heat exchanger and returns down the injection well. The working fluid runs a closed loop through the turbine, an air-cooled condenser, and a pump, and the turbine drives a generator. Brine is red, the working fluid is green, the injection well is purple, and work $W$ is gold.
:::

Consider brine that enters a binary plant at 150 °C and is reinjected at 70 °C. From the NIST data, it gives up $q = 339.1$ kJ/kg and its flow exergy falls from 87.7 to 13.0 kJ/kg, a drop of 74.8 kJ/kg [@lemmonfluid]. [](#fig-binary-hx) compares two working fluids that each stay at least 5 K colder than the brine.

:::{figure} ../../assets/figures/binary-heat-exchanger.svg
:label: fig-binary-hx
:alt: temperature against heat transferred in the heat exchanger of a binary plant
:width: 70%

**Temperature profiles in a binary plant heat exchanger.** The plot shows temperature against the heat transferred per kilogram of brine, for the brine and for two working fluids. The brine, in red, cools from 150 °C to 70 °C. One working fluid, in blue, boils at a single temperature of 65 °C, and the other, in green, is heated from 65 °C to 145 °C with the same heat capacity as the brine. The shaded gaps are the temperature differences across which heat flows.
:::

A working fluid that absorbs all of the heat while boiling at 65 °C receives exergy $q(1 - T_0/T) = (339.1)(1 - 298.15/338.15) = 40.1$ kJ/kg. The heat exchanger destroys the remaining 34.6 kJ/kg, almost half of the exergy the brine gives up. The entropy balance gives the same number: the brine loses 0.8867 kJ/(kg K) of entropy, the working fluid gains $339.1/338.15 = 1.0028$ kJ/(kg K), and $T_0 s_{\mathrm{gen}} = (298.15)(0.1162) = 34.6$ kJ/kg.

A working fluid whose temperature rises as it absorbs heat, from 65 °C to 145 °C in step with the brine, keeps the temperature difference at 5 K everywhere. Its entropy rises by $c\ln(418.15/338.15) = (4.239)(0.2123) = 0.900$ kJ/(kg K), where $c = 339.1/80 = 4.239$ kJ/(kg K) is the mean heat capacity of the brine over the range, and $T_0 s_{\mathrm{gen}} = (298.15)(0.900 - 0.8867) = 4.0$ kJ/kg. The exchanger now passes on 70.7 of the 74.8 kJ/kg. Real binary cycles approach this by preheating the liquid working fluid before it boils, by running above the critical pressure of the working fluid so that it never boils at a fixed temperature, or by using a mixture whose boiling temperature rises as it evaporates, such as ammonia and water [@doi.org/10.1016/C2014-0-02885-7]. The same matching problem leads to the transcritical {chem}`CO2` heat pumps of the [heat pumps page](heat-pumps.md#refrigerant-choice).

The 13.0 kJ/kg left in the reinjected brine is lost as well. The reinjection temperature is often set by the minerals dissolved in the brine, mainly silica, which precipitate and clog pipes and wells if the brine is cooled too far [@doi.org/10.1016/C2014-0-02885-7].

## Geothermal fluids and {chem}`CO2`

Geothermal fluids carry dissolved gases, mainly {chem}`CO2` and some {chem}`H2S`, which separate from the steam and leave a flash or dry steam plant through the condenser. A geothermal plant therefore emits some {chem}`CO2`, although far less per kilowatt-hour than a fossil-fuel plant. At the Hellisheiði plant in Iceland, the CarbFix project ([](#fig-carbfix)) dissolves the {chem}`CO2` and {chem}`H2S` from the plant in water and injects them into basalt, where most of the {chem}`CO2` reacted to form carbonate minerals within two years [@doi.org/10.1126/science.aad8132]. The project ties this module back to module 1: the same rock formations that store heat can store captured {chem}`CO2`.

:::{figure} ../../assets/schematics/carbfix.svg
:label: fig-carbfix
:alt: CO2 and H2S from a geothermal plant dissolved in water and injected into basalt, with an inset of carbonate minerals growing in the pores
:width: 100%

**{chem}`CO2` storage in basalt.** {chem}`CO2` and {chem}`H2S` from a geothermal plant are dissolved in water and injected into basalt, where they react with the rock and carbonate minerals grow in the pores. The magnified circle shows the minerals forming. The dissolved gases are orange, water is blue, the injected plume is purple, and the carbonate minerals are white.
:::

% TODO (Colin): check the references, the geothermal gradient and reservoir ranges attributed to DiPippo 2016, the 150 °C binary-plant threshold, and the CarbFix summary against Matter 2016.
