"""Quita el fondo blanco/gris claro de un clip de objeto (Flow, «fondo blanco liso») y lo guarda como WebM con alfa.

    .venv/Scripts/python -I herramientas/recortar-objeto-video.py entrada.mp4 salida.webm [--prueba T salida.png]

Cada fotograma: lo claro y neutro conectado con el borde es fondo; el resto es objeto (los destellos cian se
conservan). El filo se suaviza y se aplica un pequeño descontaminado hacia el color del objeto.
"""
import sys, subprocess, json
import numpy as np
from scipy import ndimage as ndi

ent, sal = sys.argv[1], sys.argv[2]
prueba = sys.argv[sys.argv.index("--prueba") + 1:sys.argv.index("--prueba") + 3] if "--prueba" in sys.argv else None
info = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height,r_frame_rate", "-of", "json", ent]))["streams"][0]
W, H = info["width"], info["height"]
cmd = ["ffmpeg", "-v", "error"] + (["-ss", prueba[0]] if prueba else []) + ["-i", ent] + (["-frames:v", "1"] if prueba else []) + ["-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
leer = subprocess.Popen(cmd, stdout=subprocess.PIPE)
esc = None
if not prueba:
    esc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-auto-alt-ref", "0", "-b:v", "0", "-crf", "17", "-row-mt", "1", sal], stdin=subprocess.PIPE)
FE = int(sys.argv[sys.argv.index("--feather") + 1]) if "--feather" in sys.argv else 0
if FE:
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.minimum.reduce([xx, W - 1 - xx, yy, H - 1 - yy]).astype(np.float32)
    t = np.clip(d / FE, 0, 1); borde_suave = t * t * (3 - 2 * t)
else:
    borde_suave = None
n = 0
while True:
    b = leer.stdout.read(W * H * 3)
    if len(b) < W * H * 3:
        break
    a = np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(np.int16)
    mn, mx = a.min(2), a.max(2)
    bg = (mn > 160) & ((mx - mn) < 30)
    lab, _ = ndi.label(bg)
    borde = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])); borde = borde[borde > 0]
    fondo = np.isin(lab, borde)
    fg = ndi.binary_opening(~fondo, iterations=1)
    fg = ndi.binary_fill_holes(fg)
    al = ndi.gaussian_filter(fg.astype(np.float32), 1.3)
    al = np.clip((al - 0.25) / 0.5, 0, 1)
    if borde_suave is not None: al = al * borde_suave
    rgba = np.dstack([a.astype(np.uint8), (al * 255).astype(np.uint8)])
    if prueba:
        from PIL import Image
        bgc = np.zeros((H, W, 3), np.uint8); bgc[:] = (9, 42, 96)
        k = al[..., None]
        Image.fromarray((a * k + bgc * (1 - k)).astype(np.uint8)).save(prueba[1]); sys.exit()
    esc.stdin.write(rgba.tobytes()); n += 1
esc.stdin.close(); esc.wait(); print("OK", sal, n)
