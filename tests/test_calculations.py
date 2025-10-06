import pytest
from calcapp.calculation import CalculationFactory, History

@pytest.mark.parametrize(
    "op,a,b,expected",
    [
        ("add", 1, 2, 3),
        ("+", 1, 2, 3),
        ("sub", 5, 3, 2),
        ("-", 5, 3, 2),
        ("mul", 2, 4, 8),
        ("*", 2, 4, 8),
        ("div", 8, 2, 4),
        ("/", 8, 2, 4),
    ],
)
def test_factory_and_value(op, a, b, expected):
    c = CalculationFactory.create(op, a, b)
    assert c.value() == expected

def test_factory_unknown():
    with pytest.raises(ValueError):
        CalculationFactory.create("pow", 2, 3)

def test_history_add_last_clear():
    h = History()
    assert h.last() is None
    c1 = CalculationFactory.create("add", 1, 1)
    h.add(c1)
    assert h.last() == c1
    assert len(h.all()) == 1
    h.clear()
    assert len(h.all()) == 0
    assert h.last() is None
