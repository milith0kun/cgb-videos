"""Genera nuevo/draft_content.json (version dinamica) desde el respaldo del proyecto CapCut 1221."""
import json, uuid, copy, re, wave, sys
from pathlib import Path
B = Path(__file__).resolve().parent
src = B/'respaldo/1221/draft_content.json'
d = json.loads(src.read_text(encoding='utf-8'))
M, T = d['materials'], d['tracks']
nid = lambda: str(uuid.uuid4()).upper()
us = lambda t: int(round(t*30)*1e6/30)          # alineado a 30 fps
idx = {x['id']: (k, x) for k, v in M.items() if isinstance(v, list) for x in v if isinstance(x, dict) and 'id' in x}

def kf(seg, prop, pts):
    """pts = [(segundos de la linea de tiempo, valor)]; el offset va en tiempo de la fuente."""
    st, ss, sp = seg['target_timerange']['start'], seg['source_timerange']['start'], seg['speed']
    seg['common_keyframes'].append({'id': nid(), 'material_id': '', 'property_type': 'KFType'+prop, 'keyframe_list': [
        {'id': nid(), 'curveType': 'Line', 'time_offset': int(ss+max(0, us(t)-st)*sp), 'left_control': {'x': 0.0, 'y': 0.0},
         'right_control': {'x': 0.0, 'y': 0.0}, 'values': [round(v, 5)], 'string_value': '', 'graphID': ''} for t, v in pts]})

def clonar(seg):
    n = copy.deepcopy(seg); n['id'] = nid(); n['common_keyframes'] = []
    k, m = idx[seg['material_id']]; m = copy.deepcopy(m); m['id'] = nid(); M[k].append(m); idx[m['id']] = (k, m); n['material_id'] = m['id']
    refs = []
    for r in seg['extra_material_refs']:
        k, m = idx[r]; m = copy.deepcopy(m); m['id'] = nid(); M[k].append(m); idx[m['id']] = (k, m); refs.append(m['id'])
    n['extra_material_refs'] = refs
    return n

# --- 1. Planos de la presentadora: (inicio, escala, y, escala fin, y fin, x, suave)
CORTE = 6.1
planos = [
 (0.00, 1.032, -.099, 1.12, -.130, 0, 0), (1.90, 1.25, -.185, 1.30, -.206, 0, 0),
 (3.30, 1.032, -.099, 1.09, -.120, 0, 0), (5.00, 1.12, -.060, 1.22, -.080, 0, .13),
 (6.10, 1.265, .031, 1.31, .031, .032, 0), (7.17, 1.38, -.030, 1.44, -.060, .038, .10),
 (8.37, 1.10, .098, 1.15, .090, .028, 0), (10.30, 1.35, .065, 1.41, .040, .034, 0),
 (11.60, 1.50, -.005, 1.57, -.035, .039, .10), (12.60, 1.20, .100, 1.25, .090, .030, 0),
 (13.50, 1.10, .098, 1.17, .090, .028, 0), (15.80, 1.35, .065, 1.41, .040, .034, 0),
 (17.30, 1.10, .098, 1.16, .090, .028, 0), (19.50, .99, -.030, 1.05, -.020, -.56, .27),
 (23.10, 1.30, .060, 1.36, .050, .033, .27), (25.13, 1.48, .005, 1.55, -.025, .038, 0),
 (27.10, 1.10, .098, 1.17, .090, .028, 0), (28.77, 1.45, .020, 1.52, -.010, .037, .10),
 (30.40, 1.10, .098, 1.18, .090, .028, 0), (32.56, 0, 0, 0, 0, 0, 0)]
per = T[4]['segments']; fondo = T[1]['segments']; f1 = 1/30
def claves(a, b):
    S, X, Y = [], [], []
    for i, (t, s, y, s2, y2, x, sv) in enumerate(planos[:-1]):
        fin = planos[i+1][0]
        if t < a-1e-6 or t >= b: continue
        ini = t+sv if t > a else t
        S += [(ini, s), (fin-f1, s2)]; X += [(ini, x), (fin-f1, x)]; Y += [(ini, y), (fin-f1, y2)]
    return S, X, Y
