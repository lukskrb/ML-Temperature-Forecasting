
def seasonal_naive(X, target_idx):
    """Predict that the next 24 hours will be the same as the last 24 hours"""

    return X[:, :, target_idx].copy()
