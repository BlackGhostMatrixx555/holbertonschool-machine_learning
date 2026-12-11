#!/usr/bin/env python3
"""Calculate the derivative of a polynomial."""


def poly_derivative(poly):
    """Return the derivative coefficients, or None for invalid input."""
    if not isinstance(poly, list) or not poly:
        return None
    if any(type(coef) not in (int, float) for coef in poly):
        return None
    derivative = [i * coef for i, coef in enumerate(poly) if i > 0]
    if not any(derivative):
        return [0]
    return derivative
