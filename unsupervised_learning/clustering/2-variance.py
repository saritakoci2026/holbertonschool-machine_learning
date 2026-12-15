#!/usr/bin/env python3
"""Calculates the total intra-cluster variance."""

import numpy as np


def variance(X, C):
    """Calculates the total intra-cluster variance of a dataset."""
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None

    if not isinstance(C, np.ndarray) or C.ndim != 2:
        return None

    if X.shape[0] == 0 or X.shape[1] == 0:
        return None

    if C.shape[0] == 0 or C.shape[1] == 0:
        return None

    if X.shape[1] != C.shape[1]:
        return None

    distances = np.sum(
        (X[:, np.newaxis, :] - C[np.newaxis, :, :]) ** 2,
        axis=2
    )

    min_distances = np.min(distances, axis=1)

    return np.sum(min_distances)
