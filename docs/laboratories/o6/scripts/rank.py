from pathlib import Path
import re
import pandas as pd

# Combina el cribado con los metadatos de cada publicación.
ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / 'data' / 'processed'
records = pd.read_csv(DATA / 'consolidation' / 'unique.csv', dtype=str, keep_default_na=False)
screening = pd.read_csv(DATA / 'screening' / 'screening.csv', dtype=str, keep_default_na=False)
records = records.merge(screening, on='record_id', validate='one_to_one')
records = records[records['decision'].isin(['pasa', 'dudoso'])].copy()

# La puntuación orienta la lectura mediante señales explícitas en título y resumen.
def score(record):
    title = record['title'].lower()
    text = title + ' ' + record['abstract'].lower()
    points = 10
    if re.search(r'prompt[ -]inject|jailbreak', title):
        points += 25
    elif re.search(r'out[ -]of[ -](scope|domain)|intent', title):
        points += 25
    if re.search(r'detect|classif|guardrail|guard model', title):
        points += 20
    if re.search(r'detect|classif|guardrail', text):
        points += 10
    if re.search(r'out[ -]of[ -](scope|domain)|in[ -]scope|intent', text):
        points += 10
    if re.search(r'dataset|benchmark|corpus', text):
        points += 10
    if re.search(r'f1[ -]?(score)?|precision|recall|accuracy', text):
        points += 10
    if re.search(r'bert|transformer|encoder|fine[ -]tun', text):
        points += 5
    return min(points, 100)

records['score'] = records.apply(score, axis=1)
records = records.sort_values(['score', 'record_id'], ascending=[False, True])
records.insert(0, 'rank', range(1, len(records) + 1))
records.to_csv(DATA / 'screening' / 'ranked.csv', index=False)
records.head(100).to_csv(DATA / 'screening' / 'top100.csv', index=False)
print(f'Priorizados: {len(records)} | Seleccionados: {min(100, len(records))}')
