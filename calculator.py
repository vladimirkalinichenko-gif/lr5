def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero!")
    return a / b

def is_even(number):
    return number % 2 == 0

import pytest
from calculator import add, subtract, multiply, divide, is_even

# Самые простые тесты
def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0

def test_subtract():
    assert subtract(5, 3) == 2
    assert subtract(10, 10) == 0

def test_multiply():
    assert multiply(3, 4) == 12
    assert multiply(0, 5) == 0

# Тест с проверкой исключения
def test_divide_by_zero():
    with pytest.raises(ValueError, match="Cannot divide by zero!"):
        divide(10, 0)

# Тест с несколькими утверждениями
def test_is_even():
    assert is_even(4) == True
    assert is_even(7) == False
    assert is_even(0) == True