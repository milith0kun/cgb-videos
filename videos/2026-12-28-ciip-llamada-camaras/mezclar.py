"""Monta la v2: mismo video de la v1, con narradora y voz de mujer en la primera parte.

Uso: python mezclar.py <original.mp4>
"""
import subprocess
import sys
from pathlib import Path

import numpy as np

P = Path(__file__).resolve().parent
SR, EXTRA = 48000, 1.80  # pausa sobre su mirada para la revelacion
TOTAL = 44.90 + EXTRA
SRC = sys.argv[1]
V1 = Path(sys.argv[2])
V2 = Path(sys.argv[3])


def leer(ruta, af="anull"):
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", str(ruta), "-vn", "-af", af, "-ac", "2", "-ar", str(SR),
                        "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(b, np.float32).reshape(-1, 2).copy()


def nivel(x):
    """RMS de los tramos con sonido (bloques de 50 ms)."""
    n = len(x) // 2400
    r = np.sqrt((x[:n * 2400].reshape(n, -1) ** 2).mean(1))
    return float(np.sqrt((r[r > r.max() * 0.12] ** 2).mean()))


def recorta(x):
    """Quita el silencio inicial y final de una toma generada."""
    a = np.abs(x).max(1)
    i = np.nonzero(a > a.max() * 0.02)[0]
    return x[max(i[0] - 960, 0):i[-1] + 2400]


def mas_rapido(ruta, x, factor):
    if factor <= 1.001:
        return x
    return recorta(leer(ruta, f"atempo={factor:.3f}"))


def pon(base, x, t, ganancia=1.0):
    i = int(t * SR)
    x = x[:len(base) - i] * ganancia
    f = min(480, len(x) // 2)
    x[:f] *= np.linspace(0, 1, f)[:, None]
    x[-f:] *= np.linspace(1, 0, f)[:, None]
    base[i:i + len(x)] += x


def tramo(x, a, b):
    return x[int(a * SR):int(b * SR)].copy()


# Parte de la pared: el mismo tratamiento de la v1
pared = leer(SRC, "adeclip,highpass=f=75,acompressor=threshold=-16dB:ratio=2.2:attack=8:release=160,"
                  "loudnorm=I=-14:TP=-1.5:LRA=9")
crudo = leer(SRC, "highpass=f=160,highpass=f=160")  # sin el zumbido grave
ref = nivel(tramo(pared, 17.2, 41.8))

mezcla = np.zeros((int(TOTAL * SR), 2), np.float32)
pon(mezcla, tramo(pared, 16.30, 42.94), 16.30 + EXTRA)

# Sonidos de la escena: timbre suave bajo la narradora y reacciones de ella
timbre = tramo(crudo, 0.0, 4.6)
pon(mezcla, timbre, 0.0, ref * 0.28 / nivel(timbre))
for a, b in ((4.75, 6.20), (9.52, 10.68)):
    voz_ella = tramo(crudo, a, b)
    pon(mezcla, voz_ella, a, ref * 0.75 / nivel(voz_ella))

mama = leer(P / "audio" / "mama.mp3")
pon(mezcla, mama, 6.25, ref / nivel(mama))

rutas = [P / "audio" / f"narradora-{i}.mp3" for i in range(1, 5)]
tomas = [recorta(leer(r)) for r in rutas]
# Las frases 2 a 4 van entre la reaccion (10,7 s) y la explicacion (17,15 s)
hueco = 17.12 + EXTRA - 10.75 - 0.30
factor = max(1.0, sum(len(t) for t in tomas[1:]) / SR / hueco)
tomas[1:] = [mas_rapido(r, t, factor) for r, t in zip(rutas[1:], tomas[1:])]
inicios = [0.70, 10.75]
inicios.append(inicios[1] + len(tomas[1]) / SR + 0.14)
inicios.append(inicios[2] + len(tomas[2]) / SR + 0.14)
for t, x in zip(inicios, tomas):
    pon(mezcla, x, t, ref / nivel(x))
    print(f"narradora {t:.2f} - {t + len(x) / SR:.2f} s")
print(f"velocidad frases 2-4: {factor:.3f}")

VIDEO = (
    "[0:v]split=3[a][b][c];"
    "[a]trim=end_frame=489,setpts=PTS-STARTPTS[ini];"
    f"[b]trim=start_frame=488:end_frame=489,scale=2160:3840:flags=lanczos,loop={round(EXTRA*30)-1}:1:0,"
    f"zoompan=z='1+0.14*(1-pow(1-on/{round(EXTRA*30)},3))':x='iw/2-iw/zoom/2':y='ih*0.38-ih*0.38/zoom':d=1:s=1080x1920:fps=30,"
    "setpts=N/30/TB,setsar=1[pausa];"
    "[c]trim=start_frame=489,setpts=PTS-STARTPTS[fin];"
    "[ini][pausa][fin]concat=n=3:v=1:a=0,format=yuv420p[v]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(V1), "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                "-filter_complex", VIDEO, "-map", "[v]", "-map", "1:a", "-c:v", "libx264", "-preset", "veryfast",
                "-crf", "15", "-profile:v", "high", "-af", "alimiter=limit=0.82:level=false",
                "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL), "-movflags", "+faststart", str(V2)],
               input=mezcla.tobytes(), check=True)
print("listo", V2.name)
