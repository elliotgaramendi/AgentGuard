"""Train and evaluate two linear text classifiers without exporting messages."""
import csv
import hashlib
import json
from statistics import mean

import joblib
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import SGDClassifier
from sklearn.pipeline import make_pipeline
from sklearn.metrics import classification_report, confusion_matrix, f1_score
from sklearn.utils.class_weight import compute_sample_weight

from src.data import LABELS, SPLITS, prepare
from src.evaluate import bootstrap

SEEDS = [17, 29, 43]
ALPHAS = [0.0001, 0.001]
EPOCHS = 12


def save_csv(path, rows):
    with path.open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)


# Entrena una configuración y registra su evolución en cada época.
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



# Prepara las particiones, compara las líneas base y guarda los resultados.
def run(cache, output, save_model=None):
    # Carga las particiones y ajusta TF-IDF solo con entrenamiento.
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
    # Da más peso a las clases con menos ejemplos durante el ajuste.
    weights = compute_sample_weight("balanced", labels["train"])
    trace, results, predictions = [], {}, {}
    # Compara configuraciones en validación y conserva una por cada modelo.
    for loss in ["log_loss", "hinge"]:
        candidates = {}
        for alpha in ALPHAS:
            runs = [train(loss, alpha, seed, features, labels, weights, trace) for seed in SEEDS]
            candidates[alpha] = (mean(score for _, score in runs), runs[0][0])
        best = max(ALPHAS, key=lambda alpha: candidates[alpha][0])
        score, model = candidates[best]
        if save_model is not None and loss == "hinge":
            joblib.dump(make_pipeline(vectorizer, model), save_model, compress=3)
        # Evalúa los modelos seleccionados con los mismos mensajes de prueba.
        prediction = model.predict(features["test"])
        predictions[loss] = prediction
        results[loss] = dict(alpha=best, validation_mean_macro_f1=score,
                             validation_by_alpha={a: item[0] for a, item in candidates.items()},
                             test=classification_report(labels["test"], prediction,
                                                        target_names=LABELS, output_dict=True),
                             confusion=confusion_matrix(labels["test"], prediction).tolist())
    # Estima la incertidumbre de ambas métricas y de su diferencia.
    draws = bootstrap(labels["test"], predictions)
    intervals = {metric: np.percentile([row[metric] for row in draws], [2.5, 97.5]).tolist()
                 for metric in ["log_loss", "hinge", "difference"]}
    test_rows = [row.copy() for row in manifest if row["split"] == "test"]
    for i, row in enumerate(test_rows):
        row.update({name: LABELS[p[i]] for name, p in predictions.items()})
    # Guarda predicciones, métricas y trazas para poder revisar el experimento.
    output.mkdir(parents=True, exist_ok=True)
    for name, rows in [("groups", manifest), ("training", trace), ("test", test_rows),
                       ("bootstrap", draws)]:
        save_csv(output / (name + ".csv"), rows)
    report = dict(labels=LABELS, counts=counts, audit=audit, vocabulary=len(vectorizer.vocabulary_),
                  models=results, bootstrap_ci95=intervals)
    (output / "metrics.json").write_text(json.dumps(report, indent=2) + "\n")

