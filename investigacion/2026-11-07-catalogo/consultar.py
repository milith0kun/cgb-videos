"""Lee únicamente las páginas públicas de CGB Academy; no usa sesiones de alumnos."""
import html
import json
import re
import sys
from pathlib import Path
import requests

sys.stdout.reconfigure(encoding='utf-8')
folder = Path(__file__).resolve().parent
for url in sys.argv[1:] or ['https://cgbacademy.com/']:
    response = requests.get(url, timeout=50)
    response.raise_for_status()
    response.encoding = 'utf-8'
    match = re.search(r'data-page="([^"]+)"', response.text)
    if not match:
        print(url, 'sin datos Inertia')
        continue
    page = json.loads(html.unescape(match.group(1)))
    props = page['props']
    # Solo información de catálogo publicada; excluir autenticación y estado de sesión.
    wanted = {'contact','institutions','institution','sections','featuredCourses','showcase','categories','stats','featuredTeachers','programTypeOptions','modalityOptions','membershipPlans','courses','catalog','catalogTotal','facets','programLines','areas','topPrograms','partners','filters','course','curriculum','modules','teachers','relatedCourses','certificates','learningOutcomes','requirements'}
    public = {k: v for k, v in props.items() if k in wanted}
    key = re.sub(r'[^a-zA-Z0-9_-]', '_', url.removeprefix('https://cgbacademy.com').strip('/')) or 'inicio'
    (folder / f'{key}.json').write_text(json.dumps({'url': url, 'consulta': '2026-11-07', 'component': page['component'], 'props': public}, ensure_ascii=False, indent=2), encoding='utf-8')
    print(url, page['component'], list(public))
    for k in ['courses', 'course', 'topPrograms']:
        if k in public:
            value = public[k]
            records = value.get('data', []) if isinstance(value, dict) and k != 'course' else value
            if isinstance(records, list):
                print(json.dumps([{'name': x.get('name'), 'slug': x.get('slug')} for x in records], ensure_ascii=False))
            else:
                print(json.dumps(value, ensure_ascii=False)[:12000])
