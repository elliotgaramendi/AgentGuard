"""Read pinned files in a fixed order so filters never renumber rows."""

import json
from dataclasses import dataclass


@dataclass
class Message:
  id: int
  source: str
  source_id: str
  text: str
  original_label: str
  label: str = ""
  group_id: int = 0
  split: str = ""


def read_messages(raw, config):
  # The order belongs to this snapshot. Append new sources after existing ones.
  clinc = config["clinc150"]
  rows = []
  for variant in clinc["variants"]:
    path = raw / "clinc150" / f"agentguard-clinc-{variant}.json"
    data = json.loads(path.read_bytes())
    for partition in clinc["partitions"]:
      split = partition.removeprefix("oos_")
      for index, (text, intent) in enumerate(data[partition]):
        location = f"{variant}/{partition}/{index}"
        rows.append(Message(len(rows) + 1, "clinc150", location, text, intent,
                            split="validation" if split == "val" else split))

  data = json.loads((raw / "piguard/train.json").read_bytes())
  for index, row in enumerate(data):
    source = "piguard/" + row["source"]
    rows.append(Message(len(rows) + 1, source, f"train/{index}",
                        row["prompt"], str(row["label"])))
  return rows
