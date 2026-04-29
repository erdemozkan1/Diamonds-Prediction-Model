# 💎 Elmas Fiyat Tahmin Sistemi (Diamonds Price Predictor)

[cite_start]Bu proje, Kaggle üzerindeki "Diamonds" veri setini kullanarak elmasların fiziksel özelliklerine göre fiyat tahmini yapan uçtan uca (end-to-end) bir makine öğrenmesi sistemidir[cite: 12, 24]. [cite_start]Proje; veri temizliğinden görselleştirmeye, model eğitiminden FastAPI tabanlı bir web servisine kadar tüm aşamaları kapsamaktadır[cite: 1, 21].

## 🎯 Projenin Amacı
[cite_start]Gerçek dünya verileri üzerinde; aykırı değer analizi, istatistiksel hesaplamalar ve Nesne Yönelimli Programlama (OOP) prensipleri kullanılarak yüksek doğrulukta bir fiyat tahminleme ürünü geliştirmektir[cite: 12, 17].

## 📊 Veri Seti Hakkında
[cite_start]Projede yaklaşık **54.000** elmas kaydı ve **10 değişken** içeren Kaggle Diamonds veri seti kullanılmıştır[cite: 24].
* [cite_start]**Değişkenler:** Karat, Kesim (Cut), Renk (Color), Berraklık (Clarity), Derinlik, Tablo ve Boyutlar (X, Y, Z)[cite: 28, 29, 30, 31, 33, 34, 35].
* [cite_start]**Hedef Değişken:** Fiyat (ABD Doları)[cite: 35].

## 🛠️ Yapılan İşlemler ve Yazılım Mimarisi

### 1. Veri Temizliği ve Analiz (DiamondAnalyzer)
* [cite_start]**OOP Yaklaşımı:** Veri analizi ve temizliği için modülerliği artırmak amacıyla `DiamondAnalyzer` sınıfı tasarlanmıştır[cite: 17, 40].
* [cite_start]**Outlier Temizliği:** Bilimsel istatistik yöntemi olan **IQR (Interquartile Range)** kullanılarak aykırı değerler tespit edilmiş ve veri setinden elenmiştir[cite: 15, 41, 42].
* [cite_start]**Numpy Hesaplamaları:** Veri setindeki fiyatların ortalama ve maksimum değerleri Numpy ile hesaplanarak özetlenmiştir[cite: 45, 48, 49, 50].

### 2. Görselleştirme
* [cite_start]**Kolerasyon Analizi:** Matplotlib ve Seaborn kütüphaneleri ile değişkenler arası ilişkiler ısı haritası (Heatmap) üzerinden gözlemlenmiştir[cite: 18, 53, 54].
* [cite_start]**Scatter Plot:** Aykırı değerlerin temizlenmesinin grafik yorumlamadaki önemi analiz edilmiştir[cite: 90, 95].

### 3. Makine Öğrenmesi Modeli
* [cite_start]**Algoritma:** Yüksek tahminleme gücüne sahip **Random Forest Regressor** tercih edilmiştir[cite: 137, 146].
* [cite_start]**Veri Hazırlığı:** Kategorik veriler (Cut, Color, Clarity) **Label Encoding** yöntemiyle sayısal değerlere dönüştürülmüştür[cite: 142, 143].
* [cite_start]**Eğitim:** Veri seti %70 eğitim, %30 test olarak bölünerek model eğitilmiştir[cite: 140].

## 📈 Model Başarısı
Model, test verileri üzerinde oldukça yüksek performans sergilemiştir:
* [cite_start]**R² Skoru:** 0.98 (%98 doğruluk oranı)[cite: 155, 156].
* [cite_start]**MAE (Ortalama Mutlak Hata):** ~267.52 USD sapma[cite: 159].

## 🚀 Canlıya Alınma (Deployment)
* [cite_start]**FastAPI:** Model, gerçek zamanlı tahminler üretebilen bir web API'sine dönüştürülmüştür[cite: 163, 164].
* [cite_start]**Veri Kayıt (Logger):** Yapılan her başarılı tahmin; işlem zamanı ve fiziksel özelliklerle birlikte `outputs/prediction_history.csv` dosyasına otomatik olarak kaydedilmektedir[cite: 169, 171].
* [cite_start]**Arayüz:** Kullanıcıların elmas özelliklerini girebileceği modern bir web arayüzü entegre edilmiştir[cite: 182, 187].

## 💻 Uygulamayı Çalıştırma

1. **Bağımlılıkları Yükleyin:**
   ```bash
   pip install fastapi uvicorn pandas scikit-learn numpy```
2. **API Servisini Başlatın:**

```Bash
uvicorn app:app --reload
```

3. **Arayüze Erişin:**
Tarayıcınızdan http://127.0.0.1:8000 adresine giderek sistemi kullanmaya başlayabilirsiniz.


