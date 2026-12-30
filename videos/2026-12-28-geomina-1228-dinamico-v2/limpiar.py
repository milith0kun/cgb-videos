"""Quita del recorte el halo del fondo original (pared clara, madera, ladrillo) y restos del sofá."""
import subprocess
import numpy as np
from scipy.ndimage import binary_erosion
W, H, FPS = 1080, 1920, 30
ENT = '../2026-12-28-geomina-1228-dinamico/assets/presentador-alpha.webm'
lee = subprocess.Popen(['ffmpeg', '-v', 'error', '-c:v', 'libvpx-vp9', '-i', ENT, '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], stdout=subprocess.PIPE)
esc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                        '-c:v', 'libvpx-vp9', '-pix_fmt', 'yuva420p', '-auto-alt-ref', '0', '-b:v', '0', '-crf', '20',
                        '-deadline', 'good', '-cpu-used', '4', '-row-mt', '1', 'assets/presentador-alpha.webm'], stdin=subprocess.PIPE)
n = 0
while True:
    b = lee.stdout.read(W * H * 4)
    if len(b) < W * H * 4: break
    f = np.frombuffer(b, np.uint8).reshape(H, W, 4).copy(); t = n / FPS; n += 1
    a = f[:, :, 3].astype(np.float32)
    dentro = binary_erosion(a[::2, ::2] > 128, iterations=8)
    banda = ~np.repeat(np.repeat(dentro, 2, 0), 2, 1) & (a > 0)
    y, x = np.nonzero(banda); c = f[y, x, :3].astype(np.float32)
    luma = c @ np.array([.3, .59, .11], np.float32); sat = c.max(1) - c.min(1); rb = c[:, 0] - c[:, 2]
    if t < 5.47 or t >= 17.4:
        quita = np.clip((luma - 128) / 45, 0, 1) * (sat < 55)
    else:
        quita = np.clip((luma - 95) / 45, 0, 1) * (rb > 65) * (y < 850)
    a[y, x] *= 1 - quita
    if 3.5 <= t < 5.47:
        z = f[1180:, 680:]; tela = z[:, :, 0].astype(int) > z[:, :, 2].astype(int) + 12
        a[1180:, 680:][tela] = 0
    # un píxel menos de borde, suavizado
    m = a.copy()
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)): m = np.minimum(m, np.roll(a, (dy, dx), (0, 1)))
    m = (m + np.roll(m, 1, 0) + np.roll(m, -1, 0) + np.roll(m, 1, 1) + np.roll(m, -1, 1)) / 5
    f[:, :, 3] = m.astype(np.uint8)
    esc.stdin.write(f.tobytes())
esc.stdin.close(); esc.wait(); print('listo', n)
