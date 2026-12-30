"""v2: cortes sin silencios a 1,08x, pantallas redibujadas en HTML y cara del docente."""
import json
import subprocess
import sys
from pathlib import Path

P = Path(__file__).resolve().parent
R = P.parent.parent
A = P / "assets"
D = Path.home() / "Downloads"
CLIPS = [D / "Verifica la respuesta de la IA en SQL Server.mp4",
         D / "Pregúntale a un agente cuántas ventas hay.mp4"]  # 0 = A, 1 = B
A_, B = 0, 1
V, FIN = 1.08, 2.8

# (escena, clip, desde, hasta)
TROZOS = [
    (0, B, 9.75, 12.85), (0, B, 13.10, 15.95), (0, B, 16.75, 18.90), (0, B, 19.30, 21.10),
    (1, B, 21.85, 22.45), (1, B, 26.50, 26.95), (1, B, 27.75, 30.30),
    (2, B, 40.85, 44.60), (2, B, 45.00, 45.75), (2, B, 46.15, 50.25),
    (3, A_, 20.55, 24.60), (3, A_, 25.40, 27.70), (3, A_, 28.45, 29.50), (3, A_, 29.98, 33.55),
    (4, A_, 37.40, 38.75), (4, A_, 39.45, 43.60),
]
INI, t = [], 0.0
for _, _, a, b in TROZOS:
    INI.append(t)
    t += (b - a) / V
CIERRE = round(t, 3)
TOTAL = round(t + FIN, 2)


def T(clip, src):
    for i, (_, c, a, b) in enumerate(TROZOS):
        if c == clip and a - 0.15 <= src <= b + 0.15:
            return round(INI[i] + (min(max(src, a), b) - a) / V, 3)
    raise ValueError((clip, src))


FRASES = [
    (B, 9.80, 12.80, "Miren que no estoy usando un lenguaje complejo,"),
    (B, 13.15, 15.90, "le estoy preguntando con mi propio lenguaje."),
    (B, 16.80, 18.85, "¿Cuántas ventas tenemos registradas"),
    (B, 19.35, 21.05, "y cuánto suman en dólares?"),
    (B, 21.85, 22.45, "Lo ejecuto."),
    (B, 26.50, 26.95, "Miren,"),
    (B, 27.80, 30.30, "me muestra el paso que hizo internamente."),
    (B, 40.90, 42.70, "Me dice: tenemos registradas un total"),
    (B, 42.75, 44.55, "de 2.802 ventas"),
    (B, 45.05, 45.70, "que suman"),
    (B, 46.20, 50.20, "291.822,97 dólares en el período analizado."),
    (A_, 20.60, 24.55, "Si quiero comprobar esto, lo puedo comprobar en el SQL Server."),
    (A_, 25.45, 27.65, "O sea, miren, yo voy a copiar esto"),
    (A_, 28.50, 29.45, "en el SQL Server"),
    (A_, 30.00, 33.50, "y voy a ver si efectivamente es como dice."),
    (A_, 37.45, 38.70, "A ver, ejecuto…"),
    (A_, 39.50, 41.00, "Y mire, sí me sale"),
    (A_, 41.00, 43.55, "en SQL Server, que es la base."),
]


def globos():
    """Parte cada frase en golpes de 2 a 4 palabras con su tiempo."""
    out = []
    for c, a, b, texto in FRASES:
        palabras = texto.split()
        n = max(1, round(len(palabras) / 4.6))
        cortes = [round(k * len(palabras) / n) for k in range(n + 1)]
        peso = [len(p) + 2 for p in palabras]
        ta, tb = T(c, a), T(c, b)
        for i, j in zip(cortes, cortes[1:]):
            x = ta + (tb - ta) * sum(peso[:i]) / sum(peso)
            y = ta + (tb - ta) * sum(peso[:j]) / sum(peso)
            out.append(dict(a=round(x, 3), b=round(y, 3), x=" ".join(palabras[i:j])))
    return out


def run(*a):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, a)], check=True)


