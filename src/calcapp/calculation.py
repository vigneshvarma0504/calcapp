"""Calculation entity, factory, and in-memory history."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Callable, List, Tuple

from .operation import OP_SYMBOLS

OperationFn = Callable[[float, float], float]

@dataclass(frozen=True)
class Calculation:
    a: float
    b: float
    symbol: str
    op: OperationFn

    def value(self) -> float:
        return self.op(self.a, self.b)

class CalculationFactory:
    @staticmethod
    def create(opKey: str, a: float, b: float) -> Calculation:
        if opKey not in OP_SYMBOLS:
            raise ValueError(f"Unknown operation: {opKey}")
        symbol, fn = OP_SYMBOLS[opKey]
        return Calculation(a=a, b=b, symbol=symbol, op=fn)

class History:
    """Simple in-memory history for a single session."""
    def __init__(self) -> None:
        self._items: List[Calculation] = []

    def add(self, calc: Calculation) -> None:
        self._items.append(calc)

    def clear(self) -> None:
        self._items.clear()

    def last(self) -> Calculation | None:
        return self._items[-1] if self._items else None

    def all(self) -> Tuple[Calculation, ...]:
        return tuple(self._items)
