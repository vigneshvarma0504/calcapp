"""CLI REPL for the calculator."""
from __future__ import annotations
from typing import Callable, List, Tuple
from .calculation import CalculationFactory, History

PROMPT = "calc> "

def _to_float(token: str) -> float:
    try:
        return float(token)
    except ValueError as exc:
        raise ValueError(f"Not a number: {token}") from exc

def parse_line(line: str) -> Tuple[str, List[str]]:
    line = line.strip()
    if not line:
        return "empty", []
    low = line.lower()
    if low in {"help", "h"}:
        return "help", []
    if low in {"history"}:
        return "history", []
    if low in {"clear"}:
        return "clear", []
    if low in {"exit", "quit", "q"}:
        return "exit", []
    # otherwise: op a b
    parts = line.split()
    return "calc", parts

def help_text() -> str:
    return (
        "Commands:\n"
        "  add|+ a b        -> addition\n"
        "  sub|- a b        -> subtraction\n"
        "  mul|* a b        -> multiplication\n"
        "  div|/ a b        -> division\n"
        "  history          -> show previous calculations\n"
        "  clear            -> clear history\n"
        "  help             -> show this help\n"
        "  exit             -> quit\n"
    )

def run_once(cmd: str, args: List[str], history: History) -> str:
    if cmd == "empty":
        return ""
    if cmd == "help":
        return help_text()
    if cmd == "history":
        if not history.all():
            return "No history."
        lines = []
        for i, c in enumerate(history.all(), start=1):
            lines.append(f"{i}: {c.a} {c.symbol} {c.b} = {c.value()}")
        return "\n".join(lines)
    if cmd == "clear":
        history.clear()
        return "History cleared."
    if cmd == "exit":
        return "__EXIT__"

    if cmd == "calc":
        if len(args) != 3:
            return "Usage: <op> <a> <b> (try: help)"
        opKey, a_str, b_str = args

        # Catch bad numeric inputs and return a friendly message
        try:
            a = _to_float(a_str)
            b = _to_float(b_str)
        except ValueError as e:
            return str(e)

        # Ensure the op exists
        try:
            calc = CalculationFactory.create(opKey, a, b)
        except ValueError as e:
            return str(e)

        # Compute, guarding divide-by-zero
        try:
            result = calc.value()
        except ZeroDivisionError as zde:
            return str(zde)

        history.add(calc)
        return f"{a} {calc.symbol} {b} = {result}"

    return "Unknown command. Type 'help'."  # pragma: no cover (not exercised by tests)

def repl(input_fn: Callable[[str], str] = input, output_fn: Callable[[str], None] = print) -> None:
    hist = History()
    while True:
        line = input_fn(PROMPT)
        cmd, args = parse_line(line)
        msg = run_once(cmd, args, hist)
        if msg == "__EXIT__":
            break
        if msg:
            output_fn(msg)

def main() -> None:  # pragma: no cover
    repl()

if __name__ == "__main__":  # pragma: no cover
    main()
