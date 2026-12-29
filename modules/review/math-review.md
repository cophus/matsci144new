# Math Review

Thermodynamics uses a small set of mathematical tools over and over: unit conversions, logarithms, derivatives of functions of several variables, integrals along a path, and counting. This page reviews each one with the examples where it first appears in the course. None of it is new mathematics, but thermodynamics uses it in ways that a first calculus course rarely emphasizes, in particular the partial derivative with a variable held fixed and the difference between exact and inexact differentials. Read this page before the first module and return to it as needed.

## Units and dimensional analysis

Every quantity in this course carries SI units, and most mistakes in a thermodynamics calculation show up as a units mismatch long before they show up as a wrong number. The derived units we use most are

$$
\begin{aligned}
1\ \text{J} &= 1\ \text{N m} = 1\ \text{kg m}^2/\text{s}^2, \\
1\ \text{Pa} &= 1\ \text{N/m}^2, \\
1\ \text{W} &= 1\ \text{J/s},
\end{aligned}
$$

where J is the joule (energy), N the newton (force), Pa the pascal (pressure), and W the watt (power). Multiplying the first two gives $1\ \text{Pa} \times 1\ \text{m}^3 = 1\ \text{J}$, so the product of a pressure and a volume is an energy. This is why $PV$ and $nRT$ in the ideal gas law $PV = nRT$ are both energies, with $P$ the pressure, $V$ the volume, $n$ the amount of gas in moles, $R = 8.314$ J/(mol K) the gas constant, and $T$ the absolute temperature.

As a first worked example, the molar volume of an ideal gas at $P = 1$ bar $= 10^5$ Pa and $T = 298.15$ K is

$$
\begin{aligned}
\bar{V} &= \frac{V}{n} = \frac{RT}{P} \\
&= \frac{(8.314\ \text{J/(mol K)})(298.15\ \text{K})}{10^5\ \text{Pa}} \\
&= \frac{2479\ \text{J/mol}}{10^5\ \text{J/m}^3} \\
&= 0.02479\ \text{m}^3/\text{mol},
\end{aligned}
$$

or 24.79 L/mol. Writing the pascal as J/m$^3$ makes the cancellation visible.

Two rules about dimensions are used constantly. First, both sides of an equation must have the same units, and only quantities with the same units can be added. Second, the argument of a logarithm or an exponential must be dimensionless, because $\ln x$ and $e^x$ are defined through power series in $x$, and a sum such as $x + x^2/2$ only makes sense if $x$ has no units. For this reason we never write $\ln P$ by itself. We write $\ln(P/P^\circ)$ with a reference pressure $P^\circ$, or $\exp(-\Delta G/RT)$, where the energy $\Delta G$ in J/mol is divided by $RT$, also in J/mol.

### Energy per particle and energy per mole

Energies can be quoted per particle or per mole, and the two differ by the Avogadro constant $N_A = 6.022 \times 10^{23}$ mol$^{-1}$. The thermal energy scale is $k_B T$ per particle or $RT$ per mole, with $k_B = 1.381 \times 10^{-23}$ J/K the Boltzmann constant and $R = N_A k_B$. At 298.15 K,

$$
\begin{aligned}
k_B T &= 4.116 \times 10^{-21}\ \text{J} = 0.02569\ \text{eV}, \\
RT &= 2.479\ \text{kJ/mol},
\end{aligned}
$$

where 1 eV $= 1.602 \times 10^{-19}$ J is the energy an electron gains crossing a potential difference of 1 V. Multiplying 1 eV by $N_A$ gives 96.49 kJ/mol. An energy of 1 eV per particle is therefore the same as 96.49 kJ/mol. Chemical bond energies are a few eV per bond, or a few hundred kJ/mol, roughly a hundred times $RT$. This ratio explains why most chemical bonds survive at room temperature. The same factor connects voltage to energy: moving one mole of electrons across a potential difference of $\mathsf{V}$ volts takes $F \mathsf{V}$ joules, where $F = N_A e = 96{,}485$ C/mol is the Faraday constant and $e$ the elementary charge, so 1 V corresponds to 96.49 kJ per mole of electrons.

