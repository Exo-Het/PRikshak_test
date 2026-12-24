import pytest

from calculator import Calculator

calc = Calculator()


def test_add():
    assert calc.add(2, 3) == 5


def test_subtract():
    assert calc.subtract(10, 4) == 6


def test_multiply():
    assert calc.multiply(3, 5) == 15


def test_divide():
    assert calc.divide(10, 2) == 5


def test_divide_by_zero():
    with pytest.raises(ValueError):
        calc.divide(10, 0)


def test_percentage():
    assert calc.percentage(25, 100) == 25


def test_average():
    assert calc.average([10, 20, 30]) == 20
