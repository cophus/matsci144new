# Binary Phase Diagrams

A phase diagram maps the phases that are stable at each set of conditions. The [phase equilibria page](../heat-engines/phase-equilibria.md#phase-diagrams-of-water-and-co2) drew the diagrams of pure water and {chem}`CO2` in the pressure-temperature plane. A mixture of two components adds composition as a variable. At a fixed pressure, usually 1 atm, its phase diagram is drawn in the temperature-composition plane. This page builds the temperature-composition diagram of the regular solution by sweeping the [two-phase page](two-phase.md) in temperature, finds its critical temperature, and then builds a eutectic diagram from the free energy curves of a solid and a liquid. The same diagrams describe alloys, ceramics, molten salts, and battery electrodes.

## The miscibility gap

The common tangent construction of the previous page applies at each temperature. As the temperature rises, the entropy term $RT[X\ln X + (1 - X)\ln(1 - X)]$ in Eq. [](#eq-regular-gmix) grows while the enthalpy term $\Omega X(1 - X)$ stays fixed. The hump in $\Delta\bar{G}_{\mathrm{mix}}$ shrinks and the two minima move toward each other. Above a critical temperature the curve has a single minimum and the solution mixes at every composition. [](#fig-miscibility-gap)a shows the curves for $\Omega = 11$ kJ/mol at four temperatures.

:::{figure} ../../assets/figures/miscibility-gap.svg
:label: fig-miscibility-gap
:alt: free energy of mixing at four temperatures, and the temperature-composition diagram of a regular solution
:width: 100%

**The miscibility gap of a regular solution with $\Omega = 11$ kJ/mol.** Panel (a) shows the free energy of mixing at four temperatures: $0.6\,T_c$ in blue, $0.8\,T_c$ in green, $T_c$ in gold, and $1.2\,T_c$ in red. Panel (b) shows the temperature-composition phase diagram. The blue curve is the binodal, which encloses the shaded two-phase region, and the gold dashed curve is the spinodal. The red tie line at 500 K passes through the overall composition $X = 0.65$, and the critical point sits at the top of the gap.
:::

Eq. [](#eq-binodal), the condition for the coexisting compositions, can be solved for the temperature instead of the composition:

$$
T_b(X) = \frac{\Omega(1 - 2X)}{R\ln\!\left[(1 - X)/X\right]} ,
$$ (eq-binodal-temperature)

the temperature at which a phase of composition $X$ sits on the boundary of the two-phase region. Plotting $T_b$ against $X$, and against $1 - X$ for the other branch, traces the **miscibility gap** of [](#fig-miscibility-gap)b. The spinodal of Eq. [](#eq-spinodal) can be solved for the temperature in the same way, $T_s(X) = 2\Omega X(1 - X)/R$.

The two curves meet at the top of the gap. Writing $X = 1/2 - \delta$ with $\delta$ small, $1 - 2X = 2\delta$ and $\ln[(1 - X)/X] = \ln[(1/2 + \delta)/(1/2 - \delta)] \approx 4\delta$, which gives $T_b \to \Omega(2\delta)/(4R\delta)$. The spinodal gives the same value at $X = 1/2$, where $X(1 - X) = 1/4$. The **critical temperature** is

$$
T_c = \frac{\Omega}{2R} .
$$ (eq-critical-temperature)

Above $T_c$ the solution is a single phase at every composition. For $\Omega = 11$ kJ/mol, $T_c = 11{,}000/[(2)(8.314)] = 661.5$ K, or 388 °C. A solution separates into two phases at room temperature only if $\Omega > 2R(298.15\ \text{K}) = 4.96$ kJ/mol, the threshold found on the [single-phase page](single-phase.md#the-regular-solution). The critical point of the miscibility gap plays the same role as the critical point of the liquid-vapor line of a pure substance: it marks where two coexisting phases become identical.

### Reading a two-phase region

Inside the gap, a horizontal line at the temperature of interest, a **tie line**, connects the compositions of the two coexisting phases on the binodal. At 500 K, Eq. [](#eq-binodal) with $\Omega = 11$ kJ/mol gives $X_\alpha = 0.116$ and $X_\beta = 0.884$. A sample of overall composition $X = 0.65$ at 500 K is a mixture of these two phases. The lever rule, Eq. [](#eq-lever-rule), gives the fraction of the lithium-rich phase,

$$
f_\beta = \frac{0.65 - 0.116}{0.884 - 0.116} = 0.695 .
$$

The phase rule at fixed pressure is $F = C - \Pi + 1$. In the single-phase region of a binary system, $F = 2$, and the temperature and composition can both be varied. In a two-phase region, $F = 1$: choosing the temperature fixes both phase compositions, which are read off the ends of the tie line.

Electrode materials have phase diagrams of the same kind. The two-phase region of $\mathrm{Li}_X\mathrm{FePO_4}$ narrows as the temperature rises, and heating partly lithiated samples produces a solid solution across the whole composition range at a few hundred degrees Celsius [@doi.org/10.1038/nmat1335; @doi.org/10.1149/1.2164548]. The measured diagram is not symmetric and has more structure than a single regular solution can describe, but its two-phase region at room temperature is the one that produces the voltage plateau of the previous page.

## A eutectic diagram

When the two phases in equilibrium have different free energy curves, such as a solid and a liquid, the construction uses both curves at once [@doi.org/10.1201/9781315119038]. At each temperature the stable state at each composition lies on the **lower convex envelope** of all the curves: wherever a single curve is lowest and curves upward, that phase is stable alone, and wherever a common tangent between two points lies below the curves, the two phases at its ends coexist.

As an example, consider a model system of two components A and B, with the following assumed properties:

- The solids A and B melt at $T_{m,A} = 900$ K and $T_{m,B} = 700$ K, each with an entropy of fusion $\Delta S_m = 10$ J/(mol K).
- In the solid, A and B form a regular solution with $\Omega_s = 13$ kJ/mol, which would have a miscibility gap up to $T_c = 13{,}000/[(2)(8.314)] = 782$ K.
- In the liquid, A and B form an ideal solution.

Measured from the pure solids, the free energy of the solid solution is $\bar{G}_s = \Omega_s x_B(1 - x_B) + RT[x_B\ln x_B + (1 - x_B)\ln(1 - x_B)]$, with $x_B$ the mole fraction of B. Melting pure A at temperature $T$ changes its free energy by $\Delta H_m - T\Delta S_m = \Delta S_m(T_{m,A} - T)$, taking $\Delta H_m$ and $\Delta S_m$ as constant, and the same holds for B. The free energy of the liquid is therefore

$$
\begin{aligned}
\bar{G}_l &= (1 - x_B)\,\Delta S_m(T_{m,A} - T) \\
&+ x_B\,\Delta S_m(T_{m,B} - T) \\
&+ RT\left[x_B\ln x_B + (1 - x_B)\ln(1 - x_B)\right].
\end{aligned}
$$

[](#fig-eutectic)a shows the two curves at 760 K. The liquid is lowest over most of the composition range, but near pure A the solid is lower, and a common tangent from the solid at $x_B = 0.029$ to the liquid at $x_B = 0.221$ marks a two-phase region of solid and liquid. Repeating the construction at every temperature, numerically, gives the phase diagram of [](#fig-eutectic)b.

:::{figure} ../../assets/figures/eutectic-model.svg
:label: fig-eutectic
:alt: free energy curves of a solid and a liquid, and the resulting eutectic phase diagram
:width: 100%

**A model eutectic system.** Panel (a) shows the free energy of the solid solution and of the liquid at 760 K, with the common tangent between the A-rich solid and the liquid. The solid curve is blue, the liquid curve is red, and the common tangent is the gray dashed line. Panel (b) shows the phase diagram, built from the lowest free energy that a phase or a mixture of phases can reach at each temperature. The liquid region is unshaded, the A-rich solid $\alpha$ is blue, the B-rich solid $\beta$ is green, the two-phase regions of liquid with $\alpha$ and with $\beta$ are light blue and light green, and the $\alpha + \beta$ region is gold. The dotted line marks 760 K.
:::

The diagram has the features found in many real binary systems. The **liquidus** lines fall from the melting points of the pure components: adding B to A lowers the temperature at which the liquid can exist, for the same reason that salt lowers the freezing point of water. The **solidus** lines bound the solid solutions $\alpha$ and $\beta$, which dissolve only a few percent of the other component. The **solvus** lines below them bound the $\alpha + \beta$ region, the miscibility gap of the solid. The two liquidus lines meet at the **eutectic point**, at 515 K and $x_B = 0.615$ in this model, where the liquid coexists with both $\alpha$ at $x_B = 0.067$ and $\beta$ at $x_B = 0.933$. At the eutectic temperature, a single straight line is tangent to all three curves.

Three phases in a binary system at fixed pressure leave $F = 2 - 3 + 1 = 0$ degrees of freedom. The eutectic is an invariant point, fixed in temperature and in the compositions of all three phases, like the triple point of a pure substance. A liquid of the eutectic composition freezes at a single temperature, directly into a fine mixture of $\alpha$ and $\beta$. It is the lowest-melting composition of the system. At 760 K and $x_B = 0.10$, the tie line runs from $\alpha$ at 0.029 to liquid at 0.221, and the lever rule gives a liquid fraction of $(0.10 - 0.029)/(0.221 - 0.029) = 0.37$.

Lead and tin form a real eutectic system of this kind, with a eutectic at 183 °C and 61.9 wt% Sn, far below the melting points of pure lead, 327.5 °C, and pure tin, 231.9 °C, which made the eutectic composition the standard solder for electronics [@callister]. An alloy of the eutectic composition freezes into colonies of thin alternating layers, or lamellae, of the two solids, and an alloy richer in lead first grows grains of the lead-rich solid, which end up embedded in the lamellar eutectic ([](#fig-eutectic-microstructure)) [@callister]. Batteries use eutectics too. Mixtures of salts melt at lower temperatures than the pure salts, and the molten-salt electrolytes of thermal batteries and liquid metal batteries are eutectic mixtures, such as LiCl and KCl.

:::{figure} ../../assets/schematics/eutectic-microstructure.svg
:label: fig-eutectic-microstructure
:alt: two circular micrographs of Pb-Sn alloys, one fully lamellar and one with primary lead-rich grains in a lamellar matrix
:width: 85%

**Microstructures of Pb-Sn alloys cooled through the eutectic.** Panel (a) shows an alloy at the eutectic composition, which solidifies into colonies of alternating thin layers, or lamellae, of the two solids. Panel (b) shows an alloy away from the eutectic composition, in which large Pb-rich grains form first and the remaining liquid then solidifies as the lamellar eutectic around them. The Pb-rich solid is dark gray and the Sn-rich solid is light gray.
:::

% TODO: S2 widget common-tangent.js also shows the T-X diagram with its
% binodal, spinodal, and T_c; if Colin wants it on this page as well as on
% two-phase.md, place a second copy here.

% TODO (Colin): check Delacourt 2005, Dodd 2006, and Callister, the Pb-Sn values, the LiCl-KCl example,
% and the edition of Callister to cite.
