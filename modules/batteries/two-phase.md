# Two-Phase Electrodes

A {chem}`LiFePO4` electrode holds an almost constant potential, about 3.4 V against lithium, over most of its capacity [@doi.org/10.1149/1.1837571]. Graphite shows several flat steps. A flat voltage is the signature of two phases coexisting in the electrode, one poor in lithium and one rich in it. This page shows why a solution whose like neighbors attract each other strongly enough separates into two phases, derives the common tangent construction that fixes their compositions, and explains the voltage plateau and the lever rule.

## Instability of a single phase

The [previous page](single-phase.md#the-regular-solution) found the free energy of mixing of a regular solution, Eq. [](#eq-regular-gmix),

$$
\begin{aligned}
\Delta\bar{G}_{\mathrm{mix}} &= \Omega X(1 - X) \\
&\quad + RT\left[X\ln X + (1 - X)\ln(1 - X)\right],
\end{aligned}
$$

and showed that the slope of the voltage curve at $X = 1/2$ vanishes when $\Omega = 2RT$. For larger $\Omega$, the positive enthalpy term outweighs the entropy term in the middle of the composition range, and $\Delta\bar{G}_{\mathrm{mix}}$ develops two minima separated by a hump, as in [](#fig-common-tangent)a.

A homogeneous solution with a composition $X$ under the hump can lower its free energy by splitting into two regions with compositions $X_\alpha < X < X_\beta$. If a fraction $f_\alpha$ of the sites is in the first region and $f_\beta = 1 - f_\alpha$ in the second, conservation of lithium requires $f_\alpha X_\alpha + f_\beta X_\beta = X$, and the free energy of the split system is $f_\alpha\bar{G}(X_\alpha) + f_\beta\bar{G}(X_\beta)$. This is the point at $X$ on the straight line, the chord, joining $(X_\alpha, \bar{G}(X_\alpha))$ and $(X_\beta, \bar{G}(X_\beta))$. Wherever the free energy curve bends downward, some chord lies below it: splitting lowers the free energy.

## The common tangent construction

The lowest chord that can be drawn below the curve touches it at two points and is tangent to it at both, a **common tangent** [@doi.org/10.1201/9781439883570, chap. 1]. Its two points of contact, $X_\alpha$ and $X_\beta$, are the compositions of the two coexisting phases. Any composition between them is a mixture of these two phases. Any composition outside them is a single phase.

The common tangent expresses the conditions for equilibrium between two phases. Its slope is the same at both points. From Eq. [](#eq-mu-from-gbar), the slope is the chemical potential of lithium:

$$
\mu_{\mathrm{Li}}(X_\alpha) = \mu_{\mathrm{Li}}(X_\beta) .
$$

Its intercept at $X = 0$ is also the same at both points. The [Gibbs free energy page](../fuel-cells/gibbs-energy.md#partial-molar-quantities) showed that the intercepts of a tangent to a molar free energy curve are the chemical potentials of the two components, here the host sites and the lithium. Equal intercepts mean equal chemical potentials of the second component. The common tangent is therefore the equality of chemical potentials, Eq. [](#eq-phase-equilibrium), for both components at once.

For the symmetric regular solution, the curve is symmetric about $X = 1/2$, and the common tangent of $\Delta\bar{G}_{\mathrm{mix}}$ is horizontal, with $X_\beta = 1 - X_\alpha$. Setting the slope to zero,

$$
\begin{aligned}
\frac{\dd\Delta\bar{G}_{\mathrm{mix}}}{\dd X} &= \Omega(1 - 2X) + RT\ln\!\left(\frac{X}{1 - X}\right) \\
&= 0 ,
\end{aligned}
$$ (eq-binodal)

which has the trivial solution $X = 1/2$ at the top of the hump and, for $\Omega > 2RT$, a pair of solutions $X_\alpha$ and $1 - X_\alpha$ at the minima. The equation has no closed-form solution and is solved numerically. For $\Omega = 7.5$ kJ/mol at 298.15 K, the value used in [](#fig-common-tangent), $X_\alpha = 0.068$. The curve of these compositions against temperature is called the **binodal**.

:::{figure} ../../assets/figures/common-tangent.svg
:label: fig-common-tangent
:alt: free energy of mixing with its common tangent, and the voltage plateau with the equal-area construction
:width: 100%

**Phase separation in a regular solution with $\Omega = 7.5$ kJ/mol at 298 K.** Panel (a) shows the free energy of mixing as the blue curve and the common tangent as the red dashed line, which touches the curve at the two coexisting compositions $X_\alpha$ and $X_\beta$, marked by red points. The gold squares mark the spinodal points, where the curvature of the free energy changes sign. Panel (b) shows the potential of a homogeneous solution as the blue dashed curve and the equilibrium potential as the red curve, which has a flat two-phase plateau. The shaded areas above and below the plateau are equal.
:::

### The spinodal

The curvature of the free energy curve decides how a homogeneous solution separates. Where $\dd^2\bar{G}/\dd X^2 < 0$, any small fluctuation in composition lowers the free energy: the solution is unstable. The boundary of this region, the **spinodal**, is where the curvature vanishes:

$$
\begin{aligned}
\frac{\dd^2\Delta\bar{G}_{\mathrm{mix}}}{\dd X^2} &= -2\Omega + \frac{RT}{X(1 - X)} = 0 \\
\Rightarrow \qquad X &= \frac{1}{2}\left[1 \pm \sqrt{1 - \frac{2RT}{\Omega}}\right].
\end{aligned}
$$ (eq-spinodal)

For $\Omega = 7.5$ kJ/mol at 298.15 K, $2RT/\Omega = 0.661$, and the spinodal points are $X = 0.209$ and $0.791$. Between the binodal and the spinodal, the homogeneous solution is **metastable**: small fluctuations raise its free energy. It separates only once a nucleus of the other phase forms, a process the [size effects page](size-effects.md#nucleation) treats. Inside the spinodal, the solution separates with no nucleation step, because diffusion there runs up the concentration gradient, as the [kinetics appendix](../../appendix/kinetics.md#uphill-diffusion) shows.

## The voltage plateau

At any overall composition between $X_\alpha$ and $X_\beta$, the electrode at equilibrium consists of the two phases, each with its own fixed composition, and the chemical potential of lithium in both equals the slope of the common tangent. As the electrode discharges, lithium enters, the amount of the lithium-rich phase grows at the expense of the lithium-poor one ([](#fig-two-phase-particle)). Neither composition changes. The chemical potential of lithium stays the same, and by Eq. [](#eq-potential-vs-li) so does the potential. For the symmetric regular solution, the common tangent of $\Delta\bar{G}_{\mathrm{mix}}$ has zero slope, and the plateau lies at $\mathsf{V}^\circ$.

:::{figure} ../../assets/schematics/two-phase-particle.svg
:label: fig-two-phase-particle
:alt: a particle at three stages of discharge, with a lithium-rich region growing into a lithium-poor region as the interface between them moves
:width: 100%

**A two-phase particle during discharge.** As lithium enters the particle, the lithium-rich phase at composition $X_\beta$ grows into the lithium-poor phase at $X_\alpha$, and the interface between them sweeps across. The three particles have overall compositions $X = 0.25$, 0.55, and 0.85, while $X_\alpha$ and $X_\beta$ stay fixed. The lithium-rich phase is dark blue, the lithium-poor phase is light blue, the interface is the gold dashed line, and lithium atoms are red.
:::

The phase rule of the [phase equilibria page](../heat-engines/phase-equilibria.md#the-phase-rule) gives the same conclusion. The electrode has two components, lithium and host, and $F = C - \Pi + 2 = 2 - 2 + 2 = 2$ with two phases present. Fixing the temperature and pressure uses both degrees of freedom. Nothing is left to vary: the compositions of the phases and the chemical potential of lithium are fixed. In a single-phase region, $F = 3$, and with $T$ and $P$ fixed the composition can vary, which is why a single-phase electrode has a sloping voltage.

[](#fig-common-tangent)b compares the equilibrium potential with that of a homogeneous solution forced to stay in one phase, Eq. [](#eq-regular-electrode-voltage). The homogeneous curve has a loop. The plateau cuts it so that the two shaded areas are equal. Integrating the chemical potential across the plateau shows why:

$$
\begin{aligned}
&\int_{X_\alpha}^{X_\beta} \left[\mu_{\mathrm{Li}}(X) - \mu_{\mathrm{plateau}}\right]\dd X \\
&\quad = \bar{G}(X_\beta) - \bar{G}(X_\alpha) - \mu_{\mathrm{plateau}}(X_\beta - X_\alpha) \\
&\quad = 0 ,
\end{aligned}
$$

because the common tangent, with slope $\mu_{\mathrm{plateau}}$, passes through both end points. This is the Maxwell construction that placed the vapor pressure on the van der Waals loop on the [phase equilibria page](../heat-engines/phase-equilibria.md#condensation-in-the-van-der-waals-model), applied here to the chemical potential of lithium instead of the pressure.

As an example, take a regular solution with $\Omega = 11$ kJ/mol, a model value that gives a gap as wide as that of $\mathrm{Li}_X\mathrm{FePO_4}$, and $\mathsf{V}^\circ = 3.43$ V. At 298.15 K, $\Omega/RT = 11{,}000/2479 = 4.44$. Solving Eq. [](#eq-binodal) numerically gives $X_\alpha = 0.013$ and $X_\beta = 0.987$. The electrode holds 3.43 V from 1.3% to 98.7% of its capacity. A homogeneous solution would follow a loop reaching 35.5 mV above and below the plateau at the spinodal points, $X = 0.129$ and $0.871$, from Eq. [](#eq-spinodal).

:::{anywidget} ../../widgets/common-tangent.js
:::

## The lever rule

Within the two-phase region, the fraction of each phase follows from the conservation of lithium. With $f_\alpha + f_\beta = 1$ and $f_\alpha X_\alpha + f_\beta X_\beta = X$, eliminating $f_\alpha$ gives

$$
f_\beta = \frac{X - X_\alpha}{X_\beta - X_\alpha}, \qquad f_\alpha = \frac{X_\beta - X}{X_\beta - X_\alpha} .
$$ (eq-lever-rule)

This is the **lever rule**. Its name comes from a lever balanced at $X$ with weights $f_\alpha$ and $f_\beta$ at $X_\alpha$ and $X_\beta$: each phase's fraction is proportional to the length of the lever arm on the far side. For the example above at $X = 0.60$, $f_\beta = (0.60 - 0.013)/(0.987 - 0.013) = 0.603$. Because $X_\alpha$ and $X_\beta$ lie close to 0 and 1, the fraction of the lithium-rich phase nearly equals the state of discharge. The two phases coexist as separate particles or as regions within a particle, as in [](#fig-two-phase-particle). On discharge the lithium-rich phase grows until the lithium-poor one is used up.

## Two phases with different structures

A regular solution describes two phases that share one crystal structure and differ only in composition. Often the two phases have different structures, each with its own free energy curve, $\bar{G}_\alpha(X)$ and $\bar{G}_\beta(X)$. The construction is the same: the common tangent touches one curve at $X_\alpha$ and the other at $X_\beta$. Its slope sets the plateau potential. When the two phases are close to their end compositions, as {chem}`FePO4` and {chem}`LiFePO4` nearly are, the plateau potential is the free energy of the reaction between them, $\mathrm{FePO_4} + \mathrm{Li} \rightarrow \mathrm{LiFePO_4}$, divided by $-F$, as in Eq. [](#eq-ocv).

Graphite fills in **stages** ([](#fig-graphite-staging)): at low lithium content the lithium occupies every few layers, and at higher content it fills the layers in between. Each pair of neighboring stages coexists over a range of composition. The voltage curve of graphite is therefore a series of plateaus joined by short sloping steps [@doi.org/10.1007/978-0-387-76424-5]. The [next page](phase-diagrams.md) follows the two-phase region as the temperature changes.

% TODO (Colin): check Padhi 1997 and the graphite staging description.
