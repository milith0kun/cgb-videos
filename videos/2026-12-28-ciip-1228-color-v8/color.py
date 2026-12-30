"""Colores originales mejorados (desde el video sin editar, 1228 (2).mp4): sin tinte azul.
Exposición por tramo, curva suave, piel retocada con textura, nitidez y viñeta leve.
Uso: color.py parte N total | color.py union"""
import subprocess, sys
import cv2, numpy as np
sys.path.insert(0, '.')
cv2.setNumThreads(2)
ORIGEN = 'C:/Users/User/Downloads/1228 (2).mp4'
W, H = 1080, 1920
# (hasta el cuadro, gamma, ganancias RGB): solo exposición y balance leve
TRAMOS = [(381, 1.07, (1.000, 1.000, 0.996)), (559, 1.02, (1.000, 1.004, 0.996)), (799, .92, (.985, .990, .992)),
          (1168, 1.09, (.992, 1.012, 1.000)), (10**6, 1.02, (.975, 1.000, 1.010))]
exec(open('retoque.py', encoding='utf-8').read())
x = np.arange(256) / 255
CURVA = np.interp(x, [0, .10, .25, .55, .80, 1], [0, .085, .238, .585, .842, 1])
def lut(gamma, g):
    return np.dstack([np.clip(255 * np.interp(x ** (1 / gamma), x, CURVA) * k, 0, 255) for k in g[::-1]]).astype(np.uint8)
LUTS = [lut(t[1], t[2]) for t in TRAMOS]
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
VIN = (1 - .13 * np.clip((np.hypot((xx - W/2)/(W/2), (yy - H*.45)/(H*.55)) - .65)/.75, 0, 1) ** 1.5)[..., None]
def viveza(f):
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV).astype(np.float32)
    s = hsv[..., 1] / 255; hsv[..., 1] = np.clip(hsv[..., 1] * (1 + .14 * (1 - s)), 0, 255)
    return cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)
parte, total = int(sys.argv[1]), int(sys.argv[2])
cap = cv2.VideoCapture(ORIGEN); N = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
ini, fin = N * parte // total, N * (parte + 1) // total
cap.set(cv2.CAP_PROP_POS_FRAMES, ini)
sal = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-',
    '-vf', 'scale=out_color_matrix=bt709,format=yuv420p', '-c:v', 'libx264', '-preset', 'fast', '-crf', '14', '-g', '30',
    '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', f'assets/tmp/parte{parte}.mp4'], stdin=subprocess.PIPE)
for i in range(ini, fin):
    ok, f = cap.read()
    if not ok: break
    k = next(n for n, t in enumerate(TRAMOS) if i < t[0])
    f = retoca(viveza(cv2.LUT(f, LUTS[k])))
    sal.stdin.write(np.clip(f * VIN, 0, 255).astype(np.uint8).tobytes())
sal.stdin.close(); sys.exit(sal.wait())
