import pandas as pd
from sklearn.preprocessing import StandardScaler
import numpy as np

def split_chronological(df, train_frac=0.7, val_frac=0.2):
    """Split data into training, validation and test sets"""

    df_len = len(df)

    train_end_index = int(df_len * train_frac)
    val_end_index = int(train_end_index + df_len * val_frac)

    train = df.iloc[:train_end_index]
    val = df.iloc[train_end_index:val_end_index]
    test = df.iloc[val_end_index:]

    return train, val, test

def scale_data(train, val, test):
    """Scale the data to a similar numerical range"""

    scaler = StandardScaler()

    scaled_train = scaler.fit_transform(train)
    scaled_val = scaler.transform(val)
    scaled_test = scaler.transform(test)

    scaled_train = pd.DataFrame(scaled_train, index=train.index, columns=train.columns)
    scaled_val = pd.DataFrame(scaled_val, index=val.index, columns=val.columns)
    scaled_test = pd.DataFrame(scaled_test, index=test.index, columns=test.columns)

    return scaled_train, scaled_val, scaled_test, scaler

def make_windows(df, input_len=24, horizon=24, target="T (degC)"):
    """Make a sliding window around the data to get structured input-target pairs"""

    values = df.to_numpy()
    target_idx = df.columns.get_loc(target)
    n = len(df)

    X, y, origins = [], [], []

    for i in range(n-(input_len+horizon)+1):
        x_window = values[i:i+input_len]
        y_window = values[i+input_len:i+input_len+horizon, target_idx]

        if np.isnan(x_window).any() or np.isnan(y_window).any():
            continue

        X.append(x_window)
        y.append(y_window)
        origins.append(df.index[i+input_len-1])

    return np.array(X), np.array(y), pd.DatetimeIndex(origins)