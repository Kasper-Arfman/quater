"""Units of measurement and their conversion to SI.

Calculations only ever see SI values; units exist at the edges, where numbers are
read from or shown to the user. A unit is a linear map ``si = value * factor + offset``,
optionally scaled by a metric prefix.

Volumes in cups, gallons and the like are US customary units.
"""

from dataclasses import dataclass, replace
from enum import Enum, auto

AVOGADRO = 6.02214076e23  # 1/mol

# Average molar masses of the building blocks of biopolymers (kg/mol)
BASE_PAIR_MASS = 0.650  # double-stranded DNA
DNA_NUCLEOTIDE_MASS = 0.330  # single-stranded DNA
RNA_NUCLEOTIDE_MASS = 0.340  # single-stranded RNA
AMINO_ACID_MASS = 0.110

POUND_MASS = 0.45359237  # kg
INCH_LENGTH = 0.0254  # m
FOOT_LENGTH = 12 * INCH_LENGTH
GALLON_VOLUME = 231 * INCH_LENGTH**3  # m³


class Dimension(Enum):
    """The physical quantity that a unit measures."""

    ABSORBANCE = auto()
    AMOUNT = auto()
    CONCENTRATION = auto()
    EXTINCTION = auto()
    LENGTH = auto()
    MASS = auto()
    MASS_CONCENTRATION = auto()
    MOLAR_MASS = auto()
    PRESSURE = auto()
    TEMPERATURE = auto()
    TIME = auto()
    VISCOSITY = auto()
    VOLUME = auto()


@dataclass(frozen=True)
class Prefix:
    symbol: str
    name: str
    factor: float


MEGA = Prefix("M", "mega", 1e6)
KILO = Prefix("k", "kilo", 1e3)
NO_PREFIX = Prefix("", "no prefix", 1.0)
DECI = Prefix("d", "deci", 1e-1)
CENTI = Prefix("c", "centi", 1e-2)
MILLI = Prefix("m", "milli", 1e-3)
MICRO = Prefix("µ", "micro", 1e-6)
NANO = Prefix("n", "nano", 1e-9)
PICO = Prefix("p", "pico", 1e-12)
FEMTO = Prefix("f", "femto", 1e-15)

PREFIXES = (MEGA, KILO, NO_PREFIX, DECI, CENTI, MILLI, MICRO, NANO, PICO, FEMTO)


@dataclass(frozen=True)
class Unit:
    """A unit, such as gram, and the prefix it is used with, such as milli.

    ``factor`` and ``offset`` convert the unit without its prefix. ``prefixes`` are the
    ones that make sense for it, besides none at all.
    """

    base_symbol: str
    name: str
    dimension: Dimension
    factor: float = 1.0
    offset: float = 0.0
    prefixes: tuple[Prefix, ...] = ()
    prefix: Prefix = NO_PREFIX

    @property
    def symbol(self) -> str:
        return self.prefix.symbol + self.base_symbol

    def accepts(self, prefix: Prefix) -> bool:
        return prefix == NO_PREFIX or prefix in self.prefixes

    def with_prefix(self, prefix: Prefix) -> "Unit":
        if not self.accepts(prefix):
            raise ValueError(f"{self.name} can't be used with the prefix {prefix.name}")
        return replace(self, prefix=prefix)

    def to_si(self, value: float) -> float:
        return value * self.prefix.factor * self.factor + self.offset

    def from_si(self, value: float) -> float:
        return (value - self.offset) / (self.prefix.factor * self.factor)


# Absorbance (dimensionless)
ABSORBANCE_UNIT = Unit("AU", "absorbance", Dimension.ABSORBANCE, prefixes=(MILLI,))

# Amount (mol)
MOLE = Unit("mol", "mole", Dimension.AMOUNT, prefixes=(MILLI, MICRO, NANO, PICO, FEMTO))
MOLECULE = Unit("count", "molecules", Dimension.AMOUNT, 1 / AVOGADRO)

# Concentration (mol/m³)
MOLAR = Unit(
    "M", "molar", Dimension.CONCENTRATION, 1e3, prefixes=(MILLI, MICRO, NANO, PICO, FEMTO)
)
MOLE_PER_CUBIC_METER = Unit("mol/m³", "", Dimension.CONCENTRATION)

