"""Edicion CIIP: camara virtual, color, voz en off sobre tomas de oficina y cierre.

Uso (desde la raiz): .venv/Scripts/python videos/2026-12-28-ciip-llamada-camaras/editar.py <original.mp4> <salida.mp4> [--hoja carpeta]
"""
import os
import subprocess
import sys
from collections import deque
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import cv2
import numpy as np

W, H, FPS = 1080, 1920, 30
SRC, OUT = sys.argv[1], sys.argv[2]
RAIZ = Path(__file__).resolve().parents[2]
LOGOS = RAIZ / "marca" / "logos"
NAVY = (96, 42, 9)  # BGR de #092A60

# Camara: (inicio, fin, zoom_a, zoom_b, centro_a, centro_b). Cortes en pausas o cambios de plano.
CAMARA = [
    (0.00, 2.20, 1.00, 1.12, (540, 900), (600, 820)),
    (2.20, 4.15, 1.38, 1.46, (600, 900), (600, 890)),   # manos y celular
    (4.15, 5.77, 1.16, 1.30, (600, 760), (620, 700)),    # llama
    (5.77, 7.60, 1.00, 1.10, (540, 960), (540, 860)),    # quien responde
    (7.60, 9.50, 1.24, 1.32, (530, 800), (530, 780)),
    (9.50, 11.13, 1.34, 1.14, (560, 720), (560, 800)),   # alejamiento
    (11.13, 13.60, 1.00, 1.10, (540, 960), (500, 820)),
    (13.60, 16.30, 1.22, 1.38, (500, 720), (500, 620)),  # mira a camara
    (16.30, 18.60, 1.00, 1.16, (540, 960), (540, 850)),  # presentacion
    (18.60, 20.40, 1.42, 1.46, (540, 700), (540, 690)),
    (22.80, 24.40, 1.14, 1.20, (540, 820), (540, 800)),
    (27.20, 29.20, 1.48, 1.54, (540, 660), (540, 650)),
    (29.20, 31.35, 1.20, 1.06, (540, 800), (540, 900)),
    (34.20, 36.60, 1.10, 1.34, (540, 850), (540, 740)),
    (36.60, 39.67, 1.46, 1.36, (540, 690), (540, 720)),
    (39.67, 42.94, 1.00, 1.14, (540, 960), (540, 780)),
]
# Voz en off: (inicio, fin, segundo de la toma de oficina, zoom_a, zoom_b, centro_a, centro_b)
APOYO = [
    (20.40, 22.80, 0.10, 1.30, 1.42, (520, 900), (500, 940)),   # escribe en la PC
    (24.40, 27.20, 11.30, 1.34, 1.50, (420, 900), (380, 940)),  # revisa el celular
    (31.35, 34.20, 2.00, 1.22, 1.36, (600, 960), (600, 900)),   # toma el celular
]
FUNDIDO = 0.034  # corte directo: la disolvencia duplicaba a la persona
CIERRE, TOTAL = 42.70, 44.90


def suave(p):
    p = min(max(p, 0.0), 1.0)
    return p * p * (3 - 2 * p)


def camara(img, p, za, zb, ca, cb):
    s = suave(p)
    z = za + (zb - za) * s
    cx = ca[0] + (cb[0] - ca[0]) * s
    cy = ca[1] + (cb[1] - ca[1]) * s
    cx = min(max(cx, W / (2 * z)), W - W / (2 * z))
    cy = min(max(cy, H / (2 * z)), H - H / (2 * z))
    m = np.float32([[z, 0, W / 2 - z * cx], [0, z, H / 2 - z * cy]])
    return cv2.warpAffine(img, m, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)


# Curva suave en S: negros un poco mas firmes y luces contenidas
x = np.arange(256) / 255.0
curva = x + 0.07 * np.sin(2 * np.pi * (x - 0.5)) / (2 * np.pi) * 4
curva = np.clip(np.where(curva > 0.86, 0.86 + (curva - 0.86) * 0.8, curva) * 255, 0, 255).astype(np.uint8)


def color(img):
    img = cv2.LUT(img, curva)
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    hsv[:, :, 1] = cv2.convertScaleAbs(hsv[:, :, 1], alpha=1.07)
    img = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
    borroso = cv2.GaussianBlur(img, (0, 0), 1.3)
    return cv2.addWeighted(img, 1.35, borroso, -0.35, 0)


