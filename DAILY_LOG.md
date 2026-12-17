# Günlük Gelişim Günlüğü (Daily Log)

Bu dosyada her çalışma gününün sonunda yaptığım işleri, öğrendiğim kavramları ve bir sonraki adımımı kısa notlar halinde tutuyorum.

---

### 2026-12-06 — Gün 1
- **Proje:** 01-eda-data-storytelling
- **Bugün ne yaptım?**
  - GitHub portfolyo reposunu ve çalışma yol haritamı oluşturdum.
  - Sanal ortamı (`.venv`) kurup **UCI Bank Marketing** veri setini (45.211 satır) çektim ve `data/raw/` altına CSV olarak kaydettim.
  - İlk boyut, sütun tipi ve hedef sınıf dağılımı kontrollerini yaptım.
- **Bugün ne öğrendim?**
  - Hedef değişkendeki sınıf dengesizliğini (`%88.30 no` / `%11.70 yes`) gördüm.
  - Veriyi her seferinde ağdan çekmek yerine yerel diske kaydetmenin çalışma hızını ciddi şekilde artırdığını fark ettim.
- **Sonraki adım:** Eksik değerler, tekrarlı satırlar ve sayısal özetler üzerinden veri kalitesi denetimi yapmak.

### 2026-12-09 — Gün 2
- **Proje:** 01-eda-data-storytelling
- **Bugün ne yaptım?**
  - `x.isna()` ile eksik değer oranlarını (`poutcome` %81.75, `contact` %28.80, `education` %4.11, `job` %0.64) ve tekrarlı satır olmadığını (`0`) doğruladım.
  - `x.describe()` ile `pdays = -1` gizli kodlamasını, `balance` uç değerlerini ve `duration` veri sızıntısı riskini inceledim.
  - `seaborn` ile `age` ve `marital` grafiklerini çizdim; `crosstab` ile `marital`, `housing` ve `job` hipotezlerini test ettim.
  - `duration` için `groupby().median()` + `boxplot`, tüm sayısal değişkenler için `corr()` + `heatmap` oluşturdum.
  - Tekrar eden kategorik analizleri `src/plots.py` içinde `analyze_categorical` fonksiyonuna taşıdım ve `poutcome` analizini bununla çalıştırdım.
- **Bugün ne öğrendim?**
  - Ham adet yerine grup içi oran (`normalize="index"`) kullanmanın yorumlanabilirlik açısından önemini (`married` adet olarak fazla olsa da `single` oran olarak %14.95 ile daha yüksek).
  - Ev kredisi olmayanlar (%16.70), öğrenciler (%28.68), emekliler (%22.79) ve önceki kampanyada `success` olanlar (%64.73) teklifi çok daha yüksek oranda kabul ediyor.
- **Sonraki adım:** Grafikleri `figures/` klasörüne kaydetmek ve proje raporunu tamamlamak.

### 2026-12-11 — Gün 3 (Proje 01 Final)
- **Proje:** 01-eda-data-storytelling
- **Bugün ne yaptım?**
  - `src/plots.py` içindeki `analyze_categorical` fonksiyonuna `save_path` parametresi ekleyerek 5 analizin grafiğini `figures/` klasörüne kaydettim.
  - `loan` (ihtiyaç kredisi) sütunu için ek `countplot` analizi yazıp eksen etiketlerini (`Borçsuz` / `Borçlu`) düzenledim.
  - `requirements.txt` dosyasını oluşturdum ve Proje 01 `README.md` raporunu görseller ile modelleme öncesi çıkarımlarımla tamamladım.
- **Bugün ne öğrendim?**
  - `plt.savefig` çağrısının `plt.show()`'dan önce gelmesi gerektiğini ve dışarıdaki `.py` modülü değiştiğinde Jupyter'de kernel `Restart` atmak gerektiğini.
  - `(` (işlem/fonksiyon) ile `[` (seçim/indeksleme) arasındaki farkı ve `hue` ile renk kırılımının nasıl okunduğunu pekiştirdim.
- **Sonraki adım:** Faz 1 — Proje 02 (`02-tabular-ml-pipeline`) kapsamında veri sızıntısız temel ML pipeline kurulumuna başlamak.

### 2026-12-12 — Gün 4 (Proje 02 Başlangıç)
- **Proje:** 02-tabular-ml-pipeline
- **Bugün ne yaptım?**
  - Proje 02 için sanal ortamı (`.venv`) kurup Jupyter kernel'ini bağladım.
  - Veri sızıntısını önlemek için `duration` özniteliğini çıkardım ve `stratify=y` ile %80 eğitim / %20 test ayrımını yaptım.
  - Sayısal (`SimpleImputer` + `StandardScaler`) ve kategorik (`SimpleImputer` + `OneHotEncoder`) öznitelikler için `ColumnTransformer` ve `Pipeline` kurdum.
  - İlk baseline modelimi (`LogisticRegression`, `class_weight="balanced"`) eğitip değerlendirdim (`ROC-AUC: 0.759`, `PR-AUC: 0.420`, `Recall: 0.61`, `Precision: 0.27`).
  - Test sonuçları için karışıklık matrisini (`ConfusionMatrixDisplay`) çizip `figures/baseline_confusion_matrix.png` olarak kaydettim.
- **Bugün ne öğrendim?**
  - `predict_proba` (olasılık) ile `predict` (kesin 0/1 karar) arasındaki farkı.
  - Dengesiz verilerde `Accuracy`, `Precision`, `Recall`, `F1-Score`, `ROC-AUC` ve `PR-AUC` metriklerinin nasıl yorumlandığını ve karışıklık matrisinin nasıl okunduğunu.
- **Sonraki adım:** `pdays = -1` ve `poutcome` için öznitelik mühendisliği yapıp `StratifiedKFold` ile ağaç tabanlı modelleri (Random Forest, XGBoost, LightGBM) denemek.

### 2026-12-17 — Gün 5 (Proje 02 — Öznitelik Mühendisliği)
- **Proje:** 02-tabular-ml-pipeline
- **Bugün ne yaptım?**
  - `LogisticRegression` modelinin ağırlıklarını (`coef_`) inceleyerek `poutcome_success` (+1.68) ve ay özniteliklerinin etkisini analiz ettim.
  - `02_feature_engineering.ipynb` içinde `was_contacted_before`, `is_negative_balance`, `has_any_loan` ve `total_contacts` özniteliklerini ürettim; `pdays = -1` değerlerini `0` ile temizledim.
  - `total_contacts >= 5` hipotezini `crosstab` ile test ettim (%12.64).
  - Yeni özniteliklerle `LogisticRegression` modelini tekrar eğitip kıyasladım (`ROC-AUC: 0.7589 → 0.7712`, `PR-AUC: 0.4199 → 0.4099`).
- **Bugün ne öğrendim?**
  - `.fit()` sırasında `ColumnTransformer`'ın yalnızca eğitim verisinden istatistik öğrenip sakladığını ve `LogisticRegression`'ın gradyan inişi ile ağırlıkları (`w1, w2...`) nasıl güncellediğini.
  - Doğrusal modellerde ikili eşik öznitelikleri (`is_negative_balance`, `was_contacted_before`) üretmenin sıralama gücünü (`ROC-AUC`) artırabildiğini.
- **Sonraki adım:** Aynı veriyi doğrusal olmayan ağaç tabanlı modellerle (`RandomForest`, `XGBoost`, `LightGBM`) eğitip karşılaştırmak.
