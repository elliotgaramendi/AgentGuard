from pathlib import Path
import re
import unicodedata

import pandas as pd


# Ubica las carpetas a partir de este archivo, sin depender de dónde se ejecute.
ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / 'data' / 'raw'
OUTPUT = ROOT / 'data' / 'processed' / 'consolidation'
COLUMNS = ['record_id', 'title', 'authors', 'year', 'abstract', 'doi', 'url', 'source', 'query']


# Prepara el texto para comparar títulos y apellidos.
def normalize_title(value):
    text = unicodedata.normalize('NFKD', value).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '', text)


# Elimina prefijos para comparar dos DOI con el mismo formato.
def normalize_doi(value):
    return re.sub(r'^(https?://(dx\.)?doi\.org/|doi:\s*)', '', value.strip().lower())


# Extrae el primer apellido según el formato de autores de cada fuente.
def first_surname(value, source):
    first_author = re.split(r';|\band\b', value, maxsplit=1, flags=re.IGNORECASE)[0].strip()
    if source == 'arxiv':
        first_author = first_author.split(',')[0].strip()
        first_author = first_author.split()[-1] if first_author else ''
    else:
        first_author = first_author.split(',')[0].strip().split(' ')[0]
    return normalize_title(first_author)


def read_records():
    # Lee las seis consultas y usa los mismos nombres de columnas.
    frames = []
    for source in ['scopus', 'arxiv']:
        for path in sorted((RAW / source).glob('Q*.csv')):
            frame = pd.read_csv(path, dtype=str, keep_default_na=False)
            if source == 'scopus':
                frame = frame.rename(columns={
                    'Title': 'title',
                    'Authors': 'authors',
                    'Year': 'year',
                    'Abstract': 'abstract',
                    'DOI': 'doi',
                    'Link': 'url',
                })
            else:
                # El identificador moderno de arXiv empieza por el año y mes del primer envío.
                frame['year'] = '20' + frame['arxiv_id'].str[:2]
            frame = frame.reindex(columns=['title', 'authors', 'year', 'abstract', 'doi', 'url'], fill_value='')
            frame['source'] = source
            frame['query'] = path.stem
            frames.append(frame)
    if len(frames) != 6:
        raise ValueError('Se necesitan los seis archivos CSV de las consultas.')
    records = pd.concat(frames, ignore_index=True)
    records.insert(0, 'record_id', [f'R{i:05}' for i in range(1, len(records) + 1)])
    return records


def find_duplicates(records):
    # El DOI coincidente permite unir registros aunque los títulos varíen.
    groups = []
    reviewed = pd.read_csv(OUTPUT / 'review.csv', dtype=str)
    confirmed = reviewed.loc[reviewed['status'] == 'merge'].set_index('record_id')['other_id'].to_dict()
    group_by_id = {}
    doi_index = {}
    title_index = {}
    links = []
    for record in records.to_dict('records'):
        doi = normalize_doi(record['doi'])
        title = normalize_title(record['title'])
        surname = first_surname(record['authors'], record['source'])
        group = doi_index.get(doi) if doi else None
        reason = 'Mismo DOI' if group is not None else ''
        # Si no hay coincidencia por DOI, compara título y primer apellido.
        if group is None and title and surname:
            candidate = title_index.get((title, surname))
            if candidate is not None:
                existing_doi = normalize_doi(groups[candidate][0]['doi'])
                if not doi or not existing_doi or doi == existing_doi:
                    group = candidate
                    reason = 'Mismo título y primer apellido'
        if record['record_id'] in confirmed:
            group = group_by_id[confirmed[record['record_id']]]
            reason = 'Coincidencia validada'
        if group is None:
            group = len(groups)
            groups.append([])
        else:
            links.append({
                'record_id': record['record_id'],
                'retained_id': groups[group][0]['record_id'],
                'reason': reason,
            })
        group_by_id[record['record_id']] = group
        groups[group].append(record)
        if doi:
            doi_index.setdefault(doi, group)
        if title and surname:
            title_index.setdefault((title, surname), group)
    return groups, links


def write_results(records, groups, links):
    # Guarda las apariciones originales y el vínculo de cada duplicado.
    OUTPUT.mkdir(parents=True, exist_ok=True)
    records.to_csv(OUTPUT / 'all.csv', index=False)
    duplicates = pd.DataFrame(links, columns=['record_id', 'retained_id', 'reason'])
    duplicates.to_csv(OUTPUT / 'duplicates.csv', index=False)
    # Conserva un registro por grupo y reúne sus fuentes y consultas.
    unique = []
    for group in groups:
        item = dict(group[0])
        for field in ['authors', 'year', 'abstract', 'doi', 'url']:
            if not item[field]:
                item[field] = next((entry[field] for entry in group if entry[field]), '')
        item['source'] = '; '.join(sorted({entry['source'] for entry in group}))
        item['query'] = '; '.join(sorted({entry['query'] for entry in group}))
        unique.append(item)
    pd.DataFrame(unique, columns=COLUMNS).to_csv(OUTPUT / 'unique.csv', index=False)
    # Comprueba que todas las apariciones estén representadas.
    assert len(records) == len(unique) + len(links)
    print(f'Total: {len(records)} | Únicos: {len(unique)} | Duplicados: {len(links)}')


if __name__ == '__main__':
    all_records = read_records()
    unique_groups, duplicate_links = find_duplicates(all_records)
    write_results(all_records, unique_groups, duplicate_links)
