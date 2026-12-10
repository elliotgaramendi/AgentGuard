"""Evaluate classification variability with a stratified bootstrap."""

import numpy as np
from sklearn.metrics import f1_score


# Remuestrea por clase y usa los mismos mensajes para ambos modelos.
def bootstrap(truth, predictions):
    rng = np.random.default_rng(2026)
    strata = [np.flatnonzero(truth == label) for label in range(3)]
    rows = []
    for replicate in range(2000):
        sample = np.concatenate([rng.choice(group, size=len(group)) for group in strata])
        scores = {name: f1_score(truth[sample], values[sample], average="macro", zero_division=0)
                  for name, values in predictions.items()}
        rows.append(dict(replicate=replicate, **scores, difference=scores["hinge"]-scores["log_loss"]))
    return rows