def logo(nombre, ancho):
    im = cv2.imread(str(LOGOS / nombre), cv2.IMREAD_UNCHANGED)
    a = im[:, :, 3]
    ys, xs = np.nonzero(a > 8)
    im = im[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    alto = round(im.shape[0] * ancho / im.shape[1])
    return cv2.resize(im, (ancho, alto), interpolation=cv2.INTER_AREA)


def pegar(base, lg, cx, y, op=1.0):
    h, w = lg.shape[:2]
    x0 = cx - w // 2
    a = lg[:, :, 3:4].astype(np.float32) / 255 * op
    zona = base[y:y + h, x0:x0 + w].astype(np.float32)
    base[y:y + h, x0:x0 + w] = (lg[:, :, :3] * a + zona * (1 - a)).astype(np.uint8)


LOGO_CLARO = logo("ciip/ciip-horizontal-color.png", 440)
LOGO_OSCURO = logo("ciip/ciip-horizontal-blanco.png", 440)
LOGO_FIN = logo("ciip/ciip-vertical-blanco.png", 620)
cgb = sorted((LOGOS / "cgb").glob("*horizontal*blanco*.png"))
LOGO_CGB = logo("cgb/" + cgb[0].name, 380) if cgb else None

# Degradado navy arriba para que el logo blanco se lea sobre el ladrillo
g = (np.clip(1 - np.arange(420) / 420, 0, 1) ** 1.4 * 0.78).astype(np.float32)[:, None, None]


def tarjeta():
    c = np.zeros((H, W, 3), np.uint8)
    c[:] = NAVY
    pegar(c, LOGO_FIN, W // 2, 660)
    cv2.putText(c, "cgbacademy.com", (232, 1490), cv2.FONT_HERSHEY_DUPLEX, 2.3, (211, 196, 77), 4, cv2.LINE_AA)
    if LOGO_CGB is not None:
        pegar(c, LOGO_CGB, W // 2, 1640)
    return c


def leer():
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", SRC, "-vf", "hqdn3d=1.5:1.2:4:3,fps=30",
                          "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3:
            break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)
    p.wait()


# Fotogramas de oficina que se reutilizan como apoyo (en JPEG para no llenar la memoria)
pedidos = {round(a[2] * FPS) + k for a in APOYO for k in range(round((a[1] - a[0]) * FPS) + 2)}
guardados = {}
for i, f in enumerate(leer()):
    if i in pedidos:
        guardados[i] = cv2.imencode(".jpg", f, [cv2.IMWRITE_JPEG_QUALITY, 97])[1]
    if i > max(pedidos):
        break

# Audio: sin saturacion, voz clara y -14 LUFS
filtro = "adeclip,highpass=f=75,acompressor=threshold=-16dB:ratio=2.2:attack=8:release=160,loudnorm=I=-14:TP=-1.5:LRA=9,apad=whole_dur=%s" % TOTAL
enc = subprocess.Popen(
    ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
     "-i", SRC, "-map", "0:v", "-map", "1:a", "-af", filtro, "-c:v", "libx264", "-preset", "veryfast", "-crf", "15",
     "-profile:v", "high", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
     "-t", str(TOTAL), "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)

fin = tarjeta()
fuente = leer()
ultimo = None
def cuadro(i, f):
    t = i / FPS
    seg = next((s for s in CAMARA if s[0] <= t < s[1]), None)
    if seg is None:  # debajo de un apoyo: continua el plano vecino
        seg = max((s for s in CAMARA if s[0] <= t), key=lambda s: s[0])
    img = camara(f, (t - seg[0]) / (seg[1] - seg[0]), *seg[2:])
    mezcla = 0.0
    for a0, a1, desde, za, zb, ca, cb in APOYO:
        if a0 <= t < a1:
            k = round((desde + t - a0) * FPS)
            b = camara(cv2.imdecode(guardados[k], cv2.IMREAD_COLOR), (t - a0) / (a1 - a0), za, zb, ca, cb)
            mezcla = min(suave((t - a0) / FUNDIDO), suave((a1 - t) / FUNDIDO))
            img = cv2.addWeighted(b, mezcla, img, 1 - mezcla, 0)
    img = color(img)

    # Logo: oficina (inicio) y pared; se oculta donde la toma ocupa esa zona
    if t < 5.77:
        op = min(1.0, (5.77 - t) / 0.2)
        img[:420] = (img[:420] * (1 - g * 1.2 * op) + 255 * g * 1.2 * op).astype(np.uint8)
        pegar(img, LOGO_CLARO, W // 2, 130, min(1.0, (5.77 - t) / 0.2))
    elif t >= 16.30:
        op = suave((t - 16.30) / 0.3) * (1 - mezcla)
        img[:420] = (img[:420] * (1 - g * op) + np.array(NAVY, np.float32) * g * op).astype(np.uint8)
        pegar(img, LOGO_OSCURO, W // 2, 120, op)

    if t >= CIERRE:
        k = suave((t - CIERRE) / 0.45)
        img = cv2.addWeighted(camara(fin, (t - CIERRE) / (TOTAL - CIERRE), 1.0, 1.04, (540, 960), (540, 960)), k, img, 1 - k, 0)
    return img.tobytes()



cv2.setNumThreads(1)
cola = deque()
with ThreadPoolExecutor(max_workers=max(2, (os.cpu_count() or 4) - 2)) as hilos:
    for i in range(round(TOTAL * FPS)):
        f = next(fuente, None)
        if f is not None:
            ultimo = f
        cola.append(hilos.submit(cuadro, i, ultimo))
        if len(cola) >= 24:
            enc.stdin.write(cola.popleft().result())
    while cola:
        enc.stdin.write(cola.popleft().result())

enc.stdin.close()
if enc.wait():
    sys.exit("ffmpeg fallo")
print("listo", OUT)
