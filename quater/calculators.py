"""The calculators in the app.

To add one, define a ``Calculator`` and append it to ``CALCULATORS``; the UI is
generated from the definition.
"""

from math import pi, sqrt

from quater import units as u
from quater.calculator import Calculator, Variable

BOLTZMANN = 1.380649e-23  # J/K
GAS_CONSTANT = 8.314462618  # J/(mol·K)

UV_VIS = Calculator(
    name="UV/vis",
    formula="A = ε · c · l",
    target="c",
    variables=(
        Variable(
            "A", "A", "Absorbance",
            default=0.1,
            unit=u.ABSORBANCE_UNIT,
            solve=lambda c, e, l: e * c * l,
        ),
        Variable(
            "c", "c", "Concentration",
            default=1,
            unit=u.MOLAR.with_prefix(u.MICRO),
            solve=lambda A, e, l: A / (e * l),
        ),
        Variable(
            "e", "ε", "Extinction coefficient",
            default=100_000,
            unit=u.PER_MOLAR_PER_CENTIMETER,
            solve=lambda A, c, l: A / (c * l),
        ),
        Variable(
            "l", "l", "Path length",
            default=1,
            unit=u.METER.with_prefix(u.CENTI),
            solve=lambda A, c, e: A / (e * c),
        ),
    ),
)

WEIGHT_CONCENTRATION = Calculator(
    name="Weight concentration",
    formula="ρ = M · c",
    target="c",
    variables=(
        Variable(
            "rho", "ρ", "Weight concentration",
            default=1,
            unit=u.GRAM_PER_LITER,
            solve=lambda M, c: M * c,
        ),
        Variable(
            "M", "M", "Molar mass",
            default=1,
            unit=u.GRAM_PER_MOLE,
            solve=lambda rho, c: rho / c,
        ),
        Variable(
            "c", "c", "Concentration",
            default=1,
            unit=u.MOLAR,
            solve=lambda rho, M: rho / M,
        ),
    ),
)

CONCENTRATION = Calculator(
    name="Concentration",
    formula="m = M · c · V",
    target="m",
    variables=(
        Variable(
            "m", "m", "Mass",
            default=37.275,
            unit=u.GRAM,
            solve=lambda M, c, V: M * c * V,
        ),
        Variable(
            "M", "M", "Molar mass",
            default=74.55,  # KCl
            unit=u.GRAM_PER_MOLE,
            solve=lambda m, c, V: m / (c * V),
        ),
        Variable(
            "c", "c", "Concentration",
            default=1,
            unit=u.MOLAR,
            solve=lambda m, M, V: m / (M * V),
        ),
        Variable(
            "V", "V", "Volume",
            default=500,
            unit=u.LITER.with_prefix(u.MILLI),
            solve=lambda m, M, c: m / (M * c),
        ),
    ),
)

DILUTION = Calculator(
    name="Dilution",
    formula="C₁V₁ = C₂V₂",
    target="c1",
    variables=(
        Variable(
            "c1", "C₁", "Concentration 1",
            default=1,
            unit=u.MOLAR,
            solve=lambda V1, c2, V2: c2 * V2 / V1,
        ),
        Variable(
            "V1", "V₁", "Volume 1",
            default=1,
            unit=u.LITER.with_prefix(u.MILLI),
            solve=lambda c1, c2, V2: c2 * V2 / c1,
        ),
        Variable(
            "c2", "C₂", "Concentration 2",
            default=1,
            unit=u.MOLAR,
            solve=lambda c1, V1, V2: c1 * V1 / V2,
        ),
        Variable(
            "V2", "V₂", "Volume 2",
            default=1,
            unit=u.LITER.with_prefix(u.MILLI),
            solve=lambda c1, V1, c2: c1 * V1 / c2,
        ),
    ),
)

# One-dimensional diffusion of a sphere, with D from the Stokes-Einstein equation.
DIFFUSION = Calculator(
    name="Diffusion",
    formula="⟨x²⟩ = 2Dt,  D = kT / 6πηr",
    target="x",
    variables=(
        Variable(
            "x", "x", "Distance",
            default=1,
            unit=u.METER.with_prefix(u.MICRO),
            solve=lambda r, t, n, T: sqrt(2 * BOLTZMANN * T * t / (6 * pi * n * r)),
        ),
        Variable(
            "r", "r", "Radius",
            default=75,
            unit=u.METER.with_prefix(u.NANO),
            solve=lambda x, t, n, T: 2 * BOLTZMANN * T * t / (6 * pi * n * x**2),
        ),
        Variable(
            "t", "t", "Time",
            default=171.72,
            unit=u.SECOND.with_prefix(u.MILLI),
            solve=lambda x, r, n, T: 6 * pi * n * r * x**2 / (2 * BOLTZMANN * T),
        ),
        Variable(
            "n", "η", "Viscosity",
            default=1,
            unit=u.POISE.with_prefix(u.CENTI),
            solve=lambda x, r, t, T: 2 * BOLTZMANN * T * t / (6 * pi * r * x**2),
        ),
        Variable(
            "T", "T", "Temperature",
            default=298.15,
            unit=u.KELVIN,
            solve=lambda x, r, t, n: 6 * pi * n * r * x**2 / (2 * BOLTZMANN * t),
        ),
    ),
)

GAS_LAW = Calculator(
    name="Gas law",
    formula="p · V = n · R · T",
    target="p",
    variables=(
        Variable(
            "p", "p", "Pressure",
            default=1,
            unit=u.BAR,
            solve=lambda V, n, T: n * GAS_CONSTANT * T / V,
        ),
        Variable(
            "V", "V", "Volume",
            default=24.79,
            unit=u.LITER,
            solve=lambda p, n, T: n * GAS_CONSTANT * T / p,
        ),
        Variable(
            "n", "n", "Amount",
            default=1,
            unit=u.MOLE,
            solve=lambda p, V, T: p * V / (GAS_CONSTANT * T),
        ),
        Variable(
            "T", "T", "Temperature",
            default=298.15,
            unit=u.KELVIN,
            solve=lambda p, V, n: p * V / (n * GAS_CONSTANT),
        ),
    ),
)

CALCULATORS = (UV_VIS, WEIGHT_CONCENTRATION, CONCENTRATION, DILUTION, DIFFUSION, GAS_LAW)
