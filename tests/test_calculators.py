from dataclasses import replace

import pytest

from quater.calculator import CalculationError
from quater.calculators import CALCULATORS, CONCENTRATION, DIFFUSION, DILUTION, UV_VIS
from tests.helpers import unit

EVERY_VARIABLE = [
    pytest.param(calculator, variable, id=f"{calculator.name}-{variable.key}")
    for calculator in CALCULATORS
    for variable in calculator.variables
]


@pytest.mark.parametrize(("calculator", "variable"), EVERY_VARIABLE)
def test_every_rearrangement_agrees(calculator, variable):
    """Start from arbitrary inputs, solve the equation, then recover each variable."""
    values = {v.key: v.default_si * (1.3 + i) for i, v in enumerate(calculator.variables)}
    values[calculator.target] = calculator.solve(calculator.target, values)
    assert calculator.solve(variable.key, values) == pytest.approx(values[variable.key])


@pytest.mark.parametrize("calculator", CALCULATORS, ids=lambda c: c.name)
def test_defaults_satisfy_the_equation(calculator):
    """The app opens showing the defaults, so together they must be a correct answer."""
    defaults = {v.key: v.default_si for v in calculator.variables}
    result = calculator.solve(calculator.target, defaults)
    assert result == pytest.approx(defaults[calculator.target], rel=1e-3)


def test_dna_fragment_molarity():
    """60 ng of a 200 bp fragment in 1 µL is 461.54 nM."""
    values = {
        "m": unit("ng").to_si(60),
        "M": unit("bp").to_si(200),
        "V": unit("µL").to_si(1),
    }
    assert unit("nM").from_si(CONCENTRATION.solve("c", values)) == pytest.approx(461.538, rel=1e-5)


def test_zero_division_is_reported():
    with pytest.raises(CalculationError, match="divide by zero"):
        DILUTION.solve("c1", {"V1": 0, "c2": 1, "V2": 1})


def test_impossible_temperature_is_reported():
    with pytest.raises(CalculationError, match="Temperature"):
        DIFFUSION.solve("x", {"r": 1e-9, "t": 1, "n": 1e-3, "T": unit("°C").to_si(-300)})


def test_overflow_is_reported():
    with pytest.raises(CalculationError, match="too large"):
        UV_VIS.solve("A", {"c": 1e200, "e": 1e200, "l": 1})


def test_inconsistent_definitions_are_rejected():
    first, *rest = DILUTION.variables
    with pytest.raises(ValueError, match="target"):
        replace(DILUTION, target="nope")
    with pytest.raises(ValueError, match="solved from"):
        replace(DILUTION, variables=(replace(first, solve=lambda V1: V1), *rest))
    with pytest.raises(ValueError, match="unique"):
        replace(DILUTION, variables=(first, first, *rest))
