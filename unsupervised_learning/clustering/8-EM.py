#!/usr/bin/env python3
"""Performs the EM algorithm for a GMM."""

import numpy as np

initialize = __import__('4-initialize').initialize
expectation = __import__('6-expectation').expectation
maximization = __import__('7-maximization').maximization


def expectation_maximization(
        X, k, iterations=1000, tol=1e-5, verbose=False):
    """Performs the expectation maximization algorithm for a GMM."""
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None, None, None, None, None

    if not isinstance(k, int) or isinstance(k, bool) or k <= 0:
        return None, None, None, None, None

    if not isinstance(iterations, int) or isinstance(iterations, bool):
        return None, None, None, None, None

    if iterations <= 0:
        return None, None, None, None, None

    if not isinstance(tol, (int, float)) or isinstance(tol, bool):
        return None, None, None, None, None

    if tol < 0 or not np.isfinite(tol):
        return None, None, None, None, None

    if not isinstance(verbose, bool):
        return None, None, None, None, None

    n, d = X.shape

    if n == 0 or d == 0 or k > n:
        return None, None, None, None, None

    if not np.issubdtype(X.dtype, np.number):
        return None, None, None, None, None

    if not np.all(np.isfinite(X)):
        return None, None, None, None, None

    pi, m, S = initialize(X, k)

    if pi is None or m is None or S is None:
        return None, None, None, None, None

    g, log_likelihood = expectation(X, pi, m, S)

    if g is None or log_likelihood is None:
        return None, None, None, None, None

    if verbose:
        print(
            f"Log Likelihood after 0 iterations: "
            f"{log_likelihood:.5f}"
        )

    for i in range(1, iterations + 1):
        pi, m, S = maximization(X, g)

        if pi is None or m is None or S is None:
            return None, None, None, None, None

        g, new_log_likelihood = expectation(X, pi, m, S)

        if g is None or new_log_likelihood is None:
            return None, None, None, None, None

        if verbose and (i % 10 == 0 or i == iterations):
            print(
                f"Log Likelihood after {i} iterations: "
                f"{new_log_likelihood:.5f}"
            )

        if abs(new_log_likelihood - log_likelihood) <= tol:
            log_likelihood = new_log_likelihood
            break

        log_likelihood = new_log_likelihood

    if verbose and i % 10 != 0 and i != iterations:
        print(
            f"Log Likelihood after {i} iterations: "
            f"{log_likelihood:.5f}"
        )

    return pi, m, S, g, log_likelihood