for seg, (a, b) in zip(per, [(0, CORTE), (CORTE, 32.6)]):
    S, X, Y = claves(a, b)
    kf(seg, 'PositionX', X); kf(seg, 'PositionY', Y); kf(seg, 'ScaleX', S)
    seg['clip']['scale'] = {'x': S[0][1], 'y': S[0][1]}; seg['clip']['transform'] = {'x': X[0][1], 'y': Y[0][1]}
# la copia de abajo se ve a traves del fondo semitransparente: se amplia hasta mostrar solo la pared
for s in T[0]['segments']:
    s['clip']['scale'] = {'x': 6.0, 'y': 6.0}; s['clip']['transform'] = {'x': 0.0, 'y': -5.0}
# fondo con paralaje: se acerca la mitad que la persona
fz = lambda s: max(1.0, 1+(s-1.03)*.45)
todo = [(t, fz(s)) for t, s in claves(0, CORTE)[0]+claves(CORTE, 32.6)[0]]
for seg in fondo:
    a = seg['target_timerange']['start']/1e6; b = a+seg['target_timerange']['duration']/1e6
    pts = [(t, v) for t, v in todo if a <= t <= b]
    kf(seg, 'ScaleX', pts); seg['clip']['scale'] = {'x': pts[0][1], 'y': pts[0][1]}

# --- 2. Graficos: cada uno entra en su palabra con un gesto propio
g = T[6]['segments']; canasta, libros, regalo, lista, oferta = g
final = clonar(canasta); g.append(final)
def grafico(seg, a, b, S, x, y, R, E, PX=None, PY=None):
    seg['target_timerange'] = {'start': us(a), 'duration': us(b)-us(a)}; seg['source_timerange'] = {'start': 0, 'duration': us(b)-us(a)}
    for r in seg['extra_material_refs']:
        if idx[r][0] == 'material_animations': idx[r][1]['animations'] = []
    seg['clip']['scale'] = {'x': S, 'y': S}; seg['clip']['transform'] = {'x': x, 'y': y}
    kf(seg, 'PositionX', [(a+t, v) for t, v in PX] if PX else [(a, x)])
    kf(seg, 'PositionY', [(a+t, v) for t, v in PY] if PY else [(a, y)])
    kf(seg, 'ScaleX', [(a+t, S*v) for t, v in E]); kf(seg, 'Rotation', [(a+t, v) for t, v in R])
def salida(D): return [(D-.20, 1.04), (D-.12, 1.12), (D-f1, .02)]
D = 11.60-8.97   # canasta: salta desde abajo con rebote en "canasta"
grafico(canasta, 8.97, 11.60, .62, 0, -.30, [(0, -14), (.2, 7), (.34, -4), (.47, 0), (1.3, 3), (D-f1, -3)],
        [(0, .5), (.2, 1.16), (.34, .95), (.47, 1)]+salida(D), PY=[(0, -1.3), (.2, -.2), (.34, -.33), (.47, -.30), (D-f1, -.28)])
D = 17.43-13.50  # libros: entran girando desde la derecha en "matriculate"
grafico(libros, 13.50, 17.43, .92, 0, -.30, [(0, 22), (.23, -5), (.4, 2), (.53, 0), (2.27, -2), (2.4, 0), (D-f1, 1)],
        [(0, .8), (.23, 1.08), (.4, .98), (.53, 1), (2.27, 1.03), (2.4, 1.14), (2.6, 1.05), (D-f1, 1.09)],
        PX=[(0, 1.7), (.23, -.06), (.4, .02), (.53, 0), (D-.2, 0), (D-f1, -1.9)])
