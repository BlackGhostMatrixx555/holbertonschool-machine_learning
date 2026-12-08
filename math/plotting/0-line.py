#!/usr/bin/env python3
"""Plot a cubic sequence as a line graph."""
import numpy as np
import matplotlib.pyplot as plt


def line():
    """Display a solid red line for the cubic sequence."""
    y = np.arange(0, 11) ** 3
    plt.figure(figsize=(6.4, 4.8))
    plt.plot(y, 'r-')
    plt.xlim(0, 10)
    plt.show()
