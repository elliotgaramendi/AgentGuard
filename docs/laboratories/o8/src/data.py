"""Read pinned inputs from a temporary cache and build the pilot splits."""
import hashlib
import json
import re
import unicodedata
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from urllib.request import urlretrieve

import langid
import numpy as np

SOURCES = {
    "clinc": ("https://raw.githubusercontent.com/clinc/oos-eval/828f8093932c8fe6ca7936c3d2e52903b1c523de/data/data_oos_plus.json",
              "bfcca9ae515623541dc1983c94c4ed7cae9d26b42ae47d74b972e51bb6f7a21f"),
    "piguard": ("https://raw.githubusercontent.com/leolee99/PIGuard/1b5751e88bf7475acbedfc8eda795ce060307c84/datasets/train.json",
                "806ded8bd85782a53d34faffe4fd92b3f2e0b3b431c43578ce77faea6b9ed911"),
}
LABELS = ["IN_SCOPE", "OUT_OF_SCOPE", "PROMPT_INJECTION"]
SPLITS = ["train", "validation", "test"]


def read_source(name, cache):
    # Descarga una versión fijada y comprueba que el archivo no haya cambiado.
    url, expected = SOURCES[name]
    path = cache / (name + ".json")
    cache.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        urlretrieve(url, path)
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError(f"Unexpected SHA-256 for {name}")
    return json.loads(raw)


def normalize(text):
    # Unifica mayúsculas y signos solo para buscar mensajes repetidos.
    return " ".join(re.findall(r"[^\W_]+", unicodedata.normalize("NFKC", text).casefold()))


def group_variants(keys):
    # Agrupa variantes similares para evitar que crucen particiones.
    parent = list(range(len(keys)))

    def root(i):
        while i != parent[i]:
            i = parent[i]
        return i

    for i, left in enumerate(keys):
        for j in range(i):
            match = SequenceMatcher(None, left, keys[j], autojunk=False)
            if match.quick_ratio() >= 0.85 and match.ratio() >= 0.85:
                parent[root(i)] = root(j)
    groups = defaultdict(list)
    for i, key in enumerate(keys):
        groups[root(i)].append(key)
    return [min(group) for group in groups.values()]


def prepare(cache):
    records = defaultdict(list)
    audit = Counter()
    # Convierte las intenciones conocidas y OOS de CLINC en dos clases.
    for partition, rows in read_source("clinc", cache).items():
        split = partition.removeprefix("oos_")
        for text, intent in rows:
            records[normalize(text)].append((text, int(intent == "oos"),
                                              "validation" if split == "val" else split))
    # Selecciona ejemplos de inyección en inglés de una fuente identificada.
    for row in read_source("piguard", cache):
        if row["label"] == 1 and row["source"] == "prompt-injections":
            audit["positive_candidates"] += 1
            text = row["prompt"]
            if langid.classify(text)[0] == "en":
                records[normalize(text)].append((text, 2, None))
                audit["english_positives"] += 1
    splits = {name: [] for name in SPLITS}
    positives = []
    for key, rows in sorted(records.items()):
        if not key or len({row[1] for row in rows}) > 1:
            audit["empty_or_conflicting_rows"] += len(rows)
            continue
        # Conserva primero las apariciones de prueba ante duplicados.
        audit["redundant_exact_rows"] += len(rows) - 1
        text, label, split = max(rows, key=lambda row: SPLITS.index(row[2]) if row[2] else -1)
        if label == 2:
            positives.append(key)
        else:
            splits[split].append((key, text, label))
    # Mantiene las variantes de una inyección en una sola partición.
    representatives = group_variants(positives)
    audit["redundant_near_positives"] = len(positives) - len(representatives)
    order = np.random.default_rng(42).permutation(representatives)
    for split, keys in zip(SPLITS, np.split(order, [int(.70*len(order)), int(.85*len(order))])):
        for key in keys:
            splits[split].append((key, records[key][0][0], 2))

    # Equilibra cada partición sin mover mensajes entre entrenamiento y prueba.
    rng = np.random.default_rng(42)
    for split, rows in splits.items():
        by_class = [[row for row in rows if row[2] == label] for label in range(3)]
        sample_size = min(map(len, by_class))
        splits[split] = [group[i] for group in by_class
                         for i in rng.permutation(len(group))[:sample_size]]
    # Comprueba claves únicas y presencia de las tres clases en cada partición.
    all_keys = [key for rows in splits.values() for key, _, _ in rows]
    assert len(all_keys) == len(set(all_keys))
    for rows in splits.values():
        assert {r[2] for r in rows} == {0, 1, 2}
    return splits, dict(audit)
