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
V, FIN = 1.0, 2.8

# (escena, clip, desde, hasta)
TROZOS = [(e, A_, a, b) for e, a, b in [
    (0, 4.05, 5.50), (0, 6.10, 8.85), (0, 10.70, 17.00),
    (1, 17.95, 20.05),
    (2, 20.55, 24.60),
    (3, 25.40, 27.75), (3, 28.40, 29.50), (3, 29.95, 33.65), (3, 34.55, 36.55),
    (3, 37.40, 38.75), (4, 39.50, 43.60), (4, 44.15, 48.45), (4, 48.85, 51.45)]]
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


FRASES = [(A_, *f) for f in [
    (4.10, 5.45, "Hace el análisis,"),
    (6.15, 8.80, "y me dice: ¿qué sucursal vendió más en el 3.er trimestre?"),
    (10.75, 16.90, "La sucursal que vendió más en el 3.er trimestre del 2026 fue Guayaquil, Ecuador, tal, con tantas ventas."),
    (17.95, 20.00, "¿Cómo lo calculé? Y ahí está."),
    (20.60, 24.55, "Si quiero comprobar esto, lo puedo comprobar en el SQL Server."),
    (25.45, 27.70, "O sea, miren, yo voy a copiar esto"),
    (28.45, 29.45, "en el SQL Server"),
    (30.00, 33.50, "y voy a ver si efectivamente es como dice."),
    (34.60, 36.50, "A ver, lo pego acá."),
    (37.45, 38.70, "A ver, ejecuto…"),
    (39.55, 43.55, "Y mire, sí me sale en SQL Server, que es la base."),
    (44.20, 48.40, "Me dice, pues: sucursal Guayaquil, ciudad de Guayaquil,"),
    (48.90, 51.40, "país Ecuador, total de ventas 5.817.")]]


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
    eventos += [("pop", T(A_, 39.6))]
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
        pregunta=T(A_, 6.2), respuesta=T(A_, 10.8), fila=T(A_, 14.5), calculo=T(A_, 18.0), consulta=T(A_, 20.6),
        copiar=T(A_, 25.5), sql=T(A_, 28.4), pegar=T(A_, 35.5), sale=T(A_, 39.5), fin=T(A_, 44.2)))
    plantilla = (P / "plantilla.tpl").read_text(encoding="utf-8")
    (P / "index.html").write_text(plantilla.replace("__TOTAL__", str(TOTAL)).replace("__DATOS__", json.dumps(datos, ensure_ascii=False)), encoding="utf-8")
    print("total", TOTAL, "cierre", CIERRE, "escenas", escenas)
