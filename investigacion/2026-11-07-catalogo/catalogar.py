"""Inventario de hechos del catálogo público, sin acceder a clases o material privado."""
import csv
import html
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import requests

sys.stdout.reconfigure(encoding='utf-8')
out = Path(__file__).resolve().parent
def page(number):
    url = f'https://cgbacademy.com/catalogo?page={number}'
    r = requests.get(url, timeout=45)
    r.raise_for_status()
    r.encoding = 'utf-8'
    p = json.loads(html.unescape(re.search(r'data-page="([^"]+)"', r.text)[1]))['props']
    return p['courses']

first = page(1)
with ThreadPoolExecutor(max_workers=4) as pool:
    pages = [first, *pool.map(page, range(2, first['last_page'] + 1))]
records = {}
for p in pages:
    for c in p['data']:
        records[c['id']] = {
            'id': c['id'], 'nombre': c['name'], 'escuela': c['institution']['name'],
            'categoria': (c.get('category') or {}).get('name'),
            'tipo_publicado': c['program_type_label'], 'modalidad': c['modality_label'],
            'inicio_publicado': c.get('starts_at'), 'en_curso_segun_web': c.get('in_progress'),
            'precio_pen_publicado': c['price_cents'] / 100 if c.get('price_cents') is not None else None,
            'precio_oferta_pen_publicado': c['sale_price_cents'] / 100 if c.get('sale_price_cents') is not None else None,
            'gratuito_segun_web': c.get('is_free'), 'certificados_publicados': c.get('certificates_count'),
            'minutos_estimados_web': c.get('estimated_minutes'),
            'url': 'https://cgbacademy.com/catalogo/cursos/' + c['slug'],
            'portada_url': c.get('cover_url'), 'consulta': '2026-11-07',
        }
rows = list(records.values())
(out / 'catalogo-completo.json').write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding='utf-8')
with (out / 'catalogo-completo.csv').open('w', encoding='utf-8-sig', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0])); writer.writeheader(); writer.writerows(rows)
from collections import Counter
print(json.dumps({'programas': len(rows), 'total_web': first['total'], 'paginas': len(pages), 'escuelas': dict(Counter(r['escuela'] for r in rows)), 'modalidades': dict(Counter(r['modalidad'] for r in rows))}, ensure_ascii=False))
