import pandas as pd
import csv
from io import StringIO


def load_data(uploaded_file):

    if uploaded_file is None:
        return None

    file_name = uploaded_file.name.lower()

    uploaded_file.seek(0)

    if file_name.endswith(".csv"):

        raw_data = uploaded_file.read()

        try:
            content = raw_data.decode("utf-8-sig")

        except UnicodeDecodeError:
            content = raw_data.decode("cp1254")

        if not content.strip():
            raise ValueError("CSV dosyası boş.")

        try:
            separator = csv.Sniffer().sniff(
                content[:4096],
                delimiters=",;\t"
            ).delimiter

        except csv.Error:
            separator = ","

        df = pd.read_csv(
            StringIO(content),
            sep=separator
        )

    elif file_name.endswith(".xlsx"):

        df = pd.read_excel(uploaded_file)

    else:

        raise ValueError("Desteklenmeyen dosya formatı.")

    if df.empty:

        raise ValueError("Dosyada analiz edilebilir kayıt bulunamadı.")

    return df