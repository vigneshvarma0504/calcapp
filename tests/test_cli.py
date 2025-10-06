from typing import List
from calcapp.cli import parse_line, run_once, repl

def test_parse_line_commands():
    assert parse_line("") == ("empty", [])
    assert parse_line("help") == ("help", [])
    assert parse_line("history") == ("history", [])
    assert parse_line("clear") == ("clear", [])
    assert parse_line("exit") == ("exit", [])
    assert parse_line("add 1 2")[0] == "calc"

def test_run_once_happy_paths():
    from calcapp.calculation import History
    h = History()
    msg = run_once("calc", ["add", "1", "2"], h)
    assert "1.0 + 2.0 = 3.0" in msg or msg.endswith("= 3.0")
    msg2 = run_once("history", [], h)
    assert "1: 1.0 + 2.0 = 3.0" in msg2
    assert "Commands:" in run_once("help", [], h)

def test_run_once_errors_and_clear():
    from calcapp.calculation import History
    h = History()
    assert "Usage" in run_once("calc", ["add", "1"], h)
    assert "Not a number" in run_once("calc", ["add", "x", "2"], h)
    assert "Unknown operation" in run_once("calc", ["pow", "2", "3"], h)
    assert "Cannot divide by zero" in run_once("calc", ["div", "1", "0"], h)
    assert run_once("history", [], h) == "No history."
    assert run_once("clear", [], h) == "History cleared."

def test_repl_integration():
    inputs: List[str] = ["help", "add 3 4", "history", "exit"]
    def fake_input(_: str) -> str:
        return inputs.pop(0)
    outputs: List[str] = []
    def fake_print(msg: str) -> None:
        outputs.append(msg)
    repl(input_fn=fake_input, output_fn=fake_print)
    assert any("Commands:" in o for o in outputs)
    assert any("3.0 + 4.0 = 7.0" in o for o in outputs)
    assert any("1: 3.0 + 4.0 = 7.0" in o for o in outputs)
