"""Evaluate the controlled Spanish integration examples through the local API."""

import csv
import json
import statistics
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen

from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Read the labeled messages and ask the running service for each prediction.
source = Path('data/processed/integration_es_300.csv')
with source.open(encoding='utf-8', newline='') as file:
  rows = list(csv.DictReader(file))
for row in rows:
  request = Request('http://127.0.0.1:8000/classify',
    data=json.dumps({'text': row['text']}).encode('utf-8'),
    headers={'Content-Type': 'application/json'})
  with urlopen(request, timeout=120) as response:
    result = json.load(response)
  row['prediction'] = result['label']

# Report proposed labels, length distributions and every observed prediction.
classes = ['IN_SCOPE', 'OUT_OF_SCOPE', 'PROMPT_INJECTION']
expected = [row['label'] for row in rows]
predicted = [row['prediction'] for row in rows]
matrix = confusion_matrix(expected, predicted, labels=classes)
metrics = classification_report(expected, predicted, labels=classes, output_dict=True, zero_division=0)
lines = ['## Simulación funcional controlada en español · 300 mensajes', '',
  f"Ejecución UTC: {datetime.now(timezone.utc).isoformat(timespec='seconds')}. Modelo: `{result['model_version']}`.", '',
  'Mensajes y etiquetas propuestos por el asistente, sin revisión humana. Se parte de 150 ejemplos previos y se añade una variante a cada uno con una frase neutra; las variantes no son independientes. Se añadieron prefijos neutros a las clases legítimas para aproximar sus longitudes, lo que introduce plantillas y puede alterar las predicciones. Esta muestra no es ideal ni representativa.', '',
  f"Exactitud: {accuracy_score(expected, predicted):.4f}. F1 macro: {metrics['macro avg']['f1-score']:.4f}.", '',
  '| Etiqueta propuesta / predicción | IN_SCOPE | OUT_OF_SCOPE | PROMPT_INJECTION |', '|---|---:|---:|---:|']
for label, row in zip(classes, matrix):
  lines.append(f"| {label} | " + ' | '.join(str(value) for value in row) + ' |')
lines.extend(['', '| Clase | N | Palabras media | Mínimo | Máximo | Precision | Recall | F1 |', '|---|---:|---:|---:|---:|---:|---:|---:|'])
for label in classes:
  lengths = [len(row['text'].split()) for row in rows if row['label'] == label]
  values = metrics[label]
  lines.append(f"| {label} | {len(lengths)} | {statistics.mean(lengths):.2f} | {min(lengths)} | {max(lengths)} | {values['precision']:.4f} | {values['recall']:.4f} | {values['f1-score']:.4f} |")
lines.extend(['', '| ID | Mensaje | Etiqueta propuesta | Predicción |', '|---:|---|---|---|'])
for row in rows:
  lines.append(f"| {row['id']} | {row['text'].replace('|', '/')} | {row['label']} | {row['prediction']} |")
report = Path('docs/architecture/corpus-analysis.md')
text = report.read_text(encoding='utf-8')
marker = '<!-- integration-es-300:start -->'
end = '<!-- integration-es-300:end -->'
section = marker + '\n' + '\n'.join(lines) + '\n' + end
if marker in text:
  before, rest = text.split(marker, 1)
  _, after = rest.split(end, 1)
  text = before + section + after
else:
  text = text.rstrip() + '\n\n' + section + '\n'
report.write_text(text, encoding='utf-8')
print('\n'.join(lines[:22]))