## Logarithms and exponentials

Logarithms appear in thermodynamics for three reasons. Counting arguments multiply numbers of configurations while entropy adds them, and the logarithm turns products into sums. The work of an isothermal ideal gas expansion and the entropy of a gas both contain logarithms, because both come from integrating $1/V$. Finally, probabilities of thermally activated events contain exponentials such as $e^{-E/k_BT}$, whose inverse is a logarithm. The rules we use are

$$
\begin{aligned}
\ln(ab) &= \ln a + \ln b, \\
\ln\!\left(\frac{a}{b}\right) &= \ln a - \ln b, \\
\ln\!\left(a^b\right) &= b \ln a, \\
e^{\ln a} &= a,
\end{aligned}
$$

for positive $a$ and any real $b$, along with $\ln 1 = 0$ and $\ln e = 1$. Here $\ln$ is the natural logarithm, with base $e = 2.71828$. The base 10 logarithm is $\log_{10} a = \ln a / \ln 10$, with $\ln 10 = 2.303$, so a factor of 10 in the argument of a natural logarithm adds 2.303.

Two limits matter for the entropy of mixing in module 1. For a small number $\varepsilon$, the Taylor series gives

$$
\begin{aligned}
\ln(1 + \varepsilon) &= \varepsilon - \frac{\varepsilon^2}{2} + \frac{\varepsilon^3}{3} - \cdots \approx \varepsilon, \\
e^{\varepsilon} &\approx 1 + \varepsilon .
\end{aligned}
$$

For example, with $\varepsilon = -420 \times 10^{-6}$ (the mole fraction of {chem}`CO2` in air, with a minus sign), $\ln(1 + \varepsilon) = -4.2009 \times 10^{-4}$, equal to $\varepsilon$ to four significant figures. The second limit is

$$
\lim_{x \to 0} x \ln x = 0,
$$

because $x$ goes to zero faster than $\ln x$ goes to $-\infty$. The values $x \ln x = -0.230$, $-0.0461$, $-0.00691$, and $-1.4 \times 10^{-5}$ at $x = 0.1$, $0.01$, $0.001$, and $10^{-6}$ show the trend. A pure substance therefore contributes nothing to a mixing entropy that contains the term $x \ln x$.

## Derivatives

The derivative $\dd f / \dd x$ of a function $f(x)$ is its slope, the limit of $\Delta f / \Delta x$ as $\Delta x \to 0$. The derivatives used most in this course are

$$
\begin{aligned}
\frac{\dd}{\dd x} x^m &= m x^{m-1}, \\
\frac{\dd}{\dd x} \ln x &= \frac{1}{x}, \\
\frac{\dd}{\dd x} e^{a x} &= a e^{a x},
\end{aligned}
$$

for constants $m$ and $a$, together with the product rule $(fg)' = f'g + fg'$ and the chain rule $\dd f(u(x))/\dd x = (\dd f/\dd u)(\dd u/\dd x)$.

A smooth function has a maximum or minimum where its derivative is zero. As an example, the entropy of mixing two ideal gases in module 1 is proportional to the function

$$
s(x) = -x \ln x - (1 - x) \ln(1 - x),
$$

where $x$ is the mole fraction of one gas. Using the product rule on each term,

$$
\begin{aligned}
\frac{\dd s}{\dd x} &= -\ln x - 1 + \ln(1 - x) + 1 \\
&= \ln\!\left(\frac{1 - x}{x}\right).
\end{aligned}
$$

Setting this to zero requires $(1 - x)/x = 1$, so $x = 1/2$. The second derivative, $\dd^2 s/\dd x^2 = -1/x - 1/(1-x)$, is negative for every $x$ between 0 and 1, which makes $x = 1/2$ a maximum: an equal mixture has the largest mixing entropy, $s(1/2) = \ln 2 = 0.693$.

## Partial derivatives

Thermodynamic quantities depend on several variables at once. The pressure of an ideal gas, for example, is a function of temperature and volume at fixed $n$,

