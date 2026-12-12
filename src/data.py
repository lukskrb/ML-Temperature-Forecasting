import pandas as pd
from sklearn.preprocessing import StandardScaler

def split_chronological(df, train_frac=0.7, val_frac=0.2):
    df_len = len(df)

    train_end_index = int(df_len * train_frac)
    val_end_index = int(train_end_index + df_len * val_frac)

    train = df.iloc[:train_end_index]
    val = df.iloc[train_end_index:val_end_index]
    test = df.iloc[val_end_index:]

    return train, val, test

def scale_data(train, val, test):
    scaler = StandardScaler()

    scaled_train = scaler.fit_transform(train)
    scaled_val = scaler.transform(val)
    scaled_test = scaler.transform(test)

    scaled_train = pd.DataFrame(scaled_train, index=train.index, columns=train.columns)
    scaled_val = pd.DataFrame(scaled_val, index=val.index, columns=val.columns)
    scaled_test = pd.DataFrame(scaled_test, index=test.index, columns=test.columns)

    return scaled_train, scaled_val, scaled_test, scaler
