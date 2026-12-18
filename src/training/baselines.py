"""Train baseline pipelines and compare them on validation data."""

import csv
import json
from pathlib import Path

import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.pipeline import make_pipeline
from sklearn.svm import LinearSVC


def read_split(name):
  with open(f"data/processed/{name}.csv", encoding="utf-8", newline="") as file:
    return list(csv.DictReader(file))


def main():
  train = read_split("train")
  validation = read_split("validation")
  output = Path("artifacts/baselines")
  output.mkdir(parents=True, exist_ok=True)

  # Fit the vocabulary and classifier only on training data.
  for name, classifier in [("logistic", LogisticRegression), ("svm", LinearSVC)]:
    for weight in (None, "balanced"):
      run = f"{name}_{weight or 'unweighted'}"
      model = make_pipeline(TfidfVectorizer(), classifier(class_weight=weight, random_state=42))
      model.fit([row["text"] for row in train], [row["label"] for row in train])
      predictions = model.predict([row["text"] for row in validation])
      report = classification_report([row["label"] for row in validation], predictions, output_dict=True, zero_division=0)
      (output / f"{run}.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
      joblib.dump(model, output / f"{run}.joblib")
      print(run, "validation macro F1:", report["macro avg"]["f1-score"])


if __name__ == "__main__":
  main()