D = 19.60-17.90  # 2 cursos gratis: golpe en "dos" y segundo golpe en "gratis"
grafico(regalo, 17.90, 19.60, 1.0, 0, -.27, [(0, -16), (.17, 6), (.3, -3), (.4, 0), (1.2, 0), (1.3, -5), (1.4, 4), (1.5, 0)],
        [(0, .1), (.17, 1.25), (.3, .94), (.4, 1), (1.17, 1.04), (1.3, 1.17), (1.47, 1.08), (D-.1, 1.12), (D-f1, .02)])
D = 23.10-19.60  # lista de 10 cursos: grande y legible, a la derecha
grafico(lista, 19.60, 23.10, .66, .289, .03, [(0, 10), (.27, -2), (.43, 0)], [(0, .9), (.27, 1.03), (.43, 1), (D-.2, 1.03), (D-f1, .9)],
        PX=[(0, 1.9), (.27, .24), (.43, .289), (D-.2, .289), (D-f1, 1.9)])
D = 28.77-27.43  # sello: cae de grande a su sitio en "aprovecha" y late en "oportunidad"
grafico(oferta, 27.43, 28.77, .92, 0, -.32, [(0, -10), (.17, 3), (.27, -2), (.37, 0)],
        [(0, 2.3), (.17, .92), (.27, 1.05), (.37, 1), (.77, 1.02), (.9, 1.13), (1.03, 1.04), (D-.1, 1.08), (D-f1, .02)])
D = 32.53-30.43  # canasta final: cae desde arriba en "canasta" y queda en pantalla
grafico(final, 30.43, 32.53, .70, 0, -.27, [(0, 12), (.23, -6), (.37, 4), (.5, 0), (1.3, -2), (D-f1, 2)],
        [(0, .9), (.23, 1.1), (.37, .95), (.5, 1), (1.37, 1.03), (1.5, 1.12), (1.67, 1.05), (D-f1, 1.08)],
        PY=[(0, 1.5), (.23, -.33), (.37, -.22), (.5, -.27), (D-f1, -.27)])

# --- 3. Subtitulos: "PROFESIONAL | MENTE" y "GEOMINA latam"
def subt(i, ini, dur, ws):
    seg = T[8]['segments'][i]; tpl = idx[seg['material_id']][1]; tx = idx[tpl['text_info_resources'][0]['text_material_id']][1]
    pal = []
    for j, (w, a, b) in enumerate(ws):
        if j: pal.append((' ', ws[j-1][2], ws[j-1][2]))
        pal.append((w, a, b))
    txt = ''.join(p[0] for p in pal)
    c = json.loads(tx['content']); c['text'] = txt; c['styles'][0]['range'] = [0, len(txt)]; c['styles'] = c['styles'][:1]
    tx['content'] = json.dumps(c, ensure_ascii=False, separators=(',', ':')); tx['recognize_text'] = txt.lower()
    tx['words'] = {'start_time': [p[1] for p in pal], 'end_time': [p[2] for p in pal], 'text': [p[0] for p in pal]}
    for k in ('origin_word_info', 'current_word_info'):
        tpl[k].update(text=txt, start_time=us(ini)//1000, end_time=us(ini+dur)//1000,
                      words=[{'text': p[0], 'start_time': p[1], 'end_time': p[2]} for p in pal])
    tpl['merge_content'] = txt*2
    # el corte de linea lo recalcula la plantilla; aqui se conserva el mismo reparto
    viejo = tpl['material_text_ranges']; r = [dict(x) for x in viejo]
    if i == 1: r[2]['length'] = len(txt)-r[2]['location']
    else: r[0]['length'] = 8; r[1].update(location=8, length=len(txt)-8)
    r[-1].update(location=len(txt), length=len(txt)); tpl['material_text_ranges'] = r
    seg['target_timerange'] = {'start': us(ini), 'duration': us(ini+dur)-us(ini)}
    if seg.get('source_timerange'): seg['source_timerange']['duration'] = us(ini+dur)-us(ini)
    tpl['text_info_resources'][0]['attach_info']['duration'] = us(ini+dur)-us(ini)
    for x in seg['extra_material_refs']:
        if idx[x][0] == 'material_animations':
            for an in idx[x][1]['animations']: an['duration'] = us(ini+dur)-us(ini)
