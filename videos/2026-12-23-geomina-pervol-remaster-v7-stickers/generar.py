"""Genera index.html. Los tiempos son segundos de voz (toma natural); en pantalla = voz + H."""
import json
from pathlib import Path
H, FIN = .6, 48.25  
DUR = round(H + FIN, 3)
M = json.load(open('manos.json'))

def camino(a, b, lado, punto, claves):
    """Recorrido de la mano fotograma a fotograma; `claves` son puntos medidos a mano donde MediaPipe no la ve."""
    P, ant = [], None
    for k in range(int((b - a) * 30) + 2):
        n = a + k / 30
        if claves:
            i = max([j for j, c in enumerate(claves) if c[0] <= n] or [0]); c = claves[i]
            if i + 1 < len(claves) and n > c[0]:
                d = claves[i + 1]; u = (n - c[0]) / (d[0] - c[0]); p = [c[1] + (d[1] - c[1]) * u, c[2] + (d[2] - c[2]) * u]
            else: p = list(c[1:])
        else:
            c = [m[punto] for m in M[min(int(max(n, 0) * 30), len(M) - 1)] if (m['palma'][0] < 540) == (lado == 'izq')]
            p = min(c, key=lambda q: 0 if not ant else (q[0] - ant[0]) ** 2 + (q[1] - ant[1]) ** 2) if c else ant
            if p and ant and (p[0] - ant[0]) ** 2 + (p[1] - ant[1]) ** 2 > 300 ** 2: p = ant if k % 5 else p
        P.append(p); ant = p or ant
    pri = next(p for p in P if p); P = [p or pri for p in P]
    v = lambda i: P[max(0, i - 3):i + 4]
    return [[round(sum(q[j] for q in v(i)) / len(v(i))) for j in (0, 1)] for i in range(len(P))]

# sticker: (imagen, entra, sale, mano, punto, ancho, modo, dy, claves). modo: sobre = apoyado en la mano; lado = junto a la mano sin tapar el rostro; centro = entre ambas manos
S = [('hey', -.6, 1.12, 'izq', 'palma', 430, 'sobre', 0, [[.25, 165, 1370], [.6, 170, 1360], [1.0, 175, 1395], [1.15, 260, 1200]]),
     ('cierre', 6.82, 7.86, 'der', 'palma', 430, 'sobre', -45, [[6.8, 860, 1410], [7.1, 905, 1425], [7.4, 925, 1370], [7.6, 915, 1420], [7.86, 890, 1500]]),
     ('cupos', 7.86, 10.12, 'izq', 'palma', 430, 'lado', 0, None),
     ('mallas', 12.08, 14.02, 'izq', 'indice', 470, 'sobre', 0, None),
     ('simulacion', 14.12, 15.62, 'izq', 'indice', 470, 'sobre', 0, None),
     ('vibraciones', 17.55, 19.0, 'der', 'indice', 450, 'sobre', 0, [[17.55, 985, 890], [17.8, 700, 840], [18.05, 860, 830], [18.5, 850, 830], [18.9, 760, 860], [19, 800, 900]]),
     ('costos', 19.08, 20.42, 'der', 'indice', 450, 'sobre', 0, None),
     ('jk', 25.66, 26.62, 'izq', 'indice', 470, 'centro', 0, [[25.6, 545, 600]]),
     ('deswik', 26.68, 27.74, 'izq', 'indice', 420, 'sobre', 150, [[26.6, 260, 900], [26.8, 60, 800]]),
     ('ugdb', 27.5, 28.24, 'izq', 'indice', 430, 'sobre', 110, [[27.5, 60, 805], [27.8, 60, 820], [28.0, 200, 930], [28.24, 120, 1150]]),
     ('shotplus', 28.26, 29.1, 'izq', 'palma', 430, 'sobre', 0, [[28.26, 110, 1290]]),
     ('powerbi', 29.12, 29.84, 'der', 'palma', 420, 'sobre', 0, [[29.1, 860, 850], [29.25, 960, 730], [29.5, 965, 710], [29.84, 860, 850]]),
     ('python', 29.88, 30.6, 'der', 'palma', 430, 'sobre', 40, [[29.88, 930, 1350], [30.2, 975, 1360], [30.6, 930, 1320]]),
     ('beneficio', 34.05, 36.22, 'izq', 'palma', 450, 'lado', 0, None)]
