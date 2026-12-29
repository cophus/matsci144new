# Surfaces and Particle Size

The particles in a battery electrode are often less than a micrometer across, and in {chem}`LiFePO4` electrodes they are made tens of nanometers across so that lithium and electrons have short distances to travel. In particles this small, a significant fraction of the atoms sit at a surface or at an interface between two phases, and the energy of those boundaries shifts the equilibria of the earlier pages. This page introduces surface energy and derives its consequences: the Laplace pressure, the Kelvin and Gibbs-Thomson relations, the shift of the voltage plateau in small particles, the barrier to forming a new phase, and the coarsening of particles over time. The rates of these processes belong to kinetics, which the [kinetics appendix](../../appendix/kinetics.md) introduces.

## Surface energy

Creating a surface takes work, because the atoms at the surface lose some of their neighbors. The **surface energy** $\gamma$ is the reversible work needed to create a unit area of new surface at constant temperature, pressure, and composition,

$$
\gamma = \left(\frac{\partial G}{\partial \mathcal{A}}\right)_{T,P,n} ,
$$ (eq-surface-energy)

where $\mathcal{A}$ is the surface area, following the notation of the [conventions page](../../conventions.md). Its units are J/m$^2$, equivalent to N/m. For a liquid it equals the surface tension. The same definition applies to the interface between two solid phases, with an interfacial energy that is usually smaller than the surface energy of either solid.

