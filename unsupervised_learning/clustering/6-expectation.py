#!/usr/bin/env python3
"""Expectation step of the EM algorithm for a GMM."""

import numpy as np

pdf = __import__('5-pdf').pdf


def expectation(X, pi, m, S):
    """Calculates the expectation step in the EM algorithm."""
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None, None

    if not isinstance(pi, np.ndarray) or pi.ndim != 1:
        return None, None

    if not isinstance(m, np.ndarray) or m.ndim != 2:
        return None, None

    if not isinstance(S, np.ndarray) or S.ndim != 3:
        return None, None

    n, d = X.shape
    k = pi.shape[0]

    if n == 0 or d == 0 or k == 0:
        return None, None

    if m.shape != (k, d):
        return None, None

    if S.shape != (k, d, d):
        return None, None

    if not (
        np.issubdtype(X.dtype, np.number)
        and np.issubdtype(pi.dtype, np.number)
        and np.issubdtype(m.dtype, np.number)
        and np.issubdtype(S.dtype, np.number)
    ):
        return None, None

    if not (
        np.all(np.isfinite(X))
        and np.all(np.isfinite(pi))
        and np.all(np.isfinite(m))
        and np.all(np.isfinite(S))
    ):
        return None, None

    if np.any(pi < 0) or not np.isclose(np.sum(pi), 1):
        return None, None

    weighted = np.zeros((k, n))

    for i in range(k):
        P = pdf(X, m[i], S[i])

        if P is None:
            return None, None

        weighted[i] = pi[i] * P

    total = np.sum(weighted, axis=0)

    if np.any(total <= 0) or not np.all(np.isfinite(total)):
        return None, None

    g = weighted / total

    log_likelihood = np.sum(np.log(total))

    return g, log_likelihood
