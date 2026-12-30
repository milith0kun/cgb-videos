"""Genera index.html (letra GEOMINA, logo y cierre sobre assets/base.mp4) y eventos.json."""
import json, os

os.chdir(os.path.dirname(os.path.abspath(__file__)))
D, CORTE = 39.3, 36.6
# [inicio, fin, línea pequeña, palabra clave, acento de marca]
PALABRAS = [
 [0.0, 1.66, "¿Usas", "ChatGPT?", 0], [1.68, 2.22, "¿Crees que la", "minería", 1], [2.24, 3.52, "no tiene que ver", "contigo?", 0],
 [3.55, 5.55, "Tengo", "noticias", 0], [5.62, 7.80, "Detrás de la", "IA hay…", 0], [7.84, 9.48, "enormes centros", "de datos", 1],
 [9.52, 10.70, "que necesitan", "servidores", 0], [10.72, 11.66, "mucha", "electricidad", 0], [11.68, 13.28, "y sistemas de", "refrigeración", 0],
 [13.68, 17.36, "¿Qué metal es", "fundamental?", 0], [18.45, 19.43, "es el", "cobre", 1], [19.45, 21.74, "El futuro parece", "digital", 0],
 [21.77, 24.44, "pero depende de", "minerales", 1], [24.48, 26.60, "hasta la IA", "necesita", 0], [26.64, 28.42, "la ingeniería", "minera", 1],
 [28.45, 30.48, "hablando de", "ingeniería…", 0], [30.52, 32.40, "Geomina", "LATAM", 1], [32.44, 33.86, "Mi jefe", "me dijo…", 0],
 [33.90, 35.28, "que mencione", "la marca", 1], [35.32, 36.56, "¡Chau,", "chau!", 0]]

os.makedirs('assets', exist_ok=True)
claros = json.load(open('assets/tmp/claros.json'))
cortes = json.load(open('assets/tmp/cortes.json'))
# logo en color sobre fondo claro, en blanco sobre fondo oscuro (decidido por toma)
TOMAS = []
for i, a in enumerate(cortes):
    b = cortes[i + 1] if i + 1 < len(cortes) else CORTE
    tramo = claros[int(round(a * 30)):int(round(b * 30))]
    TOMAS.append([a, 1 if sum(tramo) > len(tramo) / 2 else 0])

pal = "".join(f'<div class="pal{" marca" if m else ""}" id="p{i}" data-layout-allow-overflow><span class="s">{a}</span><span class="g">{b}</span></div>'
              for i, (_, _, a, b, m) in enumerate(PALABRAS))
datos = json.dumps(dict(D=D, CORTE=CORTE, P=[p[:2] for p in PALABRAS], L=TOMAS))
html = open('plantilla.tpl', encoding='utf-8').read()
for k, v in dict(PALABRAS=pal, DATOS=datos, D=str(D), CORTE=str(CORTE)).items():
    html = html.replace('%%' + k + '%%', v)
open('index.html', 'w', encoding='utf-8').write(html)
json.dump(dict(dur=D, cortes=[1.68, 7.84, 13.3, 18.45, 19.45, 21.77, 24.48, CORTE], palabras=[p[0] for p in PALABRAS]), open('eventos.json', 'w'))
print('index.html listo')
