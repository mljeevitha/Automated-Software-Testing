
import pytest
import math

from app import (
    add, subtract, multiply, divide, modulus, power,
    square_root, cube_root, factorial, logarithm,
    natural_log, absolute, sine, cosine, tangent,
    inverse_sine, inverse_cosine, inverse_tangent
)

# Basic arithmetic tests

def test_addition():
    assert add(5, 3) == 8

def test_subtraction():
    assert subtract(5, 3) == 2

def test_multiplication():
    assert multiply(5, 3) == 15

def test_division():
    assert divide(10, 2) == 5

def test_division_by_zero():
    with pytest.raises(ValueError):
        divide(10, 0)

def test_modulus():
    assert modulus(10, 3) == 1

def test_power():
    assert power(2, 3) == 8

# Scientific operation tests

def test_square_root():
    assert square_root(25) == 5

def test_negative_square_root():
    with pytest.raises(ValueError):
        square_root(-25)

def test_cube_root():
    assert cube_root(-27) == pytest.approx(-3)

def test_factorial():
    assert factorial(5) == 120

def test_invalid_factorial():
    with pytest.raises(ValueError):
        factorial(-5)

def test_logarithm():
    assert logarithm(100) == 2

def test_natural_log():
    assert natural_log(1) == 0

def test_absolute():
    assert absolute(-10) == 10

# Trigonometric operation tests

def test_sine():
    assert sine(30) == pytest.approx(0.5)

def test_cosine():
    assert cosine(60) == pytest.approx(0.5)

def test_tangent():
    assert tangent(45) == pytest.approx(1)

def test_tangent_undefined():
    with pytest.raises(ValueError):
        tangent(90)

def test_inverse_sine():
    assert inverse_sine(0.5) == pytest.approx(30)

def test_inverse_cosine():
    assert inverse_cosine(0.5) == pytest.approx(60)

def test_inverse_tangent():
    assert inverse_tangent(1) == pytest.approx(45)
