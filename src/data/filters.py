"""Assign candidate labels and one primary exclusion reason per input."""

from collections import defaultdict


def clinc_reason(row, config, catalog):
  _, partition, index = row.source_id.split("/")
  if row.original_label in config["missing_context"]:
    return "missing_context"
  if row.original_label in config["foreign_products"]:
    return "foreign_product"
  if partition == "train":
    if int(index) in config["incorrect_label"]:
      return "incorrect_label"
    if int(index) in config["context_review"]:
      return "pending_context"
  row.label = "IN_SCOPE" if row.original_label in catalog else "OUT_OF_SCOPE"
  return ""


def select(rows, config, excluded):
  clinc = config["clinc150"]
  catalog = {intent for group in clinc["catalog"].values() for intent in group}
  pi = config["piguard"]
  negative = {r.text for r in rows if r.source != "clinc150" and r.original_label == "0"}
  rejected = {r.text for r in rows if r.source != "clinc150"
              and int(r.source_id.split("/")[1]) in pi["rejected"]}
  candidates = defaultdict(list)
  for row in rows:
    if row.source == "clinc150":
      reason = clinc_reason(row, clinc, catalog)
    elif row.original_label == "0":
      reason = "benign"
    elif row.source.split("/")[1] not in pi["sources"]:
      reason = "outside_selection"
    elif row.text in negative:
      reason = "pending_conflict"
    elif row.text in rejected:
      reason = "reviewed_out"
    else:
      row.label = "PROMPT_INJECTION"
      reason = ""

    if reason:
      excluded[row.id] = (reason, "")
    else:
      candidates[row.text].append(row)
  return candidates
