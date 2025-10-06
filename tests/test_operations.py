import pytest
from calcapp.operation import add, subtract, multiply, divide

@pytest.mark.parametrize(
    "a,b,fn,expected",
    [
        (1, 2, add, 3),
        (5, 3, subtract, 2),
        (2, 4, multiply, 8),
        (8, 2, divide, 4),
        (-3, -7, add, -10),
        (2.5, 0.5, multiply, 1.25),
    ],
)
def test_ops(a, b, fn, expected):
    assert fn(a, b) == expected

def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(1, 0)
