"""Reading and writing numbers the way a person at the bench would."""

import math
import re

SIGNIFICANT_DIGITS = 5
THIN_SPACE = "\u2009"  # thousands separator; unlike a comma, never mistaken for a decimal

_PARTIAL_NUMBER = re.compile(r"-?\d*\.?\d*(e[+-]?\d*)?")


def normalize(text: str) -> str:
    """Strip spacing and accept a decimal comma, which many phone keyboards produce."""
    text = "".join(text.split()).lower()
    if text.count(",") == 1 and "." not in text:
        return text.replace(",", ".")
    return text.replace(",", "")


def is_partial_number(text: str) -> bool:
    """Whether ``text`` could still become a number by typing more characters."""
    return _PARTIAL_NUMBER.fullmatch(normalize(text)) is not None


def parse_number(text: str) -> float | None:
    """Read a finite number, or return None if ``text`` isn't one."""
    text = normalize(text)
    if not is_partial_number(text):
        return None
    try:
        value = float(text)
    except ValueError:
        return None
    return value if math.isfinite(value) else None


def format_number(value: float) -> str:
    """Show ``value`` to five significant digits, without dropping whole digits."""
    if value == 0:
        return "0"
    if not 1e-3 <= abs(value) < 1e9:
        mantissa, exponent = f"{value:.{SIGNIFICANT_DIGITS - 1}e}".split("e")
        return f"{_strip_zeros(mantissa)}e{int(exponent)}"
    decimals = max(0, SIGNIFICANT_DIGITS - 1 - math.floor(math.log10(abs(value))))
    return _strip_zeros(f"{value:,.{decimals}f}").replace(",", THIN_SPACE)


def _strip_zeros(text: str) -> str:
    return text.rstrip("0").rstrip(".") if "." in text else text
