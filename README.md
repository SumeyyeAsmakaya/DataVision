
# 📊 DataVision
### Veri Analiz ve Görselleştirme Platformu

DataVision, Sistem Analizi dersi final projesi kapsamında
geliştirilmiş, Python tabanlı bir veri analiz uygulamasıdır.
Kullanıcıların veri setlerini yüklemelerini, temizlemelerini,
düzenlemelerini, istatistiksel olarak analiz etmelerini ve
etkileşimli grafiklerle görselleştirmelerini sağlar.

## 🎯 Projenin Amacı

Turkcell Geleceği Yazanlar platformundaki veri bilimi
eğitimlerinde öğrenilen teorik ve uygulamalı bilgileri,
kullanıcı dostu bir web uygulamasına dönüştürmektir.

Uygulama; anket sonuçları, öğrenci verileri, satış verileri
ve benzeri tablo biçimindeki veri setlerinin analizinde
kullanılabilir.

## 🚀 Projenin Özellikleri

### 1. Genel Bakış
- Toplam kayıt ve sütun sayısı
- Eksik veri sayısı
- Tekrarlanan kayıt sayısı
- Veri setinin ön izlemesi

### 2. Veri Yükleme
- CSV ve Excel dosyası desteği
- Örnek anket veri setini tek tıklamayla yükleme
- Sütun isimleri ve veri tiplerinin gösterilmesi
- Eksik veri tespiti
- Boş ve okunamayan dosyalar için hata kontrolü

### 3. Veri Ön İşleme
- Eksik kayıtların silinmesi
- Ortalama, medyan ve mod ile eksik veri doldurma
- Tekrarlanan kayıtların temizlenmesi
- Min-Max normalizasyonu
- NumPy ile IQR tabanlı aykırı gözlem analizi

### 4. Veri Manipülasyonu
- Kategorik ve sayısal filtreleme
- Artan ve azalan sıralama
- Sütun seçimi
- Gruplama ve toplulaştırma

### 5. İstatistiksel Analiz
- Ortalama, medyan ve mod
- Minimum ve maksimum
- Standart sapma ve varyans
- Betimsel istatistikler
- Frekans ve yüzde dağılımları
- Pearson korelasyon analizi ve ısı haritası

### 6. Veri Görselleştirme
- Sütun grafiği
- Pasta grafiği
- Çizgi grafiği
- Histogram
- Dağılım grafiği
- Kutu grafiği

Grafik başlıkları ve desteklenen grafik türlerinin renkleri
özelleştirilebilir. Oluşturulan grafikler PNG olarak
kaydedilebilir.

### 7. Dışa Aktarma
- CSV formatında veri indirme
- Excel formatında veri indirme
- İstatistiksel analiz raporu oluşturma
- Dosya isimlerinin özelleştirilmesi

## 🛠️ Kullanılan Teknolojiler

| Teknoloji | Kullanım Amacı |
|---|---|
| Python | Temel programlama dili |
| Pandas | Veri okuma, manipülasyon ve analiz |
| NumPy | Sayısal işlemler ve aykırı değer analizi |
| Streamlit | Web uygulaması arayüzü |
| Plotly | Etkileşimli veri görselleştirme |
| Openpyxl | Excel dosya işlemleri |
| CSS | Arayüz tasarımı |
| TOML | Uygulama tema ayarları |

## 📚 Eğitimlerle İlişkisi

Projenin geliştirilmesinde Turkcell Geleceği Yazanlar
platformundaki aşağıdaki eğitimlerden yararlanılmıştır.

| Eğitim | Projedeki Uygulaması |
|---|---|
| Python Programlama 101-201-301 | Değişkenler, veri yapıları, fonksiyonlar, koşullar ve döngüler |
| Veri Manipülasyonu 101 | NumPy ve sayısal hesaplamalar |
| Veri Manipülasyonu 201 | Pandas, DataFrame, filtreleme ve gruplama |
| Veri Ön İşleme | Eksik veriler, normalizasyon ve aykırı gözlemler |
| Veri Okuryazarlığı | Veri türleri ve istatistiksel yorumlama |
| Veri Görselleştirme | Grafik türleri ve görsel analiz |
| Veri Bilimi İçin İstatistik 101-201 | Betimsel istatistikler ve korelasyon |
| Veri Bilimi Proje Döngüsü | Veriyi tanıma, hazırlama, analiz ve raporlama |

Proje, keşifsel veri analizi ve veri hazırlama aşamalarına
odaklanmaktadır. Makine öğrenmesi modeli içermemektedir.

## 📁 Proje Klasör Yapısı

```text
DataVision/
├── .streamlit/
│   └── config.toml
├── assets/
│   └── style.css
├── data/
│   └── sample_survey.csv
├── modules/
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── manipulation.py
│   ├── analysis.py
│   ├── visualization.py
│   └── export.py
├── .gitignore
├── app.py
├── requirements.txt
└── README.md
```

## ⚙️ Kurulum ve Çalıştırma

Projenin çalıştırılması için Python gereklidir.
Geliştirme sırasında Python 3.12 kullanılmıştır.

Proje klasöründe terminal açarak gerekli kütüphaneleri yükleyin:

```bash
python -m pip install -r requirements.txt
```

Uygulamayı başlatın:

```bash
python -m streamlit run app.py
```

Uygulama tarayıcı üzerinden açılacaktır.
Varsayılan yerel adres:

```text
http://localhost:8501
```

## 📊 Örnek Veri Seti

Projede üniversite öğrencilerinin eğitim tercihleri,
çalışma süreleri ve memnuniyet puanları üzerine hazırlanmış
örnek bir anket veri seti bulunmaktadır.

- 22 kayıt
- 7 sütun
- 3 eksik değer
- 2 tekrarlanan kayıt

Veriler eğitim ve test amacıyla üretilmiş sentetik verilerdir.
Gerçek kişilere ait anket sonuçları kullanılmamıştır.

## 🔍 Uygulamanın Kullanımı

1. Örnek veri setini yükleyin veya kendi dosyanızı seçin.
2. Veri setinin genel özelliklerini inceleyin.
3. Eksik ve tekrarlanan verileri temizleyin.
4. Gerekirse normalizasyon ve aykırı değer analizi uygulayın.
5. Filtreleme, sıralama ve gruplama işlemleri gerçekleştirin.
6. İstatistiksel analiz ve grafikler oluşturun.
7. Güncel veri setini veya analiz raporunu indirin.

Veri ön işleme işlemleri güncel veri setine yansırken,
manipülasyon sonuçları ayrı ön izleme tablolarında gösterilir.

## 👩‍💻 Geliştirici

**Sümeyye Asmakaya**

Akdeniz Üniversitesi
Teknik Bilimler Meslek Yüksekokulu
Bilgisayar Programcılığı

**Ders:** Sistem Analizi

**Proje:** Final Projesi

**Yıl:** 2026

## 📖 Eğitim Kaynağı

[Turkcell Geleceği Yazanlar](https://gelecegiyazanlar.turkcell.com.tr/)
