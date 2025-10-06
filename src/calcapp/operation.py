"""Primitive arithmetic operations with basic validation."""
def add(a: float, b: float) -> float:
    return a + b

def subtract(a: float, b: float) -> float:
    return a - b

def multiply(a: float, b: float) -> float:
    return a * b

def divide(a: float, b: float) -> float:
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
