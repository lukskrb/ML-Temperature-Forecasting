from sklearn.metrics import mean_absolute_error, root_mean_squared_error

def rmse(y_true, y_pred):
    """Root Mean Squared Error for each forecast horizon"""

    return root_mean_squared_error(y_true, y_pred, multioutput="raw_values")

def mae(y_true, y_pred):
    """Mean Absolute Error for each forecast horizon"""

    return mean_absolute_error(y_true, y_pred, multioutput="raw_values")

def mase(y_true, y_pred, naive_mae):
    """Mean absolute scaled error for each forecast horizon.

    The MAE of the model is divided by the MAE of the seasonal naive
    forecast on the training set. MASE < 1 means the model is better
    than seasonal naive, MASE > 1 means it is worse.
    """

    return mae(y_true, y_pred) / naive_mae