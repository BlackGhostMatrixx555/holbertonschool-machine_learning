#!/usr/bin/env python3
"""Calculate the shape of a nested list."""


def matrix_shape(matrix):
    """Return the size of each dimension as a list of integers."""
    shape = []
    while isinstance(matrix, list):
        shape.append(len(matrix))
        if not matrix:
            break
        matrix = matrix[0]
    return shape
