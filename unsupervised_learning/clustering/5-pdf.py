#!/usr/bin/env python3
"""Calculates the PDF of a Gaussian distribution."""

import numpy as np


def pdf(X, m, S):
    """Calculates the probability density function of a Gaussian."""
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None

    if not isinstance(m, np.ndarray) or m.ndim != 1:
        return None

    if not isinstance(S, np.ndarray) or S.ndim != 2:
        return None

    n, d = X.shape

    if n == 0 or d == 0:
        return None

    if m.shape != (d,) or S.shape != (d, d):
        return None

    if not (np.issubdtype(X.dtype, np.number)
            and np.issubdtype(m.dtype, np.number)
            and np.issubdtype(S.dtype, np.number)):
        return None

    if not (np.all(np.isfinite(X))
            and np.all(np.isfinite(m))
            and np.all(np.isfinite(S))):
        return None

    if not np.allclose(S, S.T):
        return None

    try:
        det = np.linalg.det(S)

        if det <= 0 or not np.isfinite(det):
            return None

        inv = np.linalg.inv(S)

    except np.linalg.LinAlgError:
        return None

    diff = X - m

    exponent = -0.5 * np.einsum(
        'ij,jk,ik->i',
        diff,
        inv,
        diff
    )

    denominator = np.sqrt((2 * np.pi) ** d * det)

    P = np.exp(exponent) / denominator

    return np.maximum(P, 1e-300)
