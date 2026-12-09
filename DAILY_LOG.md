# Günlük Gelişim Günlüğü (Daily Log)

Her gün çalışmanı bitirdiğinde buraya kısa bir kayıt ekleyip GitHub'a pushla. 1 ay sonra dönüp baktığında ne kadar yol katettiğini net şekilde göreceksin.

## Şablon
```markdown
### YYYY-AA-GG — Gün X
- **Proje:** 01-eda-data-storytelling
- **Bugün ne yaptım?**
  - ...
- **Bugün ne öğrendim?**
  - ...
- **Yarınki ilk adım:** ...
```

---

### 2026-12-06 — Gün 1
- **Proje:** 01-eda-data-storytelling
- **Bugün ne yaptım?**
  - ML portfolyo reposu ve roadmap kuruldu.
  - Proje 1 görev kartı incelendi.
- **Bugün ne öğrendim?**
  - ...
- **Yarınki ilk adım:** Veri setini seçip ortamı (`venv`) kurmak ve ilk veri incelemesini yapmak.

### 2026-12-09 — Gün 2
- **Proje:** 01-eda-data-storytelling
- **Bugün ne yaptım?**
  - `x.isna()` ile eksik değer oranlarını (`poutcome` %81.75, `contact` %28.80, `education` %4.11, `job` %0.64) ve tekrarlı satır olmadığını (`0`) doğruladım.
  - `x.describe()` ile `pdays = -1` gizli kodlamasını, `balance` uç değerlerini ve `duration` veri sızıntısı riskini inceledim.
  - `seaborn` ile `age` ve `marital` grafiklerini çizdim; `crosstab` ile `marital`, `housing` ve `job` hipotezlerini test ettim.
- **Bugün ne öğrendim?**
  - Ham adet yerine grup içi oran (`normalize="index"`) kullanmanın önemi (`married` adet olarak fazla olsa da `single` oran olarak %14.95 ile daha yüksek).
  - Ev kredisi olmayanlar (%16.7) ile öğrenciler ve emekliler teklifi çok daha yüksek oranda kabul ediyor.
- **Yarınki ilk adım:** Kalan 2 hipotezi (`poutcome` ve `balance`/`duration`) test edip korelasyon/boxplot çizmek.
