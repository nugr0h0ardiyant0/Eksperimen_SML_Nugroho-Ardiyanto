"""Bangun kembali data latih dan uji dari CSV UCI."""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

HERE = Path(__file__).resolve().parent


def preprocess(file=HERE.parent / "wine_raw.csv", output=HERE / "wine_preprocessing"):
    data = pd.read_csv(file, sep=";").dropna().drop_duplicates()
    data.columns = data.columns.str.lower().str.replace(" ", "_")
    data["target"] = data.pop("quality").ge(6).astype(int)
    if data.shape[1] != 12 or not np.isfinite(data.to_numpy()).all():
        raise ValueError("Periksa jumlah kolom dan nilai fitur")
    train, test = train_test_split(data, test_size=0.2, stratify=data.target, random_state=42)
    if not train.merge(test, on=list(data.columns[:-1])).empty:
        raise ValueError("Ada fitur identik di kedua bagian")
    output.mkdir(exist_ok=True, parents=True)
    for name, part in [("train", train), ("test", test)]:
        part.to_csv(output / f"{name}.csv", index=False)
    return train, test


if __name__ == "__main__":
    train, test = preprocess()
    print(f"Latih {train.shape}, uji {test.shape}")
