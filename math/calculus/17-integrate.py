#!/usr/bin/env python3
"""Calculate the indefinite integral of a polynomial."""


def poly_integral(poly, C=0):
    """Return the integral coefficients, or None for invalid input."""
    if not isinstance(poly, list) or not poly or type(C) is not int:
        return None
    if any(type(coef) not in (int, float) for coef in poly):
        return None
    integral = [C]
    for i, coef in enumerate(poly, 1):
        if coef % i == 0:
            integral.append(int(coef // i))
        else:
            integral.append(coef / i)
    while len(integral) > 1 and integral[-1] == 0:
        integral.pop()
    return integral
