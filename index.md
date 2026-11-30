---
title: MATSCI 144
site:
  hide_outline: true
  hide_title_block: true
---

:::{image} assets/images/plant01.jpg
:alt: Illustration of a geothermal power plant beside a lake, with steam rising from its cooling towers and from two wellheads, in pastel colors
:width: 100%
:class: msc-splash
:::

# Thermodynamic Evaluation of Green Energy Technologies

:::{div}
:class: msc-instructors-label
MATSCI 144, Stanford University
:::

:::{div}
:class: msc-organizers

**Colin Ophus**
Department of Materials Science and Engineering

:::

:::{div}
:class: msc-tagline
Every energy technology operates within limits set by thermodynamics. Separating CO2 from air requires a minimum amount of work, a fuel cell cannot deliver more electrical work than the Gibbs free energy of its reaction, a geothermal power plant cannot exceed the Carnot efficiency of its reservoir temperatures, and the voltage of a battery is set by the chemical potential of lithium in its two electrodes. This course develops the thermodynamics needed to calculate these limits, and uses them to evaluate green energy technologies.
:::

% TODO: hero widget from S2 (widgets/hero.js, animated tiles linking to the
% four modules). Embed as :::{anywidget} ./widgets/hero.js once it ships.

## Course content

We build classical thermodynamics from the first and second laws up to free energies, chemical potentials, and phase equilibria, and we apply each new idea to a real technology as soon as it is developed. The course has four modules, preceded by a short math review.

0. [Math review](modules/review/math-review.md). Units, logarithms, partial derivatives, exact differentials, and the counting and bookkeeping used throughout the course.
1. [CO2 and entropy](modules/entropy/co2-problem.md). The first and second laws, entropy, and the entropy of mixing, applied to the minimum work needed to capture CO2 from flue gas and from air.
2. [Fuel cells and chemical equilibria](modules/fuel-cells/fuel-cells.md). Gibbs free energy, chemical potential, and chemical equilibrium, applied to the voltage, efficiency, and losses of fuel cells and electrolyzers.
3. [Geothermal energy and heat engines](modules/heat-engines/carnot-cycle.md). Heat engines, heat pumps, the Carnot limit, irreversibility, and the phase equilibrium of water, applied to geothermal power plants.
4. [Batteries and solid phase transformations](modules/batteries/energy-storage.md). Open-circuit voltage, configurational entropy, two-phase equilibrium, and particle-size effects, applied to lithium-ion battery electrodes.

The [appendices](appendix/thermo-reference.md) collect a one-page thermodynamics reference, tables of physical constants and thermodynamic data, and a bridge from thermodynamics to kinetics.

## Using this reader

This site is the course reader. Each page is written to be read before the corresponding class, and every result on it is derived from the first and second laws, with worked numerical examples. The [notation and conventions](conventions.md) page defines the sign conventions, symbols, standard states, and units used on every page. See the [course outline](outline.md) for the module structure and learning outcomes, and the [references page](references.md) for the textbooks and data sources this reader draws on. Homework assignments and other course logistics are distributed through Canvas.

## Acknowledgements

This reader is written by Colin Ophus. MATSCI 144 was created by Professor Will Chueh, whose original course reader established the structure this reader still follows: four energy technologies, each analyzed with the thermodynamics needed to evaluate it. The course was later taught by Emma Kaeli. Peiwen Ren co-wrote the previous online version of the reader, and Yiyang Li, Petr Johanes, and Norman Jin contributed to earlier versions of the course notes.

This site is built with [MyST Markdown](https://mystmd.org/) and deployed from [GitHub](https://github.com/cophus/matsci144new). The interactive figures and much of the site tooling were developed with the help of [Claude Code](https://claude.com/claude-code) from Anthropic.
