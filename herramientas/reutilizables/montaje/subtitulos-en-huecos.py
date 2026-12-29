"""Arregla el transcript y escribe index.html. python fuente/arma.py <transcript montado>"""
import json, sys
from pathlib import Path
P = Path(__file__).resolve().parents[1]; C = json.loads((P/'corte.json').read_text(encoding='utf8')); I, D = C['inicio'], C['duracion']; ks = list(I)
fin = {k: (I[ks[i+1]] if i < len(ks)-1 else D) for i, k in enumerate(ks)}
if len(sys.argv) > 1:
    d = json.load(open(sys.argv[1], encoding='utf8')); d = d if isinstance(d, list) else d['words']; w = [[x['text'].strip(), round(x['start'],3), round(x['end'],3)] for x in d]
    for i, tx in {44:'o',55:'revisa',58:'UV,',86:'Biomedic',90:'bonita',91:'transición!',92:'Me',93:'salió.'}.items(): w[i][0] = tx
    w[6][2] = 4.1; w[7][1:] = [5.05, 5.95]; w[62][1:] = [30.92, 31.03]; w[86][2] = 40.7; del w[87]
    (P/'assets/transcript.json').write_text(json.dumps([{'text':a,'start':b,'end':c} for a,b,c in w], ensure_ascii=False, indent=1), encoding='utf8')
w = [[p['text'], p['start'], p['end']] for p in json.loads((P/'assets/transcript.json').read_text(encoding='utf8'))]
t = lambda i: w[i][1]
tomas = ''.join(f'<div class="toma" id="t-{s[0]}"><video id="v-{s[0]}" class="clip" src="assets/clips/{s[0]}.mp4" muted playsinline data-start="{I[s[0]]}" data-duration="{round(fin[s[0]]-I[s[0]],4)}" data-track-index="{i%2}"></video></div>\n' for i, s in enumerate(C['segmentos']) if s[4] == 'c')
# palabras clave: [líneas [texto, color, px, segundo], salida, y, opciones]
KW = [
 [[['¿NUBLADO Y','b',130,-.4],['SIN BLOQUEADOR?','y',92,-.25]], 1.5, 560, {}],
 [[['¡ERROR!','y',214,5.02]], 6.12, 1230, {}],
 [[['GOLPE DE','b',120,7.36],['REALIDAD','y',166,7.5]], 8.5, 1310, {}],
 [[['CALOR','y',230,t(17)-.04]], t(18)+.42, 1250, {'tacha':t(18)-.02}],
 [[['RADIACIÓN','b',150,t(25)-.04],['ULTRAVIOLETA','v',112,t(26)-.04]], 15.74, 1440, {}],
 [[['ATRAVIESA','v',156,t(31)-.04],['LAS NUBES','b',156,t(32)-.02]], 19.7, 1500, {}],
 [[['INCLUSO','b',112,t(50)-.04],['AÚN MAYOR','v',138,t(51)-.04]], 26.93, 1470, {}],
 [[['ÍNDICE UV','b',160,t(57)-.05]], 29.2, 1500, {}],
 [[['PROTECTOR','b',138,t(60)-.04],['SOLAR','c',190,t(61)-.04]], 30.88, 1450, {}],
 [[['TU PIEL','b',150,t(74)+.02],['TU SALUD','c',150,t(78)-.06],['TU FUTURO','b',150,t(82)-.05]], t(84)-.04, 1120, {}],
]
OCUP = [(6.32, 7.34), (22.4, 23.85), (39.5, 42.03), (43.84, D)]  # «Repetición», letreros de Cusco y Puno, logo y cierre
SB = [[2,2],[3,6],[8,12],[13,16],[20,24],[27,29],[34,37],[38,41],[46,49],[53,54],[59,59],[62,65],[66,72],[73,73],[84,85],[88,92]]
ocup = sorted([(min(l[3] for l in k[0]), k[1]) for k in KW] + OCUP); S = []
for a, b in SB:
    sig = [w[x][1] for x, _ in SB if x > b][:1] + [o[0] for o in ocup if o[0] >= w[a][1]][:1]
    S.append([a, b, round(max(w[a][1]-.03, max([o[1] for o in ocup if o[0] <= w[a][1]], default=0)), 3), round(min([w[b][2]+.25] + [x-.03 for x in sig]), 3)])
for a, b, x, y in S:
    print(x, y, ' '.join(q[0] for q in w[a:b+1])); assert y > x + .25, (a, b, x, y)
    for p, q in ocup: assert y <= p + 1e-6 or x >= q - 1e-6, ('subtítulo sobre palabra clave', a, b, x, y, p, q)
html = (P/'fuente/plantilla.html').read_text(encoding='utf8')
for a, b in (('@@TOMAS', tomas), ('@@DUR', str(D)), ('@@I', json.dumps(I)), ('@@W', json.dumps(w, ensure_ascii=False)), ('@@KW', json.dumps(KW, ensure_ascii=False)), ('@@SUB', json.dumps(S))): html = html.replace(a, b)
(P/'index.html').write_text(html, encoding='utf8')
