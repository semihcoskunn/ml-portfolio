import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def analyze_categorical(df, col, target="y",save_path=None):
    """Kategorik bir sütun için yüzde tablosu basar ve countplot çizer."""
    tablo = (
        pd.crosstab(df[col], df[target], normalize="index") * 100
    ).sort_values(by="yes", ascending=False)
    print(tablo.round(2))

    plt.figure(figsize=(8, 4))
    sns.countplot(data=df, x=col, hue=target)
    plt.xticks(rotation=45, ha="right")
    plt.title(f"{col} Dağılımı")
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches="tight")
    plt.show()
