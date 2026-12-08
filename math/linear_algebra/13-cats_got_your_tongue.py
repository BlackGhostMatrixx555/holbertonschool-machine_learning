#!/usr/bin/env python3
"""Concatenate array-like objects using NumPy."""
import numpy as np


def np_cat(mat1, mat2, axis=0):
    """Return a new array concatenated along the specified axis."""
    return np.concatenate((mat1, mat2), axis=axis)