subt(1, 3.30, 3.10, [('QUE',0,200),('REALMENTE',240,560),('TE',680,880),('AYUDE',920,1280),('A',1400,1520),('CRECER',1600,2080),('PROFESIONALMENTE',2360,3040)])
subt(2, 6.50, 1.667, [('POR',0,260),('ESO',260,430),('GEOMINA',660,1150),('LATAM',1150,1660)])

# --- 4. Sonido: una sola pista de voz, musica por debajo y efectos en su palabra
for s in T[0]['segments']: s['volume'] = 0.0
mus = T[9]['segments'][0]; mus['volume'] = 0.25
for s in per: s['volume'] = 0.48
def efectos(lista_):
    pista = {k: v for k, v in T[9].items() if k != 'segments'}; pista['id'] = nid(); segs = []
    for t, n, v in lista_:
        f = B/'sfx'/f'{n}.wav'; w = wave.open(str(f)); dur = int(w.getnframes()/w.getframerate()*30)*1e6/30
        dur = int(min(dur, d['duration']-us(t)))
        s = clonar(mus); m = idx[s['material_id']][1]
        m.update(type='extract_music', name=f.name, duration=int(w.getnframes()/w.getframerate()*1e6), path=f.as_posix(),
                 category_name='local', category_id='', music_id=nid().lower(), request_id='', source_platform=0, app_id=0)
        for r in s['extra_material_refs']:
            if idx[r][0] == 'beats': 
                for k, z in list(idx[r][1].items()):
                    if isinstance(z, list): idx[r][1][k] = []
        s['source_timerange'] = {'start': 0, 'duration': dur}; s['target_timerange'] = {'start': us(t), 'duration': dur}
        s['volume'] = s['last_nonzero_volume'] = round(v*.5, 3); s['track_render_index'] = len(T); segs.append(s)
    segs.sort(key=lambda s: s['target_timerange']['start'])
    for a, b in zip(segs, segs[1:]):
        assert a['target_timerange']['start']+a['target_timerange']['duration'] <= b['target_timerange']['start'], (a, b)
    pista['segments'] = segs; T.append(pista)
efectos([(1.87,'whoosh-corto-1',.28),(4.93,'whoosh-medio-1',.5),(7.13,'whoosh-corto-2',.3),(8.93,'swish-arriba',.35),(11.57,'whoosh-corto-1',.28),
         (13.47,'whoosh-corto-2',.38),(17.33,'whoosh-corto-1',.3),(17.87,'pop-doble',.6),(19.50,'whoosh-medio-1',.45),(23.0,'whoosh-corto-2',.35),
         (25.1,'whoosh-corto-1',.28),(27.43,'whoosh-grave',.8),(28.73,'whoosh-corto-2',.28),(30.33,'whoosh-medio-1',.5)])
efectos([(.10,'campanita',.35),(9.17,'pop-1',.55),(13.73,'pop-1',.5),(15.77,'pop-1',.4),(18.1,'ding-doble',.4),(27.6,'pop-doble',.5),(30.66,'ding-triple',.45)])

out = B/'nuevo/draft_content.json'
out.write_text(json.dumps(d, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
ids = [x['id'] for v in M.values() if isinstance(v, list) for x in v if isinstance(x, dict) and 'id' in x]
print('materiales', len(ids), 'repetidos', len(ids)-len(set(ids)), 'pistas', len(T))
for t in T:
    s = t['segments']
    for a, b in zip(s, s[1:]):
        if a['target_timerange']['start']+a['target_timerange']['duration'] > b['target_timerange']['start']: print('SOLAPE', t['type'], a['target_timerange'], b['target_timerange'])
