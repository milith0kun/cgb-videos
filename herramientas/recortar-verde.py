"""Recorta a una persona grabada sobre pantalla verde (clave por dominancia de verde + descontaminación + región).

    .venv/Scripts/python -I herramientas/recortar-verde.py entrada.mp4 salida.webm [--ancho 1440]
        [--segmentos corte.json] [--vf "filtro ffmpeg previo"] [--fotograma T salida.png]

- Alfa = 1 - clamp((verde - max(rojo, azul) - lo) / (hi - lo)). La región válida es el rectángulo verde (detectado en
  el primer fotograma) y, por debajo, solo la franja de las piernas con píxeles oscuros: sin pared, techo ni suelo.
- Descontaminación de borde: en los píxeles semitransparentes (pelo, manos en movimiento) se resta el verde de fondo
  (C = (I - (1-a)·B) / a) y se neutraliza el verde residual (despill).
- --ancho: resolución de trabajo (alto = ancho·16/9 en vertical). Para máxima calidad parte del archivo 4K original.
- --segmentos: JSON con {"segmentos": [[ini, fin], ...]} (tramos de la fuente, en segundos) para cortar y unir.
Sin servicios de pago.
"""
import argparse, json, subprocess, sys
import numpy as np


def dominancia(f):
    return f[..., 1] - np.maximum(f[..., 0], f[..., 2])


def rectangulo(fr):
    H, W = fr.shape[:2]; k = W / 1080.0
    g = dominancia(fr.astype(np.int16)) > 35
    cols = np.where(g.mean(0) > 0.45)[0]
    filas = np.where(g.mean(1) > 0.5)[0]
    return int(cols.min() + 4 * k), int(cols.max()), int(filas.min() + 16 * k), int(filas.max() - 2 * k)


def clave(fr, rect, lo=16.0, hi=37.0):
    H, W = fr.shape[:2]; k = W / 1080.0
    x0, x1, y0, y1 = rect
    f = fr.astype(np.int16)
    r, g, b = f[..., 0], f[..., 1], f[..., 2]
    m = np.maximum(r, b)
    d = g - m
    a = np.clip((hi - d) / (hi - lo), 0, 1)
    reg = np.zeros((H, W), bool)
    reg[y0:y1, x0:x1] = True
    banda = np.where(d[y1 - int(40 * k):y1 - int(4 * k), x0 + int(10 * k):x1 - int(10 * k)] < 30)[1]
    if banda.size:
        m2 = int(28 * k)
        bl, br = banda.min() + x0 + int(10 * k) - m2, banda.max() + x0 + int(10 * k) + m2
        mn = np.minimum(np.minimum(r, g), b)
        reg[y1:, max(bl, 0):br] = True
        a[y1:] *= 1 - np.clip((mn[y1:] - 110) / 30.0, 0, 1)
    a *= reg
    fin = int(1845 * H / 1920)
    a[fin:] *= np.clip((int(1865 * H / 1920) - np.arange(fin, H)) / (14.0 * k), 0, 1)[:, None]
    # afinado: erosión + suavizado
    p = np.pad(a, 1, mode="edge")
    a = np.minimum.reduce([p[1:-1, 1:-1], p[:-2, 1:-1], p[2:, 1:-1], p[1:-1, :-2], p[1:-1, 2:]])
    p = np.pad(a, 1, mode="edge")
    a = (p[1:-1, 1:-1] * 4 + p[:-2, 1:-1] + p[2:, 1:-1] + p[1:-1, :-2] + p[1:-1, 2:]) / 8
    a = np.clip((a - 0.08) / 0.84, 0, 1)
    # color del fondo verde de este fotograma
    muestra = d[y0:y1:8, x0:x1:8] > 45
    if muestra.sum() > 50:
        B = np.array([np.median(r[y0:y1:8, x0:x1:8][muestra]), np.median(g[y0:y1:8, x0:x1:8][muestra]), np.median(b[y0:y1:8, x0:x1:8][muestra])])
    else:
        B = np.array([70.0, 131.0, 76.0])
    # descontaminación: quita el verde de fondo mezclado en los bordes
    af = a[..., None]
    mezcla = (af > 0.04) & (af < 0.97)
    Cc = (f - (1 - af) * B) / np.maximum(af, 0.12)
    rgb = np.where(mezcla, np.clip(Cc, 0, 255), f)
    r2, g2, b2 = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    g2 = np.minimum(g2, np.maximum(r2, b2) + 2)          # despill
    out = np.dstack([r2, g2, b2]).astype(np.uint8)
    return out, (a * 255).astype(np.uint8)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("entrada"); ap.add_argument("salida")
    ap.add_argument("--ancho", type=int, default=1080)
    ap.add_argument("--segmentos"); ap.add_argument("--vf", default="")
    ap.add_argument("--fotograma", nargs=2, metavar=("T", "PNG"))
    a = ap.parse_args()
    W = a.ancho; H = W * 16 // 9
    vf = f"scale={W}:{H}:flags=lanczos" + ("," + a.vf if a.vf else "") + ",fps=30,format=rgb24"
    cmd = ["ffmpeg", "-v", "error", "-i", a.entrada]
    if a.segmentos:
        seg = json.load(open(a.segmentos, encoding="utf-8"))["segmentos"]
        fc = "".join(f"[0:v]trim={s}:{e},setpts=PTS-STARTPTS[v{i}];" for i, (s, e) in enumerate(seg))
        fc += "".join(f"[v{i}]" for i in range(len(seg))) + f"concat=n={len(seg)}:v=1:a=0,{vf}[o]"
        cmd += ["-filter_complex", fc, "-map", "[o]"]
    else:
        cmd += ["-vf", vf]
    if a.fotograma:
        cmd = ["ffmpeg", "-v", "error", "-ss", a.fotograma[0], "-i", a.entrada, "-vf", vf, "-frames:v", "1"]
    cmd += ["-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    leer = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    esc = None
    if not a.fotograma:
        esc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                                "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-auto-alt-ref", "0", "-b:v", "0", "-crf", "16",
                                "-row-mt", "1", "-deadline", "good", "-cpu-used", "4", a.salida], stdin=subprocess.PIPE)
    n, rect = 0, None
    while True:
        buf = leer.stdout.read(W * H * 3)
        if len(buf) < W * H * 3:
            break
        fr = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
        if rect is None:
            rect = rectangulo(fr)
        rgb, al = clave(fr, rect)
        if a.fotograma:
            bg = np.zeros_like(rgb); bg[:] = (9, 42, 96); k = al[..., None] / 255.0
            out = (rgb * k + bg * (1 - k)).astype(np.uint8)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-i", "-", a.fotograma[1]], input=out.tobytes())
            return
        esc.stdin.write(np.dstack([rgb, al]).tobytes())
        n += 1
        if n % 150 == 0:
            print(n, "fotogramas", flush=True)
    esc.stdin.close(); esc.wait(); print(f"OK {a.salida} ({n} fotogramas)")


if __name__ == "__main__":
    main()
