
import pandas as pd


TARGET_COL = "Usage (kW)"

FEATURE_COLS = [
    "hour",
    "day",
    "month",
    "weekday",
    "lag_1",
    "lag_2",
    "lag_3",
    "lag_24",
    "rolling_mean_3",
    "rolling_mean_24"
]


def load_dataset(file_path):
    df = pd.read_csv(file_path)

    df["datetime"] = pd.to_datetime(df["datetime"])
    df = df.sort_values("datetime").reset_index(drop=True)

    return df


def split_dataset(df, train_ratio=0.8):
    if not 0 < train_ratio < 1:
        raise ValueError("Train ratio must be between 0 and 1.")

    split_index = int(len(df) * train_ratio)

    train_df = df.iloc[:split_index]
    test_df = df.iloc[split_index:]

    X_train = train_df[FEATURE_COLS]
    y_train = train_df[TARGET_COL]

    X_test = test_df[FEATURE_COLS]
    y_test = test_df[TARGET_COL]

    return X_train, X_test, y_train, y_test
