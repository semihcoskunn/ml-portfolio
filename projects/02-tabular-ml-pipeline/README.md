# Proje 02: Uçtan Uca Tabular ML Pipeline + Optuna + SHAP

- **Faz:** Faz 1 — Klasik Makine Öğrenmesi & Deney Tasarımı
- **Başlangıç:** 12 Aralık 2026
- **Hedef Teslim:** 19 Aralık 2026

---

## Problem Tanımı

Proje 01'de keşifsel veri analizini (EDA) yaptığım **UCI Bank Marketing** veri seti üzerinde; veri sızıntısından arındırılmış, tekrar üretilebilir ve açıklanabilir bir ikili sınıflandırma (binary classification) pipeline'ı geliştiriyorum. Amaç, müşterinin vadeli mevduat teklifini kabul etme olasılığını (`yes` / `no`) tahmin etmek.

---

## Proje Yapısı

```text
02-tabular-ml-pipeline/
├── notebooks/         # Baseline, öznitelik mühendisliği ve deney notebook'ları
├── src/               # Veri hazırlama, pipeline ve eğitim modülleri
├── figures/           # ROC/PR eğrileri, karışıklık matrisi ve SHAP grafikleri
├── requirements.txt   # Kullanılan kütüphaneler
└── README.md          # Deney sonuçları, model karşılaştırmaları ve hata analizi
```

---

## Teknik Hedefler

- [x] **Veri Hazırlama & Sızıntı Önleme:** `duration` özniteliğinin çıkarılması, `stratify=y` ile train/test ayrımı.
- [x] **Baseline Model:** `ColumnTransformer` + `Pipeline` içinde `LogisticRegression` (`class_weight="balanced"`) — `ROC-AUC: 0.759`, `PR-AUC: 0.420`.
- [x] **Öznitelik Mühendisliği:** `pdays = -1` ve `poutcome = NaN` için anlamlı öznitelikler üretme (`was_contacted_before`, `is_negative_balance`, `has_any_loan`, `total_contacts`) — `ROC-AUC: 0.759 → 0.771`.
- [ ] **Model Karşılaştırması & Doğrulama:** `StratifiedKFold` ile Random Forest, XGBoost ve LightGBM kıyaslaması (`ROC-AUC`, `PR-AUC`, `F1`).
- [ ] **Hiperparametre Optimizasyonu & Açıklanabilirlik:** `Optuna` ile en iyi modelin ayarı ve `SHAP` ile karar mekanizmasının yorumlanması.