from PIL import Image
def prop(n): w, h = Image.open(f'assets/stickers/{n}.png').size; return h / w
ST = [dict(n=n, a=a, b=b, lado=l, w=w, h=round(w * prop(n)), modo=m, dy=dy, p=camino(max(a, 0), b, l, pt, k)) for n, a, b, l, pt, w, m, dy, k in S]

# palabras clave: (entra, sale, dónde, [líneas de (palabra, segundo en que se dice)], estilo por línea)
K = [(2.32, 4.72, 'gancho', [('ESPECIALÍZATE EN', 2.32, 'n'), ('PERFORACIÓN', 2.56, 'g'), ('Y VOLADURA', 3.12, 'g'), ('4.0', 3.76, 'x')]),
     (1.2, 2.24, 'arriba', [('¿TODAVÍA LO', 1.2, 'm'), ('ESTÁS PENSANDO?', 1.36, 'a s')]),
     (5.55, 6.72, 'arriba', [('MUY', 5.6, 'm'), ('IMPORTANTE', 5.8, 'a')]),
     (10.88, 12.0, 'arriba', [('LO QUE', 10.88, 'm'), ('APRENDERÁS', 11.4, 'a')]),
     (15.72, 16.72, 'mano', [('MINERÍA', 15.81, 'm2'), ('SUPERFICIAL', 16.1, 'a2')]),
     (16.76, 17.36, 'mano', [('Y MINERÍA', 16.77, 'm2'), ('SUBTERRÁNEA', 16.85, 'a2')]),
     (20.45, 22.3, 'manod', [('MEJORES', 20.45, 'm2'), ('RESULTADOS', 21.1, 'a2')]),
     (23.95, 25.25, 'arriba', [('HERRAMIENTAS', 24.05, 'm'), ('ESPECIALIZADAS', 24.55, 'a')]),
     (30.72, 32.2, 'arriba', [('+ INTELIGENCIA', 30.99, 'm'), ('ARTIFICIAL', 31.6, 'a')]),
     (32.75, 33.95, 'arriba', [('POR TU', 32.75, 'm'), ('MATRÍCULA', 32.91, 'a')]),
     (37.2, 38.8, 'arriba', [('COMPLEMENTA', 37.23, 'm'), ('TU FORMACIÓN', 37.9, 'a')]),
     (39.42, 41.12, 'arriba', [('FORTALECE TU PERFIL', 39.42, 'm'), ('PROFESIONAL', 40.54, 'a')]),
     (41.55, 43.12, 'arriba', [('DESARROLLA', 41.58, 'm'), ('COMPETENCIAS', 42.06, 'a')]),
     (43.26, 44.9, 'arriba', [('LO QUE EXIGE EL', 43.26, 'm'), ('SECTOR MINERO', 43.98, 'a')]),
     (45.0, 46.05, 'arriba', [('¡ESTE ES', 45.02, 'm'), ('EL MOMENTO!', 45.5, 'a')]),
     (46.24, 99, 'arriba', [('¿ASEGURAMOS', 46.28, 'm'), ('TU MATRÍCULA?', 46.5, 'a')])]
