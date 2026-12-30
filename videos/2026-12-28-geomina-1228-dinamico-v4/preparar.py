"""Video original sin recorte visible: tono azul muy sutil y luces celestes solo en la pared."""
import subprocess
import numpy as np
from scipy.ndimage import gaussian_filter, minimum_filter
W, H, DUR = 1080, 1920, 38.6
ALFA = '../2026-12-28-geomina-1228-dinamico-v2/assets/presentador-alpha.webm'
def lee(args, c):
    return subprocess.Popen(['ffmpeg', '-v', 'error', *args, '-t', str(DUR), '-r', '30', '-f', 'rawvideo', '-pix_fmt', c, '-'], stdout=subprocess.PIPE)
base = lee(['-i', 'assets/presentador.mp4'], 'rgb24')
alfa = lee(['-c:v', 'libvpx-vp9', '-i', ALFA, '-vf', 'alphaextract'], 'gray')
sal = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-',
    '-c:v', 'libx264', '-preset', 'fast', '-crf', '16', '-pix_fmt', 'yuv420p', '-g', '30', 'assets/fondo.mp4'], stdin=subprocess.PIPE)
# planos: (hasta, tipo de pared, límite inferior de la pared, tubos (x, y0, y1))
PLANOS = [(3.5, 'blanca', 760, [(70, 260, 760), (1010, 260, 760)]),
          (5.47, 'blanca', 1250, [(1020, 250, 1100)]),
          (13.2, 'otra', 1420, [(45, 280, 1300), (1035, 280, 1300)]),
          (17.4, 'otra', 1420, [(45, 280, 1300), (1035, 280, 1300)]),
          (18.93, 'blanca', 1500, [(55, 280, 1300), (1025, 280, 1300)]),
          (99, 'blanca', 800, [(300, 200, 800), (1010, 200, 800)])]
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
def luces(tubos):
    nucleo = np.zeros((H, W), np.float32)
    for x, y0, y1 in tubos:
        nucleo[y0:y1, x - 5:x + 5] = 1
    halo = np.clip(gaussian_filter(nucleo, 16) * 3.2, 0, 1)
    ancho = np.clip(gaussian_filter(nucleo, 60) * 9, 0, 1)
    return gaussian_filter(nucleo, 1.2)[..., None], halo[..., None], ancho[..., None]
L = [luces(p[3]) for p in PLANOS]
CELESTE = np.array([96, 200, 255], np.float32); BLANCO = np.array([232, 252, 255], np.float32)
x = np.linspace(0, 1, 256)
curva = (np.clip(x + 0.022 * np.sin(2 * np.pi * (x - .5)), 0, 1) * 255).astype(np.float32)   # contraste apenas
n = 0
while True:
    b = base.stdout.read(W * H * 3); p = alfa.stdout.read(W * H)
    if len(b) < W * H * 3 or len(p) < W * H: break
    t = n / 30; n += 1
    k = next(i for i, q in enumerate(PLANOS) if t < q[0])
    _, tipo, lim, _ = PLANOS[k]
    rgb = curva[np.frombuffer(b, np.uint8).reshape(H, W, 3)]
    a = np.frombuffer(p, np.uint8).reshape(H, W).astype(np.float32) / 255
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
        tinte = np.array([.90, .955, 1.05], np.float32)
    m = m[..., None]
    out = rgb * (1 - m * (1 - tinte))
    nucleo, halo, ancho = L[k]
    pulso = .93 + .07 * np.sin(t * 2.2)
    for capa, color, f in ((ancho, CELESTE, .22), (halo, CELESTE, .72), (nucleo, BLANCO, .97)):
        w = capa * m * (f * pulso)
        out = out * (1 - w) + color * w
    sal.stdin.write(np.clip(out, 0, 255).astype(np.uint8).tobytes())
sal.stdin.close(); sal.wait(); print('listo', n)