$$
P(T, V) = \frac{nRT}{V}.
$$

A **partial derivative** is the slope with respect to one variable while the others are held fixed, and we write the fixed variables as subscripts:

$$
\begin{aligned}
\left(\frac{\partial P}{\partial T}\right)_V &= \frac{nR}{V}, \\
\left(\frac{\partial P}{\partial V}\right)_T &= -\frac{nRT}{V^2}.
\end{aligned}
$$

Mathematics courses often drop the subscript, because the other variables are obvious from the function's argument list. In thermodynamics they are not, because the same quantity can be written as a function of different pairs of variables, and the partial derivative changes with the choice. The internal energy of an ideal gas is a clear example. For a gas of $n$ moles with molar heat capacity $\bar{C}_V$ at constant volume (introduced on the [first law page](../entropy/first-law.md)), $U = n \bar{C}_V T$ plus a constant, independent of volume, so

$$
\left(\frac{\partial U}{\partial V}\right)_T = 0 .
$$

If instead we hold the pressure fixed, the temperature must rise as the volume grows, $T = PV/nR$, and $U = \bar{C}_V P V / R$ plus a constant gives

$$
\left(\frac{\partial U}{\partial V}\right)_P = \frac{\bar{C}_V P}{R} \neq 0 .
$$

Both derivatives describe the same gas. They differ because expanding at constant temperature and expanding at constant pressure are different processes.

### The total differential

If $z(x, y)$ is a function of two variables, a small change in both produces the change

$$
\dd z = \left(\frac{\partial z}{\partial x}\right)_y \dd x + \left(\frac{\partial z}{\partial y}\right)_x \dd y ,
$$ (eq-total-differential)

called the **total differential** of $z$. Each term is a slope times a small step. For the ideal gas,

$$
\begin{aligned}
\dd P &= \frac{nR}{V}\, \dd T - \frac{nRT}{V^2}\, \dd V, \\
\text{or} \quad \frac{\dd P}{P} &= \frac{\dd T}{T} - \frac{\dd V}{V}
\end{aligned}
$$

after dividing by $P = nRT/V$. Heating a gas from 298.15 K by 1 K while compressing it by 1% therefore raises its pressure by $1/298.15 + 0.01 = 0.0134$, or 1.34%.

A second property follows from the total differential. The order of differentiation does not matter for a smooth function,

$$
\frac{\partial}{\partial y}\left(\frac{\partial z}{\partial x}\right)_y
= \frac{\partial}{\partial x}\left(\frac{\partial z}{\partial y}\right)_x .
$$ (eq-mixed-partials)

For the ideal gas pressure, both sides equal $-nR/V^2$. This equality of mixed partial derivatives is the basis of the test for exact differentials below, and of the Maxwell relations in module 2.

## Exact and inexact differentials

An expression of the form

$$
\delta z = M(x, y)\, \dd x + N(x, y)\, \dd y,
$$

