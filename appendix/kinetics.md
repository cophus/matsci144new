# From Thermodynamics to Kinetics

Thermodynamics tells which way a process goes and where it stops. It does not tell how fast the process runs. A fuel cell electrode, a battery electrode at the start of a voltage plateau, and iron ore in a stream of hydrogen each have a driving force, and each takes time to respond to it. This appendix connects the free energies of the reader to rates. It shows that a gradient in chemical potential drives diffusion and that a thermally activated rate is set by the Boltzmann factor of its barrier. It then combines these two results with the surface energies of the [surfaces and particle size page](../modules/batteries/size-effects.md) to describe the nucleation, growth, and coarsening of a new phase.

## Chemical potential as the driving force

At constant temperature and pressure, the Gibbs free energy $G$ of a system falls in every spontaneous change and reaches a minimum at equilibrium, as shown on the [Gibbs free energy page](../modules/fuel-cells/gibbs-energy.md#equilibrium-at-constant-temperature-and-pressure). When the amounts $n_i$ of the species change at fixed $T$ and $P$, $G$ changes by $\dd G = \sum_i \mu_i\,\dd n_i$, where $\mu_i$ is the chemical potential of species $i$. The same expression describes every process in this reader:

- **Reaction.** A reaction that advances by $\dd\xi$ changes $G$ by $\Delta_r G\,\dd\xi$, with $\Delta_r G = \sum_i \nu_i\mu_i$ from Eq. [](#eq-reaction-gibbs). The reaction runs forward when $\Delta_r G < 0$.
- **Transfer between phases.** Moving $\dd n$ moles of species $i$ from phase $\alpha$ to phase $\beta$ changes $G$ by $(\mu_i^\beta - \mu_i^\alpha)\,\dd n$. The species moves to the phase in which its chemical potential is lower.
- **Transport in space.** If $\mu_i$ varies with position $x$, moving $\dd n$ moles from $x$ to $x + \dd x$ changes $G$ by $(\partial\mu_i/\partial x)\,\dd x\,\dd n$. The species moves down the gradient of its chemical potential.

In each case the driving force is a difference in chemical potential, and equilibrium is the state in which all such differences vanish. Thermodynamics fixes the direction of each process. The rate depends also on the barriers that atoms must cross on the way.

## Diffusion

### Flux and the chemical potential gradient

Consider a species, such as lithium in an electrode or an ion in a liquid, whose chemical potential $\mu$ (J/mol) varies with position $x$. By the transport case above, moving one mole a distance $\dd x$ lowers $G$ by $-(\partial\mu/\partial x)\,\dd x$, which acts on the species as a force of $-\partial\mu/\partial x$ per mole. In a solid or a liquid, collisions with the surroundings limit the species to an average drift velocity proportional to this force, $\bar{v} = -B\,\partial\mu/\partial x$, where $B$ is the **mobility**. The **flux** $J$, the amount that crosses unit area per unit time, is the concentration $c$ times the drift velocity,

$$
J = c\bar{v} = -Bc\,\frac{\partial\mu}{\partial x} ,
$$ (eq-flux-mu)

with $J$ in mol/(m$^2$ s), $c$ in mol/m$^3$, and $B$ in mol m$^2$/(J s) [@doi.org/10.1201/9781439883570, chap. 2].

### Fick's first law

For a dilute species in an ideal solution, the chemical potential has the form of Eq. [](#eq-activity) with an activity proportional to concentration, $\mu = \mu^\circ + RT\ln(c/c^\circ)$, where $c^\circ$ is a reference concentration. At constant temperature, $\partial\mu/\partial x = (RT/c)\,\partial c/\partial x$, and Eq. [](#eq-flux-mu) becomes

$$
J = -D\,\frac{\partial c}{\partial x} ,
$$ (eq-fick-first)

with

$$
D = BRT .
$$ (eq-einstein)

This is **Fick's first law**, with $D$ the **diffusion coefficient** in m$^2$/s. Eq. [](#eq-einstein), which links the diffusion coefficient to the mobility, is the **Einstein relation**. Fick's law says that a species flows down its concentration gradient. It is the special case of Eq. [](#eq-flux-mu) for an ideal solution, in which the concentration gradient and the chemical potential gradient point the same way.

### Uphill diffusion

In a nonideal solution, the concentration and the chemical potential need not fall together. Take lithium on the host sites of an electrode with site fraction $X$, so that $c = c_s X$ for a concentration of sites $c_s$. The [single-phase electrodes page](../modules/batteries/single-phase.md#composition-of-an-intercalation-electrode) showed that $\mu_{\mathrm{Li}} = \dd\bar{G}/\dd X$, Eq. [](#eq-mu-from-gbar), where $\bar{G}$ is the free energy per mole of sites. Then $\partial\mu_{\mathrm{Li}}/\partial x = (\dd^2\bar{G}/\dd X^2)(\partial X/\partial x)$, and with $c = c_s X$ and $\partial c/\partial x = c_s\,\partial X/\partial x$, Eq. [](#eq-flux-mu) becomes $J = -D\,\partial c/\partial x$ with the **chemical diffusion coefficient**

$$
D = BX\,\frac{\dd^2\bar{G}}{\dd X^2} .
$$ (eq-chemical-diffusion)

The diffusion coefficient is proportional to the curvature of the free energy curve. For the regular solution of Eq. [](#eq-regular-gmix), $\dd^2\bar{G}/\dd X^2 = RT/[X(1 - X)] - 2\Omega$, where $\Omega$ is the interaction parameter, and

$$
D = B\left[\frac{RT}{1 - X} - 2\Omega X\right] .
$$

For a dilute ideal solution, with $\Omega = 0$ and $X \ll 1$, this reduces to $D = BRT$, Eq. [](#eq-einstein). [](#fig-kinetics-diffusion)b plots $D/(BRT)$ at 298 K, taking $B$ as constant. For $\Omega = 7.5$ kJ/mol, $D$ is negative between $X = 0.209$ and $0.791$, the spinodal points of Eq. [](#eq-spinodal), where the free energy curve bends downward. At $X = 0.5$, $D/(BRT) = 1/(1 - 0.5) - 2(7500)(0.5)/2479 = 2 - 3.03 = -1.03$. A negative diffusion coefficient drives lithium up its concentration gradient. A small fluctuation in composition then grows instead of decaying, and the solution separates into lithium-rich and lithium-poor regions with no nucleation step. This is **spinodal decomposition**. Between the spinodal and the binodal of the [two-phase electrodes page](../modules/batteries/two-phase.md#the-spinodal), $D$ is positive, fluctuations decay, and the new phase must nucleate.

:::{figure} ../assets/figures/kinetics-diffusion.svg
:label: fig-kinetics-diffusion
:alt: Gaussian concentration profiles spreading with time, and the chemical diffusion coefficient of a regular solution against site fraction
:width: 100%

**Diffusion.** Panel (a) shows a thin layer of $N$ moles per unit area spreading by Fick's second law, at $Dt/L^2 = 0.25$ in blue, 1 in green, and 4 in red, for any length unit $L$. Panel (b) shows the chemical diffusion coefficient of a regular solution at 298 K for $\Omega = 0$ in blue, 4 kJ/mol in green, and 7.5 kJ/mol in red. The red shading marks the spinodal region for 7.5 kJ/mol, where the coefficient is negative.
:::

### Fick's second law and the diffusion length

Conservation of the species links the flux to the change in concentration. The amount in a thin slab between $x$ and $x + \dd x$ changes at the rate at which the flux brings it in at $x$, minus the rate at which it leaves at $x + \dd x$: $(\partial c/\partial t)\,\dd x = J(x) - J(x + \dd x) = -(\partial J/\partial x)\,\dd x$. With Eq. [](#eq-fick-first) and a constant $D$,

$$
\frac{\partial c}{\partial t} = D\,\frac{\partial^2 c}{\partial x^2} .
$$ (eq-fick-second)

This is **Fick's second law**. A thin layer of $N$ moles per unit area placed at $x = 0$ at time $t = 0$ spreads as

$$
c(x, t) = \frac{N}{\sqrt{4\pi Dt}}\exp\!\left(-\frac{x^2}{4Dt}\right).
$$

Differentiating gives $\partial c/\partial t = c\,[-1/(2t) + x^2/(4Dt^2)]$ and $\partial^2 c/\partial x^2 = c\,[x^2/(4D^2t^2) - 1/(2Dt)]$, and $D$ times the second equals the first, which confirms the solution. The profile is a Gaussian with variance $\langle x^2\rangle = 2Dt$ ([](#fig-kinetics-diffusion)a). The root-mean-square distance that the species travels in a time $t$, and the time needed to travel a distance $x$, are

$$
x_{\mathrm{rms}} = \sqrt{2Dt}, \qquad t = \frac{x^2}{2D} .
$$ (eq-diffusion-length)

The distance grows as the square root of time: diffusing ten times farther takes a hundred times longer. As an example, take $D = 10^{-18}$ m$^2$/s ($10^{-14}$ cm$^2$/s), an assumed value for lithium in a slow intercalation compound. Lithium crosses a particle radius of 50 nm in $t = (5 \times 10^{-8}\ \text{m})^2/[2(10^{-18}\ \text{m}^2/\text{s})] = 1250$ s, about 21 minutes. A radius of 5 μm, a hundred times larger, takes $10^4$ times longer, $1.25 \times 10^7$ s or about 145 days. Electrode materials with slow lithium diffusion, such as {chem}`LiFePO4`, are made as nanoparticles for this reason.

## Thermally activated rates

### The Boltzmann factor

Most steps in a solid or at an interface require an atom to pass through a configuration of higher energy: squeezing between its neighbors to jump to a vacant site ([](#fig-diffusion-hop)), breaking bonds to leave a surface, or rearranging bonds in a reaction. The probability of reaching such a configuration follows from the entropy of the surroundings [@doi.org/10.1093/oso/9780192895547.001.0001, chap. 6]. Consider a small system in contact with a large reservoir at temperature $T$, with the total energy $U$ fixed. When the system is in one particular state of energy $E$, the reservoir has energy $U - E$. All microstates of the combined system are equally likely, and the probability of the state is proportional to the number of microstates of the reservoir, $\exp[S_R(U - E)/k_B]$ by Eq. [](#eq-boltzmann-entropy), where $S_R$ is the entropy of the reservoir and $k_B$ the Boltzmann constant. Because $E$ is small compared with $U$,

$$
\begin{aligned}
S_R(U - E) &\approx S_R(U) - E\,\frac{\partial S_R}{\partial U} \\
&= S_R(U) - \frac{E}{T} ,
\end{aligned}
$$

using $(\partial S/\partial U)_V = 1/T$ from the fundamental relation, Eq. [](#eq-fundamental-u). The factor $\exp[S_R(U)/k_B]$ is the same for every state of the system, and the probability of the state is

$$
P(E) \propto \exp\!\left(-\frac{E}{k_BT}\right).
$$ (eq-boltzmann-factor)

This is the **Boltzmann factor**. For a molar energy $E_m$, with $R = N_A k_B$, it reads $\exp(-E_m/RT)$.

### The Arrhenius form

An atom vibrating in a potential well attempts to cross a neighboring barrier $\nu$ times per second, with $\nu$ of order $10^{12}$ to $10^{13}$ s$^{-1}$ for atoms in a solid. By Eq. [](#eq-boltzmann-factor), a fraction $\exp(-\Delta G^\ddagger/RT)$ of the attempts succeeds, where $\Delta G^\ddagger = \Delta H^\ddagger - T\Delta S^\ddagger$ is the molar free energy of the barrier, including the entropy of the configurations at its top. The rate of crossing is

$$
\begin{aligned}
k &= \nu\exp\!\left(-\frac{\Delta G^\ddagger}{RT}\right) \\
&= \nu e^{\Delta S^\ddagger/R}\exp\!\left(-\frac{\Delta H^\ddagger}{RT}\right) \\
&= A\exp\!\left(-\frac{E_a}{RT}\right),
\end{aligned}
$$ (eq-arrhenius)

the **Arrhenius** form, with the activation energy $E_a = \Delta H^\ddagger$ and the prefactor $A = \nu e^{\Delta S^\ddagger/R}$. Diffusion coefficients in solids, the exchange current densities of electrodes, and the rate constants of reactions all follow this form over wide ranges of temperature.

:::{figure} ../assets/schematics/diffusion-hop.svg
:label: fig-diffusion-hop
:alt: an atom jumping into a neighboring vacancy between two neighbors, with the free energy along the jump path rising over a barrier
:width: 75%

**An atom jumping into a vacancy.** The atom squeezes between two neighbors, which are pushed apart at the saddle point, to reach the vacant site. The lower plot shows its free energy along the jump, which rises over a barrier $\Delta G^\ddagger$ and falls again. The jumping atom is red, its neighbors are blue, and the dashed circle is the vacancy.
:::

For an activation energy of 50 kJ/mol, an assumed value of a typical size, raising the temperature from 298.15 to 308.15 K multiplies the rate by

$$
\begin{aligned}
&\exp\!\left[\frac{E_a}{R}\left(\frac{1}{298.15} - \frac{1}{308.15}\right)\right] \\
&\quad = \exp\!\left[(6014\ \text{K})(1.0884 \times 10^{-4}\ \text{K}^{-1})\right] \\
&\quad = e^{0.655} = 1.92 .
\end{aligned}
$$

A rise of 10 K near room temperature roughly doubles the rate of a process with this activation energy.

### Forward and backward rates

Consider a process between two states, 1 and 2, whose molar Gibbs free energies differ by $\Delta G = G_2 - G_1$, separated by a barrier $\Delta G^\ddagger$ above state 1 ([](#fig-kinetics-barrier)a). Seen from state 2, the barrier is $\Delta G^\ddagger - \Delta G$. With the same attempt frequency in both directions, the net rate from 1 to 2 is

$$
\begin{aligned}
r &= \nu e^{-\Delta G^\ddagger/RT} - \nu e^{-(\Delta G^\ddagger - \Delta G)/RT} \\
&= \nu e^{-\Delta G^\ddagger/RT}\left[1 - e^{\Delta G/RT}\right] .
\end{aligned}
$$ (eq-net-rate)

Two results follow. The ratio of the forward rate to the backward rate is $e^{-\Delta G/RT}$, set by thermodynamics alone, and the net rate vanishes at equilibrium, where $\Delta G = 0$. The barrier sets the size of the rate but not its direction. Near equilibrium, $|\Delta G| \ll RT$, the expansion $e^{\Delta G/RT} \approx 1 + \Delta G/RT$ gives $r \approx \nu e^{-\Delta G^\ddagger/RT}(-\Delta G/RT)$, a rate proportional to the driving force, as assumed in Eq. [](#eq-flux-mu). Far from equilibrium, $-\Delta G \gg RT$, the backward rate is negligible and the net rate approaches the forward rate, whatever the driving force ([](#fig-kinetics-barrier)b).

:::{figure} ../assets/figures/kinetics-barrier.svg
:label: fig-kinetics-barrier
:alt: free energy along a reaction path with forward and backward barriers, and the net rate against the driving force
:width: 100%

**A thermally activated process.** Panel (a) shows the molar Gibbs free energy along the path from state 1 to state 2. The forward barrier is red, the backward barrier is gold, and the drop in free energy is green. Panel (b) shows the net rate of Eq. [](#eq-net-rate), divided by the forward rate at equilibrium, against the driving force as the blue curve, and its linear form near equilibrium as the gray dashed line.
:::

The Butler-Volmer equation of the [fuel cell losses page](../modules/fuel-cells/fuel-cell-losses.md#activation-loss), Eq. [](#eq-butler-volmer), has this structure. An activation overvoltage $\Delta\mathsf{V}_{\mathrm{act}}$ supplies a driving force $-\Delta G = F\Delta\mathsf{V}_{\mathrm{act}}$ per mole of electrons. Eq. [](#eq-net-rate) puts all of $\Delta G$ on the backward barrier. The Butler-Volmer equation instead lowers the forward barrier by a fraction $\alpha$ of $F\Delta\mathsf{V}_{\mathrm{act}}$ and raises the backward barrier by the rest, which keeps the ratio of the two rates at $e^{F\Delta\mathsf{V}_{\mathrm{act}}/RT} = e^{-\Delta G/RT}$.

## Nucleation rate

The [surfaces and particle size page](../modules/batteries/size-effects.md#nucleation) found the free energy $\Delta G(r)$ of a spherical nucleus of radius $r$, Eq. [](#eq-nucleation), and the barrier $\Delta G^*$ at the critical radius $r^*$, Eq. [](#eq-nucleation-barrier). The Boltzmann factor turns the barrier into a rate. Treat the clusters of one radius $r$ as a dilute species placed on the $N_v$ sites per unit volume of the parent phase, each cluster raising the free energy by $\Delta G(r)$. With $N_r$ clusters per unit volume, the fraction of occupied sites is $x = N_r/N_v$, and the entropy of placing the clusters is that of the [lattice gas](../modules/entropy/second-law.md#the-lattice-gas), Eq. [](#eq-lattice-entropy), $S = -k_B N_v[x\ln x + (1 - x)\ln(1 - x)]$. Its derivative is $\dd S/\dd N_r = -k_B\ln[x/(1 - x)]$. The free energy per unit volume, $G = N_r\,\Delta G(r) - TS$, is a minimum where

$$
\begin{aligned}
\frac{\dd G}{\dd N_r} &= \Delta G(r) + k_BT\ln\!\left(\frac{x}{1 - x}\right) \\
&= 0 \\
\Rightarrow \qquad N_r &\approx N_v\exp\!\left(-\frac{\Delta G(r)}{k_BT}\right) ,
\end{aligned}
$$

for $x \ll 1$. Clusters of the critical size are therefore present at $N_v\exp(-\Delta G^*/k_BT)$ per unit volume. Each becomes a growing nucleus when one more atom attaches to it, which happens at a frequency $f$ that is itself a thermally activated rate. The **nucleation rate**, the number of growing nuclei formed per unit volume per unit time, is approximately [@doi.org/10.1201/9781439883570, chap. 5]

$$
I = f N_v\exp\!\left(-\frac{\Delta G^*}{k_BT}\right) .
$$ (eq-nucleation-rate)

Because $\Delta G^*$ is proportional to $1/\Delta g_v^2$, where $\Delta g_v$ is the drop in free energy per unit volume of the new phase, the rate depends steeply on the driving force. On the size-effects page, an overpotential of 100 mV in {chem}`LiFePO4` with an assumed interfacial energy of 0.1 J/m$^2$ gave $\Delta G^* = 84.26\,k_BT$. At 110 mV, $\Delta g_v$ is 1.1 times larger and $\Delta G^* = 84.26/1.1^2 = 69.64\,k_BT$. The rate rises by $\exp(84.26 - 69.64) = e^{14.62} = 2.2 \times 10^6$, whatever the prefactor $fN_v$. A 10% increase in the driving force multiplies the nucleation rate by two million. Nucleation is effectively absent below a threshold driving force and fast above it.

### Heterogeneous nucleation

Nuclei rarely form in the bulk of the parent phase. They form on surfaces, grain boundaries, and other particles, where part of the interface already exists. Consider a nucleus forming on a flat substrate from a parent phase ([](#fig-nucleus-on-substrate)) as a spherical cap of radius $r$ that meets the substrate at a contact angle $\theta$, measured inside the nucleus. Let $\gamma$ be the energy of the interface between the nucleus and the parent phase, $\gamma_{ns}$ that between nucleus and substrate, and $\gamma_{ps}$ that between parent phase and substrate. A balance of these interfacial tensions along the substrate at the edge of the cap, **Young's equation**, gives $\gamma_{ps} = \gamma_{ns} + \gamma\cos\theta$.

:::{figure} ../assets/schematics/nucleus-on-substrate.svg
:label: fig-nucleus-on-substrate
:alt: a spherical-cap nucleus on a flat substrate with its contact angle and the three interfacial tensions at its edge
:width: 85%

**A nucleus on a substrate.** A nucleus shaped as a spherical cap meets the substrate at the contact angle $\theta$, where the three interfacial tensions balance along the substrate as Young's equation states. The nucleus and the tension $\gamma$ between the nucleus and the parent phase are gold, the nucleus-substrate tension $\gamma_{ns}$ is red, the parent-substrate tension $\gamma_{ps}$ is blue, and the substrate is gray.
:::

The cap has volume $\pi r^3(2 + \cos\theta)(1 - \cos\theta)^2/3$, curved area $2\pi r^2(1 - \cos\theta)$, and base area $\pi r^2\sin^2\theta$. Forming it creates the curved interface and replaces the parent-substrate interface over the base with a nucleus-substrate interface:

$$
\begin{aligned}
\Delta G_{\mathrm{het}}(r) &= -\frac{\pi r^3}{3}(2 + \cos\theta)(1 - \cos\theta)^2\,\Delta g_v \\
&\quad + 2\pi r^2(1 - \cos\theta)\,\gamma \\
&\quad + \pi r^2\sin^2\theta\,(\gamma_{ns} - \gamma_{ps}) .
\end{aligned}
$$

By Young's equation, $\gamma_{ns} - \gamma_{ps} = -\gamma\cos\theta$, and the two area terms combine to $\pi r^2\gamma\,[2(1 - \cos\theta) - (1 - \cos^2\theta)\cos\theta] = \pi r^2\gamma\,(1 - \cos\theta)^2(2 + \cos\theta)$, which can be checked by expanding both sides to $2 - 3\cos\theta + \cos^3\theta$. Both terms are then those of Eq. [](#eq-nucleation) multiplied by the same factor,

$$
\begin{aligned}
\Delta G_{\mathrm{het}}(r) &= S(\theta)\,\Delta G(r), \\
S(\theta) &= \frac{(2 + \cos\theta)(1 - \cos\theta)^2}{4} .
\end{aligned}
$$ (eq-heterogeneous-factor)

The critical radius is unchanged, and the barrier falls to $S(\theta)\,\Delta G^*$. For $\theta = 90°$, $S = 1/2$. For $\theta = 60°$, $\cos\theta = 0.5$ and $S = (2.5)(0.5)^2/4 = 0.156$, which lowers the barrier of 84.26 $k_BT$ at 100 mV to 13.2 $k_BT$ ([](#fig-kinetics-nucleation-growth)a). The Boltzmann factor rises from $e^{-84.26} = 2.5 \times 10^{-37}$ to $e^{-13.17} = 1.9 \times 10^{-6}$. A substrate that the new phase wets well, with a small contact angle, removes most of the barrier. New phases therefore appear first on surfaces and defects, and seed crystals start crystallization in a supersaturated solution.

## Growth

Once a nucleus is larger than $r^*$, it grows. Atoms must reach the interface through the parent phase and then attach to the new phase. The two steps act in series, and the slower one sets the rate of growth ([](#fig-growth-regimes)) [@doi.org/10.1201/9781439883570, chap. 5].

:::{figure} ../assets/schematics/growth-regimes.svg
:label: fig-growth-regimes
:alt: a growing particle with a depleted zone of solute around it, and a growing particle with uniform solute up to its interface, each with a plot of concentration against distance
:width: 100%

**Diffusion-limited and attachment-limited growth.** Each panel shows solute atoms around a growing particle and, below it, the solute concentration against distance from the particle center. In panel (a), diffusion limits growth, so the solute is depleted near the particle and the concentration falls from $c_\infty$ far away to $c_r$ at the interface. In panel (b), attachment at the interface limits growth, so the concentration stays flat up to the interface, where a barrier slows the attachment. Solute atoms are gold and the barrier is the red dotted line.
:::

### Attachment-limited growth

When transport through the parent phase is fast, the parent phase at the interface keeps its bulk composition, and the rate is set by atoms crossing the interface. Let an atom that attaches to the new phase lower its molar free energy by $\Delta\mu > 0$ and cross a barrier $\Delta G^\ddagger$ on the way. Each net attachment advances the interface by about one atomic spacing $a$, and by Eq. [](#eq-net-rate) with $\Delta G = -\Delta\mu$, the interface moves at

$$
\begin{aligned}
v &= a\nu e^{-\Delta G^\ddagger/RT}\left[1 - e^{-\Delta\mu/RT}\right] \\
&\approx \frac{a\nu e^{-\Delta G^\ddagger/RT}}{RT}\,\Delta\mu ,
\end{aligned}
$$

where the second form holds for $\Delta\mu \ll RT$. At a fixed driving force, the velocity is constant and the radius grows in proportion to time.

### Diffusion-limited growth

When attachment is fast, the parent phase at the interface is in local equilibrium with the particle, at a concentration $c_r$, and growth is limited by diffusion from the parent phase far away, at a higher concentration $c_\infty$. If the particle grows slowly compared with the time for diffusion across it, the concentration around it is close to a steady state, with $\partial c/\partial t \approx 0$. Fick's second law for a spherically symmetric field then requires $\rho^{-2}\,\dd(\rho^2\,\dd c/\dd\rho)/\dd\rho = 0$ at a distance $\rho$ from the center of the particle, which gives $\rho^2\,\dd c/\dd\rho$ = constant and $c = C_1 + C_2/\rho$ for constants $C_1$ and $C_2$. With $c = c_r$ at $\rho = r$ and $c \to c_\infty$ far away,

$$
c(\rho) = c_\infty - (c_\infty - c_r)\frac{r}{\rho} ,
$$

and the flux toward the particle at its surface is $D\,(\dd c/\dd\rho)_{\rho = r} = D(c_\infty - c_r)/r$. As the radius grows by $\dd r$, the particle, with a concentration $c_p$ of the diffusing species, takes up $(c_p - c_r)\,4\pi r^2\,\dd r$ moles, which arrive at the rate $4\pi r^2 D(c_\infty - c_r)/r$. Equating the two,

$$
\frac{\dd r}{\dd t} = \frac{Ds}{r}, \qquad s = \frac{c_\infty - c_r}{c_p - c_r} ,
$$

and integrating from a radius $r_0$ at $t = 0$,

$$
r^2 = r_0^2 + 2Dst .
$$ (eq-diffusion-growth)

The radius grows as the square root of time, like the diffusion length of Eq. [](#eq-diffusion-length) ([](#fig-kinetics-nucleation-growth)b). As an example, a crystal growing from a solution with $D = 10^{-9}$ m$^2$/s, typical of small ions in water, and an assumed $s = 0.01$, starting from a negligible radius, reaches $r = \sqrt{2(10^{-9})(0.01)(1)}$ m $= 4.5$ μm after 1 s and 45 μm after 100 s. The same parabolic law describes a product layer that thickens while a reactant diffuses through it, such as an oxide scale on a metal, or the porous iron through which hydrogen and water vapor must diffuse when iron ore is reduced, the rate limit noted on the [Ellingham diagram page](../modules/fuel-cells/ellingham.md#hydrogen-reduction-of-iron-ore).

:::{figure} ../assets/figures/kinetics-nucleation-growth.svg
:label: fig-kinetics-nucleation-growth
:alt: nucleation barrier on a substrate, linear and parabolic growth laws, and the growth rate of a particle during ripening
:width: 100%

**Nucleation, growth, and ripening.** Panel (a) shows the free energy of a nucleus at an overpotential of 100 mV with $\gamma = 0.1$ J/m$^2$, formed in the bulk in blue, or on a substrate with a contact angle of 90° in green or 60° in red, and the dots mark the critical radius. Panel (b) shows the radius against time for attachment-limited growth in blue and diffusion-limited growth in red, scaled to meet at $t_1$. Panel (c) shows the growth rate of a particle during diffusion-limited ripening against its radius divided by $r^*$, as the blue curve, which is fastest at $2r^*$, marked by the red dot.
:::

## Ripening

A population of particles that has finished nucleating and growing still carries a large interfacial area. The [surfaces and particle size page](../modules/batteries/size-effects.md#ostwald-ripening) described **Ostwald ripening**: by the Gibbs-Thomson relation, Eq. [](#eq-gibbs-thomson), small particles have a higher chemical potential than large ones, and they dissolve while the large ones grow. The growth law above gives the rate. For a dilute solute, $\mu = \mu^\circ + RT\ln(c/c^\circ)$, and the argument that gave the Kelvin equation, Eq. [](#eq-kelvin), with the concentration in place of the vapor pressure, gives the concentration in equilibrium with a particle of radius $r$,

$$
\begin{aligned}
c_r &= c_e\exp\!\left(\frac{2\gamma\bar{V}}{rRT}\right) \\
&\approx c_e\left(1 + \frac{2\gamma\bar{V}}{rRT}\right) ,
\end{aligned}
$$

where $c_e$ is the solubility at a flat interface and $\bar{V}$ is the molar volume of the particle phase. The parent phase between the particles has a mean concentration $\bar{c}$, which is in equilibrium with particles of one radius $r^*$, defined by $\bar{c} = c_e[1 + 2\gamma\bar{V}/(r^*RT)]$. A particle of radius $r$ grows by diffusion at the rate of the previous section, with $c_\infty$ replaced by $\bar{c}$. For $c_p \gg \bar{c}$,

$$
\begin{aligned}
\frac{\dd r}{\dd t} &= \frac{D(\bar{c} - c_r)}{c_p r} \\
&= \frac{2D\gamma\bar{V}c_e}{c_p RT}\,\frac{1}{r}\left(\frac{1}{r^*} - \frac{1}{r}\right) .
\end{aligned}
$$ (eq-ripening-rate)

Particles smaller than $r^*$ shrink and particles larger than $r^*$ grow. The growth is fastest at $r = 2r^*$, where the derivative of $(1/r)(1/r^* - 1/r)$ with respect to $r$, $-1/(r^2r^*) + 2/r^3$, vanishes ([](#fig-kinetics-nucleation-growth)c). As the small particles disappear, $\bar{c}$ falls and $r^*$ grows with the mean radius $\bar{r}$. With $r^*$ of the order of $\bar{r}$, Eq. [](#eq-ripening-rate) gives $\dd\bar{r}/\dd t \propto 1/\bar{r}^2$, and integrating, $\bar{r}^3 - \bar{r}_0^3 \propto t$. The statistical theory of Lifshitz, Slyozov, and Wagner confirms this cube law and gives its constant [@doi.org/10.1201/9781439883570, chap. 5]. When attachment at the interface is slower than diffusion, the growth rate is proportional to $\bar{c} - c_r$ without the factor $1/r$, which gives $\dd\bar{r}/\dd t \propto 1/\bar{r}$ and $\bar{r}^2 - \bar{r}_0^2 \propto t$.

The cube law makes coarsening slow down as it proceeds. Growing the mean radius from $\bar{r}_0$ to $2\bar{r}_0$ takes a time proportional to $(2^3 - 1)\bar{r}_0^3 = 7\bar{r}_0^3$, and growing it from $2\bar{r}_0$ to $4\bar{r}_0$ takes a time proportional to $(4^3 - 2^3)\bar{r}_0^3 = 56\bar{r}_0^3$, eight times longer. The same law governs the loss of surface area of the platinum catalyst particles in a [PEM fuel cell](../modules/fuel-cells/fuel-cells.md#fuel-cell-structure) when they ripen by dissolution and redeposition.

% TODO (Colin): check the assumed lithium diffusion coefficient (1e-14 cm2/s),
% the attempt frequency range, the Porter chapter attributions (diffusion in
% chapter 2; nucleation, growth, and coarsening in chapter 5), and the
% statement about platinum catalyst ripening.
