#!/usr/bin/env python3
"""Perform element-wise addition of two 2D matrices."""


def add_matrices2D(mat1, mat2):
    """Return a new sum matrix or None if the shapes differ."""
    if len(mat1) != len(mat2):
        return None
    if mat1 and len(mat1[0]) != len(mat2[0]):
        return None
    return [[a + b for a, b in zip(row1, row2)]
            for row1, row2 in zip(mat1, mat2)]
