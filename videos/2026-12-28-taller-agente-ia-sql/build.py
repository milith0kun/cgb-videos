"""Arma recursos (corte, cara del docente, audio) e index.html del resumen del taller."""
import json
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image

P = Path(__file__).resolve().parent
R = P.parent.parent
A = P / "assets"
D = Path.home() / "Downloads"
FUENTE = {"B": D / "Pregúntale a un agente cuántas ventas hay.mp4",
          "A": D / "Verifica la respuesta de la IA en SQL Server.mp4"}
INTRO, FIN = 2.4, 3.8

# (clip, desde, hasta, etiqueta, título)
SEG = [
    ("B", 9.75, 15.95, "PASO 1", "Pregunta con<br>tus palabras"),
    ("B", 16.70, 21.10, "PASO 1", "Pregunta con<br>tus palabras"),
    ("B", 21.75, 22.60, "PASO 2", "El agente consulta<br>la base de datos"),
    ("B", 26.45, 30.35, "PASO 2", "El agente consulta<br>la base de datos"),
    ("B", 40.85, 50.35, "PASO 3", "Responde con<br>cifras reales"),
    ("A", 20.55, 24.60, "PASO 4", "Ahora,<br>¡compruébalo!"),
    ("A", 37.35, 38.75, "PASO 4", "Ahora,<br>¡compruébalo!"),
    ("A", 39.45, 43.60, "RESULTADO", "Coincide en<br>SQL Server"),
]
INI, t = [], INTRO
for s in SEG:
    INI.append(round(t, 3))
    t += s[2] - s[1]
CIERRE = round(t, 3)
TOTAL = round(t + FIN, 2)


def T(i, src):
    """Segundo del clip original -> segundo del montaje."""
    return round(INI[i] + src - SEG[i][1], 3)


# Frases del docente: (segmento, desde, hasta, texto)
FRASES = [
    (0, 9.80, 10.90, "Miren que no"),
    (0, 10.90, 12.85, "estoy usando un lenguaje complejo,"),
    (0, 13.15, 15.90, "le estoy preguntando con mi propio lenguaje."),
    (1, 16.75, 18.85, "¿Cuántas ventas tenemos registradas"),
    (1, 19.30, 21.05, "y cuánto suman en dólares?"),
    (2, 21.85, 22.55, "Lo ejecuto."),
    (3, 26.50, 28.55, "Miren, me muestra el paso"),
    (3, 28.55, 30.30, "que hizo internamente."),
    (4, 40.90, 42.75, "Me dice: tenemos registradas un total"),
    (4, 42.75, 44.55, "de 2.802 ventas"),
    (4, 45.05, 46.15, "que suman"),
    (4, 46.20, 50.25, "291.822,97 dólares en el período analizado."),
    (5, 20.60, 22.10, "Si quiero comprobar esto,"),
    (5, 22.10, 24.55, "lo puedo comprobar en el SQL Server."),
    (6, 37.40, 38.70, "A ver, ejecuto…"),
    (7, 39.45, 41.00, "Y mire, sí me sale"),
    (7, 41.00, 43.55, "en SQL Server, que es la base."),
]


def run(*a):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, a)], check=True)


