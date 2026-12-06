# Proje 01: Uçtan Uca Keşifsel Veri Analizi (EDA) & Veri Hikayeleştirme

- **Faz:** Faz 0 — Temeller & GitHub Disiplini
- **Başlangıç:** 6 Aralık 2026
- **Teslim Tarihi:** 13 Aralık 2026 (7 Gün)
- **Hedef Süre:** Günde 1–2 saat

---

## Görev Tanımı (Brief)

Bir makine öğrenmesi mühendisinin en güçlü kası, model kurmadan önce veriyi gerçekten anlayabilmesidir. Bu projede gerçek bir tabular veri seti seçip **en az 5 iş/araştırma hipotezi** kuracak, bu hipotezleri istatistiksel özetler ve profesyonel grafiklerle test edecek ve bulgularını başkalarının kolayca okuyabileceği bir teknik rapora dönüştüreceksin.

### Atanan Gerçek Veri Seti: UCI Bank Marketing (Dataset ID: 222)
- **Kaynak:** Portekiz'deki gerçek bir bankanın telefonla doğrudan pazarlama (vadeli mevduat) kampanyası kayıtları (Moro et al., 2014). %100 gerçek veridir, yapay değildir.
- **Boyut:** 45.211 müşteri kaydı, 16 özellik (kategorik + sayısal) ve hedef değişken `y` (`yes` / `no`).
- **Neden bu veri seti?** Gerçek dünya ML problemlerinin en kritik 3 zorluğunu tek seferde barındırır:
  1. **Sınıf dengesizliği (class imbalance)**
  2. **Gizli eksik değerler** (klasik `NaN` yerine özel kodlanmış değerlere dikkat!)
  3. **Veri sızıntısı (data leakage) tuzağı** — Değişkenlerden biri modelleme aşamasında ciddi sızıntıya yol açabilir; analiz sırasında bunu tespit etmeni bekliyorum.

#### Veriyi İndirme / Yükleme
Python ile doğrudan resmi UCI paketinden çekebilirsin:
```bash
pip install ucimlrepo pandas numpy matplotlib seaborn
```
```python
from ucimlrepo import fetch_ucirepo

bank_marketing = fetch_ucirepo(id=222)
X = bank_marketing.data.features
y = bank_marketing.data.targets
```
Alternatif olarak [UCI Bank Marketing sayfasından](https://archive.ics.uci.edu/dataset/222/bank+marketing) `bank-full.csv` dosyasını indirip `data/raw/` klasörüne koyabilirsin.

---

## Zorunlu Teknik Gereksinimler

1. **Klasör Yapısı:**
   ```text
   01-eda-data-storytelling/
   ├── data/raw/          # Ham veri (.gitignore ile takip dışı, nasıl indirileceği README'de yazar)
   ├── notebooks/         # Temiz, baştan sona hatasız çalışan EDA notebook'u
   ├── src/               # Tekrar kullanılabilir yardımcı fonksiyonlar (örn. data_loader.py, plots.py)
   ├── figures/           # Raporda kullanılacak yüksek çözünürlüklü (.png) grafikler
   ├── requirements.txt   # Kullanılan kütüphaneler ve sürümleri
   └── README.md          # Bulgular, grafikler ve modelleme önerilerini içeren final rapor
   ```
2. **Veri Kalitesi Denetimi:** Eksik değerler, tekrarlayan satırlar, veri tipleri, aykırı değerler (IQR / Z-score) ve sınıf dengesi analizi.
3. **Hipotez Odaklı Analiz:** Rastgele grafik çizmek yerine en az **5 net soru/hipotez** belirle (örn. *"Sözleşme süresi kısa olan müşterilerde churn oranı anlamlı derecede daha yüksek mi?"*) ve her birini grafik + sayısal kanıtla yanıtla.
4. **Modülerlik:** En az 2 grafik veya veri temizleme fonksiyonunu notebook dışına `src/` altına taşı ve notebook içinden `import` ederek kullan.
5. **Modelleme Öncesi Çıkarımlar:** Raporun sonunda *"Bu veriyle ML modeli kursam nelere dikkat ederdim?"* (hangi özellikler güçlü, hangi dönüşümler gerekir, veri dengesizliği var mı?) bölümünü yaz.

---

## 7 Günlük Önerilen Plan

- **Gün 1:** GitHub reposunu oluştur, bu klasörü ilk kez pushla, sanal ortamı (`venv`) kur ve veri setini seç.
- **Gün 2:** Veri yükleme, boyut/tip kontrolü, eksik veri ve aykırı değer analizi.
- **Gün 3:** Tek değişkenli (univariate) dağılım analizleri ve hedef değişken incelemesi.
- **Gün 4:** 5 hipotezi belirle ve iki/çok değişkenli (bivariate/multivariate) analizleri + korelasyonları çıkar.
- **Gün 5:** Tekrar eden grafik/temizleme kodlarını `src/` altına modüler fonksiyonlar olarak taşı.
- **Gün 6:** En iyi 4–6 grafiği `figures/` klasörüne kaydet ve `README.md` raporunu yaz.
- **Gün 7:** Notebook'u *Restart & Run All* ile sıfırdan test et, `DAILY_LOG.md`'yi güncelle, pushla ve **kod incelemesi (Code Review)** iste!

---

## Değerlendirme Rubriği (Code Review Kriterlerim)

| Kriter | Beklenen Standart |
|---|---|
| **Git Disiplini** | En az 5 farklı günde anlamlı commit mesajları, ham veri/venv repoya eklenmemiş |
| **Veri Anlayışı** | Eksik değer, aykırı değer ve hedef değişken dağılımı eksiksiz incelenmiş |
| **Görselleştirme** | Grafiklerde başlık, eksen etiketleri, okunabilir font ve net mesaj var |
| **Kod Kalitesi** | Notebook baştan sona hatasız çalışıyor, `src/` modülleri temiz ve okunabilir |
| **Raporlama** | `README.md` tek başına okunduğunda projeyi ve ML çıkarımlarını net anlatıyor |
