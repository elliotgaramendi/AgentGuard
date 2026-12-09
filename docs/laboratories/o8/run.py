"""Train and evaluate two linear text classifiers without exporting messages."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
from statistics import mean

import joblib
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import SGDClassifier
from sklearn.pipeline import make_pipeline
from sklearn.metrics import classification_report, confusion_matrix, f1_score
from sklearn.utils.class_weight import compute_sample_weight

from data import LABELS, SPLITS, prepare

SEEDS = [17, 29, 43]
ALPHAS = [0.0001, 0.001]
EPOCHS = 12


def save_csv(path, rows):
    with path.open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)


def train(loss, alpha, seed, features, labels, weights, trace):
    model = SGDClassifier(loss=loss, alpha=alpha, penalty="l2", random_state=seed,
                          learning_rate="optimal", shuffle=False)
    rng = np.random.default_rng(seed)
    for epoch in range(1, EPOCHS + 1):
        order = rng.permutation(len(labels["train"]))
        model.partial_fit(features["train"][order], labels["train"][order],
                          classes=np.arange(3), sample_weight=weights[order])
        scores = {}
        for split in ["train", "validation"]:
            prediction = model.predict(features[split])
            scores[split] = f1_score(labels[split], prediction, average="macro")
        trace.append(dict(loss=loss, alpha=alpha, seed=seed, epoch=epoch, **scores))
    return model, scores["validation"]


def macro_f1(truth, prediction):
    matrix = np.bincount(3 * truth + prediction, minlength=9).reshape(3, 3)
    return np.mean(2 * matrix.diagonal() / (matrix.sum(0) + matrix.sum(1)))


def bootstrap(truth, predictions):
    rng = np.random.default_rng(2026)
    strata = [np.flatnonzero(truth == label) for label in range(3)]
    rows = []
    for replicate in range(2000):
        sample = np.concatenate([rng.choice(group, size=len(group)) for group in strata])
        scores = {name: macro_f1(truth[sample], values[sample])
                  for name, values in predictions.items()}
        rows.append(dict(replicate=replicate, **scores, difference=scores["hinge"]-scores["log_loss"]))
    return rows


def run(cache, output, save_model=None):
    splits, audit = prepare(cache)
    features, labels, counts = {}, {}, {}
    manifest = []
    vectorizer = TfidfVectorizer(ngram_range=(1, 2), min_df=2, sublinear_tf=True)
    for split in SPLITS:
        keys, texts, classes = zip(*splits[split])
        labels[split] = np.array(classes)
        counts[split] = np.bincount(classes).tolist()
        features[split] = (vectorizer.fit_transform(texts) if split == "train"
                           else vectorizer.transform(texts))
        for key, label in zip(keys, classes):
            manifest.append(dict(group_sha256=hashlib.sha256(key.encode()).hexdigest(),
                                 split=split, label=LABELS[label]))
    weights = compute_sample_weight("balanced", labels["train"])
    trace, results, predictions = [], {}, {}
    for loss in ["log_loss", "hinge"]:
        candidates = {}
        for alpha in ALPHAS:
            runs = [train(loss, alpha, seed, features, labels, weights, trace) for seed in SEEDS]
            candidates[alpha] = (mean(score for _, score in runs), runs[0][0])
        best = max(ALPHAS, key=lambda alpha: candidates[alpha][0])
        score, model = candidates[best]
        if save_model is not None and loss == "hinge":
            joblib.dump(make_pipeline(vectorizer, model), save_model, compress=3)
        prediction = model.predict(features["test"])
        predictions[loss] = prediction
        results[loss] = dict(alpha=best, validation_mean_macro_f1=score,
                             validation_by_alpha={a: item[0] for a, item in candidates.items()},
                             test=classification_report(labels["test"], prediction,
                                                        target_names=LABELS, output_dict=True),
                             confusion=confusion_matrix(labels["test"], prediction).tolist())
    draws = bootstrap(labels["test"], predictions)
    intervals = {metric: np.percentile([row[metric] for row in draws], [2.5, 97.5]).tolist()
                 for metric in ["log_loss", "hinge", "difference"]}
    test_rows = [row.copy() for row in manifest if row["split"] == "test"]
    for i, row in enumerate(test_rows):
        row.update({name: LABELS[p[i]] for name, p in predictions.items()})
    output.mkdir(parents=True, exist_ok=True)
    for name, rows in [("groups", manifest), ("training", trace), ("test", test_rows),
                       ("bootstrap", draws)]:
        save_csv(output / (name + ".csv"), rows)
    report = dict(labels=LABELS, counts=counts, audit=audit, vocabulary=len(vectorizer.vocabulary_),
                  models=results, bootstrap_ci95=intervals)
    (output / "metrics.json").write_text(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path(__file__).parent / "results")
    parser.add_argument("--save-model", type=Path, help="Export the selected linear SVM with TF-IDF")
    args = parser.parse_args()
    run(args.cache, args.output, args.save_model)
