# Machine Learning Portfolyo & Gelişim Yol Haritam

Teorik bilgimi sağlamlaştırırken her aşamada **gerçek dünya verileriyle uçtan uca çalışan ML projeleri** geliştirmek için hazırladığım çalışma planım.

---

## Çalışma Yaklaşımım

1. **Problem & Gerçek Veri:** Her projede yapay veri yerine gerçek akademik ve endüstriyel veri setleriyle çalışıyorum.
2. **Günlük İlerleme & Git Disiplini:** Her çalışma gününde küçük, anlamlı commit'ler atarak gelişimimi [DAILY_LOG.md](DAILY_LOG.md) üzerinden takip ediyorum.
3. **Kalite Standartlarım:** Her projede şu noktalara dikkat ediyorum:
   - Veri sızıntısını (data leakage) önleme ve doğru deney tasarımı
   - Modüler, okunabilir ve tekrar üretilebilir Python kodu
   - Doğru metrik seçimi ve hata analizi (error analysis)
   - Görseller ve çıkarımlarla desteklenmiş anlaşılır `README.md` dokümantasyonu

---

## Yol Haritası

```mermaid
flowchart LR
    F0["Faz 0: Temeller & EDA"] --> F1["Faz 1: Klasik ML"]
    F1 --> F2["Faz 2: Deep Learning"]
    F2 --> F3["Faz 3: MLOps & Deploy"]
    F3 --> F4["Faz 4: Uzmanlık & Capstone"]
```

### Faz 0: Temeller, GitHub Disiplini & Veri Analizi (Hafta 1–2)
**Hedef:** Temiz mühendislik alışkanlıkları kazanmak ve veriyi modellemeden önce gerçekten anlamak.
- **Konular:**
  - Git & GitHub iş akışı (branch, anlamlı commit mesajları, `.gitignore`, sanal ortam yönetimi)
  - NumPy (vektörizasyon, broadcasting), Pandas (temizleme, gruplama, birleştirme)
  - Matplotlib & Seaborn ile etkili görselleştirme ve veri hikayeleştirme
  - Temel istatistik: dağılımlar, korelasyon, aykırı değerler, eksik/bilinmeyen veri stratejileri
- **Proje 01 — Keşifsel Veri Analizi (EDA) & Veri Hikayeleştirme:** Gerçek bir bankacılık veri seti (UCI Bank Marketing) üzerinde hipotezler kurup görsellerle desteklenen, profesyonel bir analiz raporu ve temiz Python modülleri üretme.

---

### Faz 1: Klasik Makine Öğrenmesi & Deney Tasarımı (Hafta 3–6)
**Hedef:** Tabular verilerde yarışma/endüstri seviyesinde, veri sızıntısız ve açıklanabilir modeller kurmak.
- **Konular:**
  - Denetimli Öğrenme: Linear/Logistic Regression, Regularization (L1/L2), Decision Trees, Random Forest, Gradient Boosting (XGBoost, LightGBM, CatBoost)
  - Pipeline kurulumu (`scikit-learn` `Pipeline` & `ColumnTransformer`)
  - Doğrulama stratejileri: K-Fold, Stratified K-Fold, TimeSeriesSplit
  - Metrikler ve dengesiz veri: ROC-AUC, PR-AUC, F1, RMSE/MAE, threshold tuning
  - Hiperparametre optimizasyonu (`Optuna`) ve model açıklanabilirliği (`SHAP`)
  - Denetimsiz Öğrenme: K-Means, DBSCAN, Hiyerarşik Kümeleme, PCA / UMAP
- **Proje 02 — Uçtan Uca Tabular ML Pipeline:** Baseline → Feature Engineering → Cross-Validation → Optuna → SHAP analizi içeren kapsamlı sınıflandırma veya regresyon projesi.
- **Proje 03 — Müşteri / Veri Segmentasyonu (Unsupervised):** Gerçek e-ticaret/işlem verisiyle (örn. UCI Online Retail) kümeleme ve boyut indirgeme.

---

