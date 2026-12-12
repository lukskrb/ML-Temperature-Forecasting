"""Preprocessing of Jena Climate dataset into a clean hourly time series"""
import numpy as np
import pandas as pd

# Known faults found during data exploration (shown in notebooks/01_data_exploration.ipynb)
PRESSURE_FAULT = ("2011-06-06 13:10", "2011-06-06 14:20")
WIND_FAULT = ("2015-07-13 09:00", "2015-07-13 12:10")
WIND_COLUMNS = ["wv (m/s)", "max. wv (m/s)", "wd (deg)"]

# constants
MAX_GAP_HOURS = 3
HOUR_PERIOD = 24
DAY_PERIOD = 365.25


def load_raw(path):
    """Load raw data from csv file and set date time column as index"""

    df = pd.read_csv(path)
    df["Date Time"] = pd.to_datetime(arg=df["Date Time"], format="%d.%m.%Y %H:%M:%S")
    df = df.set_index("Date Time")
    return df

def remove_duplicates(df):
    """Sort by time and drop duplicated timestamps, keeps the first occurrence"""

    df = df.sort_index()
    return df[~df.index.duplicated(keep="first")]

def mask_sensor_faults(df):
    """Replace known faulty measurements with NaN"""

    df = df.copy()
    df.loc[PRESSURE_FAULT[0]:PRESSURE_FAULT[1]] = np.nan
    df.loc[WIND_FAULT[0]:WIND_FAULT[1], WIND_COLUMNS] = np.nan
    return df

def add_wind_vector(df):
    """Add wind vector to dataframe"""

    df = df.copy()

    wd_rad = np.deg2rad(df["wd (deg)"])

    df["wind_x"] = df["wv (m/s)"] * np.cos(wd_rad)
    df["wind_y"] = df["wv (m/s)"] * np.sin(wd_rad)

    df["max_wind_x"] = df["max. wv (m/s)"] * np.cos(wd_rad)
    df["max_wind_y"] = df["max. wv (m/s)"] * np.sin(wd_rad)

    df = df.drop(columns=WIND_COLUMNS)

    return df

def resample_hourly(df):
    """Resample to hourly data"""

    df = df.resample("h").mean()
    return df

def fill_short_gaps(df, max_hours=MAX_GAP_HOURS):
    """Interpolate gaps of at most `MAX_GAP_HOURS` consecutive missing values.

    Longer gaps are left as NaN, so that windows containing them can be
    skipped later.
    """

    df = df.copy()

    for col in df.columns:
        s = df[col]

        is_na = s.isna()
        group = (is_na != is_na.shift()).cumsum()
        gap_len = is_na.groupby(group).transform("sum")
        short_gap = is_na & (gap_len <= max_hours)

        interpolated = s.interpolate(limit_area="inside")
        df.loc[short_gap, col] = interpolated[short_gap]

    return df

def add_time_features(df):
    """Add time features to dataframe"""

    df = df.copy()

    angle = (2*np.pi*df.index.hour)/HOUR_PERIOD
    df["hour_sin"] = np.sin(angle)
    df["hour_cos"] = np.cos(angle)

    angle = (2*np.pi*df.index.dayofyear)/DAY_PERIOD
    df["day_sin"] = np.sin(angle)
    df["day_cos"] = np.cos(angle)

    return df

def preprocess(raw_path):
    """Preprocess raw data"""

    df = load_raw(raw_path)
    df = remove_duplicates(df)
    df = mask_sensor_faults(df)
    df = add_wind_vector(df)
    df = resample_hourly(df)
    df = fill_short_gaps(df)
    df = add_time_features(df)
    df = df.loc[:"2016-12-31 23:00"]
    return df
