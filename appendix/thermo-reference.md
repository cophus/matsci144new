# Thermodynamics Reference

This page collects the main relations of the reader in one place. Each row links to the page that derives the relation and defines its symbols. The notation follows the [notation and conventions](../conventions.md) page: $Q$ is the heat added to a system and $W$ the work done by it, a bar marks a molar quantity, $n_i$ and $\mu_i$ are the amount and the chemical potential of species $i$, $\nu_i$ is its stoichiometric coefficient in a reaction, and $R = 8.314$ J/(mol K).

## The laws

| Law | Statement | Derived on |
| --- | --- | --- |
| Zeroth | Two systems that are each in thermal equilibrium with a third are in thermal equilibrium with each other. This shared property is the temperature $T$. | [thermodynamic temperature](../modules/heat-engines/carnot-theorem.md#the-thermodynamic-temperature-scale) |
| First | $\Delta U = Q - W$, $\quad \dd U = \delta Q - \delta W$ | [first law](../modules/entropy/first-law.md#the-first-law) |
| Second | $\dd S = \delta Q_{\mathrm{rev}}/T$, $\quad S_{\mathrm{gen}} = \Delta S_{\mathrm{sys}} + \Delta S_{\mathrm{surr}} \geq 0$ | [entropy](../modules/entropy/second-law.md#entropy) |
| Third | $S \to 0$ as $T \to 0$ for a perfect crystal, which fixes absolute entropies $\bar{S}(T) = \int_0^T (\bar{C}_P/T')\,\dd T' + \sum \Delta\bar{H}_{\mathrm{tr}}/T_{\mathrm{tr}}$ | [third law](../modules/entropy/second-law.md#third-law) |
| Boltzmann | $S = k_B\ln\Omega$, with $\Omega$ the number of microstates | [entropy from counting](../modules/entropy/second-law.md#entropy-from-counting) |

## Potentials and natural variables

| Potential | Definition | Differential | Natural variables |
| --- | --- | --- | --- |
| internal energy | $U$ | $\dd U = T\,\dd S - P\,\dd V + \sum_i \mu_i\,\dd n_i$ | $S$, $V$, $n_i$ |
| enthalpy | $H = U + PV$ | $\dd H = T\,\dd S + V\,\dd P + \sum_i \mu_i\,\dd n_i$ | $S$, $P$, $n_i$ |
| Helmholtz free energy | $A = U - TS$ | $\dd A = -S\,\dd T - P\,\dd V + \sum_i \mu_i\,\dd n_i$ | $T$, $V$, $n_i$ |
| Gibbs free energy | $G = H - TS$ | $\dd G = -S\,\dd T + V\,\dd P + \sum_i \mu_i\,\dd n_i$ | $T$, $P$, $n_i$ |

Each potential is a Legendre transform of $U$ ([Gibbs free energy page](../modules/fuel-cells/gibbs-energy.md#legendre-transforms)). The coefficients of the differentials are the partial derivatives $T = (\partial U/\partial S)_{V,n}$, $P = -(\partial U/\partial V)_{S,n}$, $S = -(\partial G/\partial T)_{P,n}$, $V = (\partial G/\partial P)_{T,n}$, and $\mu_i = (\partial G/\partial n_i)_{T,P,n_{j \neq i}}$. At constant $T$ and $P$, $G = \sum_i n_i\mu_i$. The temperature dependence of $G$ follows the Gibbs-Helmholtz equation, $[\partial(G/T)/\partial T]_P = -H/T^2$.

## Maxwell relations

| From | Maxwell relation |
| --- | --- |
| $\dd U = T\,\dd S - P\,\dd V$ | $(\partial T/\partial V)_S = -(\partial P/\partial S)_V$ |
| $\dd H = T\,\dd S + V\,\dd P$ | $(\partial T/\partial P)_S = (\partial V/\partial S)_P$ |
| $\dd A = -S\,\dd T - P\,\dd V$ | $(\partial S/\partial V)_T = (\partial P/\partial T)_V$ |
| $\dd G = -S\,\dd T + V\,\dd P$ | $(\partial S/\partial P)_T = -(\partial V/\partial T)_P$ |

Each follows from the equality of the mixed second derivatives of a state function, at fixed composition ([Maxwell relations](../modules/fuel-cells/gibbs-energy.md#maxwell-relations)).

## Heat capacity and reaction enthalpy

| Relation | Equation | Derived on |
| --- | --- | --- |
| heat capacities | $C_V = (\partial U/\partial T)_V$, $\quad C_P = (\partial H/\partial T)_P$ | [heat capacity](../modules/entropy/first-law.md#heat-capacity) |
| ideal gas | $\bar{C}_P = \bar{C}_V + R$ | [enthalpy](../modules/entropy/first-law.md#enthalpy) |
| Hess's law | $\Delta_r H^\circ = \sum_i \nu_i\Delta_f H_i^\circ$, $\quad \Delta_r S^\circ = \sum_i \nu_i\bar{S}_i^\circ$, $\quad \Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ$ | [reaction data](../modules/fuel-cells/gibbs-energy.md#reaction-data-and-hesss-law) |
| Kirchhoff's law | $\Delta_r H(T_2) = \Delta_r H(T_1) + \int_{T_1}^{T_2} \Delta_r C_P\,\dd T$ | [Kirchhoff's law](../modules/entropy/first-law.md#kirchhoffs-law) |

## Equilibrium criteria

| Conditions | Criterion | Derived on |
| --- | --- | --- |
| isolated system, $U$ and $V$ fixed | $S$ is a maximum, and $S_{\mathrm{gen}} \geq 0$ for any change | [entropy generation](../modules/entropy/second-law.md#entropy-generation) |
| constant $T$ and $V$ | $A$ is a minimum | [Legendre transforms](../modules/fuel-cells/gibbs-energy.md#legendre-transforms) |
| constant $T$ and $P$ | $G$ is a minimum, $\Delta G \leq 0$ for any spontaneous change, and the work other than expansion work is $W_{\mathrm{other}} \leq -\Delta G$ | [equilibrium at constant $T$ and $P$](../modules/fuel-cells/gibbs-energy.md#equilibrium-at-constant-temperature-and-pressure) |
| two phases $\alpha$ and $\beta$ | $T$, $P$, and $\mu_i^\alpha = \mu_i^\beta$ for each species | [chemical potential](../modules/fuel-cells/gibbs-energy.md#chemical-potential) |
| a reaction | $\Delta_r G = \sum_i \nu_i\mu_i = 0$, $\quad K = \exp(-\Delta_r G^\circ/RT)$ | [law of mass action](../modules/fuel-cells/chemical-equilibrium.md#the-law-of-mass-action) |
| an electrochemical cell at open circuit | equal electrochemical potentials $\tilde{\mu}_i = \mu_i + z_iF\phi$ for species that cross each interface, $\quad \mathsf{V} = -\Delta_r G/(n_eF)$ | [open circuit](../modules/fuel-cells/fuel-cell-voltage.md#open-circuit-as-constrained-equilibrium) |

## Mixtures and solutions

| Relation | Equation | Derived on |
| --- | --- | --- |
| ideal gas | $PV = nRT$, $\quad p_i = x_iP$ | [ideal gas law](../modules/entropy/co2-problem.md#the-ideal-gas-law) |
| ideal-gas chemical potential | $\mu_i = \mu_i^\circ(T) + RT\ln(p_i/P^\circ)$ | [chemical potential of an ideal gas](../modules/entropy/minimum-work.md#chemical-potential-of-an-ideal-gas) |
| activity | $\mu_i = \mu_i^\circ + RT\ln a_i$, $\quad Q = \prod_i a_i^{\nu_i}$, $\quad \Delta_r G = \Delta_r G^\circ + RT\ln Q$ | [activities](../modules/fuel-cells/chemical-equilibrium.md#activities-and-the-reaction-quotient) |
| entropy of mixing, binary | $\Delta S_{\mathrm{mix}} = -nR[x\ln x + (1 - x)\ln(1 - x)]$ | [entropy of mixing](../modules/entropy/minimum-work.md#entropy-of-mixing) |
| regular solution | $\Delta\bar{G}_{\mathrm{mix}} = \Omega X(1 - X) + RT[X\ln X + (1 - X)\ln(1 - X)]$, $\quad T_c = \Omega/(2R)$ | [regular solution](../modules/batteries/single-phase.md#the-regular-solution) |
| activity coefficient | $a_i = \gamma_i x_i$, $\quad RT\ln\gamma_A = \Omega x_B^2$ for the regular solution | [activity coefficients](../modules/batteries/single-phase.md#activity-and-activity-coefficients) |
| Gibbs-Duhem | $x_A\,\dd\mu_A + x_B\,\dd\mu_B = 0$ at constant $T$ and $P$ | [Gibbs-Duhem equation](../modules/batteries/single-phase.md#the-gibbs-duhem-equation) |
| lever rule | $f_\beta = (X - X_\alpha)/(X_\beta - X_\alpha)$ | [lever rule](../modules/batteries/two-phase.md#the-lever-rule) |

## Phase and reaction equilibria

| Relation | Equation | Derived on |
| --- | --- | --- |
| Clapeyron | $\dd P/\dd T = \Delta\bar{H}/(T\Delta\bar{V})$ | [Clapeyron equation](../modules/heat-engines/phase-equilibria.md#the-clapeyron-equation) |
| Clausius-Clapeyron | $\ln(P_2/P_1) = -(\Delta\bar{H}_{\mathrm{vap}}/R)(1/T_2 - 1/T_1)$ | [Clausius-Clapeyron equation](../modules/heat-engines/phase-equilibria.md#the-clausius-clapeyron-equation) |
| phase rule | $F = C - \Pi + 2$ | [phase rule](../modules/heat-engines/phase-equilibria.md#the-phase-rule) |
| van 't Hoff | $\dd\ln K/\dd T = \Delta_r H^\circ/(RT^2)$ | [temperature dependence of $K$](../modules/fuel-cells/chemical-equilibrium.md#temperature-dependence-of-k) |
| Nernst | $\mathsf{V} = \mathsf{V}^\circ - (RT/n_eF)\ln Q$, $\quad \mathsf{V}^\circ = -\Delta_r G^\circ/(n_eF)$ | [Nernst equation](../modules/fuel-cells/fuel-cell-voltage.md#the-nernst-equation) |
| cell temperature coefficient | $(\partial\mathsf{V}/\partial T)_P = \Delta_r S/(n_eF)$ | [temperature dependence](../modules/fuel-cells/fuel-cell-voltage.md#temperature-dependence) |
| battery voltage | $\mathsf{V} = (\mu_{\mathrm{Li}}^{-} - \mu_{\mathrm{Li}}^{+})/F$ | [open-circuit voltage](../modules/batteries/battery-voltage.md#open-circuit-voltage-from-chemical-potentials) |

## Work limits and efficiencies

| Relation | Equation | Derived on |
| --- | --- | --- |
| minimum work at constant $T$ and $P$ | $W_{\mathrm{min}} = \Delta G$ | [minimum work](../modules/entropy/minimum-work.md#minimum-work-and-the-gibbs-free-energy) |
| lost work | $W_{\mathrm{in}} = W_{\mathrm{min}} + T_0S_{\mathrm{gen}}$ | [lost work](../modules/entropy/separations.md#lost-work) |
| second-law efficiency | $\eta_{\mathrm{II}} = W_{\mathrm{min}}/W_{\mathrm{actual}}$ for processes that consume work, $\quad \eta_{\mathrm{II}} = W_{\mathrm{actual}}/W_{\mathrm{max}}$ for processes that produce work | [exergy and second-law efficiency](../modules/entropy/separations.md#exergy-and-second-law-efficiency) |
| electrical work of a cell | $W_{\mathrm{elec}} = n_eF\mathsf{V} \leq -\Delta_r G$ | [maximum electrical work](../modules/fuel-cells/fuel-cells.md#maximum-electrical-work) |
| Carnot efficiency | $\eta_{\mathrm{Carnot}} = 1 - T_C/T_H$ | [Carnot cycle](../modules/heat-engines/carnot-cycle.md#the-carnot-cycle) |
| Carnot COP | $\mathrm{COP}_{\mathrm{HP}} \leq T_H/(T_H - T_C)$, $\quad \mathrm{COP}_{\mathrm{R}} \leq T_C/(T_H - T_C)$ | [Carnot COP](../modules/heat-engines/heat-pumps.md#the-carnot-cop) |
| steady-flow energy balance | $q - w_s = h_2 - h_1$ | [steady-flow devices](../modules/heat-engines/heat-pumps.md#steady-flow-devices) |
| flow exergy | $e = (h - h_0) - T_0(s - s_0)$ | [exergy of a flowing stream](../modules/heat-engines/geothermal.md#exergy-of-a-flowing-stream) |

## Rates

| Relation | Equation | Derived on |
| --- | --- | --- |
| flux | $J = -Bc\,\partial\mu/\partial x$, $\quad$ Fick's law $J = -D\,\partial c/\partial x$ with $D = BRT$ | [diffusion](kinetics.md#diffusion) |
| thermally activated rate | $k = \nu\exp(-\Delta G^\ddagger/RT)$ | [thermally activated rates](kinetics.md#thermally-activated-rates) |
| nucleation barrier and rate | $\Delta G^* = 16\pi\gamma^3/(3\Delta g_v^2)$, $\quad I = fN_v\exp(-\Delta G^*/k_BT)$ | [nucleation rate](kinetics.md#nucleation-rate) |