A count of broken bonds estimates $\gamma$ for a solid. In copper, a face-centered cubic metal, each atom has $z = 12$ nearest neighbors. Subliming one mole of copper breaks all of its bonds. Each bond is shared by two atoms, which makes the energy per bond $2\Delta H_{\mathrm{sub}}/(zN_A)$, where $\Delta H_{\mathrm{sub}} = 337.4$ kJ/mol is the enthalpy of sublimation [@doi.org/10.18434/T4D303]. An atom on a close-packed (111) surface has lost 3 of its 12 neighbors ([](#fig-surface-bonds)). Cleaving the crystal breaks these bonds and creates two surfaces, and each surface atom carries half of each broken bond, an energy of

$$
\begin{aligned}
\frac{3}{2}\cdot\frac{2\Delta H_{\mathrm{sub}}}{zN_A} &= \frac{3}{12}\cdot\frac{337{,}400\ \text{J/mol}}{6.022 \times 10^{23}\ \text{mol}^{-1}} \\
&= 1.40 \times 10^{-19}\ \text{J} = 0.87\ \text{eV}.
\end{aligned}
$$

The (111) surface of an fcc crystal with lattice parameter $a = 0.3615$ nm has $4/(\sqrt{3}a^2) = 1.77 \times 10^{19}$ atoms per m$^2$, and the estimate is $\gamma = (1.40 \times 10^{-19})(1.77 \times 10^{19}) = 2.5$ J/m$^2$. Measured surface energies of solid copper are about 1.8 J/m$^2$ [@tyson1977]: the estimate has the right size and overshoots, because the atoms that remain at a surface relax and strengthen their remaining bonds. Liquids have weaker cohesion and lower surface energies. Water at 25 °C has $\gamma = 0.0720$ J/m$^2$ [@lemmonfluid].

:::{figure} ../../assets/schematics/surface-bonds.svg
:label: fig-surface-bonds
:alt: an atom in an fcc crystal with its 12 neighbors, and an atom on a (111) surface missing the 3 neighbors above it
:width: 85%

**Broken bonds at a surface.** The drawing looks down on the (111) plane of an fcc crystal such as copper. In panel (a), an atom inside the crystal has 12 neighbors: 6 in its own plane, 3 in the plane above, and 3 in the plane below. In panel (b), an atom on a (111) surface has lost the 3 neighbors above it, so 3 of its bonds are broken. The atom considered is gold, atoms in the same plane are copper, atoms in the plane below are dark brown, atoms in the plane above are light brown, and the missing atoms are red dashed circles.
:::

## The Laplace pressure

Surface energy makes the pressure inside a small droplet or particle higher than outside. Consider a spherical droplet of radius $r$ ([](#fig-laplace-droplet)a). If it grows reversibly by $\dd r$, the pressure difference $\Delta P$ across its surface does work $\Delta P\,\dd V = \Delta P(4\pi r^2\,\dd r)$, which must equal the work needed to create the new surface, $\gamma\,\dd\mathcal{A} = \gamma(8\pi r\,\dd r)$. Setting the two equal gives the **Laplace pressure**,

$$
\Delta P = \frac{2\gamma}{r} .
$$ (eq-laplace)

A water droplet 1 μm in radius has an internal pressure $2(0.0720)/(10^{-6}) = 1.44 \times 10^5$ Pa, or 1.44 bar, above its surroundings. At 10 nm the excess is 144 bar.

:::{figure} ../../assets/schematics/laplace-droplet.svg
:label: fig-laplace-droplet
:alt: a droplet squeezed by its surface energy, and a small and a large droplet with their surrounding vapor
:width: 100%

**Pressure and vapor pressure of droplets.** Panel (a) shows that the surface energy $\gamma$ squeezes a droplet of radius $r$, so the pressure inside exceeds the pressure outside by $2\gamma/r$. Panel (b) shows that a small droplet is surrounded by a higher vapor pressure than a large one. The liquid and the vapor molecules are blue.
:::

## The Kelvin equation

The higher pressure raises the chemical potential of the liquid in a droplet. For a liquid of molar volume $\bar{V}$, which barely changes with pressure, Eq. [](#eq-g-derivatives) gives $\Delta\mu = \bar{V}\Delta P = 2\gamma\bar{V}/r$. The vapor in equilibrium with the droplet must have the same chemical potential. For an ideal vapor, Eq. [](#eq-ideal-gas-mu), $RT\ln[P_{\mathrm{sat}}(r)/P_{\mathrm{sat}}(\infty)] = 2\gamma\bar{V}/r$. The vapor pressure of a droplet of radius $r$ is therefore

$$
P_{\mathrm{sat}}(r) = P_{\mathrm{sat}}(\infty)\exp\!\left(\frac{2\gamma\bar{V}}{rRT}\right),
$$ (eq-kelvin)

the **Kelvin equation**, where $P_{\mathrm{sat}}(\infty)$ is the vapor pressure over a flat surface from the [phase equilibria page](../heat-engines/phase-equilibria.md#vapor-pressure-and-humidity). For water at 25 °C, with $\bar{V} = 18.07$ cm$^3$/mol, a droplet of radius 10 nm has

$$
\begin{aligned}
\frac{2\gamma\bar{V}}{rRT} &= \frac{2(0.0720)(18.07 \times 10^{-6})}{(10^{-8})(8.314)(298.15)} \\
&= 0.105, \\
\frac{P_{\mathrm{sat}}(r)}{P_{\mathrm{sat}}(\infty)} &= e^{0.105} = 1.11 .
\end{aligned}
$$

The droplet needs air 11% above saturation to keep from evaporating ([](#fig-laplace-droplet)b). [](#fig-kelvin-nucleation)a shows the ratio against the radius. Small droplets evaporate in air that is exactly saturated over a flat surface, which is why clouds form on dust and salt particles rather than from droplets that grow out of pure vapor.

:::{figure} ../../assets/figures/kelvin-nucleation.svg
:label: fig-kelvin-nucleation
:alt: vapor pressure of a water droplet against its radius, and the free energy of a nucleus against its radius
:width: 100%

**Two consequences of surface energy.** Panel (a) shows the vapor pressure of a water droplet at 25 °C, relative to that of a flat surface, from the Kelvin equation. Panel (b) shows the free energy of a spherical nucleus of a new phase in an electrode, in units of $k_BT$ at 298 K, for an interfacial energy of 0.1 J/m$^2$ and a molar volume of 43.9 cm$^3$/mol. The curves in panel (b) are for overpotentials of 30 mV in blue, 50 mV in green, and 100 mV in red, and the points mark the barrier at the critical radius.
:::

## The Gibbs-Thomson relation

The same argument applies to any small particle of a phase, solid or liquid, in contact with a medium that can exchange atoms with it. Adding $\dd n$ moles to a spherical particle increases its volume by $\bar{V}\,\dd n = 4\pi r^2\,\dd r$ and its surface area by $8\pi r\,\dd r$, which costs surface energy $\gamma\, 8\pi r\,\dd r$. Per mole added, the extra free energy is

$$
\Delta\mu = \frac{\gamma\, 8\pi r\,\dd r}{4\pi r^2\,\dd r/\bar{V}} = \frac{2\gamma\bar{V}}{r} ,
$$ (eq-gibbs-thomson)

the **Gibbs-Thomson relation**. Every quantity that depends on the chemical potential of the particle shifts with its size. A small solid particle in its own melt melts at a lower temperature, because its raised chemical potential must be balanced by a lower temperature at which the solid is more stable. The free energy of the liquid relative to the bulk solid is $\Delta H_m(1 - T/T_m)$ per mole, with $\Delta H_m$ the enthalpy of melting and $T_m$ the bulk melting point, and the particle melts where this equals $\Delta\mu$, which gives

$$
T_m(r) = T_m\left(1 - \frac{2\gamma_{sl}\bar{V}_s}{\Delta H_m\, r}\right),
$$ (eq-melting-point-depression)

where $\gamma_{sl}$ is the solid-liquid interfacial energy and $\bar{V}_s$ the molar volume of the solid. Gold particles a few nanometers across melt hundreds of kelvin below the melting point of bulk gold [@doi.org/10.1103/PhysRevA.13.2287].

### The voltage of small particles

In a two-phase electrode, the plateau voltage is set by the free energy of the reaction between the two phases. If the particles are small, surface and interface energies add to the free energy of each phase. Suppose that the phase formed on discharge carries an extra free energy of $\Delta\mu = 2\gamma\bar{V}/r$ per mole relative to the phase it replaces, where $\gamma$ is an effective interfacial energy. The free energy of the cell reaction rises by $\Delta\mu$. By Eq. [](#eq-ocv), the plateau falls by

$$
\Delta\mathsf{V} = \frac{2\gamma\bar{V}}{Fr} .
$$ (eq-size-voltage-shift)

For {chem}`LiFePO4`, with a molar volume of 43.9 cm$^3$/mol, and an assumed $\gamma = 0.5$ J/m$^2$, particles of radius 10 nm shift the plateau by $2(0.5)(43.9 \times 10^{-6})/[(96{,}485)(10^{-8})] = 0.046$ V, and particles of radius 50 nm by 9.1 mV. The shift falls as $1/r$ because the interface area per mole of material falls as $r^2/r^3$. The interface between the two phases inside a particle also costs energy. In small enough particles it narrows the two-phase region, as measured for nanoscale {chem}`LiFePO4` [@doi.org/10.1149/1.2710960].

## Nucleation

A new phase must start somewhere. In a two-phase electrode at the start of a plateau, or in any material that is cooled into a two-phase region, the new phase begins as a small cluster, a **nucleus**, which carries the surface energy of its interface. Let the new phase lower the free energy by $\Delta g_v$ per unit volume, and let its interface with the parent phase have energy $\gamma$. The free energy of forming a spherical nucleus of radius $r$ ([](#fig-nucleus)) is

$$
\Delta G(r) = -\frac{4}{3}\pi r^3\,\Delta g_v + 4\pi r^2\gamma .
$$ (eq-nucleation)

:::{figure} ../../assets/schematics/nucleus.svg
:label: fig-nucleus
:alt: a spherical cluster of a new phase inside the parent phase, bounded by its interface
:width: 75%

**A nucleus of a new phase.** A spherical cluster of the new phase, of radius $r$, forms inside the parent phase, and its surface is an interface with energy $\gamma$ per unit area. The new phase is gold, the parent phase is blue, and the gold circle is the interface.
:::

The surface term dominates at small $r$, where the free energy first rises. It reaches a maximum where $\dd\Delta G/\dd r = -4\pi r^2\Delta g_v + 8\pi r\gamma = 0$, at the **critical radius**

$$
r^* = \frac{2\gamma}{\Delta g_v} ,
$$

and nuclei larger than $r^*$ lower their free energy by growing. Substituting $r^*$ into Eq. [](#eq-nucleation) gives the height of the **nucleation barrier**,

$$
\begin{aligned}
\Delta G^* &= -\frac{4}{3}\pi\frac{8\gamma^3}{\Delta g_v^3}\Delta g_v + 4\pi\frac{4\gamma^2}{\Delta g_v^2}\gamma \\
&= \frac{16\pi\gamma^3}{3\,\Delta g_v^2} .
\end{aligned}
$$ (eq-nucleation-barrier)

Nuclei form by random fluctuations. The rate at which they form is proportional to $\exp(-\Delta G^*/k_BT)$, which the [kinetics appendix](../../appendix/kinetics.md#nucleation-rate) develops. Because $\Delta G^*$ scales as $1/\Delta g_v^2$, a small driving force gives an enormous barrier, and a material can stay in a metastable state far inside a two-phase region.

### Nucleation overpotential

In an electrode, the driving force comes from the potential. Pushing the potential past the plateau by an overpotential $\eta$ makes each mole of lithium transferred deliver an extra free energy $F|\eta|$ to the new phase, which gives $\Delta g_v = F|\eta|/\bar{V}$ per unit volume. With an assumed interfacial energy of 0.1 J/m$^2$ and the molar volume of {chem}`LiFePO4`, an overpotential of 10 mV gives

$$
\begin{aligned}
\Delta g_v &= \frac{(96{,}485)(0.010)}{43.9 \times 10^{-6}} \\
&= 2.20 \times 10^7\ \text{J/m}^3, \\
r^* &= \frac{2(0.1)}{2.20 \times 10^7} = 9.1\ \text{nm},
\end{aligned}
$$

and a barrier $\Delta G^* = 16\pi(0.1)^3/[3(2.20 \times 10^7)^2] = 3.47 \times 10^{-17}$ J. At 298 K, $k_BT = 4.12 \times 10^{-21}$ J, and the barrier is 8400 $k_BT$: no nucleus will ever form. At 100 mV, the barrier falls a hundredfold, to 84 $k_BT$, with $r^* = 0.91$ nm. [](#fig-kelvin-nucleation)b shows the barrier at three overpotentials. A cell must therefore be driven past its plateau before the new phase nucleates. The voltage at the start of a plateau often shows a dip on discharge, or a peak on charge, that relaxes once the new phase has formed and grows. Lithium metal plated onto a current collector shows the same nucleation overpotential. In practice, nuclei form preferentially on surfaces, defects, and particle edges, where part of the interface already exists and the barrier is lower.

## Ostwald ripening

The Gibbs-Thomson relation also drives particles to coarsen. In a collection of particles of different sizes that can exchange atoms through a surrounding medium, the small particles have a higher chemical potential than the large ones, by Eq. [](#eq-gibbs-thomson). Atoms therefore dissolve from the small particles, diffuse through the medium, and deposit on the large ones. The small particles shrink and vanish, the large ones grow, and the total interfacial area and its energy fall. This process is **Ostwald ripening** ([](#fig-ostwald-ripening)). The platinum nanoparticle catalysts of the PEM fuel cells in [module 2](../fuel-cells/fuel-cells.md#fuel-cell-structure) lose surface area this way over their lifetime: platinum dissolves from the smallest particles and redeposits on larger ones. The thermodynamics fixes the direction of ripening. Its rate depends on diffusion through the medium. For diffusion-limited ripening, the cube of the mean particle radius grows in proportion to time [@doi.org/10.1201/9781439883570, chaps. 4 and 5].

:::{figure} ../../assets/schematics/ostwald-ripening.svg
:label: fig-ostwald-ripening
:alt: small particles dissolving and large particles growing, with atoms diffusing between them, and later fewer larger particles
:width: 100%

**Ostwald ripening.** Small particles dissolve, and their atoms diffuse through the matrix to the large particles, which grow. Later, on the right, the particles are fewer and larger and have less total interface. The particles are gold and the dashed arrows are the diffusion paths.
:::

% TODO (Colin): check Tyson and Miller 1977, Buffat and Borel 1976, and Meethong 2007 and the values taken from them,
% the effective interfacial energies assumed for LiFePO4 (0.5 and 0.1 J/m2),
% and the Ostwald ripening rate law attributed to Porter 2009.
