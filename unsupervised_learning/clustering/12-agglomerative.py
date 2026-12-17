#!/usr/bin/env python3
"""Performs agglomerative clustering."""

import scipy.cluster.hierarchy
import matplotlib.pyplot as plt


def agglomerative(X, dist):
    """Performs agglomerative clustering on a dataset."""
    Z = scipy.cluster.hierarchy.linkage(X, method='ward')

    clss = scipy.cluster.hierarchy.fcluster(
        Z, t=dist, criterion='distance'
    ) - 1

    scipy.cluster.hierarchy.dendrogram(
        Z, color_threshold=dist
    )

    plt.show()

    return clss
