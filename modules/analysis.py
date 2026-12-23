
import pandas as pd


def get_numeric_data(df):

    numeric_df = df.select_dtypes(include="number")

    columns = [
        column for column in numeric_df.columns
        if str(column).lower() != "id"
        and not str(column).lower().endswith("_id")
    ]

    return numeric_df[columns]


def descriptive_statistics(df, column):

    data = df[column].dropna()
    modes = data.mode()

    return {
        "Kayıt Sayısı": data.count(),
        "Eksik Veri": df[column].isnull().sum(),
        "Ortalama": data.mean(),
        "Medyan": data.median(),
        "Mod": ", ".join(map(str, modes.tolist())) if not modes.empty else None,
        "Minimum": data.min(),
        "Maksimum": data.max(),
        "Standart Sapma": data.std(),
        "Varyans": data.var(),
        "Değer Aralığı": data.max() - data.min()
    }


def statistical_summary(df):

    numeric_df = get_numeric_data(df)

    return numeric_df.describe().T


def frequency_analysis(df, column):

    frequency = df[column].value_counts(dropna=False)

    percentage = df[column].value_counts(
        normalize=True,
        dropna=False
    ) * 100

    result = pd.DataFrame({
        "Frekans": frequency,
        "Yüzde (%)": percentage.round(2)
    })

    result.index.name = (
        "Değer"
        if column in ["Frekans", "Yüzde (%)"]
        else column
    )

    return result.reset_index()


def correlation_analysis(df):

    numeric_df = get_numeric_data(df)

    return numeric_df.corr(method="pearson")
