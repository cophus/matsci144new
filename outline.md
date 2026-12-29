# Course Outline

MATSCI 144 is a 4 unit undergraduate course with two 80 minute classes per week over the ten weeks of the quarter. The reader opens with a math review, to read before the first class, and then works through four modules, each built around one energy technology. The exact week-by-week schedule, homework assignments, and exam dates are distributed through Canvas.

% TODO: grading and assessment structure, once S4 and Colin settle section 7 of
% COURSE-PLAN. Confirm the unit count and prerequisites against ExploreCourses.

## Modules

| Module | Technology | Thermodynamics |
| --- | --- | --- |
| 0. [Math review](modules/review/math-review.md) | | units, logarithms, partial derivatives, exact differentials, counting |
| 1. [{chem}`CO2` and entropy](modules/entropy/co2-problem.md) | carbon capture from flue gas and air | ideal gas, first law, enthalpy, second law, entropy of mixing, minimum work |
| 2. [Fuel cells and chemical equilibria](modules/fuel-cells/fuel-cells.md) | fuel cells, electrolyzers, and hydrogen reduction of iron ore | Gibbs free energy, chemical potential, chemical equilibrium, Ellingham diagrams, Nernst equation |
| 3. [Geothermal energy and heat engines](modules/heat-engines/carnot-cycle.md) | geothermal power plants, heat pumps, and {chem}`CO2` storage | Carnot cycle and theorem, phase equilibria and real gases, coefficient of performance, irreversibility, exergy of a cooling brine |
| 4. [Batteries and solid phase transformations](modules/batteries/energy-storage.md) | lithium-ion batteries | open-circuit voltage, solution models, common tangent, binary phase diagrams, particle-size effects |

## Learning outcomes

After each module, students should be able to do the following.

**Module 1: {chem}`CO2` and entropy**

- Apply the First and Second Laws to energy and separation problems using internal energy, enthalpy, heat capacity, entropy, and Gibbs free energy.
- Quantify the entropy of mixing and use it to compute the minimum reversible work required to separate {chem}`CO2`-containing mixtures, explaining why real separations necessarily require more work.
- Connect reversible pathways, chemical potentials, and exergy to evaluate feasibility, and compare separation strategies by their second-law efficiency.

**Module 2: Fuel cells and chemical equilibria**

- Determine equilibrium conditions by minimizing Gibbs free energy, apply the law of mass action, and read Ellingham diagrams to find the temperature and gas composition at which an oxide such as iron ore can be reduced.
- Use chemical potentials and the Nernst equation to predict fuel-cell voltage as activities, partial pressures, and temperature change.
- Relate chemical work to electrical work, distinguishing fuel cells from heat engines and identifying what sets voltage, efficiency (including second-law efficiency), and practical performance limits.

**Module 3: Geothermal energy and heat engines**

- Use phase diagrams, the Clausius-Clapeyron equation, and real-gas models to describe water and {chem}`CO2`, and analyze heat-engine and heat-pump cycles on P-V, T-S, and P-h diagrams.
- Derive the Carnot efficiency and the Carnot coefficient of performance, and use them to bound the conversion of heat to work and the heat a heat pump delivers per unit of work.
- Explain how irreversibility (friction, finite temperature differences, non-quasistatic steps) generates entropy and reduces real engine and heat-pump performance, and evaluate geothermal plants by their second-law efficiency.

**Module 4: Batteries and solid phase transformations**

- Explain open-circuit battery voltage in terms of chemical potentials of Li in the negative and positive electrodes, and relate voltage changes to state of charge and electrode materials.
- Predict voltage-composition behavior of single-phase electrodes from the ideal and regular solution models, using configurational entropy, activity, and chemical potential.
- Construct binary phase diagrams from free-energy curves with the common tangent and lever rule, and use them to explain voltage plateaus during phase coexistence and (de)intercalation.

## Prerequisites and background

The course assumes single-variable calculus and introductory chemistry and physics. The [math review](modules/review/math-review.md) covers the partial derivatives, differentials, and logarithms used throughout, and every page develops the thermodynamics it needs from the first and second laws.
