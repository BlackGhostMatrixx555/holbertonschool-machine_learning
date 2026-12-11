#!/usr/bin/env python3
"""Calculate the sum of the squares of consecutive integers."""


def summation_i_squared(n):
    """Return the sum of squares from 1 to n, or None if invalid."""
    if type(n) is not int or n < 1:
        return None
    return n * (n + 1) * (2 * n + 1) // 6
