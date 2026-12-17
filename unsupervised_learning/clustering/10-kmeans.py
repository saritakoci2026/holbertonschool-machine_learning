#!/usr/bin/env python3
"""Performs K-means clustering using sklearn."""

import sklearn.cluster


def kmeans(X, k):
    """Performs K-means clustering on a dataset."""
    model = sklearn.cluster.KMeans(n_clusters=k)
    clss = model.fit_predict(X)
    C = model.cluster_centers_

    return C, clss
