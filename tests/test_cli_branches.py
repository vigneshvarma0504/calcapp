from calcapp.cli import parse_line, run_once, help_text
from calcapp.calculation import History

def test_parse_line_case_insensitive_aliases():
    # Exercise lowercasing paths thoroughly
    assert parse_line("HELP") == ("help", [])
    assert parse_line("H") == ("help", [])
    assert parse_line("HISTORY") == ("history", [])
    assert parse_line("CLEAR") == ("clear", [])
    assert parse_line("EXIT") == ("exit", [])
    assert parse_line("QUIT") == ("exit", [])
    assert parse_line("Q") == ("exit", [])

def test_help_and_clear_run_paths():
    h = History()
    # help branch produces the canonical help text
    assert "Commands:" in run_once("help", [], h)
    # clear branch returns confirmation regardless of current history
    assert run_once("clear", [], h) == "History cleared."
    # build non-empty history, then clear again
    _ = run_once("calc", ["add", "1", "2"], h)
    assert run_once("clear", [], h) == "History cleared."
    # history now empty again
    assert run_once("history", [], h) == "No history."
    # ensure help_text itself is covered directly
    txt = help_text()
    assert "add|+ a b" in txt and "exit" in txt
