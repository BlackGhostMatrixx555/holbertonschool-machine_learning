#!/usr/bin/env python3
"""Perform element-wise arithmetic on NumPy operands."""


def np_elementwise(mat1, mat2):
    """Return the sum, difference, product and quotient in a tuple."""
    return mat1 + mat2, mat1 - mat2, mat1 * mat2, mat1 / mat2
