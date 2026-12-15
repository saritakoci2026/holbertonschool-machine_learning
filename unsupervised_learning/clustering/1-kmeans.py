#!/usr/bin/env python3
"""Performs K-means clustering."""

import numpy as np

initialize = __import__('0-initialize').initialize


def kmeans(X, k, iterations=1000):
    """Performs K-means clustering on a dataset."""
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None, None

    if X.shape[0] == 0 or X.shape[1] == 0:
        return None, None

    if not isinstance(k, int) or isinstance(k, bool) or k <= 0:
        return None, None

    if not isinstance(iterations, int) or isinstance(iterations, bool):
        return None, None

    if iterations <= 0:
        return None, None

    C = initialize(X, k)
    if C is None:
        return None, None

    min_values = np.min(X, axis=0)
    max_values = np.max(X, axis=0)

    for i in range(iterations):
        distances = np.linalg.norm(
            X[:, np.newaxis] - C,
            axis=2
        )

        clss = np.argmin(distances, axis=1)

        C_prev = C.copy()

        counts = np.bincount(clss, minlength=k)

        for j in range(k):
            if counts[j] == 0:
                continue

            C[j] = np.mean(X[clss == j], axis=0)

        empty_clusters = np.where(counts == 0)[0]

        if empty_clusters.size > 0:
            C[empty_clusters] = np.random.uniform(
                min_values,
                max_values,
                size=(empty_clusters.size, X.shape[1])
            )

        if np.array_equal(C, C_prev):
            break

    return C, clss
