import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import pytest
from calculator import operations as ops


@pytest.mark.parametrize(
    "a,b,expected",
    [
        (0, 0, 0.0),
        (1, 2, 3.0),
        (-1, 1.5, 0.5),
        (1e9, 1e9, 2e9),
    ],
)
def test_add(a, b, expected):
    assert ops.add(a, b) == expected


@pytest.mark.parametrize(
    "a,b,expected",
    [
        (0, 0, 0.0),
        (5, 2, 3.0),
        (-1, 1.5, -2.5),
    ],
)
def test_sub(a, b, expected):
    assert ops.sub(a, b) == expected


@pytest.mark.parametrize(
    "a,b,expected",
    [
        (0, 0, 0.0),
        (3, 2, 6.0),
        (-1, 1.5, -1.5),
    ],
)
def test_mul(a, b, expected):
    assert ops.mul(a, b) == expected


@pytest.mark.parametrize(
    "a,b,expected",
    [
        (6, 2, 3.0),
        (-3, 1.5, -2.0),
    ],
)
def test_div(a, b, expected):
    assert ops.div(a, b) == expected


def test_div_by_zero():
    with pytest.raises(ZeroDivisionError) as ei:
        ops.div(1, 0)
    assert "division by zero" in str(ei.value)
