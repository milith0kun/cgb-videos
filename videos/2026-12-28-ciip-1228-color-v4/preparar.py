"""Retoque sobre el fondo ya corregido: piel suavizada con textura, nitidez y contraste local.
Uso: preparar.py parte total | preparar.py prueba"""
import subprocess, sys
import cv2
import numpy as np
cv2.setNumThreads(2)
W, H = 1080, 1920
ORIGEN = '../2026-12-28-ciip-1228-color-v3/assets/fondo.mp4'
CLAHE = cv2.createCLAHE(clipLimit=1.25, tileGridSize=(6, 8))

def retoca(f):
    ycc = cv2.cvtColor(f, cv2.COLOR_BGR2YCrCb)
    m = cv2.inRange(ycc, (55, 137, 82), (245, 178, 128))
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    m = cv2.GaussianBlur(cv2.dilate(m, np.ones((5, 5), np.uint8)), (0, 0), 3).astype(np.float32)[..., None] / 255
    liso = cv2.bilateralFilter(f, 11, 34, 9).astype(np.float32)
    fino = f.astype(np.float32) - cv2.GaussianBlur(f, (0, 0), 1.0)
    piel = liso + 0.28 * fino                       # conserva poro: no queda de plástico
    piel = np.where(piel > 185, 185 + (piel - 185) * 0.6, piel)   # baja el brillo de la frente
    piel = piel * 0.985 + 4.0                       # piel apenas más luminosa
    # nitidez y contraste local en todo lo que no es piel
    lab = cv2.cvtColor(f, cv2.COLOR_BGR2LAB)
    lab[..., 0] = cv2.addWeighted(CLAHE.apply(lab[..., 0]), 0.45, lab[..., 0], 0.55, 0)
    base = cv2.cvtColor(lab, cv2.COLOR_LAB2BGR).astype(np.float32)
    det = f.astype(np.float32) - cv2.GaussianBlur(f, (0, 0), 1.4)
    det = np.where(np.abs(det) < 2.0, 0, det)       # no realza el grano
    base += 0.55 * det
    return np.clip(base * (1 - 0.85 * m) + piel * 0.85 * m, 0, 255).astype(np.uint8)

if sys.argv[1] == 'prueba':
    for n, t in enumerate((5, 22, 32)):
        cap = cv2.VideoCapture(ORIGEN); cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); _, f = cap.read()
        cv2.imwrite(f'assets/tmp/prueba{n}.png', np.hstack([f, retoca(f)]))
    sys.exit()
parte, total = int(sys.argv[1]), int(sys.argv[2])
cap = cv2.VideoCapture(ORIGEN)
N = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)); ini, fin = N * parte // total, N * (parte + 1) // total
cap.set(cv2.CAP_PROP_POS_FRAMES, ini)
sal = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-',
    '-vf', 'scale=out_color_matrix=bt709,format=yuv420p', '-c:v', 'libx264', '-preset', 'fast', '-crf', '14', '-g', '30',
    '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', f'assets/tmp/parte{parte}.mp4'], stdin=subprocess.PIPE)
for _ in range(fin - ini):
    ok, f = cap.read()
    if not ok:
        break
    sal.stdin.write(retoca(f).tobytes())
sal.stdin.close(); sys.exit(sal.wait())
