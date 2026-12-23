import pandas as pd
import numpy as np


def missing_values(df):
    return df.isnull().sum()


def remove_missing(df):
    return df.dropna().reset_index(drop=True)


def fill_missing(df, column, method):
    df = df.copy()

    if method == "Ortalama":
        value = df[column].mean()

    elif method == "Medyan":
        value = df[column].median()

    elif method == "Mod":
        modes = df[column].mode()

        if modes.empty:
            raise ValueError("Mod hesaplanamadı.")

        value = modes.iloc[0]

    else:
        raise ValueError("Geçersiz yöntem.")

    if pd.isna(value):
        raise ValueError("Doldurma değeri hesaplanamadı.")

    df[column] = df[column].fillna(value)

    return df


def remove_duplicates(df):
    return df.drop_duplicates().reset_index(drop=True)


def normalize_data(df, columns):
    df = df.copy()

    for column in columns:
        minimum = df[column].min()
        maximum = df[column].max()

        if pd.isna(minimum) or pd.isna(maximum):
            continue

        if maximum != minimum:
            df[column] = (
                (df[column] - minimum) /
                (maximum - minimum)
            )
        else:
            df[column] = df[column].where(
                df[column].isna(), 0.0
            )

    return df
def detect_outliers(df, column):

    values = df[column].dropna().to_numpy(dtype=float)
    values = values[np.isfinite(values)]

    if len(values) < 4:
        raise ValueError("Analiz için yeterli sayısal veri bulunmuyor.")

    q1, q3 = np.percentile(values, [25, 75])

    iqr = q3 - q1

    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr

    outliers = df[
        (df[column] < lower_bound) |
        (df[column] > upper_bound)
    ]

    return outliers, lower_bound, upper_bound