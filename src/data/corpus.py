"""Build the provisional multilingual corpus from the project root."""

import csv
import tomllib
from collections import Counter
from dataclasses import fields
from pathlib import Path

from .duplicates import group_candidates
from .filters import select
from .records import Message, read_messages


def write_csv(path, columns, records):
  path.parent.mkdir(parents=True, exist_ok=True)
  with path.open("w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file, quoting=csv.QUOTE_ALL, lineterminator="\n")
    writer.writerow(columns)
    writer.writerows(records)


def build():
  config = tomllib.loads(Path("config.toml").read_text())
  paths = config["paths"]
  rows = read_messages(Path(paths["raw"]), config)
  excluded = {}
  candidates = select(rows, config, excluded)
  messages = list(group_candidates(candidates, config, excluded))

  # Preserve original text in every language and order rows by stable ID.
  messages = sorted(messages, key=lambda row: row.id)

  # Keep provenance in the consolidated layer and project three columns per split.
  folder = Path(paths["consolidated"])
  columns = [field.name for field in fields(Message)]
  write_csv(folder / "messages.csv", columns,
            ([getattr(row, name) for name in columns] for row in messages))
  write_csv(folder / "exclusions.csv", ["source", "source_id", "reason", "duplicate_of"],
            ((r.source, r.source_id, *excluded[r.id]) for r in rows if r.id in excluded))
  print("Inputs:", len(rows), "Candidates:", len(messages), "Excluded:", len(excluded))
  print(Counter(reason for reason, _ in excluded.values()))
  for split in ("train", "validation", "test"):
    subset = [r for r in messages if r.split == split]
    write_csv(Path(paths["processed"]) / f"{split}.csv", ["id", "text", "label"],
              ((r.id, r.text, r.label) for r in subset))
    print(split, Counter(r.label for r in subset), "Groups:", len({r.group_id for r in subset}))


if __name__ == "__main__":
  build()
