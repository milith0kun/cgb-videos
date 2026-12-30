"""Sigue la punta del dedo en cada gesto (assets/persona.webm) y guarda manos.json."""
import json
import subprocess

import numpy as np

# id, desde, hasta, (zona de la mano: x0, y0, x1, y1) o puntos a mano, (dx, dy) del ícono respecto a la punta
ARRIBA, AL_LADO = (0, -105), (-115, -75)
GESTOS = [
    ('casco', 1.05, 1.60, (140, 850, 285, 1150), ARRIBA),
    ('perforadora', 2.56, 3.18, (250, 500, 440, 800), ARRIBA),
    ('blast', 3.20, 4.60, (668, 420, 880, 780), ARRIBA),
    ('reloj', 8.80, 10.45, [(8.8, 466, 800), (9.2, 471, 804), (9.6, 486, 825), (10.0, 466, 852), (10.45, 466, 852)], AL_LADO),
    ('malla', 12.55, 13.95, (90, 600, 262, 950), ARRIBA),
    ('monitor', 14.05, 15.72, (80, 850, 262, 1220), ARRIBA),
    ('tajo', 15.80, 16.95, (120, 980, 265, 1260), ARRIBA),
    ('tunel', 17.02, 17.45, (120, 980, 265, 1260), ARRIBA),
    ('vibra', 18.00, 19.05, (780, 700, 1000, 1060), ARRIBA),
    ('costos', 19.20, 20.40, (850, 940, 1060, 1300), ARRIBA),
    ('sube', 20.48, 22.30, (850, 860, 1060, 1200), ARRIBA),
    ('tools', 23.60, 24.60, [(23.6, 455, 850), (24.0, 450, 848), (24.6, 500, 852)], (-135, -110)),
    ('jk', 25.85, 26.30, (220, 400, 440, 800), ARRIBA),
    ('de', 26.95, 28.10, (0, 700, 200, 1060), (45, -110)),
    ('sh', 28.30, 29.15, (0, 1140, 200, 1420), (60, -115)),
    ('pb', 29.25, 30.10, (925, 560, 1080, 900), (-30, -110)),
    ('py', 30.20, 30.90, (850, 1220, 1080, 1450), (-35, -115)),
    ('chip', 31.00, 31.90, [(31.0, 760, 1055), (31.9, 760, 1040)], (130, -60)),
    ('libro', 37.95, 38.75, [(37.95, 444, 545), (38.2, 460, 600), (38.45, 474, 662), (38.75, 474, 662)], (-95, -80)),
    ('perfil', 40.25, 41.05, [(40.25, 440, 765), (40.6, 438, 768), (41.05, 438, 768)], AL_LADO),
    ('momento', 45.05, 45.75, [(45.05, 444, 786), (45.75, 444, 790)], AL_LADO),
    ('birrete', 46.80, 48.32, (240, 880, 420, 1100), (-75, -80)),
]


def fotogramas():
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-c:v', 'libvpx-vp9', '-i', 'assets/persona.webm', '-vf', 'alphaextract',
                          '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(1080 * 1920)
        if len(b) < 1080 * 1920:
            return
        yield np.frombuffer(b, np.uint8).reshape(1920, 1080)


puntas = {g[0]: [] for g in GESTOS}
for i, a in enumerate(fotogramas()):
    t = i / 30
    for nombre, d, h, zona, _ in GESTOS:
        if not (d <= t <= h) or isinstance(zona, list):
            continue
        x0, y0, x1, y1 = zona
        ys, xs = np.nonzero(a[y0:y1, x0:x1] > 128)
        if len(ys):
            alto = ys.min()
            puntas[nombre].append((t, x0 + float(np.median(xs[ys <= alto + 10])), y0 + float(alto)))

salida = []
for nombre, d, h, zona, (dx, dy) in GESTOS:
    if isinstance(zona, list):
        pts = [(float(t), float(x), float(y)) for t, x, y in zona]
    else:
        crudo = np.array(puntas[nombre])
        pts = []
        for k in range(0, len(crudo), 2):                    # mediana móvil: sin saltos
            v = crudo[max(0, k - 3):k + 4]
            pts.append((round(float(crudo[k, 0]), 3), float(np.median(v[:, 1])), float(np.median(v[:, 2]))))
    camino = [(t, round(min(max(x + dx, 125), 955)), round(y + dy)) for t, x, y in pts]
    salida.append({'ic': nombre, 'a': d, 'b': h, 'camino': camino})
    print(nombre, len(camino), 'punta inicial', (round(pts[0][1]), round(pts[0][2])), 'final', (round(pts[-1][1]), round(pts[-1][2])))
json.dump(salida, open('manos.json', 'w'))
