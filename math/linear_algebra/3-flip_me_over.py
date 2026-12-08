#!/usr/bin/env python3
"""Transpose a two-dimensional matrix."""


def matrix_transpose(matrix):
    """Return a new matrix with rows and columns exchanged."""
    return [list(column) for column in zip(*matrix)]
