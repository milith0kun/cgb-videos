"""Genera index.html: cámara, manos, íconos 3D, cápsulas de software, VFX y subtítulos (tiempos del video adjunto)."""
import json
import unicodedata
from pathlib import Path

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


def camino(t0, dur, modo):
    """Trayectoria de una mano desde t0: modo 'alta', 'izq' o 'der'. Suavizada y continua."""
    clave = {'alta': lambda p: p[1], 'izq': lambda p: p[0], 'der': lambda p: -p[0]}[modo]
    pts, ant = [], None
    for k in range(int(dur * 30) + 1):
        r = crudo(min(t0 + k / 30, DUR - 0.05))
        manos = MANOS[min(int(r * 30), len(MANOS) - 1)] if r is not None else []
        if manos:
            if ant is None:
                p = min((m['palma'] for m in manos), key=clave)
            else:
                p = min((m['palma'] for m in manos), key=lambda q: (q[0] - ant[0]) ** 2 + (q[1] - ant[1]) ** 2)
                if (p[0] - ant[0]) ** 2 + (p[1] - ant[1]) ** 2 > 220 ** 2:
                    p = ant
        else:
            p = ant or ([330, 1150] if modo != 'der' else [750, 1150])
        pts.append(p)
        ant = p
    return [[round(sum(q[0] for q in pts[max(0, i - 3):i + 4]) / len(pts[max(0, i - 3):i + 4])),
             round(sum(q[1] for q in pts[max(0, i - 3):i + 4]) / len(pts[max(0, i - 3):i + 4]))] for i in range(len(pts))]


# ---- íconos 3D: (sprite, entra, sale, mano, x, y, tamaño) ----
IZQ, DER = 185, 895
ICONOS = [('blast', 2.3, 6.8, 'der', DER, 640, 300), ('perforadora', 4.75, 6.95, 'izq', IZQ, 640, 320),
          ('alerta', 9.2, 12.8, 'izq', IZQ, 600, 300), ('reloj', 10.9, 12.85, 'der', DER, 600, 330),
          ('malla', 15.05, 16.9, 'izq', IZQ, 600, 340), ('perforadora', 15.45, 16.9, 'der', DER, 600, 320),
          ('blast', 16.95, 18.0, 'alta', DER, 600, 310), ('tajo', 18.05, 20.15, 'izq', IZQ, 610, 360),
          ('tunel', 19.2, 20.15, 'der', DER, 600, 330), ('vibra', 20.25, 21.65, 'der', DER, 600, 350),
          ('ganancia', 21.85, 24.8, 'der', DER, 620, 350), ('tools', 26.15, 27.75, 'alta', IZQ, 600, 300),
          ('regalo', 35.4, 40.2, 'izq', IZQ, 620, 340), ('gratis', 37.9, 40.3, 'der', 885, 610, 380),
          ('libro', 40.35, 42.5, 'izq', IZQ, 600, 320), ('perfil', 42.65, 45.5, 'der', DER, 600, 310),
          ('casco', 45.55, 48.2, 'alta', IZQ, 600, 320), ('momento', 47.05, 48.4, 'der', DER, 600, 290),
          ('escudo', 48.25, DUR, 'izq', 165, 640, 300), ('casco', 48.55, DUR, 'der', 915, 640, 270)]
ICONOS = [dict(n=n, a=a, b=b, x=x, y=y, s=round(s * 1.12), p=camino(a, 0.8, m)) for n, a, b, m, x, y, s in ICONOS]

# ---- cápsulas de software: (id, entra, mano, columna, fila, nombre, detalle) ----
CAP = [('jk', 27.9, 'izq', 0, 0, 'JKSimBlast', 'Simulación de voladura'), ('deswik', 29.05, 'der', 1, 0, 'Deswik', 'Planeamiento minero'),
       ('ugdb', 29.7, 'alta', 2, 0, 'Deswik.UGDB', 'Underground Drill &amp; Blast'), ('shotplus', 30.4, 'izq', 0, 1, 'SHOTPlus', 'Secuenciado · Orica'),
       ('pbi', 31.3, 'der', 1, 1, 'Power BI', 'Datos y reportes'), ('py', 32.3, 'alta', 2, 1, 'Python + IA', 'Optimización')]
CAPS = [dict(id=i, a=a, x=190 + c * 350, y=304 + f * 246, p=camino(a, 1.0, m)) for i, a, m, c, f, _, _ in CAP]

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
    for i, _, _, _, _, n, d in CAP)
iconos_html = ''.join(f'<div class="ico" id="i{k}" style="width:{d["s"]}px;height:{d["s"]}px;background-image:url(assets/i3d/{d["n"]}.webp)"></div>'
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
.tit{{position:absolute;left:30px;width:1020px;top:215px;text-align:center;opacity:0;font-style:italic;font-weight:900}}
.tit p{{font-size:64px;line-height:1.08;white-space:nowrap;-webkit-text-stroke:12px #1a213f;paint-order:stroke fill;text-shadow:0 8px 18px rgba(0,0,0,.6)}}
.tit p.fuego{{font-size:96px;color:#4dc4d3}}
#hook{{position:absolute;left:0;width:1080px;top:0;text-align:center;font-style:italic;font-weight:900;transform-origin:540px 0}}
#hook p{{white-space:nowrap;line-height:1.02;-webkit-text-stroke:16px #1a213f;paint-order:stroke fill;text-shadow:0 10px 30px rgba(0,0,0,.65)}}
#h1{{font-size:104px}} #h2{{font-size:104px;color:#ffffff}} #h3{{font-size:250px;color:#4dc4d3;line-height:.98}}
.ico{{position:absolute;left:0;top:0;opacity:0;background-size:800% 600%;background-repeat:no-repeat}}
.cap{{position:absolute;left:0;top:0;width:330px;height:236px;opacity:0;text-align:center;border-radius:26px;
  background:linear-gradient(160deg,rgba(26,33,63,.92),rgba(9,20,48,.94));border:3px solid #4dc4d3;
  box-shadow:0 0 26px rgba(77,196,211,.5),0 18px 34px rgba(0,0,0,.5),inset 0 1px 0 rgba(255,255,255,.22)}}
.cap .lg{{height:100px;display:flex;align-items:center;justify-content:center;margin:8px 14px 0}}
.cap .lg img{{max-width:100%;max-height:94px}}
.cap b{{display:block;font-size:34px;font-weight:900;line-height:1.15;white-space:nowrap}}
.cap span{{display:block;font-size:28px;font-weight:700;color:#4dc4d3;line-height:1.02;margin:2px 8px 0}}
#c-ugdb .lg img{{width:290px}}
#ia{{position:absolute;left:0;top:0;width:150px;height:150px;opacity:0;background-image:url(assets/i3d/chip.webp);background-size:800% 600%}}
#logo{{position:absolute;left:300px;width:480px;top:230px}}
#cta{{position:absolute;left:70px;width:940px;top:272px;height:262px;border-radius:60px;opacity:0;text-align:center;padding-top:32px;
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
<div class="full" data-layout-allow-overlap>
  <img id="logo" src="assets/marca/geomina-horizontal-blanco.png" alt="GEOMINA LATAM">
  <div id="hook"><p id="h1">PERFORACIÓN</p><p id="h2">Y VOLADURA</p><p id="h3">4.0</p></div>
  {titulos_html}
  {iconos_html}
  {caps_html}
  <div id="ia"></div>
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
