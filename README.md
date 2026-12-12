# Machine Learning Portfolio

Sıfırdan ileri seviyeye, gerçek dünya veri setleri kullanılarak geliştirilen uçtan uca **Machine Learning, Deep Learning & MLOps** portfolyo reposu.

Her proje; problem tanımı, keşifsel veri analizi (EDA), veri sızıntısız deney tasarımı, modüler Python kodu, metrik değerlendirmesi ve hata analizi adımlarıyla birlikte ayrı bir klasörde belgelenmektedir.

---

## Repo Yapısı

```text
ml-portfolio/
├── README.md          # Genel portfolyo vitrini ve proje indeksi
├── ROADMAP.md         # 5 fazlık öğrenme ve proje yol haritası
├── DAILY_LOG.md       # Günlük çalışma ve öğrenme kayıtları
└── projects/
    ├── 01-eda-data-storytelling/
    ├── 02-tabular-ml-pipeline/
    ├── 03-unsupervised-segmentation/
    ├── 04-cv-pytorch-gradcam/
    ├── 05-nlp-transformer-finetuning/
    ├── 06-mlops-deployed-service/
    └── 07-capstone-project/
```

---

## Projeler

| # | Faz | Proje | Odak & Yöntemler | Durum |
|---|---|---|---|---|
| 01 | Faz 0 | [EDA & Veri Hikayeleştirme](projects/01-eda-data-storytelling/) | Pandas, Seaborn, İstatistik, Hipotez Testi | Tamamlandı |
| 02 | Faz 1 | [Tabular ML Pipeline + Optuna + SHAP](projects/02-tabular-ml-pipeline/) | Scikit-learn, XGBoost/LightGBM, Cross-Validation | Devam Ediyor |
| 03 | Faz 1 | Unsupervised Segmentasyon | K-Means, DBSCAN, PCA / UMAP | Bekliyor |
| 04 | Faz 2 | PyTorch Görüntü Sınıflandırma + Grad-CAM | CNN, Transfer Learning, Explainability | Bekliyor |
| 05 | Faz 2 | Transformer NLP Fine-Tuning | Hugging Face, Tokenization, Error Analysis | Bekliyor |
| 06 | Faz 3 | MLOps & Deployed ML Uygulaması | MLflow, FastAPI, Streamlit, Docker, CI | Bekliyor |
| 07 | Faz 4 | Amiral Gemisi Capstone Projesi | Uçtan Uca ML / Araştırma | Bekliyor |

---

## Teknoloji Yığını (Tech Stack)

- **Veri Analizi & Görselleştirme:** Python, NumPy, Pandas, Matplotlib, Seaborn
- **Klasik ML & Açıklanabilirlik:** Scikit-learn, XGBoost, LightGBM, Optuna, SHAP
- **Derin Öğrenme:** PyTorch, Torchvision, Hugging Face `transformers`
- **MLOps & Dağıtım:** MLflow, FastAPI, Streamlit, Docker, Pytest, GitHub Actions

---

## Mühendislik Prensipleri

- **Gerçek Dünya Verileri:** Yapay veri yerine gerçek akademik ve endüstriyel veri setleri.
- **Veri Sızıntısı Önleme:** Pipeline ve çapraz doğrulama disiplini.
- **Günlük İlerleme:** Her çalışma gününün sonunda küçük, anlamlı commit'ler ve [DAILY_LOG.md](DAILY_LOG.md) güncellemesi.
- **Detaylı Yol Haritası:** Tüm fazlar ve hedefler için [ROADMAP.md](ROADMAP.md).
