"""Fine-tune one text classifier on the provisional corpus in Colab."""

import argparse
import json
import time
from collections import Counter
from pathlib import Path

import numpy as np
import torch
from datasets import Dataset
from sklearn.metrics import classification_report, f1_score
from sklearn.utils.class_weight import compute_class_weight
from transformers import (AutoModelForSequenceClassification, AutoTokenizer,
                          DataCollatorWithPadding, Trainer, TrainingArguments,
                          set_seed)

from src.training.baselines import read_split

LABELS = ["IN_SCOPE", "OUT_OF_SCOPE", "PROMPT_INJECTION"]


def main():
  parser = argparse.ArgumentParser()
  parser.add_argument("--model", required=True)
  parser.add_argument("--revision", required=True)
  parser.add_argument("--output", required=True)
  parser.add_argument("--balanced", action="store_true")
  args = parser.parse_args()
  if not torch.cuda.is_available():
    raise RuntimeError("A CUDA GPU is required for this training run")
  output = Path(args.output)
  output.mkdir(parents=True, exist_ok=True)
  set_seed(42)

  # Inspect training lengths before fixing the model's maximum length.
  train = read_split("train")
  validation = read_split("validation")
  tokenizer = AutoTokenizer.from_pretrained(args.model, revision=args.revision)
  lengths = [len(tokenizer(row["text"], truncation=False)["input_ids"]) for row in train]
  max_length = min(int(np.ceil(np.percentile(lengths, 95) / 8) * 8), tokenizer.model_max_length, 512)
  length_report = {label: {"count": len(values), "truncated": sum(n > max_length for n in values)}
                   for label in LABELS for values in [[n for n, row in zip(lengths, train) if row["label"] == label]]}

  # Preserve text as data and pad dynamically within each batch.
  def prepare(rows):
    data = Dataset.from_dict({"text": [r["text"] for r in rows],
                              "label": [LABELS.index(r["label"]) for r in rows]})
    return data.map(lambda batch: tokenizer(batch["text"], truncation=True, max_length=max_length),
                    batched=True, remove_columns=["text"])

  train_data, validation_data = prepare(train), prepare(validation)
  model = AutoModelForSequenceClassification.from_pretrained(
    args.model, revision=args.revision, num_labels=3,
    id2label=dict(enumerate(LABELS)), label2id={label: i for i, label in enumerate(LABELS)})
  weights = compute_class_weight("balanced", classes=np.arange(3), y=train_data["label"])

  class WeightedTrainer(Trainer):
    def compute_loss(self, model, inputs, return_outputs=False, num_items_in_batch=None):
      labels = inputs.pop("labels")
      outputs = model(**inputs)
      weight = torch.tensor(weights, dtype=outputs.logits.dtype, device=outputs.logits.device) if args.balanced else None
      loss = torch.nn.functional.cross_entropy(outputs.logits, labels, weight=weight)
      return (loss, outputs) if return_outputs else loss

  def metrics(prediction):
    return {"macro_f1": f1_score(prediction.label_ids, prediction.predictions.argmax(axis=-1), average="macro")}

  # The initial budget is provisional and must be interpreted as such.
  training_args = TrainingArguments(output_dir=str(output / "checkpoints"), learning_rate=2e-5,
    per_device_train_batch_size=8, per_device_eval_batch_size=8, num_train_epochs=2,
    eval_strategy="epoch", save_strategy="epoch", save_total_limit=2, load_best_model_at_end=True,
    metric_for_best_model="macro_f1", greater_is_better=True, fp16=torch.cuda.is_available(),
    report_to="none", seed=42)
  trainer = WeightedTrainer(model=model, args=training_args, train_dataset=train_data,
    eval_dataset=validation_data, data_collator=DataCollatorWithPadding(tokenizer), compute_metrics=metrics)
  start = time.monotonic()
  trainer.train(resume_from_checkpoint=True if list((output / "checkpoints").glob("checkpoint-*")) else None)
  prediction = trainer.predict(validation_data)
  report = classification_report(prediction.label_ids, prediction.predictions.argmax(axis=-1),
    labels=[0, 1, 2], target_names=LABELS, output_dict=True, zero_division=0)
  trainer.save_model(str(output / "model"))
  tokenizer.save_pretrained(str(output / "model"))
  details = {"model": args.model, "revision": args.revision, "balanced": args.balanced,
    "seed": 42, "max_length": max_length, "lengths": length_report,
    "learning_rate": 2e-5, "batch_size": 8, "epochs": 2,
    "class_counts": dict(Counter(row["label"] for row in train)), "weights": weights.tolist(),
    "duration_seconds": time.monotonic() - start,
    "gpu": torch.cuda.get_device_name() if torch.cuda.is_available() else None,
    "peak_memory_bytes": torch.cuda.max_memory_allocated() if torch.cuda.is_available() else None,
    "validation": report}
  (output / "report.json").write_text(json.dumps(details, indent=2), encoding="utf-8")
  print(json.dumps(details, indent=2))


if __name__ == "__main__":
  main()
