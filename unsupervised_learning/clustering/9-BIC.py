#!/usr/bin/env python3
"""Determines the best number of clusters using the BIC."""

import numpy as np

expectation_maximization = __import__('8-EM').expectation_maximization


def BIC(X, kmin=1, kmax=None, iterations=1000,
        tol=1e-5, verbose=False):
    """Finds the best number of clusters for a GMM using BIC."""
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None, None, None, None

    if not np.issubdtype(X.dtype, np.number):
        return None, None, None, None

    if not np.all(np.isfinite(X)):
        return None, None, None, None

    n, d = X.shape

    if n == 0 or d == 0:
        return None, None, None, None

    if not isinstance(kmin, int) or isinstance(kmin, bool):
        return None, None, None, None

    if kmin <= 0 or kmin > n:
        return None, None, None, None

    if kmax is None:
        kmax = n

    if not isinstance(kmax, int) or isinstance(kmax, bool):
        return None, None, None, None

    if kmax < kmin or kmax > n:
        return None, None, None, None

    if not isinstance(iterations, int) or isinstance(iterations, bool):
        return None, None, None, None

    if iterations <= 0:
        return None, None, None, None

    if not isinstance(tol, (int, float)) or isinstance(tol, bool):
        return None, None, None, None

    if tol < 0 or not np.isfinite(tol):
        return None, None, None, None

    if not isinstance(verbose, bool):
        return None, None, None, None

    log_likelihoods = np.zeros(kmax - kmin + 1)
    bics = np.zeros(kmax - kmin + 1)

    best_k = None
    best_result = None
    best_bic = np.inf

    for i, k in enumerate(range(kmin, kmax + 1)):
        pi, m, S, g, log_likelihood = expectation_maximization(
            X, k, iterations, tol, verbose
        )

        if (
            pi is None or m is None or S is None
            or g is None or log_likelihood is None
        ):
            return None, None, None, None

        log_likelihoods[i] = log_likelihood

        p = (
            k - 1
            + k * d
            + k * d * (d + 1) / 2
        )

        bics[i] = p * np.log(n) - 2 * log_likelihood

        if bics[i] < best_bic:
            best_bic = bics[i]
            best_k = k
            best_result = (pi, m, S)

    return best_k, best_result, log_likelihoods, bics
