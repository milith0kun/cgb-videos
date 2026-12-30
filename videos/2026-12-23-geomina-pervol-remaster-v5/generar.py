"""Genera index.html: cámara, manos, íconos 3D, cápsulas de software, VFX y subtítulos (tiempos del video adjunto)."""
import json
import unicodedata
from pathlib import Path
from iconos import svg

DUR = 50.333
# tramos (desde, hasta, desfase): tiempo de la toma original = t - desfase
TRAMOS = [(2.2, 24.65, 2.2), (24.65, 34.25, 2.1), (34.25, DUR, 2.033)]
CORTES = [7.0, 9.2, 12.9, 16.7, 18.0, 19.15, 20.15, 21.6, 24.75, 27.6, 31.2, 34.3, 40.5, 45.4, 48.65]
MANOS = json.load(open('manos.json'))


def crudo(t):
    for a, b, d in TRAMOS:
        if a <= t < b:
            return t - d
    return None


def camino(t0, dur, mano, respaldo):
    """Posición (palma, punta) de la mano izquierda o derecha de la pantalla, fotograma a fotograma desde t0."""
    pts, ant = [], None
    for k in range(int(dur * 30) + 1):
        r = crudo(min(t0 + k / 30, DUR - 0.05))
        manos = MANOS[min(int(r * 30), len(MANOS) - 1)] if r is not None else []
        lado = [m for m in manos if (m['palma'][0] < 540) == (mano == 'izq')]
        if lado:
            ref = ant or respaldo
            p = min((m['palma'] for m in lado), key=lambda q: (q[0] - ref[0]) ** 2 + (q[1] - ref[1]) ** 2)
            if ant and (p[0] - ant[0]) ** 2 + (p[1] - ant[1]) ** 2 > 260 ** 2:
                p = [(ant[0] + p[0]) / 2, (ant[1] + p[1]) / 2]
        else:
            p = ant or respaldo
        pts.append(p)
        ant = p
    v = lambda i: pts[max(0, i - 2):i + 3]
    return [[round(sum(q[0] for q in v(i)) / len(v(i))), round(sum(q[1] for q in v(i)) / len(v(i)))] for i in range(len(pts))]


# ---- íconos 3D en la mano que ella usa: (sprite, entra, sale, mano, posición si la mano no se detecta, tamaño) ----
IZ, DE = [250, 900], [830, 900]
# entrada y salida = inicio y fin de cada gesto de esa mano (medidos con tramos.py)
ICONOS = [('perforadora', 4.47, 6.83, 'izq', [354, 731], 240), ('blast', 4.57, 6.83, 'der', [721, 667], 230),
          ('alerta', 9.97, 11.30, 'izq', [465, 886], 230), ('reloj', 11.47, 12.43, 'izq', [438, 951], 240),
          ('malla', 14.87, 16.10, 'izq', [204, 838], 260), ('blast', 16.43, 18.00, 'izq', [217, 1201], 250),
          ('tajo', 18.05, 19.57, 'izq', [217, 1201], 270), ('tunel', 19.62, 20.20, 'der', [985, 890], 250),
          ('vibra', 20.27, 21.23, 'der', [867, 925], 260), ('ganancia', 21.33, 23.10, 'der', [903, 1161], 260),
          ('tools', 26.10, 26.87, 'izq', [483, 977], 220), ('regalo', 36.13, 36.97, 'izq', [383, 903], 260),
          ('gratis', 38.63, 39.50, 'der', [906, 1438], 300), ('libro', 41.10, 41.90, 'izq', [192, 1262], 250),
          ('perfil', 43.30, 44.07, 'der', [836, 1260], 240), ('casco', 45.27, 46.60, 'izq', [184, 1303], 250),
          ('momento', 47.07, 47.60, 'izq', [429, 830], 220), ('escudo', 48.70, DUR, 'izq', [391, 1051], 250)]
ICONOS = [dict(n=n, a=a, b=b, lado=m, s=round(s * 1.18), p=camino(a, b - a, m, r)) for n, a, b, m, r, s in ICONOS]


for d in ICONOS:
    if d['n'] == 'tunel':
        d['p'] = [[985, 890]]   # mano derecha alzada que MediaPipe no detecta: punto medido
