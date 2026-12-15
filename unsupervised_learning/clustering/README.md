# Clustering

This directory contains implementations of clustering algorithms
for unsupervised machine learning.

## 0. Initialize K-means

The `0-initialize.py` module contains the `initialize(X, k)` function.

This function initializes cluster centroids using a multivariate
uniform distribution.

### Parameters

- `X`: A NumPy array of shape (n, d) containing the dataset.
- `k`: A positive integer representing the number of clusters.

### Return

- A NumPy array of shape (k, d) containing the initialized centroids.
- `None` if the input is invalid.

### Implementation

The minimum and maximum values are calculated independently
for each dimension using NumPy.

Centroids are generated using `numpy.random.uniform`.

## Requirements

- Python 3
- NumPy
