#!/usr/bin/env python3
"""Perform element-wise addition of two arrays."""


def add_arrays(arr1, arr2):
    """Return the sum of equally sized arrays or None."""
    if len(arr1) != len(arr2):
        return None
    return [a + b for a, b in zip(arr1, arr2)]
