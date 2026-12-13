import lightgbm as lgb
import numpy as np

def flatten_windows(X):
    """Turn windows of shape (N, 24, n_features) into a table of shape (N, 24 * n_features)."""

    return X.reshape(X.shape[0], -1)

def feature_names(columns, input_len=24):
    """Names like 'T (degC)_t-23', ..., 'T (degC)_t-0' in the same order as flatten_windows."""

    f_names = []

    for t in range(input_len-1,-1,-1):
        for col in columns:
            f_names.append(f"{col}_t-{t}")

    return f_names

def train_lgbm(X_train, y_train, X_val, y_val, params):
    """Train one LightGBM model per forecast horizon"""

    models = []

    for h in range(y_train.shape[1]):
        model = lgb.LGBMRegressor(**params)
        model.fit(
            X_train, y_train[:, h],
            eval_X=X_val,
            eval_y=y_val[:, h],
            callbacks=[lgb.early_stopping(50, verbose=False)]
          )
        models.append(model)

        print(f"Horizon {h+1}: {model.best_iteration_} trees")

    return models

def predict_lgbm(models, X):
    """Predict all horizons, shape (N, n_horizons)."""

    return np.column_stack([model.predict(X) for model in models])

