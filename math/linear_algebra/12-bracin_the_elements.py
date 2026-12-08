#!/usr/bin/env python3
"""Perform element-wise arithmetic using NumPy."""
import numpy as np


def np_elementwise(mat1, mat2):
    """Return the sum, difference, product and quotient in a tuple."""
    a = np.asarray(mat1)
    b = np.asarray(mat2)
    return a + b, a - b, a * b, a / b
