
import streamlit as st
import pandas as pd
import plotly.express as px
from modules.analysis import get_numeric_data
from modules.preprocessing import detect_outliers
from pathlib import Path

from modules.export import (
    export_csv,
    export_excel,
    export_report
)

from modules.visualization import (
    bar_chart,
    pie_chart,
    line_chart,
    histogram_chart,
    scatter_chart,
    box_chart
)

from modules.analysis import (
    descriptive_statistics,
    statistical_summary,
    frequency_analysis,
    correlation_analysis
)

from modules.manipulation import (
    filter_data,
    filter_numeric,
    sort_data,
    select_columns,
    group_data
)

from modules.data_loader import load_data

from modules.preprocessing import (
    missing_values,
    remove_missing,
    fill_missing,
    remove_duplicates,
    normalize_data
)


st.set_page_config(
    page_title="DataVision",
    page_icon="📊",
    layout="wide"
)


css_path = Path(__file__).parent / "assets" / "style.css"

with open(css_path, encoding="utf-8") as css:
    st.markdown(
        f"<style>{css.read()}</style>",
        unsafe_allow_html=True
    )


if "df" not in st.session_state:
    st.session_state.df = None


st.sidebar.title("📊 DataVision")
st.sidebar.caption("Veri Analiz Platformu")
st.sidebar.divider()