# Molar extinction coefficient (m²/mol). These don't take prefixes, because a prefix
# would apply to only a part of the unit: 1 mM⁻¹cm⁻¹ is 1000 M⁻¹cm⁻¹.
PER_MILLIMOLAR_PER_CENTIMETER = Unit("mM⁻¹cm⁻¹", "", Dimension.EXTINCTION, 100.0)
SQUARE_METER_PER_MOLE = Unit("m²/mol", "", Dimension.EXTINCTION)
PER_MOLAR_PER_CENTIMETER = Unit("M⁻¹cm⁻¹", "", Dimension.EXTINCTION, 0.1)
SQUARE_CENTIMETER_PER_MOLE = Unit("cm²/mol", "", Dimension.EXTINCTION, 1e-4)

# Length (m)
METER = Unit("m", "meter", Dimension.LENGTH, prefixes=(KILO, CENTI, MILLI, MICRO, NANO, PICO))
YARD = Unit("yd", "yard", Dimension.LENGTH, 3 * FOOT_LENGTH)
FOOT = Unit("ft", "foot", Dimension.LENGTH, FOOT_LENGTH)
INCH = Unit("in", "inch", Dimension.LENGTH, INCH_LENGTH)
ANGSTROM = Unit("Å", "ångström", Dimension.LENGTH, 1e-10)

# Mass (kg)
POUND = Unit("lb", "pound", Dimension.MASS, POUND_MASS)
OUNCE = Unit("oz", "ounce", Dimension.MASS, POUND_MASS / 16)
GRAM = Unit("g", "gram", Dimension.MASS, 1e-3, prefixes=(KILO, MILLI, MICRO, NANO, PICO))

# Mass concentration (kg/m³)
_GRAM_PREFIXES = (MILLI, MICRO, NANO, PICO)
GRAM_PER_MICROLITER = Unit(
    "g/µL", "", Dimension.MASS_CONCENTRATION, 1e6, prefixes=_GRAM_PREFIXES
)
GRAM_PER_MILLILITER = Unit(
    "g/mL", "", Dimension.MASS_CONCENTRATION, 1e3, prefixes=_GRAM_PREFIXES
)
POUND_PER_GALLON = Unit("lb/gal", "", Dimension.MASS_CONCENTRATION, POUND_MASS / GALLON_VOLUME)
GRAM_PER_DECILITER = Unit("g/dL", "", Dimension.MASS_CONCENTRATION, 10.0, prefixes=_GRAM_PREFIXES)
WEIGHT_PERCENT = Unit("% (w/v)", "", Dimension.MASS_CONCENTRATION, 10.0)
OUNCE_PER_GALLON = Unit(
    "oz/gal", "", Dimension.MASS_CONCENTRATION, POUND_MASS / 16 / GALLON_VOLUME
)
GRAM_PER_LITER = Unit("g/L", "", Dimension.MASS_CONCENTRATION, prefixes=_GRAM_PREFIXES)

# Molar mass (kg/mol)
BASE_PAIR = Unit(
    "bp", "base pairs", Dimension.MOLAR_MASS, BASE_PAIR_MASS, prefixes=(MEGA, KILO)
)
RNA_NUCLEOTIDE = Unit("nt RNA", "", Dimension.MOLAR_MASS, RNA_NUCLEOTIDE_MASS)
DNA_NUCLEOTIDE = Unit("nt DNA", "", Dimension.MOLAR_MASS, DNA_NUCLEOTIDE_MASS)
AMINO_ACID = Unit("aa", "amino acids", Dimension.MOLAR_MASS, AMINO_ACID_MASS)
GRAM_PER_MOLE = Unit("g/mol", "", Dimension.MOLAR_MASS, 1e-3, prefixes=(KILO,))
DALTON = Unit("Da", "dalton", Dimension.MOLAR_MASS, 1e-3, prefixes=(MEGA, KILO))