with $M$ and $N$ any two functions, is called a **differential form**. It is **exact** if it is the total differential of some function $z(x, y)$, in which case $M = (\partial z/\partial x)_y$ and $N = (\partial z/\partial y)_x$. Equation [](#eq-mixed-partials) then gives the test

$$
\begin{gathered}
\left(\frac{\partial M}{\partial y}\right)_x = \left(\frac{\partial N}{\partial x}\right)_y \\
\text{if and only if the form is exact.}
\end{gathered}
$$ (eq-exactness-test)

The integral of an exact differential between two points depends only on the endpoints, because it equals $z(\text{end}) - z(\text{start})$. The integral of an inexact differential depends on the path taken between them. A simple example makes the difference visible. Integrate the two forms

$$
\begin{aligned}
\delta a &= y\, \dd x \quad \text{and} \\
\dd b &= y\, \dd x + x\, \dd y
\end{aligned}
$$

from the point $(x, y) = (1, 1)$ to the point $(2, 2)$ along two paths. On path 1 we first move along $x$ at $y = 1$, then along $y$ at $x = 2$. On path 2 we first move along $y$ at $x = 1$, then along $x$ at $y = 2$. Along a segment at fixed $y$, $\dd y = 0$; along a segment at fixed $x$, $\dd x = 0$. The four integrals are

$$
\begin{aligned}
&\text{path 1:} \\
\int \delta a &= \int_1^2 (1)\, \dd x + 0 = 1, \\
\int \dd b &= \int_1^2 (1)\, \dd x + \int_1^2 (2)\, \dd y = 3, \\
&\text{path 2:} \\
\int \delta a &= 0 + \int_1^2 (2)\, \dd x = 2, \\
\int \dd b &= \int_1^2 (1)\, \dd y + \int_1^2 (2)\, \dd x = 3.
\end{aligned}
$$

The form $\dd b$ is exact, since it is the total differential of $b = xy$, and it gives 3 on both paths, equal to $b(2,2) - b(1,1) = 4 - 1$. The form $\delta a$ fails the test of Eq. [](#eq-exactness-test), since $\partial y/\partial y = 1$ while $\partial 0/\partial x = 0$, and it gives a different answer on each path. No function $a(x, y)$ exists whose change is $\delta a$.

### Work, heat, and entropy

The same distinction separates state functions from heat and work. As shown on the [first law page](../entropy/first-law.md), the work done by a gas in a slow expansion is $\delta W = P\, \dd V$. Written in the variables $T$ and $V$ for an ideal gas, this is

$$
\delta W = 0 \cdot \dd T + \frac{nRT}{V}\, \dd V,
$$

with $M = 0$ and $N = nRT/V$. The test fails, since $\partial M/\partial V = 0$ while $\partial N/\partial T = nR/V$. Work is therefore an inexact differential and depends on the path. We write it with $\delta$ instead of $\dd$ for this reason.

The heat added in the same slow process is $\delta Q = \dd U + \delta W = n\bar{C}_V\, \dd T + (nRT/V)\, \dd V$, which is also inexact, because its second coefficient depends on $T$ while its first does not depend on $V$. Dividing by $T$ changes this:

$$
\frac{\delta Q}{T} = \frac{n \bar{C}_V}{T}\, \dd T + \frac{nR}{V}\, \dd V .
$$

Now $\partial (n\bar{C}_V/T)/\partial V = 0$ and $\partial (nR/V)/\partial T = 0$. The test passes, and $\delta Q / T$ is the exact differential of some state function. That function is the entropy $S$, and integrating gives $S = n\bar{C}_V \ln(T/T_0) + nR \ln(V/V_0)$ plus a constant, for reference values $T_0$ and $V_0$. The [second law page](../entropy/second-law.md) develops this result physically. A factor such as $1/T$ that turns an inexact differential into an exact one is called an integrating factor.

## Integrals

The definite integral $\int_a^b f(x)\, \dd x$ is the area under $f(x)$ between $x = a$ and $x = b$, and by the fundamental theorem of calculus it equals $F(b) - F(a)$ for any antiderivative $F$ with $F' = f$. In thermodynamics an integral is usually a total change built from small steps, such as the work $W = \int P\, \dd V$ or the heat $Q = \int C\, \dd T$, where $C$ is a heat capacity. The integrals used most are

$$
\begin{aligned}
\int_a^b \frac{\dd x}{x} &= \ln\!\left(\frac{b}{a}\right), \\
\int x^m\, \dd x &= \frac{x^{m+1}}{m+1} \quad (m \neq -1), \\
\int \ln x\, \dd x &= x \ln x - x .
\end{aligned}
$$

The first one gives the work of an isothermal ideal gas expansion: with $P = nRT/V$ at constant $T$,

$$
W = \int_{V_1}^{V_2} \frac{nRT}{V}\, \dd V = nRT \ln\!\left(\frac{V_2}{V_1}\right),
$$

where $V_1$ and $V_2$ are the initial and final volumes. When an integrand depends on several variables, as $P(T, V)$ does, the integral is only defined once the path is specified, as in the example of the previous section.

## Stirling's approximation

Entropy is computed by counting configurations, and the counts involve factorials of enormous numbers. For large $N$, the factorial $N! = 1 \times 2 \times \cdots \times N$ is handled with **Stirling's approximation**. Taking the logarithm turns the product into a sum, and the sum is close to an integral:

$$
\begin{aligned}
\ln N! &= \sum_{k=1}^{N} \ln k \\
&\approx \int_1^N \ln x\, \dd x \\
&= \Big[x \ln x - x\Big]_1^N \\
&= N \ln N - N + 1 .
\end{aligned}
$$

Dropping the 1, which is negligible against $N \ln N$, gives

$$
\ln N! \approx N \ln N - N .
$$ (eq-stirling)

The table below compares the approximation with the exact value. The relative error falls roughly as $1/N$, and for a mole of molecules, $N \approx 6 \times 10^{23}$, it is far below anything we could measure.

| $N$ | $\ln N!$ (exact) | $N \ln N - N$ | relative error |
| --- | --- | --- | --- |
| 10 | 15.104 | 13.026 | 13.8% |
| 100 | 363.74 | 360.52 | 0.89% |
| 1000 | 5912.13 | 5907.76 | 0.074% |

## Moles, mass, and composition

Thermodynamic quantities are usually written per mole, while engineering quantities such as emissions are usually given per kilogram or per tonne, and we convert between the two often. The amount of substance is $n = m/M$, where $m$ is the mass and $M$ the molar mass. Air, for example, is 78.08% {chem}`N2`, 20.95% {chem}`O2`, 0.93% Ar, and about 0.04% {chem}`CO2` by mole, with a mean molar mass of 28.96 g/mol for dry air. The mole fraction $x_i = n_i / n$ and the mass fraction $w_i = m_i / m$ of a species $i$ are related by

$$
w_i = x_i \frac{M_i}{\bar{M}},
$$

with $M_i$ the molar mass of species $i$ and $\bar{M}$ the mean molar mass of the mixture. For {chem}`CO2` at a mole fraction of 420 ppm in air, the mass fraction is $420 \times 44.01 / 28.96 = 638$ ppm.

Stoichiometry converts amounts through a balanced reaction. Burning methane follows

$$
\mathrm{CH_4} + 2\,\mathrm{O_2} \rightarrow \mathrm{CO_2} + 2\,\mathrm{H_2O},
$$

so each mole of {chem}`CH4` (16.04 g/mol) produces one mole of {chem}`CO2` (44.01 g/mol). Burning 1 kg of methane, which is $1000/16.04 = 62.34$ mol, produces 62.34 mol or 2.744 kg of {chem}`CO2`. If the oxygen comes from air, approximated as 21% {chem}`O2` and 79% {chem}`N2` by mole, each mole of {chem}`O2` brings $79/21 = 3.76$ mol of {chem}`N2`, which passes through the flame unreacted. Burning one mole of {chem}`CH4` with exactly enough air therefore produces 1 mol {chem}`CO2`, 2 mol {chem}`H2O`, and $2 \times 3.76 = 7.52$ mol {chem}`N2`. The {chem}`CO2` mole fraction is $1/10.52 = 9.5\%$ in the hot gas, and $1/8.52 = 11.7\%$ after the water condenses. Real gas turbines burn with a large excess of air, which dilutes the {chem}`CO2` further; module 1 shows why this dilution raises the minimum work of capturing it.

## Numerical hygiene

Carry at least one or two more significant figures through a calculation than you report at the end, and round only the final answer. Logarithms deserve care, because $\ln(1 + \varepsilon)$ for small $\varepsilon$ is a small difference between nearly equal numbers, and rounding $1 + \varepsilon$ too early destroys it; use the expansion $\ln(1 + \varepsilon) \approx \varepsilon$ instead. Finally, check the units of every answer, and check that its sign and size are physically reasonable: a minimum work that comes out negative, or a molar energy a thousand times larger than a chemical bond energy, points to an error in the setup rather than a surprising result.