KW = [dict(a=a, b=b, z=z, l=[t for _, t, _ in ls], p=camino(a, min(b, FIN), 'izq' if z == 'mano' else 'der', 'indice', None) if z.startswith('mano') else None) for a, b, z, ls in K]
kw = ''.join(f'<div class="kw z-{z}" id="k{i}">' + ''.join(f'<p class="{c}" data-t="{t}">{t}</p>' for t, _, c in ls) + '</div>' for i, (_, _, z, ls) in enumerate(K))
st = ''.join(f'<div class="st" id="s{i}" style="width:{d["w"]}px;height:{d["h"]}px"><img src="assets/stickers/{d["n"]}.png" alt=""><i style="-webkit-mask-image:url(assets/stickers/{d["n"]}.png)"></i></div>' for i, d in enumerate(ST))
REC = ['jk', 'deswik', 'ugdb', 'shotplus', 'powerbi', 'python']
rec = ''.join(f'<div class="st" id="r{i}" style="width:318px;height:{round(318 * prop(n))}px"><img src="assets/stickers/{n}.png" alt=""></div>' for i, n in enumerate(REC))
html = f'''<!doctype html>
<html lang="es" data-resolution="portrait"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face{{font-family:"Montserrat";src:url("assets/fonts/Montserrat-Variable.ttf") format("truetype");font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#092a60}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:"Montserrat",sans-serif;color:#fff}}
.full,#mundo,#fondo-w,#persona-w,#persona-s,video,canvas{{position:absolute;left:0;top:0;width:1080px;height:1920px}}
video{{object-fit:cover}}
#velo{{position:absolute;inset:-200px;background:linear-gradient(180deg,rgba(4,40,62,.66) 0%,rgba(4,40,62,.30) 30%,rgba(4,40,62,0) 50%,rgba(4,40,62,0) 78%,rgba(4,40,62,.40) 100%)}}
#persona-w{{filter:drop-shadow(0 0 26px rgba(4,24,38,.55))}}
.st{{position:absolute;left:0;top:0;opacity:0;filter:drop-shadow(0 18px 20px rgba(2,16,26,.55))}}
.st img{{position:absolute;inset:0;width:100%;height:100%}}
.st i{{position:absolute;inset:0;-webkit-mask-size:100% 100%;background:linear-gradient(115deg,transparent 42%,rgba(255,255,255,.85) 50%,transparent 58%) no-repeat;background-size:300% 100%}}
.kw{{position:absolute;left:0;top:0;width:1080px;text-align:center;font-style:italic;font-weight:900;opacity:0}}
.kw p{{position:relative;white-space:nowrap;line-height:1.06;-webkit-text-stroke:16px #06303f;paint-order:stroke fill;filter:drop-shadow(0 0 3px #4dc4d3) drop-shadow(0 9px 0 #042330) drop-shadow(0 14px 14px rgba(0,0,0,.5))}}
.kw .n{{font-size:52px}} .kw .g{{font-size:112px}} .kw .x{{font-size:210px;color:#ffd21f;line-height:.95}}
.kw .m{{font-size:76px}} .kw .a{{font-size:108px;color:#ffd21f}}
.kw .s{{font-size:92px}} .kw .m2{{font-size:56px}} .kw .a2{{font-size:70px;color:#ffd21f}}
.z-mano,.z-manod{{width:530px}}
#logo{{position:absolute;right:44px;top:62px;width:400px;filter:drop-shadow(0 3px 10px rgba(2,16,26,.8))}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
<div id="mundo">
  <div id="fondo-w"><video id="fondo" class="clip" src="assets/fondo.mp4" data-start="0" data-duration="{DUR}" data-track-index="0" muted playsinline></video></div>
  <div id="velo"></div>
  <canvas id="atras" width="1080" height="1920" data-layout-ignore></canvas>
  <div id="persona-w"><div id="persona-s"><video id="persona" class="clip" src="assets/persona-limpia.webm" data-start="{H}" data-duration="{FIN}" data-media-start="0" data-track-index="1" muted playsinline></video></div></div>
</div>
<div class="full" data-layout-allow-overlap>
  {kw}{rec}{st}
  <canvas id="fx" width="1080" height="1920" data-layout-ignore></canvas>
  <img id="logo" src="assets/marca/geomina-horizontal-blanco.png" alt="GEOMINA LATAM">
</div>
<audio id="mezcla" class="clip" src="assets/mezcla.wav" data-start="0" data-duration="{DUR}" data-track-index="3" data-volume="1"></audio>
</div>
<script>var D={json.dumps(dict(H=H, DUR=DUR, ST=ST, KW=KW))};</script>
<script src="motor.js"></script>
</body></html>'''
Path('index.html').write_text(html, encoding='utf-8')
json.dump(dict(H=H, dur=DUR, st=[[d['n'], d['a']] for d in ST], kw=[t for d in KW for t in d['l']]), open('eventos.json', 'w'))
