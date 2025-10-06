from calcapp.cli import parse_line, run_once
from calcapp.calculation import History

def test_run_once_empty_and_exit():
    h = History()
    # empty returns nothing
    assert run_once("empty", [], h) == ""
    # exit returns sentinel so repl can stop
    assert run_once("exit", [], h) == "__EXIT__"

def test_parse_line_aliases():
    assert parse_line("h") == ("help", [])
    assert parse_line("quit") == ("exit", [])
    assert parse_line("q") == ("exit", [])
