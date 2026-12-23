
import pandas as pd


def filter_data(df, column, values):
    return df[df[column].isin(values)].reset_index(drop=True)


def filter_numeric(df, column, minimum, maximum):
    return df[
        (df[column] >= minimum) &
        (df[column] <= maximum)
    ].reset_index(drop=True)


def sort_data(df, column, ascending=True):
    return df.sort_values(
        by=column,
        ascending=ascending
    ).reset_index(drop=True)


def select_columns(df, columns):
    return df[columns].copy()


def group_data(df, group_column, value_column, operation):

    operations = {
        "Ortalama": "mean",
        "Toplam": "sum",
        "Minimum": "min",
        "Maksimum": "max",
        "Kayıt Sayısı": "count",
        "Medyan": "median"
    }

    return (
        df.groupby(group_column, dropna=False)[value_column]
        .agg(operations[operation])
        .reset_index()
    )
