#!/usr/bin/env python3
"""Transpose a NumPy array."""


def np_transpose(matrix):
    """Return an independent transposed NumPy array."""
    return matrix.transpose().copy()
