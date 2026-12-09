import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def analyze_categorical(df, col, target="y"):
    """Kategorik bir sütun için yüzde tablosu basar ve countplot çizer."""
    # 1. Pandas ile crosstab yüzde tablosunu oluştur ve target="yes" oranına göre sırala
    # tablo = ...
    # print(tablo)

    # 2. Seaborn ile countplot çiz, başlık ekle ve plt.show() ile göster
    # plt.figure(figsize=(8, 4))
    # ...
    tablo = (pd.crosstab(df[col],df[target], normalize="index") * 100).sort_values(by="yes", ascending=False)
    print(tablo)

    sns.countplot(data=df, x=col, hue=target)
    plt.xticks(rotation=45)
    plt.title(f"{col} Dağılımı")
    plt.show()
