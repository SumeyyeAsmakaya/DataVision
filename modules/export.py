import pandas as pd
from modules.analysis import get_numeric_data
from io import BytesIO


def export_csv(df):
    return df.to_csv(index=False).encode("utf-8-sig")


def export_excel(df):
    output = BytesIO()

    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        df.to_excel(
            writer,
            index=False,
            sheet_name="Veri Seti"
        )

    return output.getvalue()


def export_report(df):
    output = BytesIO()
    numeric_df = get_numeric_data(df)

    with pd.ExcelWriter(output, engine="openpyxl") as writer:

        df.to_excel(
            writer,
            index=False,
            sheet_name="Veri Seti"
        )

        df.isnull().sum().rename("Eksik Veri").to_excel(
            writer,
            sheet_name="Eksik Veri Analizi"
        )

        if not numeric_df.empty:

            numeric_df.describe().T.to_excel(
                writer,
                sheet_name="İstatistiksel Özet"
            )

            numeric_df.corr().to_excel(
                writer,
                sheet_name="Korelasyon Analizi"
            )

    return output.getvalue()