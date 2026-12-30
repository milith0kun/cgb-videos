"""Fondo original (sin ella, desenfocado y azulado) y presentadora con color mejorado y luz de borde celeste."""
import subprocess
import numpy as np
from scipy.ndimage import gaussian_filter, zoom, maximum_filter
W, H, BAJA, DUR = 1080, 1920, 200, 38.6   # BAJA: se corre el cuadro para dejar aire sobre la cabeza
def lee(args, c):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', *args, '-t', str(DUR), '-r', '30', '-f', 'rawvideo', '-pix_fmt', c, '-'], stdout=subprocess.PIPE)
    return p
base = lee(['-i', 'assets/presentador.mp4'], 'rgb24')
alfa = lee(['-c:v', 'libvpx-vp9', '-i', '../2026-12-28-geomina-1228-dinamico-v2/assets/presentador-alpha.webm'], 'rgba')
def escribe(args):
    return subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-s', f'{W}x{H}', '-r', '30', *args], stdin=subprocess.PIPE)
fondo = escribe(['-pix_fmt', 'rgb24', '-i', '-', '-c:v', 'libx264', '-preset', 'fast', '-crf', '17', '-pix_fmt', 'yuv420p', '-g', '30', 'assets/fondo.mp4'])
persona = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', '30', '-i', '-',
    '-c:v', 'libvpx-vp9', '-pix_fmt', 'yuva420p', '-auto-alt-ref', '0', '-b:v', '0', '-crf', '20', '-deadline', 'good', '-cpu-used', '4', '-row-mt', '1', 'assets/persona.webm'], stdin=subprocess.PIPE)
# curva de color: sombras algo abiertas, contraste suave
x = np.linspace(0, 1, 256); s = np.clip(x + 0.10 * np.sin(2 * np.pi * (x - .5)) / 2 + 0.035 * np.sin(np.pi * x), 0, 1)
curva = np.stack([np.clip(s * 1.045, 0, 1), s * 1.005, np.clip(s * .975, 0, 1)], 1) * 255
curva = curva.astype(np.float32)
n = 0
while True:
    b = base.stdout.read(W * H * 3); p = alfa.stdout.read(W * H * 4)
    if len(b) < W * H * 3 or len(p) < W * H * 4: break
    n += 1
    rgb = np.frombuffer(b, np.uint8).reshape(H, W, 3)
    a = np.frombuffer(p, np.uint8).reshape(H, W, 4)[:, :, 3].astype(np.float32) / 255
    # fondo: rellenar el hueco de la persona con lo que la rodea, a 1/4 de tamaño
    ch = rgb.reshape(480, 4, 270, 4, 3).mean((1, 3), dtype=np.float32)
    m = maximum_filter(a[::4, ::4], 9) > .15
    libre = (~m).astype(np.float32)
    peso = gaussian_filter(libre, 14)
    rell = np.stack([gaussian_filter(ch[:, :, k] * libre, 14) / np.maximum(peso, 1e-3) for k in range(3)], 2)
    suave = gaussian_filter(m.astype(np.float32), 3)[:, :, None]
    ch = ch * (1 - suave) + rell * suave
    ch = gaussian_filter(ch, (1.3, 1.3, 0))
    gris = ch @ np.array([.3, .59, .11], np.float32)
    ch = gris[:, :, None] + (ch - gris[:, :, None]) * .8
    ch = ch * np.array([.46, .60, .76], np.float32) + np.array([4, 12, 24], np.float32)
    g = np.clip(zoom(ch, (4, 4, 1), order=1), 0, 255).astype(np.uint8)
    g = np.concatenate([g[:BAJA][::-1], g[:H - BAJA]])
    fondo.stdin.write(g.tobytes())
    # persona: color
    out = np.zeros((H, W, 4), np.uint8)
    ys = np.where(a.max(1) > 0)[0]; xs = np.where(a.max(0) > 0)[0]
    if len(ys):
        y0, y1, x0, x1 = ys[0], ys[-1] + 1, xs[0], xs[-1] + 1
        c = rgb[y0:y1, x0:x1]
        v = np.stack([curva[:, k][c[:, :, k]] for k in range(3)], 2)
        gr = v @ np.array([.3, .59, .11], np.float32)
        v = gr[:, :, None] + (v - gr[:, :, None]) * 1.08
        # luz celeste de borde: donde el recorte cae hacia fuera
        al = a[y0:y1, x0:x1]
        d = np.pad(al[::2, ::2], 12)
        ext = np.minimum(np.minimum(np.roll(d, 7, 1), np.roll(d, -7, 1)), np.roll(d, 7, 0))
        rim = gaussian_filter(np.clip(d - ext, 0, 1), 2.2)[12:-12, 12:-12]
        rim = np.repeat(np.repeat(rim, 2, 0), 2, 1)[:al.shape[0], :al.shape[1]][:, :, None] * .75
        v = np.clip(v, 0, 255)
        v = 255 - (255 - v) * (1 - rim * np.array([.25, .80, 1.0], np.float32))
        out[y0:y1, x0:x1, :3] = v.astype(np.uint8)
        out[y0:y1, x0:x1, 3] = (al * 255).astype(np.uint8)
    persona.stdin.write(out.tobytes())
for q in (fondo, persona):
    q.stdin.close(); q.wait()
print('listo', n)