### Faz 2: Derin Öğrenme (Deep Learning) — PyTorch (Hafta 7–11)
**Hedef:** Hazır kod kopyalamadan PyTorch ile kendi eğitim döngülerini yazabilmek ve modern mimarileri kullanmak.
- **Konular:**
  - Sinir ağlarının matematiği: ileri yayılım, geri yayılım (backpropagation), aktivasyonlar, loss fonksiyonları, optimizasyon (SGD, AdamW)
  - PyTorch temelleri: `Tensor`, `autograd`, `Dataset`, `DataLoader`, temiz train/val döngüsü, early stopping, model checkpointing
  - Regularization: Dropout, BatchNorm, Weight Decay, Data Augmentation
  - Bilgisayarlı Görü (CNN, Transfer Learning: ResNet / EfficientNet / ViT, Grad-CAM)
  - Doğal Dil İşleme (Tokenization, Embeddings, Transformers, Hugging Face `transformers`)
- **Proje 04 — Bilgisayarlı Görü Projesi:** PyTorch ile sıfırdan basit CNN + Transfer Learning karşılaştırması, veri artırma ve Grad-CAM ile modelin nereye baktığını görselleştirme.
- **Proje 05 — NLP / Transformer Fine-Tuning:** Hugging Face ile gerçek Türkçe veya İngilizce metin sınıflandırma / duygu analizi modeli eğitimi ve hata analizi.

---

### Faz 3: MLOps, Deployment & Üretim Standartları (Hafta 12–15)
**Hedef:** Notebook içinde kalan modelleri gerçek kullanıcıların erişebileceği çalışan sistemlere dönüştürmek.
- **Konular:**
  - Notebook'tan modüler Python koduna geçiş (`src/` yapısı, config dosyaları)
  - Deney takibi (`MLflow` veya `Weights & Biases`)
  - `FastAPI` ile model API'si yazma, `Pydantic` ile girdi doğrulama
  - `Streamlit` veya `Gradio` ile interaktif demo arayüzü
  - `Docker` ile paketleme, `pytest` ile temel testler ve `GitHub Actions` ile CI
- **Proje 06 — Canlıya Alınmış Uçtan Uca ML Servisi:** Eğitim + deney takibi + REST API + interaktif web arayüzü + Docker içeren tam paket portfolyo projesi.

---

### Faz 4: İleri Seviye Uzmanlık & Capstone (Hafta 16–20)
**Hedef:** Portfolyonun amiral gemisi olacak, uçtan uca araştırma ve mühendislik derinliği sunan bir proje geliştirmek.
Odak seçenekleri:
- **Seçenek A — LLM & RAG / Agentic AI:** Kendi dokümanları üzerinde çalışan, değerlendirme (eval) metrikleri olan bir RAG sistemi.
- **Seçenek B — İleri Bilgisayarlı Görü:** Nesne tespiti / segmentasyon (YOLO, SAM vb.) + gerçek zamanlı çıkarım optimizasyonu.
- **Seçenek C — Araştırma & Makale Replikasyonu:** Güncel bir ML makalesini sıfırdan kodlama, ablation study ve istatistiksel karşılaştırma.
- **Proje 07 (Capstone):** Mimari diyagramı, benchmark tablosu, canlı demosu ve teknik özetiyle eksiksiz amiral gemisi proje.

---

## İlerleme Takip Tablosu

| # | Faz | Proje | Durum | Teslim Tarihi |
|---|---|---|---|---|
| 01 | Faz 0 | Keşifsel Veri Analizi (EDA) & Hikayeleştirme | Tamamlandı | 11 Aralık 2026 |
| 02 | Faz 1 | Uçtan Uca Tabular ML Pipeline + SHAP | Devam Ediyor | 19 Aralık 2026 |
| 03 | Faz 1 | Unsupervised Segmentasyon | Bekliyor | - |
| 04 | Faz 2 | PyTorch Görüntü Sınıflandırma + Grad-CAM | Bekliyor | - |
| 05 | Faz 2 | Transformer NLP Fine-Tuning | Bekliyor | - |
| 06 | Faz 3 | MLOps & Deployed ML Uygulaması | Bekliyor | - |
| 07 | Faz 4 | Amiral Gemisi Capstone Projesi | Bekliyor | - |
