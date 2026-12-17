"""Edita el anuncio CIIP LATAM a partir de la toma 122819 -> salida/v1.mp4

Ejecutar desde la raíz:  .venv\\Scripts\\python proyectos\\2026-12-16-edicion-4-videos\\editar.py
No modifica los originales. Texto y tiempos salen de analisis/*.deepgram.json.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parents[2]
PROY = Path(__file__).resolve().parent
ENTRADA = RAIZ / "entrada" / "VID_20261216_122819.mp4"
TMP = PROY / "tmp"
SALIDA = PROY / "salida"
TMP.mkdir(exist_ok=True)
SALIDA.mkdir(exist_ok=True)
VERSION = sys.argv[1] if len(sys.argv) > 1 else "v1"

NAVY, ACERO, CIAN, BLANCO = (9, 42, 96), (20, 98, 135), (77, 196, 211), (255, 255, 255)
FUENTE = RAIZ / "marca" / "fuentes" / "Montserrat-Variable.ttf"
LOGOS = RAIZ / "marca" / "logos"
W, H, FPS = 1080, 1920, 30

# Tramos de la toma que se conservan (se quitan la pausa larga y el principio/final sin voz)
TRAMOS = [(0.85, 9.80), (11.20, 23.55)]
DUR = sum(b - a for a, b in TRAMOS)


def nueva_t(t):
    """Tiempo original -> tiempo en el video editado (None si cae en un corte)."""
    acum = 0.0
    for a, b in TRAMOS:
        if a <= t <= b:
            return acum + (t - a)
        acum += b - a
    return None


def fuente(px, peso=800):
    f = ImageFont.truetype(str(FUENTE), px)
    f.set_variation_by_axes([peso])
    return f


# ---------- texto y tiempos ----------
datos = json.loads((PROY / "analisis" / "VID_20261216_122819.deepgram.json").read_text(encoding="utf-8"))
palabras = datos["results"]["channels"][0]["alternatives"][0]["words"]

# Correcciones de escritura (el audio no cambia): nombre oficial, cifras y la palabra que
# el reconocimiento oyó mal y que sí aparece en la toma 1 del mismo guion.
CAMBIO = {"divides": "deslizas", "0": "cero"}
tokens = []  # (texto, inicio, fin)
i = 0
while i < len(palabras):
    w = palabras[i]
    pw = w["punctuated_word"]
    if w["word"] == "50" and palabras[i + 1]["word"] == "por":
        tokens.append(("50 %", w["start"], palabras[i + 2]["end"]))
        i += 3
        continue
    if w["word"].startswith("ciplatan"):
        mitad = (w["start"] + w["end"]) / 2
        tokens.append(("CIIP", w["start"], mitad))
        tokens.append(("LATAM" + (pw[-1] if pw[-1] in ",." else ""), mitad, w["end"]))
        i += 1
        continue
    pw = CAMBIO.get(pw, CAMBIO.get(w["word"], pw)) + (pw[-1] if pw[-1] in ",.?" and w["word"] in CAMBIO else "")
    tokens.append((pw, w["start"], w["end"]))
    i += 1
# Signos de apertura
tokens = [(("¡" + t) if t.startswith("Matricúlate") else t, a, b) for t, a, b in tokens]

# Frases (índices de tokens) en el orden hablado
frases_txt = [
    "Mientras tú deslizas la pantalla,",
    "otras personas como tú están aprendiendo",
    "a identificar oportunidades de inversión.",
    "¿Qué estás esperando para comenzar?",
    "Aprende desde cero sobre bolsa de valores",
    "y trading con Python, TradingView,",
    "MetaTrader 5, Excel e inteligencia artificial.",
    "Por ser alumno de CIIP LATAM,",
    "tienes un 50 % de descuento,",
    "más beneficios especiales.",
    "¡Matricúlate ya!",
]
frases, k = [], 0
for ft in frases_txt:
    n = len(ft.replace("50 %", "50%").split())
    frases.append(tokens[k:k + n])
    limpio = lambda s: re.sub(r"[^\wáéíóúñ%]", "", s.lower())
    assert limpio(" ".join(t for t, _, _ in tokens[k:k + n])) == limpio(ft), (ft, tokens[k:k + n])
    # El texto mostrado es el de la frase escrita (con su puntuación), repartido por palabra
    for (t, a, b), nuevo in zip(tokens[k:k + n], ft.replace("50 %", "50%").split()):
        pass
    tokens[k:k + n] = [(nuevo.replace("50%", "50 %"), a, b) for (t, a, b), nuevo in zip(tokens[k:k + n], ft.replace("50 %", "50%").split())]
    k += n
assert k == len(tokens), (k, len(tokens))

# ---------- imágenes de subtítulos ----------
FS = 66
f_sub = fuente(FS, 800)
Y_BASE = 1290  # borde inferior del bloque; la zona segura llega a y = 1330


def pintar_frase(toks, activo):
    """Frase completa en 1-2 líneas sobre pastilla navy; la palabra activa en cian."""
    d0 = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    anchos = [d0.textlength(t + " ", font=f_sub) for t, _, _ in toks]
    maxw = 860
    lineas, linea, ancho = [], [], 0
    for idx, (t, _, _) in enumerate(toks):
        if linea and ancho + anchos[idx] > maxw:
            lineas.append(linea)
            linea, ancho = [], 0
        linea.append(idx)
        ancho += anchos[idx]
    lineas.append(linea)
    alto_l = int(FS * 1.3)
    anchos_l = [sum(anchos[i] for i in l) - d0.textlength(" ", font=f_sub) for l in lineas]
    bw, bh = int(max(anchos_l) + 90), alto_l * len(lineas) + 50
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    x0, y0 = (W - bw) // 2, Y_BASE - bh
    d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], radius=34, fill=NAVY + (235,))
    for li, l in enumerate(lineas):
        x = (W - anchos_l[li]) / 2
        y = y0 + 25 + li * alto_l
        for i2 in l:
            t = toks[i2][0]
            d.text((x, y), t, font=f_sub, fill=(CIAN if i2 == activo else BLANCO) + (255,))
            x += anchos[i2]
    return img


vacio = TMP / "vacio.png"
Image.new("RGBA", (W, H), (0, 0, 0, 0)).save(vacio)
eventos = []  # (png, ini, fin) en tiempo editado
n_png = 0
for fr in frases:
    for idx, (t, a, b) in enumerate(fr):
        na, nb = nueva_t(a), nueva_t(b)
        if na is None:
            continue
        # la palabra queda activa hasta que empieza la siguiente (o hasta su fin + 0.25 s si es la última)
        if idx + 1 < len(fr):
            nb = nueva_t(fr[idx + 1][1]) or nb
        else:
            nb = (nueva_t(b) or nb) + 0.25
        png = TMP / f"sub_{n_png:03d}.png"
        pintar_frase(fr, idx).save(png)
        n_png += 1
        eventos.append((png, na, nb))

lista = TMP / "subs.txt"
filas, cursor = [], 0.0
for png, a, b in eventos:
    a = max(a, cursor)
    if a > cursor + 1e-3:
        filas.append((vacio, a - cursor))
    if b > a:
        filas.append((png, b - a))
        cursor = b
if DUR > cursor:
    filas.append((vacio, DUR - cursor))
with open(lista, "w", encoding="utf-8") as fh:
    for png, dur in filas:
        fh.write(f"file '{png.as_posix()}'\nduration {dur:.4f}\n")
    fh.write(f"file '{filas[-1][0].as_posix()}'\n")

# ---------- cierre (tarjeta final) ----------
def logo(ruta, ancho):
    im = Image.open(ruta).convert("RGBA")
    return im.resize((ancho, int(im.height * ancho / im.width)), Image.LANCZOS)


tarj = Image.new("RGB", (W, H), NAVY)
d = ImageDraw.Draw(tarj)
l1 = logo(LOGOS / "ciip" / "ciip-horizontal-blanco.png", 860)
tarj.paste(l1, ((W - l1.width) // 2, 620), l1)
d.rectangle([(W - 160) // 2, 620 + l1.height + 60, (W + 160) // 2, 620 + l1.height + 66], fill=CIAN)
f_cta = fuente(76, 900)
txt = "Matricúlate ya"
d.text(((W - d.textlength(txt, font=f_cta)) / 2, 620 + l1.height + 120), txt, font=f_cta, fill=BLANCO)
l2 = logo(LOGOS / "cgb" / "cgb-horizontal-blanco.png", 360)
tarj.paste(l2, ((W - l2.width) // 2, 1330), l2)
tarj.save(TMP / "cierre.png")

# ---------- video principal ----------
logo_top = logo(LOGOS / "ciip" / "ciip-horizontal-navy.png", 400)
logo_top.save(TMP / "logo_top.png")

v_trim = "".join(
    f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];" for i, (a, b) in enumerate(TRAMOS))
a_trim = "".join(
    f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={b - a - 0.03:.3f}:d=0.03[a{i}];"
    for i, (a, b) in enumerate(TRAMOS))
n = len(TRAMOS)
conc_v = "".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[vc];"
conc_a = "".join(f"[a{i}]" for i in range(n)) + f"concat=n={n}:v=0:a=1[ac];"
filtro = (
    v_trim + a_trim + conc_v + conc_a +
    f"[vc]scale={W}:{H}:flags=lanczos,fps={FPS},"
    "colorbalance=rs=-0.035:gs=-0.005:bs=0.035:rm=-0.02:bm=0.02,"
    "eq=contrast=1.06:saturation=1.04:gamma=0.98,format=yuv420p[vb];"
    "[3:v]format=rgba,fade=t=in:st=0.1:d=0.5:alpha=1[lg];"
    "[2:v]format=rgba[sb];"
    "[vb][lg]overlay=60:190:format=auto[v1];"
    "[v1][sb]overlay=0:0:format=auto,format=yuv420p[vout];"
    "[ac]highpass=f=80,afftdn=nr=10:nf=-45,"
    "loudnorm=I=-14:TP=-1.5:LRA=9[aout]"
)
principal = TMP / "principal.mp4"
cmd = ["ffmpeg", "-v", "error", "-y",
       "-i", str(ENTRADA),
       "-loop", "1", "-t", "1", "-i", str(TMP / "cierre.png"),  # índice 1 sin uso aquí; se mantiene numeración
       "-f", "concat", "-safe", "0", "-i", str(lista),
       "-loop", "1", "-framerate", str(FPS), "-i", str(TMP / "logo_top.png"),
       "-filter_complex", filtro, "-map", "[vout]", "-map", "[aout]",
       "-t", f"{DUR:.3f}", "-c:v", "libx264", "-crf", "16", "-preset", "slow",
       "-r", str(FPS), "-c:a", "aac", "-b:a", "192k", "-ar", "48000", str(principal)]
subprocess.run(cmd, check=True)

# ---------- unir con el cierre ----------
FADE = 0.4
CIERRE_S = 3.0
final = SALIDA / f"{VERSION}.mp4"
filtro2 = (
    f"[1:v]fade=t=in:st=0:d=0.3,fps={FPS},format=yuv420p,settb=AVTB,setpts=PTS-STARTPTS[c];"
    f"[0:v]fps={FPS},settb=AVTB,setpts=PTS-STARTPTS[m];"
    f"[m][c]xfade=transition=fade:duration={FADE}:offset={DUR - FADE:.3f},format=yuv420p[vv];"
    f"anullsrc=r=48000:cl=stereo,atrim=0:{CIERRE_S},asetpts=PTS-STARTPTS[sil];"
    f"[0:a][sil]acrossfade=d={FADE}[aa]"
)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(principal),
                "-loop", "1", "-framerate", str(FPS), "-t", str(CIERRE_S), "-i", str(TMP / "cierre.png"),
                "-filter_complex", filtro2, "-map", "[vv]", "-map", "[aa]",
                "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p", "-crf", "16", "-preset", "slow",
                "-r", str(FPS), "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(final)], check=True)
print("OK", final, f"duración esperada ≈ {DUR + CIERRE_S - FADE:.1f}s")
