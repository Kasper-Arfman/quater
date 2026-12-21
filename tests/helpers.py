from quater.units import UNITS, Unit

ALL_UNITS = [unit.with_prefix(p) for unit in UNITS for p in (unit.prefix, *unit.prefixes)]


def unit(symbol: str) -> Unit:
    """Look up a unit, including any prefix, by how it is displayed."""
    return next(unit for unit in ALL_UNITS if unit.symbol == symbol)