CAP = [('jk', 27.90, 28.47, 'izq', [370, 660], 0, 0, 'JKSimBlast', 'Simulación de voladura'),
       ('deswik', 29.05, 29.68, 'izq', [110, 900], 1, 0, 'Deswik', 'Planeamiento minero'),
       ('ugdb', 29.72, 30.38, 'izq', [110, 930], 2, 0, 'Deswik.UGDB', 'Underground Drill &amp; Blast'),
       ('shotplus', 30.43, 31.25, 'izq', [120, 1300], 0, 1, 'SHOTPlus', 'Secuenciado · Orica'),
       ('pbi', 31.33, 32.20, 'der', [980, 760], 1, 1, 'Power BI', 'Datos y reportes'),
       ('py', 32.30, 32.70, 'izq', [150, 1330], 2, 1, 'Python + IA', 'Optimización')]
CAPS = [dict(id=i, a=a, b=b, lado=m, x=190 + c * 350, y=390 + f * 225, p=camino(a, b - a, m, r)) for i, a, b, m, r, c, f, _, _ in CAP]

# ---- títulos: (desde, hasta, líneas) ; *palabra* = fuego ----
TITULOS = [(7.0, 10.85, ['CERRANDO', '*MATRÍCULAS*']), (10.9, 12.85, ['ÚLTIMOS', '*CUPOS*']),
           (15.0, 17.9, ['MALLAS Y', '*VOLADURA*']), (18.05, 20.15, ['SUPERFICIAL Y', '*SUBTERRÁNEA*']),
           (20.2, 23.3, ['VIBRACIONES', '*Y COSTOS*']), (36.3, 40.25, ['BENEFICIO', '*GRATIS*']),
           (42.6, 46.9, ['TU PERFIL', '*PROFESIONAL*'])]

titulos_html = ''.join(
    f'<div class="tit" id="t{i}">' + ''.join(f'<p class="{"fuego" if l.startswith("*") else ""}">{l.strip("*")}</p>' for l in ls) + '</div>'
    for i, (_, _, ls) in enumerate(TITULOS))
LOGO = {'jk': 'jk.png', 'deswik': 'deswik.png', 'ugdb': 'ugdb.png', 'shotplus': 'shotplus.png', 'pbi': 'power-bi.svg', 'py': 'python.svg'}
caps_html = ''.join(
    f'<div class="cap" id="c-{i}"><div class="lg"><img src="assets/logos/{LOGO[i]}" alt=""></div><b>{n}</b><span>{d}</span></div>'
    for i, _, _, _, _, _, _, n, d in CAP)
iconos_html = ''.join(f'<div class="ico" id="i{k}" style="width:{d["s"]}px;height:{d["s"]}px">{svg(d["n"])}</div>'
                      for k, d in enumerate(ICONOS))
videos = ''.join(f'<video id="persona{k}" class="clip persona" src="assets/persona.webm" data-start="{a}" data-duration="{round(b - a, 3)}" '
                 f'data-media-start="{round(a - d, 3)}" data-track-index="1" muted playsinline></video>' for k, (a, b, d) in enumerate(TRAMOS))
DATOS = json.dumps(dict(DUR=DUR, CORTES=CORTES, ICONOS=ICONOS, CAPS=CAPS, TIT=[[a, b] for a, b, _ in TITULOS]), ensure_ascii=False)

