#!/usr/bin/env python3
"""Finds the optimum number of clusters using variance."""

import numpy as np

kmeans = __import__('1-kmeans').kmeans
variance = __import__('2-variance').variance


def optimum_k(X, kmin=1, kmax=None, iterations=1000):
    """Tests different numbers of clusters to find the optimum k."""
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None, None

    if X.shape[0] == 0 or X.shape[1] == 0:
        return None, None

    if not isinstance(kmin, int) or isinstance(kmin, bool):
        return None, None

    if kmin <= 0:
        return None, None

    if kmax is None:
        kmax = X.shape[0]

    if not isinstance(kmax, int) or isinstance(kmax, bool):
        return None, None

    if kmax <= kmin:
        return None, None

    if not isinstance(iterations, int) or isinstance(iterations, bool):
        return None, None

    if iterations <= 0:
        return None, None

    results = []
    d_vars = []
    first_var = None

    for k in range(kmin, kmax + 1):
        C, clss = kmeans(X, k, iterations)

        if C is None or clss is None:
            return None, None

        var = variance(X, C)

        if var is None:
            return None, None

        if first_var is None:
            first_var = var

        results.append((C, clss))
        d_vars.append(first_var - var)

    return results, d_vars
