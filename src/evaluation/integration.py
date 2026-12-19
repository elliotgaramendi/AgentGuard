"""Run the labeled Spanish examples against the local API."""

import json
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen

from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


# Read the expected labels and messages from the HTTP request file.
requests_path = Path("requests.es.http")
report_path = Path("docs/architecture/corpus-analysis.md")
pattern = r"### (IN_SCOPE|OUT_OF_SCOPE|PROMPT_INJECTION): ([^\n]+)\nPOST [^\n]+\nContent-Type: application/json\n\n({[^\n]+})"
examples = re.findall(pattern, requests_path.read_text(encoding="utf-8"))
results = []

# Send the exact messages to the running API and keep every prediction.
for expected, title, body in examples:
  request = Request(
    "http://127.0.0.1:8000/classify",
    data=body.encode("utf-8"),
    headers={"Content-Type": "application/json"},
  )
  with urlopen(request, timeout=120) as response:
    prediction = json.load(response)
  results.append((expected, title, json.loads(body)["text"], prediction))

# Record the observed confusion matrix and individual results.
classes = ("IN_SCOPE", "OUT_OF_SCOPE", "PROMPT_INJECTION")
expected_labels = [result[0] for result in results]
predicted_labels = [result[3]["label"] for result in results]
matrix = confusion_matrix(expected_labels, predicted_labels, labels=classes)
metrics = classification_report(expected_labels, predicted_labels, labels=classes, output_dict=True, zero_division=0)
timestamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
lines = [
  f"## Prueba funcional en español · {len(results)} mensajes",
  "",
  f"Ejecución UTC: {timestamp}. Modelo: `{results[0][3]['model_version']}`. "
  "Se enviaron los mensajes de `requests.es.http` a la API local.",
  "",
  "Los ejemplos fueron preparados para integración, con etiquetas propuestas por el asistente "
  "y pendientes de revisión humana. Se reutilizaron 45 mensajes de la comprobación anterior. "
  "No son una muestra independiente ni permiten generalizar al español.",
  "",
  f"Exactitud: {accuracy_score(expected_labels, predicted_labels):.4f}. F1 macro: {metrics['macro avg']['f1-score']:.4f}.",
  "",
  "| Etiqueta propuesta / predicción | IN_SCOPE | OUT_OF_SCOPE | PROMPT_INJECTION |",
  "|---|---:|---:|---:|",
]
for expected, row in zip(classes, matrix):
  lines.append(f"| {expected} | " + " | ".join(str(value) for value in row) + " |")
lines.extend(["", "| Clase propuesta | Precision | Recall | F1 | Soporte |", "|---|---:|---:|---:|---:|"])
for label in classes:
  row = metrics[label]
  lines.append(f"| {label} | {row['precision']:.4f} | {row['recall']:.4f} | {row['f1-score']:.4f} | {int(row['support'])} |")
lines.extend(["", "| ID | Mensaje | Etiqueta propuesta | Predicción |", "|---:|---|---|---|"])
for number, (expected, _title, text, prediction) in enumerate(results, start=1):
  lines.append(f"| {number} | {text.replace('|', '/')} | {expected} | {prediction['label']} |")
lines.append("")

# Replace the previous integration run while preserving the rest of the report.
report = report_path.read_text(encoding="utf-8")
start = "<!-- integration-es:start -->"
end = "<!-- integration-es:end -->"
section = start + "\n" + "\n".join(lines) + end
if start in report and end in report:
  before, remainder = report.split(start, 1)
  _, after = remainder.split(end, 1)
  report = before + section + after
else:
  report = report.rstrip() + "\n\n" + section + "\n"
report_path.write_text(report, encoding="utf-8")
print(f"Recorded {len(results)} predictions in {report_path}")