def recursos():
    (A / "sfx").mkdir(exist_ok=True)
    clave = ["A", "B"]
    for nombre, filtro in (("pantalla", "crop=1080:608:0:656,unsharp=5:5:0.8"),
                           ("cara", "crop=160:160:880:1048,scale=440:440:flags=lanczos,unsharp=5:5:0.7")):
        partes = []
        for i, (c, a, b, *_) in enumerate(SEG):
            f = filtro + ",fps=30,setpts=PTS-STARTPTS"
            if i == 0:
                f += f",tpad=start_duration={INTRO}:start_mode=clone"
            if i == len(SEG) - 1:
                f += f",tpad=stop_duration={FIN}:stop_mode=clone"
            partes.append(f"[{clave.index(c)}:v]trim={a}:{b},setpts=PTS-STARTPTS,{f}[v{i}]")
        g = ";".join(partes) + ";" + "".join(f"[v{i}]" for i in range(len(SEG))) + f"concat=n={len(SEG)}:v=1[v]"
        run("-i", FUENTE["A"], "-i", FUENTE["B"], "-filter_complex", g, "-map", "[v]", "-c:v", "libx264",
            "-crf", "17", "-g", "30", "-pix_fmt", "yuv420p", "-an", A / f"{nombre}.mp4")

    musica = A / "musica.wav"
    if not musica.exists():
        subprocess.run([str(R / ".venv/Scripts/python"), str(R / "kits/explicativos/musica/biblioteca.py"),
                        "pista", "tech-2", str(int(TOTAL) + 1), str(musica)], check=True)
    sfx = R / "kits/explicativos/musica/sfx"
    elegidos = {k: sorted((sfx / k).glob("*.*"))[0] for k in ("whoosh", "pop")}
    eventos = [("whoosh", INI[i] - 0.12) for i in (0, 2, 4, 5, 7)] + [("whoosh", CIERRE - 0.12)]
    eventos += [("pop", T(4, 42.9)), ("pop", T(4, 46.3)), ("pop", T(7, 41.9))]
    entradas = ["-i", FUENTE["A"], "-i", FUENTE["B"], "-i", musica]
    for k, _ in eventos:
        entradas += ["-i", elegidos[k]]
    g = []
    for i, (c, a, b, *_) in enumerate(SEG):
        d = b - a
        g.append(f"[{clave.index(c)}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,"
                 f"afade=t=in:d=0.04,afade=t=out:st={d - 0.06:.3f}:d=0.06,adelay={int(INI[i] * 1000)}:all=1[a{i}]")
    g.append("".join(f"[a{i}]" for i in range(len(SEG))) +
             f"amix=inputs={len(SEG)}:normalize=0,highpass=f=90,afftdn=nf=-28,loudnorm=I=-15:TP=-2:LRA=9,aresample=48000[voz]")
    g.append(f"[2:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{TOTAL},loudnorm=I=-30:TP=-6,aresample=48000,"
             f"afade=t=out:st={TOTAL - 1.2:.2f}:d=1.2[mus]")
    for n, (k, seg) in enumerate(eventos):
        g.append(f"[{3 + n}:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.22,adelay={int(max(seg, 0) * 1000)}:all=1[s{n}]")
    g.append("[voz][mus]" + "".join(f"[s{n}]" for n in range(len(eventos))) +
             f"amix=inputs={2 + len(eventos)}:normalize=0,apad=whole_dur={TOTAL},atrim=0:{TOTAL},"
             "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[m]")
    run(*entradas, "-filter_complex", ";".join(g), "-map", "[m]", A / "mezcla.wav")

    flyer = next(Path.home().glob("AppData/Local/Temp/claude/*/476fcd70-*/images/1.webp"), None)
    if flyer:
        Image.open(flyer).convert("RGB").crop((424, 381, 578, 537)).resize((616, 624), Image.LANCZOS).save(A / "docente.png")
    for o, n in ((R / "marca/logos/ciip/ciip-horizontal-cian-blanco.png", "ciip.png"),
                 (R / "marca/logos/cgb/cgb-horizontal-blanco.png", "cgb.png")):
        shutil.copy(o, A / n)


def html():
    plantilla = (P / "plantilla.tpl").read_text(encoding="utf-8")
    datos = dict(
        total=TOTAL, intro=INTRO, cierre=CIERRE,
        seg=[dict(t=INI[i], etiqueta=s[3], titulo=s[4]) for i, s in enumerate(SEG)],
        frases=[dict(a=T(i, a), b=T(i, b), x=x) for i, a, b, x in FRASES],
        # cámara: [segundo, duración, cx, cy, ancho visible] en píxeles de la pantalla grabada
        camara=[
            [0, 0, 440, 300, 760], [T(0, 12.9), 1.6, 330, 250, 470],
            [INI[1], 0.6, 300, 235, 420], [INI[2], 0.4, 215, 225, 330],
            [INI[3], 0.5, 330, 325, 500], [T(3, 28.6), 1.2, 300, 320, 420],
            [INI[4], 0.6, 430, 350, 660], [T(4, 42.7), 0.7, 350, 350, 500], [T(4, 46.1), 0.8, 470, 350, 520],
            [INI[5], 0.0, 440, 330, 720], [T(5, 21.6), 1.0, 340, 405, 470],
            [INI[6], 0.0, 540, 270, 660], [T(6, 37.9), 0.8, 540, 200, 600],
            [INI[7], 0.6, 500, 265, 660], [T(7, 40.9), 1.0, 410, 310, 390],
        ],
        # resaltes: [desde, hasta, x, y, ancho, alto]
        resaltes=[
            [T(0, 13.3), INI[2], 123, 198, 318, 23],
            [INI[2], INI[3], 85, 174, 25, 25],
            [T(3, 27.4), INI[4], 114, 280, 268, 62],
            [T(4, 40.9), T(4, 42.7), 115, 367, 360, 19],
            [T(4, 42.75), T(4, 46.0), 210, 367, 190, 19],
            [T(4, 46.1), INI[5], 340, 367, 250, 19],
            [T(5, 21.6), INI[6], 114, 368, 412, 80],
            [T(6, 37.6), INI[7], 263, 46, 552, 112],
            [T(7, 41.0), CIERRE, 262, 309, 165, 24],
        ],
        datos=[
            [T(4, 42.9), INI[5], "d1"], [T(4, 46.3), INI[5], "d2"], [T(7, 41.9), CIERRE, "d3"],
        ],
    )
    (P / "index.html").write_text(plantilla.replace("__TOTAL__", str(TOTAL)).replace("__DATOS__", json.dumps(datos, ensure_ascii=False)), encoding="utf-8")


if __name__ == "__main__":
    if "html" not in sys.argv:
        recursos()
    html()
    print("total", TOTAL, "cierre", CIERRE, "inicios", INI)
