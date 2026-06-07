"""A simple calculator module."""


def add(a, b):
    """Add two numbres and return the result."""
    return a + b


def subtract(a, b):
    """Subtrakt two numbers and return the result."""
    return a - b


def multiply(a, b):
    """Multiply two numbers and return the result."""
    return a * b


def divide(a, b):
    """Divide a by b and return the result."""
    if b == 0:
        raise ValueError("Cannot devide by zero")
    return a / b
