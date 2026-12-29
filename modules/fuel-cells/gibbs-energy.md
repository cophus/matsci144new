# Gibbs Free Energy and Chemical Potential

Module 1 introduced the Gibbs free energy $G = H - TS$ through a single result: at constant temperature and pressure, $-\Delta G$ is the most work other than expansion work that a process can deliver. This page builds $G$ up systematically. It starts from the fundamental relation for the internal energy, constructs the enthalpy, the Helmholtz free energy, and the Gibbs free energy as Legendre transforms, defines the chemical potential and partial molar quantities, derives the Maxwell relations and the Gibbs-Helmholtz equation, and shows how reaction quantities are computed from tabulated data [@doi.org/10.1201/9781315119038, chaps. 5 and 6; @doi.org/10.1201/9781420005851, chaps. 4 and 5]. These are the tools used for chemical equilibrium, fuel cells, phase equilibria, and battery electrodes in the rest of the course.

## The fundamental relation

For a closed system undergoing a reversible change, the first law gives $\dd U = \delta Q_{\mathrm{rev}} - \delta W_{\mathrm{rev}}$. The [second law page](../entropy/second-law.md#entropy) defined $\delta Q_{\mathrm{rev}} = T\,\dd S$, and for expansion work $\delta W_{\mathrm{rev}} = P\,\dd V$, so

$$
\dd U = T\,\dd S - P\,\dd V .
$$

Because every quantity in this equation is a state function, it holds for any change between two equilibrium states, reversible or not; only the split of $\dd U$ into heat and work depends on the path. If the amounts $n_i$ of the chemical species in the system can change, through reactions or through matter crossing the boundary, the internal energy also changes with each $n_i$:

$$
\begin{aligned}
\dd U &= T\,\dd S - P\,\dd V + \sum_i \mu_i\, \dd n_i , \\
\mu_i &= \left(\frac{\partial U}{\partial n_i}\right)_{S,\,V,\,n_{j \neq i}} .
\end{aligned}
$$ (eq-fundamental-u)

This is the **fundamental relation**. It says that $U$ is naturally a function of $S$, $V$, and the $n_i$, its **natural variables**, and its partial derivatives are $T = (\partial U/\partial S)_{V,n}$, $P = -(\partial U/\partial V)_{S,n}$, and the chemical potentials $\mu_i$. If $U(S, V, n_i)$ is known for a system, every other thermodynamic property follows from it by differentiation. The difficulty is practical: no laboratory instrument holds entropy constant, and holding the volume of a solid or liquid constant while heating it requires enormous pressures. Experiments and devices control temperature and pressure instead.

## Legendre transforms

A **Legendre transform** replaces a natural variable by the slope conjugate to it, without losing any information [@callen1985, chaps. 3, 5, and 7]. [](#fig-legendre-tangent) shows the idea for $U(S)$ at fixed volume. The curve can be described by its points $(S, U)$, or equally well by its family of tangent lines, each specified by its slope and its intercept. The slope at a point is $T = \partial U/\partial S$, and the tangent line meets the axis $S = 0$ at the intercept $U - TS$. Because $U(S)$ is convex, each slope $T$ belongs to exactly one tangent line, and the intercept as a function of slope, $A(T) = U - TS$, contains the same information as $U(S)$.

:::{figure} ../../assets/figures/legendre-tangent.svg
:label: fig-legendre-tangent
:alt: the internal energy against entropy, with a tangent line whose slope is the temperature and whose intercept is the Helmholtz free energy
:width: 70%

**Legendre transform of $U(S)$.** The plot shows the internal energy $U$ against the entropy $S$ at fixed volume, and the tangent to this curve at one state. The slope of the tangent is the temperature $T$, and its intercept at $S = 0$ is the Helmholtz free energy $A = U - TS$. The internal energy is the red curve, the tangent is the blue dashed line, and the gold dot marks the intercept.
:::

Applying the transform to one or both of the variables $S$ and $V$ gives three new energy functions. The **enthalpy** replaces $V$ by $P$:

$$
\begin{aligned}
H &= U + PV, \\
\dd H &= \dd U + P\,\dd V + V\,\dd P \\
&= T\,\dd S + V\,\dd P + \sum_i \mu_i\, \dd n_i ,
\end{aligned}
$$

where the second step substitutes Eq. [](#eq-fundamental-u) and the $P\,\dd V$ terms cancel. The **Helmholtz free energy** replaces $S$ by $T$:

$$
\begin{aligned}
A &= U - TS, \\
\dd A &= \dd U - T\,\dd S - S\,\dd T \\
&= -S\,\dd T - P\,\dd V + \sum_i \mu_i\, \dd n_i .
\end{aligned}
$$

The **Gibbs free energy** replaces both:

$$
\begin{aligned}
G &= U + PV - TS = H - TS, \\
\dd G &= \dd U + P\,\dd V + V\,\dd P - T\,\dd S - S\,\dd T ,
\end{aligned}
$$

and substituting Eq. [](#eq-fundamental-u) for $\dd U$, the $T\,\dd S$ and $P\,\dd V$ terms cancel, leaving

$$
\dd G = -S\,\dd T + V\,\dd P + \sum_i \mu_i\, \dd n_i .
$$ (eq-dg)

| Potential | Definition | Differential | Natural variables |
| --- | --- | --- | --- |
| internal energy $U$ | | $T\,\dd S - P\,\dd V + \sum_i \mu_i\,\dd n_i$ | $S, V, n_i$ |
| enthalpy $H$ | $U + PV$ | $T\,\dd S + V\,\dd P + \sum_i \mu_i\,\dd n_i$ | $S, P, n_i$ |
| Helmholtz free energy $A$ | $U - TS$ | $-S\,\dd T - P\,\dd V + \sum_i \mu_i\,\dd n_i$ | $T, V, n_i$ |
| Gibbs free energy $G$ | $H - TS$ | $-S\,\dd T + V\,\dd P + \sum_i \mu_i\,\dd n_i$ | $T, P, n_i$ |

The Gibbs free energy has the two variables that experiments control as its natural variables, which is why it is the central quantity for chemistry, materials, and energy conversion.

## Equilibrium at constant temperature and pressure

The [minimum work page](../entropy/minimum-work.md#minimum-work-and-the-gibbs-free-energy) showed that for a process at constant $T$ and $P$, in contact with surroundings at $T$ ([](#fig-constant-tp-system)), the work other than expansion work done by the system obeys $W_{\mathrm{other}} \leq -\Delta G$. If the system does no such work, as in a beaker of reacting chemicals, $W_{\mathrm{other}} = 0$ and the inequality becomes

$$
\begin{gathered}
\Delta G \leq 0 \\
\text{(constant } T \text{ and } P,\ W_{\mathrm{other}} = 0\text{)}.
\end{gathered}
$$

Every spontaneous change at constant temperature and pressure lowers the Gibbs free energy, and the system reaches equilibrium when $G$ can fall no further: **at equilibrium, $G$ is a minimum**. This is the second law, rewritten for a system in contact with a reservoir. The entropy of the system plus reservoir is maximized, and the reservoir's share of it has been expressed through the heat the system exchanges with it. The same argument shows that $A$ is a minimum at equilibrium at constant $T$ and $V$.

:::{figure} ../../assets/schematics/constant-tp-system.svg
:label: fig-constant-tp-system
:alt: a cylinder under a weighted piston in a large bath at temperature T, open to the atmosphere at pressure P
:width: 100%

**A system at constant temperature and pressure.** A cylinder of gas under a weighted piston sits in a bath at temperature $T$ and is open to the atmosphere at pressure $P$. Heat $Q$ flows between the bath and the gas in either direction to keep the temperature fixed, and the gas does work $P\,\dd V$ on the atmosphere as its volume changes. Heat is red and work is gold.
:::

The name "free energy" refers to the part of the enthalpy change that is free to be converted to work. In $\Delta G = \Delta H - T\Delta S$, the term $T\Delta S$ is the heat that must be exchanged with the surroundings at temperature $T$ to keep the entropy balance, and it is not available as work.

## Chemical potential

Equation [](#eq-dg) shows that the chemical potential is also the derivative of the Gibbs free energy,

$$
\mu_i = \left(\frac{\partial G}{\partial n_i}\right)_{T,\,P,\,n_{j \neq i}} ,
$$ (eq-mu-definition)

the increase in $G$ when one mole of species $i$ is added at constant temperature, pressure, and amounts of every other species. It is the same quantity as the derivative of $U$ in Eq. [](#eq-fundamental-u), because $\dd U$ and $\dd G$ contain the same $\sum_i \mu_i\,\dd n_i$ term.

The chemical potential decides where matter moves. Suppose species $i$ can move between two phases $\alpha$ and $\beta$ at constant $T$ and $P$, through a membrane that passes only $i$ ([](#fig-chemical-potential-transfer)). Moving $\dd n$ moles from $\alpha$ to $\beta$ changes the Gibbs free energy by

$$
\dd G = \mu_i^\beta\, \dd n - \mu_i^\alpha\, \dd n = (\mu_i^\beta - \mu_i^\alpha)\,\dd n .
$$

The second law requires $\dd G \leq 0$. Matter therefore moves spontaneously from the phase where its chemical potential is higher to the phase where it is lower, and the two phases are in equilibrium with respect to species $i$ when

$$
\mu_i^\alpha = \mu_i^\beta .
$$ (eq-phase-equilibrium)

:::{figure} ../../assets/schematics/chemical-potential-transfer.svg
:label: fig-chemical-potential-transfer
:alt: two compartments separated by a membrane that passes species i, before and after species i moves to the side of lower chemical potential
:width: 100%

**Transfer down a chemical potential difference.** Two regions, $\alpha$ and $\beta$, are separated by a membrane that passes only species $i$. Species $i$ moves from the region where its chemical potential is higher to the region where it is lower, until $\mu_i^\alpha = \mu_i^\beta$. Species $i$ is red, the other species, which cannot cross, is blue, and the membrane is the red dashed line.
:::

Temperature plays the same role for heat and pressure for volume: heat flows from high $T$ to low, a piston moves from high $P$ to low, and species $i$ moves from high $\mu_i$ to low. Equation [](#eq-phase-equilibrium) is used for every equilibrium in the rest of the course: liquid and vapor in module 3, two solid phases in a battery electrode in module 4, and, with the electrical potential included, ions across a fuel cell electrolyte on the [fuel cell voltage page](fuel-cell-voltage.md).

The Gibbs free energy is extensive: doubling the amount of every species at fixed $T$ and $P$ doubles $G$. Written as $G(T, P, \lambda n_1, \lambda n_2, \ldots) = \lambda G(T, P, n_1, n_2, \ldots)$ for any scale factor $\lambda$, and differentiated with respect to $\lambda$ at $\lambda = 1$, this gives

$$
G = \sum_i n_i \mu_i ,
$$ (eq-euler-g)

so the chemical potentials add up, weighted by the amounts, to the total Gibbs free energy. For a pure substance, $G = n\mu$ and the chemical potential is the molar Gibbs free energy, $\mu = \bar{G}$.

## Partial molar quantities

The chemical potential is one example of a **partial molar quantity**, defined for any extensive property $X$ as $\bar{X}_i = (\partial X/\partial n_i)_{T,P,n_{j \neq i}}$, the change in $X$ per mole of species $i$ added to a mixture at constant temperature, pressure, and amounts of everything else. Partial molar quantities differ from the properties of the pure species whenever the species interact. Adding one mole of water to a large volume of ethanol, for example, increases the volume by less than the 18 cm$^3$ that a mole of pure water occupies, because the molecules pack together more tightly in the mixture.

For a mixture of two species $A$ and $B$, there is a graphical construction for the partial molar quantities that module 4 uses repeatedly. Write the molar Gibbs free energy of the mixture as a function of the mole fraction of $B$, $\bar{G}(x)$ with $x = x_B = n_B/n$, so that $G = n\bar{G}(x)$ for a total amount $n = n_A + n_B$. Differentiating with respect to $n_B$ at fixed $n_A$, using the chain rule and $\partial x/\partial n_B = n_A/n^2 = (1-x)/n$,

$$
\begin{aligned}
\mu_B &= \frac{\partial (n\bar{G})}{\partial n_B} = \bar{G} + n \frac{\dd \bar{G}}{\dd x}\frac{1-x}{n} \\
&= \bar{G} + (1-x)\frac{\dd \bar{G}}{\dd x} .
\end{aligned}
$$

The same steps with $\partial x/\partial n_A = -n_B/n^2 = -x/n$ give

$$
\mu_A = \bar{G} - x \frac{\dd \bar{G}}{\dd x} .
$$

These are the two ends of the tangent line to $\bar{G}(x)$. A line tangent to the curve at composition $x$ has height $\bar{G}(x) + (x' - x)\,\dd\bar{G}/\dd x$ at any other composition $x'$, which is $\mu_A$ at $x' = 0$ and $\mu_B$ at $x' = 1$. This is the **tangent-intercept construction**: the chemical potentials of the two species in a mixture are the intercepts of the tangent at the mixture composition with the two pure-component axes, as shown in [](#fig-tangent-intercept).

:::{figure} ../../assets/figures/tangent-intercept.svg
:label: fig-tangent-intercept
:alt: molar Gibbs free energy of an ideal binary mixture against composition, with a tangent whose intercepts are the chemical potentials
:width: 75%

**Tangent-intercept construction.** The plot shows the molar Gibbs free energy of an ideal mixture of $A$ and $B$ against $x_B$, and the tangent to this curve at $x_B = 0.3$. The intercepts of the tangent at $x_B = 0$ and $x_B = 1$ are the chemical potentials $\mu_A$ and $\mu_B$ in the mixture. The free energy is the red curve, the tangent is the blue dashed line, the gold dots mark the intercepts, and the gray line joins the pure-component values $\mu_A^\circ$ and $\mu_B^\circ$.
:::

For an ideal gas mixture, the [minimum work page](../entropy/minimum-work.md#chemical-potential-of-an-ideal-gas) found $\mu_i = \mu_i^\circ + RT\ln(x_i P/P^\circ)$. At $P = P^\circ$, Eq. [](#eq-euler-g) then gives the molar Gibbs free energy of the mixture as

$$
\begin{aligned}
\bar{G}(x) &= (1-x)\mu_A^\circ + x\mu_B^\circ \\
&+ RT\left[x\ln x + (1-x)\ln(1-x)\right],
\end{aligned}
$$

a straight line between the pure components plus the mixing term $-T\Delta \bar{S}_{\mathrm{mix}}$ from module 1, which bows the curve downward. This is the curve in [](#fig-tangent-intercept). Module 4 adds an interaction term to it, which can make the curve develop two minima and the mixture separate into two phases.

## Maxwell relations

Each differential in the table above is an exact differential of a state function, and its mixed second derivatives are therefore equal, as shown in the [math review](../review/math-review.md#the-total-differential). Applying this to Eq. [](#eq-dg) at fixed composition, the coefficients of $\dd T$ and $\dd P$ are $(\partial G/\partial T)_P = -S$ and $(\partial G/\partial P)_T = V$, and equating the two orders of differentiation,

$$
\begin{aligned}
\frac{\partial}{\partial P}\left(\frac{\partial G}{\partial T}\right)_P &= \frac{\partial}{\partial T}\left(\frac{\partial G}{\partial P}\right)_T \\
\Rightarrow \qquad -\left(\frac{\partial S}{\partial P}\right)_T &= \left(\frac{\partial V}{\partial T}\right)_P .
\end{aligned}
$$

The same step applied to $\dd U$, $\dd H$, and $\dd A$ gives the full set of **Maxwell relations**:

| From | Maxwell relation |
| --- | --- |
| $\dd U = T\,\dd S - P\,\dd V$ | $\left(\dfrac{\partial T}{\partial V}\right)_S = -\left(\dfrac{\partial P}{\partial S}\right)_V$ |
| $\dd H = T\,\dd S + V\,\dd P$ | $\left(\dfrac{\partial T}{\partial P}\right)_S = \left(\dfrac{\partial V}{\partial S}\right)_P$ |
| $\dd A = -S\,\dd T - P\,\dd V$ | $\left(\dfrac{\partial S}{\partial V}\right)_T = \left(\dfrac{\partial P}{\partial T}\right)_V$ |
| $\dd G = -S\,\dd T + V\,\dd P$ | $\left(\dfrac{\partial S}{\partial P}\right)_T = -\left(\dfrac{\partial V}{\partial T}\right)_P$ |

The Maxwell relations convert derivatives of entropy, which cannot be measured directly, into derivatives of $P$, $V$, and $T$, which can. For an ideal gas, $V = nRT/P$ gives $(\partial V/\partial T)_P = nR/P$, so the last relation gives $(\partial S/\partial P)_T = -nR/P$, and integrating at constant temperature, $\Delta S = -nR\ln(P_2/P_1)$. This is the result derived from a reversible expansion path on the [second law page](../entropy/second-law.md#entropy-of-an-ideal-gas), now obtained from the equation of state alone. For a solid, $(\partial V/\partial T)_P = \alpha V$, where $\alpha$ is the volumetric thermal expansion coefficient. Copper has a molar volume of 7.09 cm$^3$/mol and $\alpha = 4.95 \times 10^{-5}$ K$^{-1}$ (three times its linear expansion coefficient of $16.5 \times 10^{-6}$ K$^{-1}$), so compressing it isothermally by 1 GPa changes its entropy by

$$
\begin{aligned}
\Delta \bar{S} &= -\alpha \bar{V} \Delta P \\
&= -(4.95 \times 10^{-5}\ \text{K}^{-1}) \\
&\qquad \times (7.09 \times 10^{-6}\ \text{m}^3/\text{mol})(10^9\ \text{Pa}) \\
&= -0.35\ \text{J/(mol K)},
\end{aligned}
$$

about a hundred times less than compressing an ideal gas by a factor of two, $R\ln 2 = 5.76$ J/(mol K).

## Temperature and pressure dependence of G

The coefficients in Eq. [](#eq-dg) give the change of $G$ with temperature and pressure directly:

$$
\left(\frac{\partial G}{\partial T}\right)_{P,n} = -S, \qquad \left(\frac{\partial G}{\partial P}\right)_{T,n} = V .
$$ (eq-g-derivatives)

Because entropy is always positive, $G$ falls as temperature rises, and it falls fastest for the phase with the highest entropy, which is why gases become stable at high temperature (module 3). The pressure derivative explains why activities of pure solids and liquids are set to one on the [conventions page](../../conventions.md#standard-states-and-activities). For one mole of an ideal gas, integrating $\bar{V} = RT/P$ from 1 to 100 bar at 298 K raises $\bar{G}$ by $RT\ln 100 = 11.4$ kJ/mol. For one mole of liquid water, with $\bar{V} = 18.07$ cm$^3$/mol nearly constant, the same pressure change raises $\bar{G}$ by only $(18.07 \times 10^{-6}\ \text{m}^3/\text{mol})(99 \times 10^5\ \text{Pa}) = 179$ J/mol, small enough to neglect in most calculations.

The temperature derivative is often more useful in a form that involves the enthalpy. Differentiating $G/T$ with the product rule and then substituting $(\partial G/\partial T)_P = -S$ and $G + TS = H$,

$$
\begin{aligned}
\left(\frac{\partial (G/T)}{\partial T}\right)_P &= \frac{1}{T}\left(\frac{\partial G}{\partial T}\right)_P - \frac{G}{T^2} \\
&= -\frac{TS + G}{T^2} = -\frac{H}{T^2} .
\end{aligned}
$$ (eq-gibbs-helmholtz)

This is the **Gibbs-Helmholtz equation**. It holds for any change at constant pressure as well, so that $\partial(\Delta G/T)/\partial T = -\Delta H/T^2$ for a reaction. The [chemical equilibrium page](chemical-equilibrium.md#temperature-dependence-of-k) uses it to find how equilibrium constants change with temperature, and the [fuel cell voltage page](fuel-cell-voltage.md#temperature-dependence) uses the first form, Eq. [](#eq-g-derivatives), to find how the cell voltage changes with temperature.

## Reaction data and Hess's law

Because enthalpy, entropy, and Gibbs free energy are state functions, their changes for a reaction do not depend on how the reaction is carried out. This is **Hess's law**. It lets us build any reaction out of formation reactions, in which one mole of a compound is formed from its elements in their standard states. With the standard enthalpies of formation $\Delta_f H_i^\circ$ and standard molar entropies $\bar{S}_i^\circ$ from the [data tables](../../appendix/data-tables.md), the standard reaction quantities are

$$
\begin{aligned}
\Delta_r H^\circ &= \sum_i \nu_i \Delta_f H_i^\circ, \\
\Delta_r S^\circ &= \sum_i \nu_i \bar{S}_i^\circ, \\
\Delta_r G^\circ &= \Delta_r H^\circ - T\Delta_r S^\circ ,
\end{aligned}
$$ (eq-hess)

with the stoichiometric coefficients $\nu_i$ positive for products and negative for reactants. The entropy sum uses the absolute entropies fixed by the [third law](../entropy/second-law.md#third-law), and elements in their standard states have $\Delta_f H^\circ = 0$ but nonzero $\bar{S}^\circ$.

For the hydrogen fuel cell reaction, $\mathrm{H_2} + \frac{1}{2}\mathrm{O_2} \rightarrow \mathrm{H_2O(l)}$, at 298.15 K:

$$
\begin{aligned}
\Delta_r H^\circ &= -285.83 - 0 - \tfrac{1}{2}(0) \\
&= -285.83\ \text{kJ/mol}, \\
\Delta_r S^\circ &= 69.95 - 130.68 - \tfrac{1}{2}(205.15) \\
&= -163.31\ \text{J/(mol K)}, \\
\Delta_r G^\circ &= -285.83\ \text{kJ/mol} \\
&\quad - (298.15\ \text{K})(-0.16331\ \text{kJ/(mol K)}) \\
&= -237.14\ \text{kJ/mol}.
\end{aligned}
$$

The entropy falls because 1.5 moles of gas become 1 mole of liquid, so $-T\Delta_r S^\circ = +48.69$ kJ/mol makes $\Delta_r G^\circ$ less negative than $\Delta_r H^\circ$. If the water forms as vapor, $\Delta_r H^\circ = -241.83$ kJ/mol, $\Delta_r S^\circ = -44.42$ J/(mol K), and $\Delta_r G^\circ = -228.58$ kJ/mol. For methane burned to {chem}`CO2` and liquid water, $\mathrm{CH_4} + 2\mathrm{O_2} \rightarrow \mathrm{CO_2} + 2\mathrm{H_2O(l)}$, the same sums give $\Delta_r H^\circ = -890.30$ kJ/mol, $\Delta_r S^\circ = -242.87$ J/(mol K), and $\Delta_r G^\circ = -817.89$ kJ/mol. In both reactions most of the enthalpy is available as work, and the fraction $\Delta_r G^\circ / \Delta_r H^\circ$ (83% for hydrogen with liquid water, 92% for methane) is the maximum efficiency of a fuel cell running the reaction, as the [fuel cell voltage page](fuel-cell-voltage.md#efficiency) develops.

% TODO (Colin): verify the copper molar volume and thermal expansion coefficient.
% TODO: tangent-intercept and legendre widgets from S2 (concepts 10 and 11), if
% Colin picks them.
