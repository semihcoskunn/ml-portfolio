# Proje 01: Uçtan Uca Keşifsel Veri Analizi (EDA) & Veri Hikayeleştirme

- **Faz:** Faz 0 — Temeller & GitHub Disiplini
- **Başlangıç:** 6 Aralık 2026
- **Hedef Teslim:** 13 Aralık 2026

---

## Problem Tanımı

Model kurmadan önce veriyi gerçekten anlamak, doğru özellik mühendisliği ve deney tasarımının temelidir. Bu projede gerçek bir bankacılık pazarlama veri seti üzerinde hipotezler kuruyor, istatistiksel özetler ve görselleştirmelerle bu hipotezleri test ediyor ve modelleme öncesi çıkarımlarımı raporluyorum.

### Veri Seti: UCI Bank Marketing (Dataset ID: 222)
- **Kaynak:** Portekiz'deki bir bankanın telefonla doğrudan pazarlama (vadeli mevduat) kampanyası kayıtları (Moro et al., 2014).
- **Boyut:** 45.211 müşteri kaydı, 16 özellik (kategorik + sayısal) ve hedef değişken `y` (`yes` / `no`).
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
- [ ] **Final Rapor & Grafikler:** `figures/` çıktılarının kaydedilmesi ve modelleme önerilerinin tamamlanması.
