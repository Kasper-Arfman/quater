import pytest

from quater import units as u
from tests.helpers import ALL_UNITS, unit


@pytest.mark.parametrize("unit", ALL_UNITS, ids=lambda unit: unit.symbol)
def test_conversion_round_trips(unit):
    assert unit.from_si(unit.to_si(12.5)) == pytest.approx(12.5)


@pytest.mark.parametrize(
    ("value", "source", "target", "expected"),
    [
        (0, "°C", "K", 273.15),
        (60, "°F", "K", 288.70556),
        (212, "°F", "°C", 100),
        (491.67, "°R", "°C", 0),
        (1, "M", "nM", 1e9),
        (1, "mM", "mol/m³", 1),
        (1, "% (w/v)", "g/L", 10),
        (1, "g/L", "ng/µL", 1000),
        (1, "mg/mL", "µg/µL", 1),
        (100, "mg/dL", "g/L", 1),
        (1, "lb/gal", "g/L", 119.826427),
        (1, "kbp", "kDa", 650),
        (1, "MDa", "kg/mol", 1000),
        (1, "m²/mol", "M⁻¹cm⁻¹", 10),
        (1, "mM⁻¹cm⁻¹", "M⁻¹cm⁻¹", 1000),
        (1, "M⁻¹cm⁻¹", "cm²/mol", 1000),
        (1, "h", "min", 60),
        (1, "days", "h", 24),
        (1, "in", "cm", 2.54),
        (1, "yd", "ft", 3),
        (1, "nm", "Å", 10),
        (1, "kg", "g", 1000),
        (1, "lb", "g", 453.59237),
        (1, "oz", "g", 28.349523),
        (1, "gal", "L", 3.785411784),
        (1, "gal", "quart", 4),
        (1, "fl oz", "mL", 29.5735296),
        (1, "tbsp", "tsp", 3),
        (1, "ft³", "L", 28.316847),
        (1, "atm", "mbar", 1013.25),
        (1, "atm", "psi", 14.695949),
        (1, "atm", "Torr", 760),
        (1, "atm", "inHg", 29.921252),
        (1, "MPa", "bar", 10),
        (1, "cP", "mPa·s", 1),
        (1, "lb/(ft·s)", "cP", 1488.16394),
    ],
)
def test_known_conversions(value, source, target, expected):
    source, target = unit(source), unit(target)
    assert source.dimension is target.dimension
    assert target.from_si(source.to_si(value)) == pytest.approx(expected, rel=1e-6, abs=1e-9)


def test_symbols_are_unambiguous():
    symbols = [unit.symbol for unit in ALL_UNITS]
    assert len(set(symbols)) == len(symbols)


def test_unsuitable_prefixes_are_rejected():
    with pytest.raises(ValueError, match="ounce"):
        u.OUNCE.with_prefix(u.NANO)


@pytest.mark.parametrize("dimension", u.Dimension)
def test_choices_are_listed_from_large_to_small(dimension):
    factors = [unit.factor for unit in u.units_of(dimension)]
    assert factors
    assert factors == sorted(factors, reverse=True)
    prefixes = [prefix.factor for prefix in u.prefixes_of(dimension)]
    assert prefixes == sorted(prefixes, reverse=True)
