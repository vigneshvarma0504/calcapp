"""Primitive arithmetic operations with basic validation."""
from typing import Tuple

NumberPair = Tuple[float, float]

def _ensure_two_numbers(args: Tuple[float, float]) -> NumberPair:
    # LBYL: Look Before You Leap – validate shape ahead of time
    if len(args) != 2:
        raise ValueError("Exactly two operands are required.")
    return args

def add(a: float, b: float) -> float:
    return a + b

def subtract(a: float, b: float) -> float:
    return a - b

def multiply(a: float, b: float) -> float:
    return a * b

def divide(a: float, b: float) -> float:
    # EAFP: raise if invalid
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b

OP_SYMBOLS = {
    "add": ("+", add),
    "+": ("+", add),
    "sub": ("-", subtract),
    "-": ("-", subtract),
    "subtract": ("-", subtract),
    "mul": ("*", multiply),
    "*": ("*", multiply),
    "multiply": ("*", multiply),
    "div": ("/", divide),
    "/": ("/", divide),
    "divide": ("/", divide),
}
