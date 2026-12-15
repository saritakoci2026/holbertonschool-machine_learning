#!/usr/bin/env python3
"""Initializes variables for a Gaussian Mixture Model."""

import numpy as np

kmeans = __import__('1-kmeans').kmeans


def initialize(X, k):
    """Initializes priors, means, and covariance matrices for GMM."""
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None, None, None

    if X.shape[0] == 0 or X.shape[1] == 0:
        return None, None, None

    if not isinstance(k, int) or isinstance(k, bool) or k <= 0:
        return None, None, None

    pi = np.full(k, 1 / k)

    m, _ = kmeans(X, k)

    if m is None:
        return None, None, None

    S = np.tile(np.identity(X.shape[1]), (k, 1, 1))

    return pi, m, S
