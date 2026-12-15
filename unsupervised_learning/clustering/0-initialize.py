#!/usr/bin/env python3
"""Initialize centroids for K-means clustering."""

import numpy as np


def initialize(X, k):
    """Initializes cluster centroids for K-means."""
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None

    if not isinstance(k, int) or isinstance(k, bool) or k <= 0:
        return None

    if X.shape[0] == 0 or X.shape[1] == 0:
        return None

    min_values = np.min(X, axis=0)
    max_values = np.max(X, axis=0)

    centroids = np.random.uniform(
        min_values,
        max_values,
        size=(k, X.shape[1])
    )

    return centroids