def recursos(escenas):
    partes = []
    for i, (_, c, a, b) in enumerate(TROZOS):
        f = (f"trim={a}:{b},setpts=(PTS-STARTPTS)/{V},crop=160:160:880:1048,hqdn3d=3:3:4:4,"
             "scale=480:480:flags=lanczos,cas=0.6,eq=contrast=1.05:saturation=1.08,fps=30")
        if i == len(TROZOS) - 1:
            f += f",tpad=stop_duration={FIN}:stop_mode=clone"
        partes.append(f"[{c}:v]{f}[v{i}]")
    n = len(TROZOS)
    g = ";".join(partes) + ";" + "".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1[v]"
    run("-i", CLIPS[0], "-i", CLIPS[1], "-filter_complex", g, "-map", "[v]", "-c:v", "libx264",
        "-crf", "16", "-g", "30", "-pix_fmt", "yuv420p", "-an", A / "cara.mp4")

    sfx = R / "kits/explicativos/musica/sfx"
    efecto = {k: sorted((sfx / k).glob("*.*"))[0] for k in ("whoosh", "pop")}
    eventos = [("whoosh", t - 0.1) for t in escenas[1:]] + [("whoosh", CIERRE - 0.1)]
    eventos += [("pop", T(B, 42.9)), ("pop", T(B, 46.3)), ("pop", T(A_, 40.2))]
    entradas = ["-i", CLIPS[0], "-i", CLIPS[1], "-i", A / "musica.wav"]
    for k, _ in eventos:
        entradas += ["-i", efecto[k]]
    g = []
    for i, (_, c, a, b) in enumerate(TROZOS):
        d = (b - a) / V
        g.append(f"[{c}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={V},aformat=sample_rates=48000:channel_layouts=stereo,"
                 f"afade=t=in:d=0.02,afade=t=out:st={d - 0.03:.3f}:d=0.03,adelay={int(INI[i] * 1000)}:all=1[a{i}]")
    g.append("".join(f"[a{i}]" for i in range(n)) +
             f"amix=inputs={n}:normalize=0,highpass=f=90,afftdn=nf=-28,loudnorm=I=-15:TP=-2:LRA=9,aresample=48000[voz]")
    g.append(f"[2:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{TOTAL},loudnorm=I=-29:TP=-6,aresample=48000,"
             f"afade=t=out:st={TOTAL - 1:.2f}:d=1[mus]")
    for k, (_, seg) in enumerate(eventos):
        g.append(f"[{3 + k}:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.2,adelay={int(max(seg, 0) * 1000)}:all=1[s{k}]")
    g.append("[voz][mus]" + "".join(f"[s{k}]" for k in range(len(eventos))) +
             f"amix=inputs={2 + len(eventos)}:normalize=0,apad=whole_dur={TOTAL},atrim=0:{TOTAL},"
             "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[m]")
    run(*entradas, "-filter_complex", ";".join(g), "-map", "[m]", A / "mezcla.wav")


if __name__ == "__main__":
    escenas = [round(INI[next(i for i, x in enumerate(TROZOS) if x[0] == e)], 3) for e in range(5)]
    if "html" not in sys.argv:
        recursos(escenas)
    datos = dict(total=TOTAL, cierre=CIERRE, escenas=escenas, frases=globos(), t=dict(
        escribir=T(B, 13.2), escrito=T(B, 20.9), ejecutar=T(B, 21.9), sql=T(B, 27.8), fila=T(B, 29.0),
        ventas=T(B, 42.8), dolares=T(B, 46.2), pregunta2=T(A_, 20.6), copiar=T(A_, 25.5), pegar=T(A_, 30.1),
        correr=T(A_, 38.0), sale=T(A_, 39.5), coincide=T(A_, 40.2)))
    plantilla = (P / "plantilla.tpl").read_text(encoding="utf-8")
    (P / "index.html").write_text(plantilla.replace("__TOTAL__", str(TOTAL)).replace("__DATOS__", json.dumps(datos, ensure_ascii=False)), encoding="utf-8")
    print("total", TOTAL, "cierre", CIERRE, "escenas", escenas)
