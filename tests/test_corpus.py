"""Check the generated data contract against the pinned inputs."""

import csv
import tomllib
import unittest
from collections import Counter
from pathlib import Path

from src.data.records import read_messages


def read_csv(path):
  with path.open(encoding="utf-8", newline="") as file:
    return list(csv.DictReader(file))


class CorpusTest(unittest.TestCase):
  def test_lineage_and_splits(self):
    config = tomllib.loads(Path("config.toml").read_text())
    paths = config["paths"]
    raw = read_messages(Path(paths["raw"]), config)
    folder = Path(paths["consolidated"])
    messages = read_csv(folder / "messages.csv")
    exclusions = read_csv(folder / "exclusions.csv")

    # Each original location must have exactly one outcome.
    expected = Counter((row.source, row.source_id) for row in raw)
    actual = Counter((row["source"], row["source_id"]) for row in messages + exclusions)
    self.assertEqual(actual, expected)
    self.assertEqual(len(messages[0]), 8)
    self.assertEqual(len(exclusions[0]), 4)
    ids = {row["id"] for row in messages}
    self.assertEqual(len(ids), len(messages))
    for row in exclusions:
      if row["reason"] == "duplicate":
        self.assertIn(row["duplicate_of"], ids)

    # Follow each ID back to its original text and official partition.
    groups = {}
    for row in messages:
      original = raw[int(row["id"]) - 1]
      self.assertEqual(row["text"], original.text)
      self.assertEqual(row["source_id"], original.source_id)
      if original.split:
        self.assertEqual(row["split"], original.split)
      self.assertEqual(groups.setdefault(row["group_id"], row["split"]), row["split"])

    # The final layer must be a lossless projection, including multiline prompts.
    for split in ("train", "validation", "test"):
      actual = read_csv(Path(paths["processed"]) / f"{split}.csv")
      expected = [{key: r[key] for key in ("id", "text", "label")}
                  for r in messages if r["split"] == split]
      self.assertEqual(actual, expected)
      self.assertEqual({r["label"] for r in actual},
                       {"IN_SCOPE", "OUT_OF_SCOPE", "PROMPT_INJECTION"})
