# Proje 01: Uçtan Uca Keşifsel Veri Analizi (EDA) & Veri Hikayeleştirme

- **Faz:** Faz 0 — Temeller & GitHub Disiplini
- **Başlangıç:** 6 Aralık 2026
- **Tamamlanma:** 11 Aralık 2026

---

## Problem Tanımı

Model kurmadan önce veriyi gerçekten anlamak, doğru öznitelik mühendisliği ve deney tasarımının temelidir. Bu projede gerçek bir bankacılık pazarlama veri seti üzerinde hipotezler kuruyor, istatistiksel özetler ve görselleştirmelerle bu hipotezleri test ediyor ve modelleme öncesi çıkarımlarımı raporluyorum.

### Veri Seti: UCI Bank Marketing (Dataset ID: 222)
- **Kaynak:** Portekiz'deki bir bankanın telefonla doğrudan pazarlama (vadeli mevduat) kampanyası kayıtları (Moro et al., 2014).
- **Boyut:** 45.211 müşteri kaydı, 16 öznitelik (kategorik + sayısal) ve hedef değişken `y` (`yes` / `no`).
- **Veri Setindeki Kritik Zorluklar:**
  1. **Sınıf Dengesizliği:** `no` (%88.30) vs `yes` (%11.70).
  2. **Gizli Eksik / Özel Kodlu Değerler:** `poutcome` (%81.75 `NaN`) ve `pdays = -1` (daha önce hiç aranmamış müşteriler).
  3. **Veri Sızıntısı (Data Leakage) Riski:** `duration` (görüşme süresi) tahmin anında bilinmeyen bir bilgi olduğu için modelleme aşamasında hariç tutulmalıdır.

---

## Proje Yapısı

```text
01-eda-data-storytelling/
├── data/raw/          # Ham veri (.gitignore ile takip dışı)
├── notebooks/         # Temiz EDA notebook'u (01_eda.ipynb)
├── src/               # Tekrar kullanılabilir görselleştirme/analiz modülleri (plots.py)
├── figures/           # Raporda kullanılacak grafikler
├── requirements.txt   # Kullanılan kütüphaneler
└── README.md          # Proje dokümantasyonu ve bulgular
```

---

## Veri Kurulumu

```bash
pip install ucimlrepo pandas numpy matplotlib seaborn jupyter
```
```python
from ucimlrepo import fetch_ucirepo

bank_marketing = fetch_ucirepo(id=222)
X = bank_marketing.data.features
y = bank_marketing.data.targets
```

---

## Uygulanan Adımlar & İlk Bulgular

- [x] **Veri Kalitesi Denetimi:** Eksik değer oranları (`poutcome` %81.75, `contact` %28.80, `education` %4.11, `job` %0.64) ve tekrarlı satır kontrolü (`0` tekrar) tamamlandı.
- [x] **Hipotez Testleri & Görselleştirme:**
  - `marital`: Adet olarak `married` fazla görünse de oran olarak `single` (%14.95) daha yüksek.
  - `housing`: Ev kredisi olmayanlarda kabul oranı (%16.70), olanlara (%7.70) göre 2 kattan fazla.
  - `job`: En yüksek kabul oranı `student` (%28.68) ve `retired` (%22.79) gruplarında.
  - `duration`: Kabul edenlerde medyan görüşme süresi 426 sn, reddedenlerde 164 sn (veri sızıntısı adayı).
  - `poutcome`: Önceki kampanyada `success` olanlarda yeni kampanyayı kabul oranı **%64.73**.
- [x] **Modülerleştirme:** Tekrar eden kategorik analiz ve grafik çizimi `src/plots.py` (`analyze_categorical`) içine taşındı.
- [x] **Final Rapor & Grafikler:** `figures/` çıktılarının kaydedilmesi ve modelleme önerilerinin tamamlanması.

---

## Görselleştirmeler

### Sayısal Değişkenler Korelasyon Matrisi
Sayısal öznitelikler birbirinden büyük ölçüde bağımsızdır; en belirgin pozitif ilişki `pdays` ve `previous` (`0.45`) arasındadır.

![Korelasyon Matrisi](figures/correlation_heatmap.png)

### Önceki Kampanya Sonucu (`poutcome`)
Önceki kampanyada teklifi kabul eden (`success`) müşterilerin **%64.73**'ü bu kampanyada da `yes` yanıtı vermiştir.

![Önceki Kampanya Sonucu](figures/poutcome.png)

### Meslek Dağılımı (`job`)
`student` (**%28.68**) ve `retired` (**%22.79**) grupları genel ortalamanın (%11.70) oldukça üzerinde kabul oranına sahiptir.

![Meslek Dağılımı](figures/job.png)

### Ev Kredisi Durumu (`housing`) & Medeni Durum (`marital`)
Ev kredisi olmayan müşteriler (%16.70) ve bekar müşteriler (`single`, %14.95) oran bazında daha yüksek dönüşüm göstermektedir.

![Ev Kredisi Durumu](figures/housing.png)

![Medeni Durum Dağılımı](figures/marital_distribution.png)

---

## Modelleme Öncesi Çıkarımlarım (Faz 1'e Hazırlık)

Bu veri seti üzerinde bir sonraki aşamada sınıflandırma modeli kurarken şu 4 kritik noktaya dikkat edeceğim:

1. **Veri Sızıntısını (`duration`) Önleme:** Görüşme süresi yalnızca arama bittikten sonra bilindiği için tahmin anında mevcut değildir. Gerçekçi bir model performansı için `duration` sütunu eğitim setinden çıkarılmalıdır.
2. **Sınıf Dengesizliği (%88.30 `no` vs. %11.70 `yes`):** Yalnızca `accuracy` metriği yanıltıcı olacağından `ROC-AUC`, `PR-AUC` ve `F1-Score` metrikleri takip edilmeli; `StratifiedKFold` ve `class_weight="balanced"` stratejileri uygulanmalıdır.
3. **Gizli Kodlamalar ve Eksik Değerler:** `pdays = -1` ve `poutcome = NaN` değerleri *"müşteri daha önce hiç aranmadı"* bilgisini taşımaktadır. Bu kayıtlar silinmek yerine `"never_contacted"` kategorisi ve ikili bayrak (`was_contacted_before`) olarak öznitelik mühendisliğinde kullanılmalıdır.
4. **Çarpıklık ve Uç Değerler (`balance`):** Bakiye dağılımında aşırı uç değerler bulunduğundan doğrusal modeller için robust ölçekleme veya dönüşüm uygulanmalıdır.
