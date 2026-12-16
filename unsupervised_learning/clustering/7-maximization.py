#!/usr/bin/env python3
"""Maximization step of the EM algorithm for a GMM."""

import numpy as np


def maximization(X, g):
    """Calculates the maximization step in the EM algorithm."""
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None, None, None

    if not isinstance(g, np.ndarray) or g.ndim != 2:
        return None, None, None

    n, d = X.shape
    k = g.shape[0]

    if n == 0 or d == 0 or k == 0:
        return None, None, None

    if g.shape[1] != n:
        return None, None, None

    if not (
        np.issubdtype(X.dtype, np.number)
        and np.issubdtype(g.dtype, np.number)
    ):
        return None, None, None

    if not (
        np.all(np.isfinite(X))
        and np.all(np.isfinite(g))
    ):
        return None, None, None

    if np.any(g < 0):
        return None, None, None

    N = np.sum(g, axis=1)

    if np.any(N <= 0):
        return None, None, None

    pi = N / n

    m = np.matmul(g, X) / N[:, np.newaxis]

    S = np.zeros((k, d, d))

    for j in range(k):
        diff = X - m[j]

        S[j] = np.matmul(
            g[j] * diff.T,
            diff
        ) / N[j]

    return pi, m, S