html = f'''<!doctype html>
<html lang="es" data-resolution="portrait"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face{{font-family:"Montserrat";src:url("assets/fonts/Montserrat-Variable.ttf") format("truetype");font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#1a213f}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:"Montserrat",sans-serif;color:#fff}}
.full,#mundo,#fondo-w,#persona-w,#persona-s,video,canvas{{position:absolute;left:0;top:0;width:1080px;height:1920px}}
video{{object-fit:cover}}
#velo{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(9,20,48,.82) 0%,rgba(9,20,48,.45) 24%,rgba(9,20,48,.06) 44%,rgba(9,20,48,.05) 66%,rgba(9,20,48,.78) 92%)}}
#dim{{position:absolute;inset:0;background:#0b1430;opacity:0}}
.tit{{position:absolute;left:30px;width:1020px;top:285px;text-align:center;opacity:0;font-style:italic;font-weight:900}}
.tit p{{font-size:64px;line-height:1.08;white-space:nowrap;-webkit-text-stroke:12px #1a213f;paint-order:stroke fill;text-shadow:0 8px 18px rgba(0,0,0,.6)}}
.tit p.fuego{{font-size:96px;color:#4dc4d3}}
#hook{{position:absolute;left:0;width:1080px;top:0;text-align:center;font-style:italic;font-weight:900;transform-origin:540px 0}}
#hook p{{white-space:nowrap;line-height:1.02;-webkit-text-stroke:16px #1a213f;paint-order:stroke fill;text-shadow:0 10px 30px rgba(0,0,0,.65)}}
#h1{{font-size:104px}} #h2{{font-size:104px;color:#ffffff}} #h3{{font-size:250px;color:#4dc4d3;line-height:.98}}
.ico{{position:absolute;left:0;top:0;opacity:0}}
.ico svg{{width:100%;height:100%;overflow:visible;filter:drop-shadow(0 0 10px rgba(77,196,211,.95)) drop-shadow(0 8px 14px rgba(9,20,48,.8))}}
.ico path{{fill:none;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1 1}}
.ico path.s{{stroke:#092a60;stroke-width:11}}
.ico path.t{{stroke:#fff;stroke-width:5}}
.ico .c path.t{{stroke:#4dc4d3}}
.ico g{{transform-origin:50px 50px}}
.ico .gt{{font:900 italic 21px Montserrat;fill:#fff;stroke:#092a60;stroke-width:5;paint-order:stroke;text-anchor:middle}}
.cap{{position:absolute;left:0;top:0;width:330px;height:236px;opacity:0;text-align:center;border-radius:26px;
  background:linear-gradient(160deg,rgba(26,33,63,.92),rgba(9,20,48,.94));border:3px solid #4dc4d3;
  box-shadow:0 0 26px rgba(77,196,211,.5),0 18px 34px rgba(0,0,0,.5),inset 0 1px 0 rgba(255,255,255,.22)}}
.cap .lg{{height:100px;display:flex;align-items:center;justify-content:center;margin:8px 14px 0}}
.cap .lg img{{max-width:100%;max-height:94px}}
.cap b{{display:block;font-size:34px;font-weight:900;line-height:1.15;white-space:nowrap}}
.cap span{{display:block;font-size:28px;font-weight:700;color:#4dc4d3;line-height:1.02;margin:2px 8px 0}}
#c-ugdb .lg img{{width:290px}}
#ia{{position:absolute;left:0;top:0;opacity:0}}
#logo{{position:absolute;left:300px;width:480px;top:230px;filter:drop-shadow(0 4px 12px rgba(9,20,48,.85))}}
#cta{{position:absolute;left:70px;width:940px;top:290px;height:262px;border-radius:60px;opacity:0;text-align:center;padding-top:32px;
  background:linear-gradient(135deg,#146287,#092a60 60%,#1a213f);border:5px solid #4dc4d3;box-shadow:0 0 60px rgba(77,196,211,.75),0 24px 40px rgba(0,0,0,.5);overflow:hidden}}
#cta p{{font-size:70px;font-weight:900;line-height:1.12;white-space:nowrap;color:#ffffff}}
#cta p+p{{color:#4dc4d3;-webkit-text-stroke:10px #1a213f;paint-order:stroke fill;font-size:84px}}
#brillo{{position:absolute;top:-40px;left:0;width:120px;height:360px;background:linear-gradient(90deg,transparent,rgba(255,255,255,.75),transparent)}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
<div id="mundo">
  <div id="fondo-w"><video id="fondo" class="clip" src="assets/fondo.mp4" data-start="0" data-duration="{DUR}" data-track-index="0" muted playsinline></video></div>
  <div id="velo"></div><div id="dim"></div>
  <canvas id="atras" width="1080" height="1920" data-layout-ignore></canvas>
  <div id="persona-w"><div id="persona-s">{videos}</div></div>
</div>
<canvas id="cort" width="1080" height="1920" data-layout-ignore></canvas>
<div class="full" data-layout-allow-overlap>
  <img id="logo" src="assets/marca/geomina-horizontal-blanco.png" alt="GEOMINA LATAM">
  <div id="hook"><p id="h1">PERFORACIÓN</p><p id="h2">Y VOLADURA</p><p id="h3">4.0</p></div>
  {titulos_html}
  {iconos_html}
  {caps_html}
  <div id="ia" class="ico" style="width:150px;height:150px">{svg("chip")}</div>
  <div id="cta"><p>¿ASEGURAMOS</p><p>TU MATRÍCULA?</p><div id="brillo"></div></div>
  <canvas id="fx" width="1080" height="1920" data-layout-ignore></canvas>
</div>
<audio id="mezcla" class="clip" src="assets/mezcla.wav" data-start="0" data-duration="{DUR}" data-track-index="3" data-volume="1"></audio>
</div>
<script>
var D={DATOS};
</script>
<script src="motor.js"></script>
</body></html>'''
Path('index.html').write_text(html, encoding='utf-8')
json.dump(dict(caps=[c['a'] for c in CAPS], iconos=[d['a'] for d in ICONOS], titulos=[t[0] for t in TITULOS], cortes=CORTES, tramos=TRAMOS, dur=DUR),
          open('eventos.json', 'w'))
print('index.html')
