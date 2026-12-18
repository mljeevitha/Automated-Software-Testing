import math

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
def modulus(a, b):
    if b == 0:
        raise ValueError("Cannot calculate modulus with zero")
    return a % b

def power(a, b):
    return a ** b

# Scientific operations

def square_root(a):
    if a < 0:
        raise ValueError("Square root of a negative number is not real")
    return math.sqrt(a)

def cube_root(a):
    return math.copysign(abs(a) ** (1 / 3), a)

def factorial(a):
    if isinstance(a, bool) or not isinstance(a, int) or a < 0:
        raise ValueError("Factorial requires a non-negative integer")
    return math.factorial(a)

def logarithm(a):
    if a <= 0:
        raise ValueError("Logarithm requires a positive number")
    return math.log10(a)

def natural_log(a):
    if a <= 0:
        raise ValueError("Natural logarithm requires a positive number")
    return math.log(a)

def absolute(a):
    return abs(a)

# Trigonometric operations
# Input angles are in degrees

def sine(a):
    return math.sin(math.radians(a))

def cosine(a):
    return math.cos(math.radians(a))

def tangent(a):
    if math.isclose(math.cos(math.radians(a)), 0, abs_tol=1e-12):
        raise ValueError("Tangent is undefined at this angle")
    return math.tan(math.radians(a))

# Inverse trigonometric operations
# Results are returned in degrees

def inverse_sine(a):
    return math.degrees(math.asin(a))

def inverse_cosine(a):
    return math.degrees(math.acos(a))

def inverse_tangent(a):
    return math.degrees(math.atan(a))
