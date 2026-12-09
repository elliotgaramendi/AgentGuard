"""Time one CPU fine-tuning epoch on the CLINC150 OOS+ scope labels."""

import argparse
import hashlib
import json
import platform
import random
import resource
import sys
import time
from pathlib import Path

import torch
import transformers
from transformers import BertForSequenceClassification, BertTokenizerFast, set_seed


SEED = 42
EXAMPLES_PER_CLASS = 64
BATCH_SIZE = 8
MAX_LENGTH = 48
LEARNING_RATE = 2e-5
CPU_THREADS = 4


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", type=Path, help="Path to CLINC150 data_oos_plus.json")
    parser.add_argument("model", type=Path, help="Path to the local BERT Mini directory")
    args = parser.parse_args()

    raw = args.dataset.read_bytes()
    data = json.loads(raw)
    rng = random.Random(SEED)
    examples = [
        (text, label)
        for split, label in (("train", 0), ("oos_train", 1))
        for text, _ in rng.sample(data[split], EXAMPLES_PER_CLASS)
    ]
    rng.shuffle(examples)
    set_seed(SEED)
    torch.set_num_threads(CPU_THREADS)

    tokenizer = BertTokenizerFast(vocab_file=str(args.model / "vocab.txt"), do_lower_case=True)
    model = BertForSequenceClassification.from_pretrained(
        args.model, num_labels=2, local_files_only=True, weights_only=True
    )
    model.train()
    optimizer = torch.optim.AdamW(model.parameters(), lr=LEARNING_RATE)
    texts, labels = zip(*examples)
    inputs = tokenizer(
        list(texts), padding="max_length", truncation=True,
        max_length=MAX_LENGTH, return_tensors="pt",
    )
    targets = torch.tensor(labels)

    started = time.perf_counter()
    for offset in range(0, len(examples), BATCH_SIZE):
        batch = slice(offset, offset + BATCH_SIZE)
        optimizer.zero_grad()
        batch_inputs = {key: tensor[batch] for key, tensor in inputs.items()}
        output = model(**batch_inputs, labels=targets[batch])
        if not torch.isfinite(output.loss).item():
            raise RuntimeError("Training loss is not finite.")
        output.loss.backward()
        optimizer.step()
    elapsed = time.perf_counter() - started

    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    rss_bytes = rss if sys.platform == "darwin" else rss * 1024
    print(json.dumps({
        "device": "cpu",
        "architecture": platform.machine(),
        "python": platform.python_version(),
        "torch": str(torch.__version__),
        "transformers": transformers.__version__,
        "dataset_sha256": hashlib.sha256(raw).hexdigest(),
        "weights_sha256": hashlib.sha256((args.model / "pytorch_model.bin").read_bytes()).hexdigest(),
        "seed": SEED,
        "threads": CPU_THREADS,
        "examples": len(examples),
        "examples_per_class": EXAMPLES_PER_CLASS,
        "batch_size": BATCH_SIZE,
        "max_length": MAX_LENGTH,
        "learning_rate": LEARNING_RATE,
        "epochs": 1,
        "parameters": sum(p.numel() for p in model.parameters()),
        "epoch_seconds": round(elapsed, 2),
        "peak_process_mib": round(rss_bytes / 1024 ** 2, 1),
    }, indent=2))


if __name__ == "__main__":
    main()