# Pressure (Pa)
ATMOSPHERE = Unit("atm", "atmosphere", Dimension.PRESSURE, 101_325.0)
BAR = Unit("bar", "", Dimension.PRESSURE, 1e5, prefixes=(MILLI, MICRO))
POUND_PER_SQUARE_INCH = Unit(
    "psi", "", Dimension.PRESSURE, POUND_MASS * 9.80665 / INCH_LENGTH**2
)
INCH_OF_MERCURY = Unit("inHg", "", Dimension.PRESSURE, 25.4 * 133.322387415)
MILLIMETER_OF_MERCURY = Unit("mmHg", "", Dimension.PRESSURE, 133.322387415)
TORR = Unit("Torr", "", Dimension.PRESSURE, 101_325 / 760, prefixes=(MILLI,))
PASCAL = Unit("Pa", "pascal", Dimension.PRESSURE, prefixes=(MEGA, KILO))

# Temperature (K)
KELVIN = Unit("K", "kelvin", Dimension.TEMPERATURE)
CELSIUS = Unit("°C", "Celsius", Dimension.TEMPERATURE, offset=273.15)
FAHRENHEIT = Unit("°F", "Fahrenheit", Dimension.TEMPERATURE, 5 / 9, offset=459.67 * 5 / 9)
RANKINE = Unit("°R", "Rankine", Dimension.TEMPERATURE, 5 / 9)

# Time (s)
YEAR = Unit("years", "", Dimension.TIME, 365.25 * 86_400)
WEEK = Unit("weeks", "", Dimension.TIME, 7 * 86_400.0)
DAY = Unit("days", "", Dimension.TIME, 86_400.0)
HOUR = Unit("h", "hour", Dimension.TIME, 3600.0)
MINUTE = Unit("min", "minute", Dimension.TIME, 60.0)
SECOND = Unit("s", "second", Dimension.TIME, prefixes=(MILLI, MICRO, NANO))

# Viscosity (Pa·s)
POUND_PER_FOOT_SECOND = Unit("lb/(ft·s)", "", Dimension.VISCOSITY, POUND_MASS / FOOT_LENGTH)
PASCAL_SECOND = Unit("Pa·s", "", Dimension.VISCOSITY, prefixes=(MILLI, MICRO))
POISE = Unit("P", "poise", Dimension.VISCOSITY, 0.1, prefixes=(CENTI,))

# Volume (m³)
CUBIC_METER = Unit("m³", "", Dimension.VOLUME)
CUBIC_FOOT = Unit("ft³", "", Dimension.VOLUME, FOOT_LENGTH**3)
GALLON = Unit("gal", "gallon", Dimension.VOLUME, GALLON_VOLUME)
LITER = Unit("L", "liter", Dimension.VOLUME, 1e-3, prefixes=(DECI, MILLI, MICRO, NANO, PICO))
QUART = Unit("quart", "", Dimension.VOLUME, GALLON_VOLUME / 4)
PINT = Unit("pint", "", Dimension.VOLUME, GALLON_VOLUME / 8)
CUP = Unit("cup", "", Dimension.VOLUME, GALLON_VOLUME / 16)
FLUID_OUNCE = Unit("fl oz", "", Dimension.VOLUME, GALLON_VOLUME / 128)
CUBIC_INCH = Unit("in³", "", Dimension.VOLUME, INCH_LENGTH**3)
TABLESPOON = Unit("tbsp", "", Dimension.VOLUME, GALLON_VOLUME / 256)
TEASPOON = Unit("tsp", "", Dimension.VOLUME, GALLON_VOLUME / 768)

UNITS = tuple(value for value in list(vars().values()) if isinstance(value, Unit))


def units_of(dimension: Dimension) -> tuple[Unit, ...]:
    """All units that measure ``dimension``, without prefixes, from large to small."""
    units = (unit for unit in UNITS if unit.dimension is dimension)
    return tuple(sorted(units, key=lambda unit: unit.factor, reverse=True))


def prefixes_of(dimension: Dimension) -> tuple[Prefix, ...]:
    """The prefixes used by any unit of ``dimension``, from large to small."""
    units = units_of(dimension)
    return tuple(prefix for prefix in PREFIXES if any(unit.accepts(prefix) for unit in units))
