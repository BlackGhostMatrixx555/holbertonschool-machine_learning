#!/usr/bin/env python3
"""Transpose an array-like object using NumPy."""
import numpy as np


def np_transpose(matrix):
    """Return an independent transposed NumPy array."""
    return np.transpose(matrix).copy()