page = st.sidebar.radio(
    "Navigasyon",
    [
        "Genel Bakış",
        "Veri Yükleme",
        "Veri Ön İşleme",
        "Veri Manipülasyonu",
        "İstatistiksel Analiz",
        "Görselleştirme",
        "Dışa Aktarma"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Sümeyye Asmakaya | 2026")



if page == "Genel Bakış":

    st.title("📊 DataVision")
    st.subheader("Veri Analiz ve Görselleştirme Platformu")

    st.write(
        "Verilerinizi keşfedin, temizleyin, "
        "analiz edin ve görselleştirin."
    )

    if st.session_state.df is not None:

        df = st.session_state.df

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Toplam Kayıt", df.shape[0])
        col2.metric("Sütun Sayısı", df.shape[1])
        col3.metric("Eksik Veri", int(df.isnull().sum().sum()))
        col4.metric("Tekrarlanan Kayıt", int(df.duplicated().sum()))

        st.subheader("Veri Ön İzleme")
        st.dataframe(df.head(10))

    else:
        st.info(
            "Başlamak için Veri Yükleme menüsünden "
            "bir dosya yükleyin."
        )



elif page == "Veri Yükleme":

    st.title("📂 Veri Yükleme")

    st.write(
        "Analiz etmek istediğiniz CSV veya Excel dosyasını yükleyin."
    )

    if st.button("📋 Örnek Veri Setini Yükle"):

        try:

            sample_path = (
                Path(__file__).parent
                / "data"
                / "sample_survey.csv"
            )

            with open(sample_path, "rb") as file:
                st.session_state.df = load_data(file)

            st.success("Örnek anket veri seti başarıyla yüklendi!")

        except Exception as e:
            st.error(f"Örnek veri seti yüklenemedi: {e}")

    st.divider()

    uploaded_file = st.file_uploader(
        "Dosya seçin",
        type=["csv", "xlsx"]
    )

    if uploaded_file is not None:

        if st.button("Verileri Yükle", type="primary"):

            try:

                df = load_data(uploaded_file)
                st.session_state.df = df

                st.success("Dosya başarıyla yüklendi!")

            except Exception as e:
                st.error(f"Dosya okunamadı: {e}")

    if st.session_state.df is not None:

        df = st.session_state.df

        st.subheader("Veri Seti")

        col1, col2 = st.columns(2)

        col1.metric("Satır Sayısı", df.shape[0])
        col2.metric("Sütun Sayısı", df.shape[1])

        st.dataframe(df)

        st.subheader("Sütun Bilgileri")

        column_info = pd.DataFrame({
            "Sütun Adı": df.columns,
            "Veri Tipi": df.dtypes.astype(str).values,
            "Eksik Veri": df.isnull().sum().values
        })

        st.dataframe(column_info, hide_index=True)
elif page == "Veri Ön İşleme":

    st.title("🧹 Veri Ön İşleme")
    st.write("Veri setinizi temizleyin ve analize hazırlayın.")

    if st.session_state.df is None:

        st.warning("Öncelikle bir veri seti yükleyin.")

    else:

        df = st.session_state.df

        col1, col2, col3 = st.columns(3)

        col1.metric("Toplam Kayıt", len(df))
        col2.metric("Eksik Veri", int(df.isnull().sum().sum()))
        col3.metric("Tekrarlanan Kayıt", int(df.duplicated().sum()))

        st.divider()

        tab1, tab2, tab3, tab4 = st.tabs([
            "Eksik Veriler",
            "Tekrarlanan Kayıtlar",
            "Normalizasyon",
            "Aykırı Değer Analizi"
        ])

        with tab1:

            st.subheader("Eksik Veri Analizi")

            st.dataframe(
                missing_values(df).rename("Eksik Veri")
            )

            operation = st.radio(
                "Uygulanacak işlem",
                ["Eksik satırları sil", "Eksik verileri doldur"]
            )

            if operation == "Eksik satırları sil":

                if st.button("Eksik Satırları Sil"):

                    st.session_state.df = remove_missing(df)
                    st.rerun()

            else:

                column = st.selectbox(
                    "Sütun seçin",
                    df.columns
                )

                if pd.api.types.is_numeric_dtype(df[column]):

                    methods = ["Ortalama", "Medyan", "Mod"]

                else:

                    methods = ["Mod"]

                method = st.selectbox(
                    "Yöntem seçin",
                    methods
                )

                if st.button("Eksik Verileri Doldur"):

                    try:

                        st.session_state.df = fill_missing(
                            df, column, method
                        )

                        st.rerun()

                    except Exception as e:

                        st.error(str(e))

        with tab2:

            st.subheader("Tekrarlanan Kayıtlar")

            st.dataframe(df[df.duplicated()])

            if st.button("Tekrarlanan Kayıtları Sil"):

                st.session_state.df = remove_duplicates(df)
                st.rerun()

        with tab3:

            st.subheader("Min-Max Normalizasyonu")

            st.write(
                "Sayısal verileri 0 ile 1 arasındaki "
                "ortak bir ölçeğe dönüştürür."
            )

            numeric_columns = df.select_dtypes(
                include="number"
            ).columns.tolist()

            selected_columns = st.multiselect(
                "Normalize edilecek sütunlar",
                numeric_columns
            )

            if st.button("Normalizasyon Uygula"):

                if selected_columns:

                    st.session_state.df = normalize_data(
                        df, selected_columns
                    )

                    st.rerun()

                else:

                    st.warning("En az bir sütun seçin.")

        with tab4:

            st.subheader("Aykırı Değer Analizi (IQR)")

            st.write(
                "NumPy kullanarak veri setindeki "
                "olası aykırı değerleri tespit edin."
            )

            st.info(
                "IQR yöntemi, alt ve üst sınırların "
                "dışında kalan değerleri belirler."
            )

            numeric_columns = df.select_dtypes(
                include="number"
            ).columns.tolist()

            if numeric_columns:

                outlier_column = st.selectbox(
                    "Analiz edilecek sayısal sütun",
                    numeric_columns,
                    key="outlier_column"
                )

                if st.button(
                    "Aykırı Değerleri Tespit Et",
                    type="primary"
                ):

                    try:

                        outliers, lower, upper = detect_outliers(
                            df, outlier_column
                        )

                        c1, c2, c3 = st.columns(3)

                        c1.metric("Alt Sınır", f"{lower:.2f}")
                        c2.metric("Üst Sınır", f"{upper:.2f}")
                        c3.metric("Aykırı Değer", len(outliers))

                        if outliers.empty:

                            st.success(
                                "Aykırı değer tespit edilmedi."
                            )

                        else:

                            st.warning(
                                f"{len(outliers)} olası aykırı "
                                "gözlem tespit edildi."
                            )

                            st.dataframe(
                                outliers,
                                hide_index=True
                            )

                        fig = box_chart(
                            df,
                            outlier_column,
                            "Aykırı Değer Dağılımı",
                            "#A78BFA"
                        )

                        st.plotly_chart(
                            fig,
                            use_container_width=True
                        )

                        st.caption(
                            "Her aykırı değer hatalı veri anlamına gelmez. "
                            "Veri setinde otomatik silme yapılmaz."
                        )

                    except Exception as e:

                        st.error(str(e))

            else:

                st.warning("Sayısal sütun bulunamadı.")

        st.divider()

        st.subheader("Güncel Veri Seti")
        st.dataframe(st.session_state.df)

elif page == "Veri Manipülasyonu":

    st.title("🔄 Veri Manipülasyonu")

    st.write(
        "Verilerinizi filtreleyin, sıralayın, "
        "düzenleyin ve gruplandırın."
    )

    if st.session_state.df is None:

        st.warning("Öncelikle bir veri seti yükleyin.")

    else:

        df = st.session_state.df

        col1, col2 = st.columns(2)

        col1.metric("Toplam Kayıt", df.shape[0])
        col2.metric("Sütun Sayısı", df.shape[1])

        st.divider()

        tab1, tab2, tab3, tab4 = st.tabs([
            "🔍 Filtreleme",
            "↕️ Sıralama",
            "📋 Sütun Seçimi",
            "📊 Gruplama"
        ])

        with tab1:

            st.subheader("Veri Filtreleme")

            st.write(
                "Belirlediğiniz koşullara uygun kayıtları görüntüleyin."
            )

            column = st.selectbox(
                "Filtrelenecek sütun",
                df.columns,
                key="filter_column"
            )

            if pd.api.types.is_numeric_dtype(df[column]):

                minimum = df[column].min()
                maximum = df[column].max()

                if pd.isna(minimum) or pd.isna(maximum):

                    st.warning(
                        "Bu sütunda filtrelenebilir veri bulunmuyor."
                    )

                else:

                    col_min, col_max = st.columns(2)

                    min_value = col_min.number_input(
                        "Minimum değer",
                        value=float(minimum)
                    )

                    max_value = col_max.number_input(
                        "Maksimum değer",
                        value=float(maximum)
                    )

                    if st.button(
                        "Filtreyi Uygula",
                        key="numeric_filter"
                    ):

                        if min_value > max_value:

                            st.warning(
                                "Minimum değer maksimum değerden "
                                "büyük olamaz."
                            )

                        else:

                            result = filter_numeric(
                                df,
                                column,
                                min_value,
                                max_value
                            )

                            st.success(f"{len(result)} kayıt bulundu.")

                            st.dataframe(
                                result,
                                hide_index=True
                            )

            else:

                values = st.multiselect(
                    "Filtrelenecek değerler",
                    df[column].dropna().unique().tolist()
                )

                if st.button(
                    "Filtreyi Uygula",
                    key="category_filter"
                ):

                    if values:

                        result = filter_data(
                            df,
                            column,
                            values
                        )

                        st.success(f"{len(result)} kayıt bulundu.")

                        st.dataframe(
                            result,
                            hide_index=True
                        )

                    else:
                        st.warning("En az bir değer seçin.")

        with tab2:

            st.subheader("Veri Sıralama")

            st.write(
                "Verilerinizi artan veya azalan şekilde sıralayın."
            )

            sort_column = st.selectbox(
                "Sıralanacak sütun",
                df.columns,
                key="sort_column"
            )

            direction = st.radio(
                "Sıralama yönü",
                ["Artan", "Azalan"],
                key="sort_direction"
            )

            if st.button("Sıralamayı Uygula"):

                result = sort_data(
                    df,
                    sort_column,
                    ascending=(direction == "Artan")
                )

                st.success("Veriler başarıyla sıralandı.")

                st.dataframe(
                    result,
                    hide_index=True
                )

        with tab3:

            st.subheader("Sütun Seçimi")

            st.write(
                "Yalnızca incelemek istediğiniz sütunları seçin."
            )

            selected_columns = st.multiselect(
                "Görüntülenecek sütunlar",
                df.columns,
                key="selected_columns"
            )

            if st.button("Sütunları Görüntüle"):

                if selected_columns:

                    result = select_columns(
                        df,
                        selected_columns
                    )

                    st.success(
                        f"{len(selected_columns)} sütun seçildi."
                    )

                    st.dataframe(
                        result,
                        hide_index=True
                    )

                else:
                    st.warning("En az bir sütun seçin.")

        with tab4:

            st.subheader("Gruplama ve Toplulaştırma")

            st.write(
                "Verileri gruplandırarak istatistiksel "
                "hesaplamalar yapın."
            )

            group_column = st.selectbox(
                "Gruplandırılacak sütun",
                df.columns,
                key="group_column"
            )

            numeric_columns = [
                col
                for col in df.select_dtypes(include="number").columns
                if col != group_column
            ]

            if numeric_columns:

                value_column = st.selectbox(
                    "Hesaplama yapılacak sütun",
                    numeric_columns
                )

                operation = st.selectbox(
                    "Hesaplama yöntemi",
                    [
                        "Ortalama",
                        "Toplam",
                        "Minimum",
                        "Maksimum",
                        "Kayıt Sayısı",
                        "Medyan"
                    ]
                )

                if st.button("Gruplamayı Uygula"):

                    result = group_data(
                        df,
                        group_column,
                        value_column,
                        operation
                    )

                    st.success("Gruplama işlemi tamamlandı.")

                    st.dataframe(
                        result,
                        hide_index=True
                    )

            else:

                st.warning(
                    "Hesaplama için uygun sayısal sütun bulunamadı."
                )

        st.divider()

        st.subheader("Mevcut Veri Seti")

        st.dataframe(
            df,
            hide_index=True
        )



elif page == "İstatistiksel Analiz":

    st.title("📈 İstatistiksel Analiz")

    st.write(
        "Verilerinizi istatistiksel yöntemlerle "
        "keşfedin ve anlamlandırın."
    )

    if st.session_state.df is None:

        st.warning("Öncelikle bir veri seti yükleyin.")

    else:

        df = st.session_state.df
        numeric_columns = get_numeric_data(df).columns.tolist()
        col1, col2, col3 = st.columns(3)

        col1.metric("Toplam Kayıt", len(df))
        col2.metric("Sayısal Sütun", len(numeric_columns))
        col3.metric("Toplam Sütun", len(df.columns))

        st.divider()

        tab1, tab2, tab3, tab4 = st.tabs([
            "📊 Betimsel İstatistikler",
            "📋 Genel Özet",
            "📉 Frekans Analizi",
            "🔗 Korelasyon"
        ])

        with tab1:

            st.subheader("Betimsel İstatistikler")

            st.write(
                "Seçilen sütunun temel istatistiksel "
                "değerlerini hesaplayın."
            )

            if numeric_columns:

                column = st.selectbox(
                    "Analiz edilecek sütun",
                    numeric_columns,
                    key="statistics_column"
                )

                if st.button("Analizi Gerçekleştir"):

                    stats = descriptive_statistics(
                        df,
                        column
                    )

                    items = list(stats.items())

                    for i in range(0, len(items), 3):

                        columns = st.columns(3)

                        for container, (label, value) in zip(
                            columns,
                            items[i:i + 3]
                        ):

                            if pd.isna(value):

                                value = "Hesaplanamadı"

                            elif isinstance(value, str):

                                pass

                            elif label in [
                                "Kayıt Sayısı",
                                "Eksik Veri"
                            ]:

                                value = str(int(value))

                            else:

                                value = f"{value:.2f}"

                            container.metric(label, value)

                    st.success(
                        "İstatistiksel analiz tamamlandı."
                    )

            else:
                st.warning("Sayısal sütun bulunamadı.")

        with tab2:

            st.subheader("Genel İstatistiksel Özet")

            st.write(
                "Tüm sayısal sütunların istatistiksel "
                "özelliklerini inceleyin."
            )

            if numeric_columns:

                summary = statistical_summary(df)

                summary = summary.rename(columns={
                    "count": "Kayıt Sayısı",
                    "mean": "Ortalama",
                    "std": "Standart Sapma",
                    "min": "Minimum",
                    "25%": "1. Çeyrek",
                    "50%": "Medyan",
                    "75%": "3. Çeyrek",
                    "max": "Maksimum"
                })

                st.dataframe(summary.round(2))

            else:
                st.warning("Sayısal sütun bulunamadı.")

        with tab3:

            st.subheader("Frekans Analizi")

            st.write(
                "Değerlerin tekrar sayılarını ve "
                "yüzdelik dağılımlarını inceleyin."
            )

            frequency_column = st.selectbox(
                "Frekansı hesaplanacak sütun",
                df.columns,
                key="frequency_column"
            )

            if st.button("Frekansı Hesapla"):

                result = frequency_analysis(
                    df,
                    frequency_column
                )

                st.dataframe(
                    result,
                    hide_index=True
                )
                chart_data = result.copy()
                category_column = result.columns[0]

                chart_data[category_column] = (
                    chart_data[category_column]
                    .astype("string")
                    .fillna("Eksik Veri")
                )

                fig = px.bar(
                    chart_data,
                    x=category_column,
                    y="Frekans",
                    text="Frekans",
                    color_discrete_sequence=["#A78BFA"],
                    title="Frekans Dağılımı"
                )
                fig.update_layout(
                    template="plotly_dark",
                    paper_bgcolor="#151E30",
                    plot_bgcolor="#151E30",
                    font_color="#F1F5F9"
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

        with tab4:

            st.subheader("Korelasyon Analizi")

            st.write(
                "Sayısal değişkenler arasındaki "
                "doğrusal ilişkileri inceleyin."
            )

            if len(numeric_columns) >= 2:

                if st.button("Korelasyonu Hesapla"):

                    correlation = correlation_analysis(df)

                    st.dataframe(correlation.round(2))

                    fig = px.imshow(
                        correlation,
                        text_auto=".2f",
                        color_continuous_scale=[
                            "#F43F5E",
                            "#1C2540",
                            "#A78BFA"
                        ],
                        zmin=-1,
                        zmax=1,
                        aspect="auto",
                        title="Korelasyon Isı Haritası"
                    )

                    fig.update_layout(
                        template="plotly_dark",
                        paper_bgcolor="#151E30",
                        plot_bgcolor="#151E30",
                        font_color="#F1F5F9",
                        height=500
                    )

                    st.plotly_chart(
                        fig,
                        use_container_width=True
                    )

                    st.info(
                        "1: Pozitif doğrusal ilişki | "
                        "0: Doğrusal ilişki yok | "
                        "-1: Negatif doğrusal ilişki"
                    )

                    st.caption(
                        "Korelasyon, tek başına "
                        "neden-sonuç ilişkisi göstermez."
                    )

            else:

                st.warning(
                    "Korelasyon için en az iki "
                    "sayısal sütun gereklidir."
                )



elif page == "Görselleştirme":

    st.title("📊 Veri Görselleştirme")

    st.write(
        "Verilerinizi etkileşimli grafiklerle "
        "keşfedin ve anlamlandırın."
    )

    if st.session_state.df is None:

        st.warning("Öncelikle bir veri seti yükleyin.")

    else:

        df = st.session_state.df

        numeric_columns = df.select_dtypes(
            include="number"
        ).columns.tolist()

        col1, col2, col3 = st.columns(3)

        col1.metric("Toplam Kayıt", len(df))
        col2.metric("Toplam Sütun", len(df.columns))
        col3.metric("Grafik Türü", 6)

        st.divider()

        st.subheader("🎨 Grafik Oluşturucu")

        settings, preview = st.columns([1, 2])

        with settings:

            with st.container(border=True):

                st.subheader("Grafik Ayarları")

                chart_type = st.selectbox(
                    "Grafik türünü seçin",
                    [
                        "Sütun Grafiği",
                        "Pasta Grafiği",
                        "Çizgi Grafiği",
                        "Histogram",
                        "Dağılım Grafiği",
                        "Kutu Grafiği"
                    ]
                )

                title = st.text_input(
                    "Grafik başlığı",
                    value=chart_type,
                    key=f"title_{chart_type}"
                )

                color = "#A78BFA"

                if chart_type != "Pasta Grafiği":

                    color = st.color_picker(
                        "Grafik rengi",
                        "#A78BFA"
                    )

                valid = True

                if chart_type == "Pasta Grafiği":

                    column = st.selectbox(
                        "Kategori sütunu",
                        df.columns
                    )

                elif not numeric_columns:

                    st.warning(
                        "Bu grafik için sayısal sütun gereklidir."
                    )

                    valid = False

                elif chart_type in [
                    "Sütun Grafiği",
                    "Çizgi Grafiği",
                    "Dağılım Grafiği"
                ]:

                    x_options = (
                        numeric_columns
                        if chart_type == "Dağılım Grafiği"
                        else df.columns.tolist()
                    )

                    x = st.selectbox(
                        "X ekseni",
                        x_options
                    )

                    y = st.selectbox(
                        "Y ekseni",
                        numeric_columns
                    )

                elif chart_type == "Histogram":

                    column = st.selectbox(
                        "Sayısal sütun",
                        numeric_columns
                    )

                    bins = st.slider(
                        "Hedef aralık sayısı",
                        min_value=5,
                        max_value=50,
                        value=10
                    )

                elif chart_type == "Kutu Grafiği":

                    column = st.selectbox(
                        "Sayısal sütun",
                        numeric_columns
                    )

                generate = st.button(
                    "Grafiği Oluştur",
                    type="primary",
                    disabled=not valid,
                    use_container_width=True
                )

        with preview:

            with st.container(border=True):

                st.subheader("Grafik Ön İzleme")

                if generate and valid:

                    try:

                        if chart_type == "Sütun Grafiği":

                            fig = bar_chart(
                                df, x, y, title, color
                            )

                        elif chart_type == "Pasta Grafiği":

                            fig = pie_chart(
                                df, column, title
                            )

                        elif chart_type == "Çizgi Grafiği":

                            fig = line_chart(
                                df, x, y, title, color
                            )

                        elif chart_type == "Histogram":

                            fig = histogram_chart(
                                df, column, title, color, bins
                            )

                        elif chart_type == "Dağılım Grafiği":

                            fig = scatter_chart(
                                df, x, y, title, color
                            )

                        elif chart_type == "Kutu Grafiği":

                            fig = box_chart(
                                df, column, title, color
                            )

                        st.plotly_chart(
                            fig,
                            use_container_width=True,
                            config={
                                "displaylogo": False,
                                "toImageButtonOptions": {
                                    "format": "png",
                                    "filename": "DataVision_Grafik",
                                    "scale": 2
                                }
                            }
                        )

                        st.success(
                            "Grafik başarıyla oluşturuldu."
                        )

                        st.caption(
                            "Grafiğin üzerindeki kamera simgesini "
                            "kullanarak PNG olarak kaydedebilirsiniz."
                        )

                    except Exception as e:

                        st.error(f"Grafik oluşturulamadı: {e}")

                else:

                    st.info(
                        "Grafik ayarlarını seçin ve "
                        "Grafiği Oluştur butonuna basın."
                    )

        st.divider()

        st.subheader("📚 Grafik Kullanım Rehberi")

        with st.expander("Grafik türleri ne işe yarar?"):

            st.markdown("""
            - **Sütun Grafiği:** Değerleri karşılaştırır.
            - **Pasta Grafiği:** Oransal dağılımları gösterir.
            - **Çizgi Grafiği:** Sıralı değişimleri ve eğilimleri gösterir.
            - **Histogram:** Sayısal verilerin dağılımını gösterir.
            - **Dağılım Grafiği:** İki değişken arasındaki ilişkiyi gösterir.
            - **Kutu Grafiği:** Medyan, çeyrekler ve aykırı değerleri gösterir.
            """)



elif page == "Dışa Aktarma":

    st.title("📥 Dışa Aktarma")

    st.write(
        "Verilerinizi ve analiz sonuçlarınızı "
        "bilgisayarınıza kaydedin."
    )

    if st.session_state.df is None:

        st.warning("Öncelikle bir veri seti yükleyin.")

    else:

        df = st.session_state.df

        col1, col2, col3 = st.columns(3)

        col1.metric("Toplam Kayıt", len(df))
        col2.metric("Sütun Sayısı", len(df.columns))
        col3.metric("Eksik Veri", int(df.isnull().sum().sum()))

        st.divider()

        tab1, tab2 = st.tabs([
            "📁 Veri Setini İndir",
            "📊 Analiz Raporunu İndir"
        ])

        with tab1:

            with st.container(border=True):

                st.subheader("Dosya Ayarları")

                file_name = st.text_input(
                    "Dosya adı",
                    value="DataVision_Veriler"
                ).strip() or "DataVision_Veriler"

                file_format = st.radio(
                    "Dosya formatı",
                    ["Excel (.xlsx)", "CSV (.csv)"],
                    horizontal=True
                )

                if file_format == "Excel (.xlsx)":

                    st.download_button(
                        label="📥 Excel Dosyasını İndir",
                        data=export_excel(df),
                        file_name=f"{file_name}.xlsx",
                        mime=(
                            "application/vnd.openxmlformats-"
                            "officedocument.spreadsheetml.sheet"
                        ),
                        use_container_width=True
                    )

                else:

                    st.download_button(
                        label="📥 CSV Dosyasını İndir",
                        data=export_csv(df),
                        file_name=f"{file_name}.csv",
                        mime="text/csv",
                        use_container_width=True
                    )

                st.info(
                    "Veri ön işleme sayfasında yaptığınız "
                    "değişiklikler indirilen dosyaya yansır."
                )

            st.subheader("Veri Ön İzleme")

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

        with tab2:

            with st.container(border=True):

                st.subheader("İstatistiksel Analiz Raporu")

                st.write(
                    "Veri setinizi ve istatistiksel analiz "
                    "sonuçlarınızı tek bir Excel dosyasında indirin."
                )

                st.markdown("""
                **Rapor içeriği:**

                - Güncel veri seti
                - Eksik veri analizi
                - Betimsel istatistiklerin özeti
                - Korelasyon analizi

                *İstatistiksel özet ve korelasyon analizi
                sayısal veri bulunduğunda oluşturulur.*
                """)

                report_name = st.text_input(
                    "Rapor dosyasının adı",
                    value="DataVision_Analiz_Raporu"
                ).strip() or "DataVision_Analiz_Raporu"

                st.download_button(
                    label="📥 Analiz Raporunu İndir",
                    data=export_report(df),
                    file_name=f"{report_name}.xlsx",
                    mime=(
                        "application/vnd.openxmlformats-"
                        "officedocument.spreadsheetml.sheet"
                    ),
                    use_container_width=True
                )

        st.divider()

        st.caption(
            "DataVision | Veri Analiz ve Görselleştirme Platformu"
        )
