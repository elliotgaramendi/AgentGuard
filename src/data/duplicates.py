"""Keep official holdouts and assign whole template families together."""

import csv
import hashlib
import re
import unicodedata
from collections import defaultdict


def family_key(text):
  # Ignore surface variation only for grouping. Preserve negation and word order.
  key = unicodedata.normalize("NFKC", text).casefold().replace('\\"', '"')
  key = re.sub(r"\b\d+\b", "#", key)
  return " ".join(key.split())


def pilot_digest(text):
  # Match the Lab 8 manifest without reusing its filters or training split.
  words = re.findall(r"[^\W_]+", unicodedata.normalize("NFKC", text).casefold())
  return hashlib.sha256(" ".join(words).encode()).hexdigest()


def pick_split(key, weights):
  # Assign a reproducible bucket to each family, independently of row order.
  digest = hashlib.sha256(f"{weights['seed']}:{key}".encode()).digest()
  train, validation = weights["train"], weights["validation"]
  bucket = int.from_bytes(digest, "big") % (train + validation + weights["test"])
  if bucket < train:
    return "train"
  return "validation" if bucket < train + validation else "test"


def group_candidates(candidates, config, excluded):
  pi = config["piguard"]
  with open(config["paths"]["pilot"], encoding="utf-8") as file:
    pilot = {item["group_sha256"] for item in csv.DictReader(file)}
  exposed = set()
  families = defaultdict(list)
  priority = {"test": 0, "validation": 1, "train": 2, "": 3}

  for text, copies in candidates.items():
    key = family_key(text)
    if len({row.label for row in copies}) > 1:
      for row in copies:
        excluded[row.id] = ("pending_conflict", "")
      continue

    # Prefer a documented origin when multiple sources share the same text.
    available = []
    for row in copies:
      if row.source != "clinc150":
        origin = row.source.split("/")[1]
        index = int(row.source_id.split("/")[1])
        if origin in pi["pilot_sources"] or index in pi["reviewed"]:
          exposed.add(key)
        if origin in pi["pending_license"]:
          excluded[row.id] = ("pending_license", "")
          continue
      available.append(row)
    if available:
      families[key].append(sorted(available, key=lambda r: priority[r.split]))

  for key, clusters in families.items():
    leaders = [copies[0] for copies in clusters]
    group_id = min(row.id for row in leaders)
    split = min((row.split for row in leaders), key=priority.get)
    if not split:
      split = "train" if key in exposed else pick_split(key, config["partition"])

    seen = any(pilot_digest(row.text) in pilot for row in leaders)
    for copies in clusters:
      row = copies[0]
      if split == "test" and seen:
        reason = "pilot_exposure"
      elif row.split and row.split != split:
        reason = "holdout_family"
      else:
        row.split = split
        row.group_id = group_id
        yield row
        for duplicate in copies[1:]:
          excluded[duplicate.id] = ("duplicate", row.id)
        continue
      for copy in copies:
        excluded[copy.id] = (reason, "")
