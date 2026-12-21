"""The model behind every calculator: an equation, solved for any of its variables."""

import inspect
import math
from collections.abc import Callable, Mapping
from dataclasses import dataclass

from quater.units import Unit


class CalculationError(Exception):
    """The equation has no usable answer. The message is meant for the user."""


@dataclass(frozen=True)
class Variable:
    """One quantity in an equation.

    ``solve`` computes this variable from all the others. Its parameters are the keys
    of those other variables, and it both receives and returns SI values.
    The user can enter it in any unit of the same dimension as ``unit``, which is the
    unit shown initially and the one that ``default`` is expressed in.
    """

    key: str
    symbol: str
    name: str
    default: float
    unit: Unit
    solve: Callable[..., float]

    @property
    def default_si(self) -> float:
        return self.unit.to_si(self.default)


@dataclass(frozen=True)
class Calculator:
    """An equation and the variables it relates. ``target`` is solved for initially."""

    name: str
    formula: str
    variables: tuple[Variable, ...]
    target: str

    def __post_init__(self) -> None:
        """Reject inconsistent definitions at import time rather than on first use."""
        keys = {variable.key for variable in self.variables}
        if len(keys) != len(self.variables):
            raise ValueError(f"{self.name}: variable keys must be unique")
        if self.target not in keys:
            raise ValueError(f"{self.name}: unknown target {self.target!r}")
        for variable in self.variables:
            if set(inspect.signature(variable.solve).parameters) != keys - {variable.key}:
                raise ValueError(
                    f"{self.name}: {variable.key!r} must be solved from all other variables"
                )

    def solve(self, target: str, values: Mapping[str, float]) -> float:
        """Compute ``target`` from the SI ``values`` of the other variables."""
        solver = next(v.solve for v in self.variables if v.key == target)
        known = {v.key: values[v.key] for v in self.variables if v.key != target}

        for variable in self.variables:
            if known.get(variable.key, 0) < 0:
                raise CalculationError(f"{variable.name} can't be below zero")
        try:
            result = solver(**known)
        except ZeroDivisionError:
            raise CalculationError("No solution: this would divide by zero") from None
        except OverflowError:
            result = math.inf
        if not math.isfinite(result):
            raise CalculationError("The result is too large")
        return result
