"""Original sin filtros: piel suave y natural, enfoque fuera de la piel y pared en azul muy sutil. Uso: preparar.py [parte total]."""
import subprocess, sys
import numpy as np
from scipy.ndimage import gaussian_filter, minimum_filter
W, H, DUR = 1080, 1920, 36.6
ALFA = '../2026-12-28-geomina-1228-dinamico-v2/assets/presentador-alpha.webm'
PARTE, TOTAL = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (0, 1)
N = int(round(DUR * 30)); INI, FIN = N * PARTE // TOTAL, N * (PARTE + 1) // TOTAL
SALIDA = f'assets/tmp/parte{PARTE}.mp4'
def lee(args, c):
    return subprocess.Popen(['ffmpeg', '-v', 'error', *args, '-t', str(DUR), '-r', '30', '-f', 'rawvideo', '-pix_fmt', c, '-'], stdout=subprocess.PIPE)
R = 'hqdn3d=1.4:1.0:3:2'
base = lee(['-i', 'assets/presentador.mp4', '-vf', R], 'rgb24')
nitida = lee(['-i', 'assets/presentador.mp4', '-vf', R + ',cas=0.4'], 'rgb24')
suave = lee(['-i', 'assets/presentador.mp4', '-vf', R + ',format=gbrp,bilateral=sigmaS=5:sigmaR=0.07:planes=7'], 'rgb24')
alfa = lee(['-c:v', 'libvpx-vp9', '-i', ALFA, '-vf', 'alphaextract'], 'gray')
sal = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-',
    '-c:v', 'libx264', '-preset', 'fast', '-crf', '14', '-pix_fmt', 'yuv420p', '-g', '30', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', SALIDA], stdin=subprocess.PIPE)
# planos: (hasta, tipo de pared, límite inferior de la pared, tubos (x, y0, y1))
PLANOS = [(3.5, 'blanca', 760, [(70, 260, 760), (1010, 260, 760)]),
          (5.47, 'blanca', 1250, [(1020, 250, 1100)]),
          (13.2, 'otra', 1420, [(45, 280, 1300), (1035, 280, 1300)]),
          (17.4, 'otra', 1420, [(45, 280, 1300), (1035, 280, 1300)]),
          (18.93, 'blanca', 1500, [(55, 280, 1300), (1025, 280, 1300)]),
          (99, 'blanca', 800, [(300, 200, 800), (1010, 200, 800)])]
yy = np.arange(H, dtype=np.float32)[:, None]
x = np.linspace(0, 1, 256)
curva = (np.clip(x + 0.028 * np.sin(2 * np.pi * (x - .5)), 0, 1) * 255).astype(np.float32)   # contraste apenas
n = 0
while True:
    b = base.stdout.read(W * H * 3); p = alfa.stdout.read(W * H)
    bn = nitida.stdout.read(W * H * 3); bs = suave.stdout.read(W * H * 3)
    if len(b) < W * H * 3 or len(p) < W * H: break
    t = n / 30; n += 1
    if n > FIN: break
    if n <= INI: continue
    k = next(i for i, q in enumerate(PLANOS) if t < q[0])
    _, tipo, lim, _ = PLANOS[k]
    a = np.frombuffer(p, np.uint8).reshape(H, W).astype(np.float32) / 255
    o = np.frombuffer(b, np.uint8).reshape(H, W, 3)
    # piel: por color (YCbCr) y solo dentro de la persona, para no confundirla con ladrillo o madera
    f = o.astype(np.float32)
    lu = f @ np.array([.299, .587, .114], np.float32)
    cb = 128 + (f[..., 2] - lu) * .564; cr = 128 + (f[..., 0] - lu) * .713
    piel = np.clip((cr - 133) / 8, 0, 1) * np.clip((182 - cr) / 8, 0, 1) * np.clip((cb - 80) / 8, 0, 1) * np.clip((134 - cb) / 8, 0, 1) * np.clip((lu - 45) / 30, 0, 1)
    piel = gaussian_filter(piel * a, 2.0)[..., None]
    n_ = np.frombuffer(bn, np.uint8).reshape(H, W, 3); s_ = np.frombuffer(bs, np.uint8).reshape(H, W, 3)
    rgb = n_ * (1 - piel) + (f * .3 + s_ * .7) * piel
    rgb = curva[np.clip(rgb + .5, 0, 255).astype(np.uint8)]
    gr = (rgb @ np.array([.2126, .7152, .0722], np.float32))[..., None]
    croma = rgb.max(2, keepdims=True) - rgb.min(2, keepdims=True)
    rgb = gr + (rgb - gr) * (1 + .09 * np.clip(1 - croma / 120, 0, 1) * (1 - piel))
    # piel: brillos más suaves y tono cálido natural (menos rosado)
    tono = rgb * np.array([.990, 1.004, .962], np.float32)
    tono = np.where(tono > 180, 180 + (tono - 180) * .66, tono)
    tono = 255 * (np.clip(tono, 0, 255) / 255) ** .83   # piel más clara, sin quemar luces
    rgb = np.clip(rgb + (tono - rgb) * piel, 0, 255)
    piso = np.clip((lim + 40 - yy) / 80, 0, 1)
    if tipo == 'blanca':
        # solo píxeles claros y sin color: pelo, polo, piel y sofá quedan fuera sin depender del recorte
        luma = rgb @ np.array([.3, .59, .11], np.float32); sat = rgb.max(2) - rgb.min(2)
        m = np.clip((luma - 95) / 75, 0, 1) * np.clip((58 - sat) / 22, 0, 1)
        m *= 1 - minimum_filter(a, 9)
        m = gaussian_filter(m, .7) * piso
        tinte = np.array([.875, .935, 1.0], np.float32)
    else:
        m = (1 - gaussian_filter(a, 1.0)) * piso
        tinte = np.array([.825, .975, 1.19], np.float32)
        gp = (rgb @ np.array([.2126, .7152, .0722], np.float32))[..., None]
        rgb = rgb + (gp - rgb) * (.36 * m[..., None])   # pared de ladrillo/madera: menos naranja antes de azular
    m = m[..., None]
    out = rgb * (1 - m * (1 - tinte))
    # tono frío en todo el video: menos cálidos fuera de la piel y balance hacia azul/celeste
    gr = (out @ np.array([.2126, .7152, .0722], np.float32))[..., None]
    calido = np.clip((out[..., :1] - out[..., 2:]) / 90, 0, 1) * (1 - piel)
    out = out + (gr - out) * (.20 * calido)
    frio = np.array([.915, .995, 1.085], np.float32)
    out = out * (1 + (frio - 1) * (1 - .55 * piel)) + np.array([0, 2, 7], np.float32) * (1 - piel) * np.clip(1 - gr / 190, 0, 1)
    sal.stdin.write(np.clip(out, 0, 255).astype(np.uint8).tobytes())
sal.stdin.close(); sal.wait(); print('listo', n)
