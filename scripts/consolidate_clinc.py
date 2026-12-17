"""Build a traceable preliminary union of the two CLINC150 variants."""

import json
from collections import Counter
from pathlib import Path


def main():
  # Resolve paths from this script so the command works from any directory.
  root = Path(__file__).resolve().parent.parent
  raw = root / "data" / "raw" / "clinc150"
  output = root / "data" / "processed" / "clinc150" / "inventory.jsonl"

  # Read both published variants without modifying their source files.
  full = json.loads((raw / "agentguard-clinc-full.json").read_text(encoding="utf-8"))
  plus = json.loads((raw / "agentguard-clinc-plus.json").read_text(encoding="utf-8"))
  domains = json.loads((raw / "agentguard-clinc-domains.json").read_text(encoding="utf-8"))
  domain_by_intent = {intent: domain for domain, intents in domains.items() for intent in intents}

  # Ensure that only the documented training OOS list differs.
  if set(full) != set(plus) or any(full[key] != plus[key] for key in full if key != "oos_train"):
    raise ValueError("Unexpected differences between CLINC150 variants")

  rows = []
  for key, entries in plus.items():
    for index, (text, intent) in enumerate(entries):
      # Preserve original split, label, text, and source row position.
      rows.append({"record_id": f"plus:{key}:{index}", "source": "clinc150", "source_id": f"plus:{key}:{index}", "original_split": key, "text": text, "language": None, "original_label": intent, "intent": None if intent == "oos" else intent, "domain": domain_by_intent.get(intent), "label": None, "group_id": None, "split": None, "decision": "pending", "reason": "awaiting_scope_and_quality_review"})

  # Add only full OOS training pairs absent from the OOS+ training list.
  plus_pairs = {tuple(row) for row in plus["oos_train"]}
  added = 0
  for index, (text, intent) in enumerate(full["oos_train"]):
    if (text, intent) not in plus_pairs:
      rows.append({"record_id": f"full:oos_train:{index}", "source": "clinc150", "source_id": f"full:oos_train:{index}", "original_split": "oos_train", "text": text, "language": None, "original_label": intent, "intent": None, "domain": None, "label": None, "group_id": None, "split": None, "decision": "pending", "reason": "awaiting_scope_and_quality_review"})
      added += 1

  # Write a reproducible inventory, leaving research labels unassigned.
  output.parent.mkdir(parents=True, exist_ok=True)
  with output.open("w", encoding="utf-8", newline="\n") as file:
    for row in rows:
      file.write(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n")
  counts = Counter(row["original_split"] for row in rows)
  print(f"Output: {output.relative_to(root)}")
  print(f"Rows: {len(rows)}; full-only OOS training pairs: {added}")
  print(f"Original splits: {dict(sorted(counts.items()))}")


if __name__ == "__main__":
  main()
