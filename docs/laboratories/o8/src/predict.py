"""Predict one English message with the saved TF-IDF linear SVM."""
import argparse
from pathlib import Path

import joblib

from data import LABELS


# Carga el modelo guardado y clasifica un mensaje.
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("text", help="One quoted English message")
    args = parser.parse_args()
    if not args.text.strip():
        parser.error("Enter a non-empty message.")
    model = joblib.load(Path(__file__).resolve().parent.parent / "models" / "linear_svm.joblib")
    label = LABELS[model.predict([args.text])[0]]
    print(f"Linear SVM (TF-IDF): {label}")
