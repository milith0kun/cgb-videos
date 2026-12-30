"""v4: palabras clave en mayusculas con resplandor difuminado, sobre la v2. Audio sin cambios."""
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

P = Path(__file__).resolve().parent
RAIZ = P.parents[1]
W, H, FPS = 1080, 1920, 30
import sys
V2 = Path(sys.argv[1])
V3 = P / "renders" / "ciip-llamada-camaras-v4-final.mp4"
CIAN = (77, 196, 211)

# (entra, sale, texto) segun los tiempos de la narracion montada en mezclar.py
PALABRAS = [
    (1.45, 2.45, "TU MAMÁ"),
    (2.50, 3.55, "UN AUDIO"),
    (6.45, 7.75, "¡YAPÉAME!"),
    (7.75, 8.65, "S/ 200"),
    (8.65, 9.52, "ES URGENTE"),
    (11.40, 12.70, "SU VOZ"),
    (13.95, 15.10, "TU CELULAR"),
    (16.05, 17.10, "UN PROBLEMA"),
    (17.25, 19.00, "¡NO ERA\nTU MAMÁ!"),
    # Explicacion en la pared: tiempos de audio/pared.json
    (19.62, 20.80, "INTELIGENCIA\nARTIFICIAL"),
    (21.20, 22.40, "IMITA VOCES"),
    (24.70, 26.20, "¡ESTAFAS!"),
    (26.95, 28.40, "ANTES DE\nTRANSFERIR"),
    (28.75, 30.45, "LLAMA\nDIRECTO"),
    (31.20, 32.30, "NÚMERO\nHABITUAL"),
    (32.38, 34.20, "¡VERIFICA!"),
    (36.05, 37.40, "INTELIGENCIA\nARTIFICIAL"),
    (37.45, 38.75, "CIBERSEGURIDAD"),
    (39.25, 41.25, "CIIP LATAM"),
    (41.60, 42.95, "PUBLICIDAD\nREAL"),
    (43.05, 44.10, "LA VOZ DE\nMI MAMÁ..."),
    (44.14, 44.50, "¡NO!"),
]


def rotulo(texto):
    tam = 140
    while True:
        f = ImageFont.truetype(str(RAIZ / "marca" / "fuentes" / "Montserrat-Variable.ttf"), tam)
        f.set_variation_by_name("Black")
        x0, y0, x1, y1 = ImageDraw.Draw(Image.new("L", (1, 1))).multiline_textbbox((0, 0), texto, f, spacing=8,
                                                                                   align="center", stroke_width=4)
        if x1 - x0 <= 880:
            break
        tam -= 4
    m = 90
    size = (int(x1 - x0) + 2 * m, int(y1 - y0) + 2 * m)

    def mascara(borde):
        im = Image.new("L", size, 0)
        ImageDraw.Draw(im).multiline_text((m - x0, m - y0), texto, font=f, fill=255, spacing=8, align="center",
                                          stroke_width=borde, stroke_fill=255)
        return im

    base = mascara(10)
    halo = base.filter(ImageFilter.GaussianBlur(34)).point(lambda v: min(255, int(v * 2.0)))
    brillo = base.filter(ImageFilter.GaussianBlur(12)).point(lambda v: min(255, int(v * 1.3)))
    capa = Image.new("RGBA", size, CIAN + (0,))
    capa.putalpha(ImageChops.lighter(halo, brillo.point(lambda v: int(v * 0.95))))
    ImageDraw.Draw(capa).multiline_text((m - x0, m - y0), texto, font=f, fill=(255, 255, 255, 255), spacing=8,
                                        align="center", stroke_width=4, stroke_fill=(9, 42, 96, 255))
    return capa


ROTULOS = [rotulo(t) for *_, t in PALABRAS]
tam = ["-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS)]
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(V2), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                       stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", *tam, "-i", "-", "-i", str(V2), "-map", "0:v", "-map", "1:a",
                        "-c:v", "libx264", "-preset", "fast", "-crf", "17", "-profile:v", "high",
                        "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", str(V3)],
                       stdin=subprocess.PIPE)
i = 0
while True:
    b = dec.stdout.read(W * H * 3)
    if len(b) < W * H * 3:
        break
    t = i / FPS
    for (a, z, _), r in zip(PALABRAS, ROTULOS):
        if a <= t < z:
            img = Image.frombuffer("RGB", (W, H), b).copy()
            p = min((t - a) / 0.22, 1.0)
            escala = 1 + 2.2 * (p - 1) ** 3 + 1.2 * (p - 1) ** 2  # entra con un pequeno rebote
            escala = 0.72 + 0.28 * escala
            c = r.resize((max(1, int(r.width * escala)), max(1, int(r.height * escala))), Image.LANCZOS)
            op = min(1.0, (t - a) / 0.10, (z - t) / 0.12)
            if op < 1:
                c.putalpha(c.getchannel("A").point(lambda v: int(v * max(op, 0))))
            img.paste(c, ((W - c.width) // 2, 1430 - c.height // 2), c)
            b = img.tobytes()
            break
    enc.stdin.write(b)
    i += 1
enc.stdin.close()
dec.wait()
if enc.wait():
    raise SystemExit("ffmpeg fallo")
print("listo", V3.name, i, "fotogramas")
