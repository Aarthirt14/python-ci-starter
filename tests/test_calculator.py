import pytest

from src.calculator import add, divide, multiply, subtract


def test_add_positive_numbers():
    assert add(2, 3) == 5


def test_add_negative_number():
    assert add(-2, 3) == 1


def test_subtract_numbers():
    assert subtract(10, 4) == 6


def test_multiply_numbers():
    assert multiply(3, 4) == 12


def test_divide_numbers():
    assert divide(10, 2) == 5


def test_divide_returns_fraction():
    assert divide(5, 2) == 2.5


def test_divide_by_zero_raises_error():
    with pytest.raises(ZeroDivisionError, match="Cannot divide by zero"):
        divide(10, 0)
