#!/usr/bin/env python3
"""Multiply two two-dimensional matrices."""


def mat_mul(mat1, mat2):
    """Return the matrix product or None for incompatible shapes."""
    if not mat1 or not mat2 or len(mat1[0]) != len(mat2):
        return None
    columns = list(zip(*mat2))
    return [[sum(a * b for a, b in zip(row, col)) for col in columns]
            for row in mat1]
