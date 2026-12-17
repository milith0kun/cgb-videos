"""Prepara los medios de la reel: video base sin audio, voz limpia, música con ducking y efectos.

Salida en videos/2026-12-16-reel-viral-ciip/assets/. No toca los originales.
"""
import subprocess
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
V = RAIZ / "videos" / "2026-12-16-reel-viral-ciip" / "assets"
ENT = RAIZ / "entrada" / "VID_20261216_122819.mp4"
SFX = RAIZ / "kits" / "explicativos" / "musica" / "sfx"
TRAMOS = [(0.85, 9.80), (11.20, 23.55)]
DUR = sum(b - a for a, b in TRAMOS)  # 21.30
HOLD = 1.0          # congelado final para "Matricúlate ya"
TOT = DUR + HOLD + 2.7  # 25.0 s con el cierre
FADE_OUT = TOT


def ff(*args):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, args)], check=True)


# 1) Video base 1080x1920 yuv420p, sin audio, con fotograma clave cada segundo
vt = "".join(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];" for i, (a, b) in enumerate(TRAMOS))
fv = (vt + "[v0][v1]concat=n=2:v=1:a=0,scale=1080:1920:flags=lanczos,fps=30,"
      "colorbalance=rs=-0.035:gs=-0.005:bs=0.035:rm=-0.02:bm=0.02,"
      "eq=contrast=1.06:saturation=1.04:gamma=0.98,tpad=stop_mode=clone:stop_duration=1.0,format=yuv420p[vout]")
ff("-i", ENT, "-filter_complex", fv, "-map", "[vout]", "-an", "-c:v", "libx264", "-profile:v", "high",
   "-pix_fmt", "yuv420p", "-crf", "14", "-preset", "slow", "-g", "30", "-keyint_min", "30",
   "-movflags", "+faststart", V / "base.mp4")

# 2) Voz limpia (-14 LUFS), mismos cortes
at = "".join(
    f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={b - a - 0.03:.3f}:d=0.03[a{i}];"
    for i, (a, b) in enumerate(TRAMOS))
fa = at + "[a0][a1]concat=n=2:v=0:a=1,highpass=f=80,afftdn=nr=10:nf=-45,loudnorm=I=-14:TP=-1.5:LRA=9,apad=pad_dur=1.0[aout]"
ff("-i", ENT, "-filter_complex", fa, "-map", "[aout]", "-ar", "48000", "-ac", "2", V / "audio" / "voz.wav")

# 3) Música: baja con la voz (sidechain) y sube en el cierre; fundido final
fm = (
    f"[0:a]volume=0.33,atrim=0:{FADE_OUT},asetpts=PTS-STARTPTS[m];"
    "[1:a]apad=whole_dur=" + f"{FADE_OUT}" + "[v];"
    "[m][v]sidechaincompress=threshold=0.015:ratio=9:attack=15:release=450:makeup=1[d];"
    f"[d]afade=t=in:d=0.6,afade=t=out:st={FADE_OUT - 1.5:.2f}:d=1.2[out]"
)
ff("-i", V / "audio" / "musica-cruda.wav", "-i", V / "audio" / "voz.wav", "-filter_complex", fm,
   "-map", "[out]", "-ar", "48000", "-ac", "2", V / "audio" / "musica.wav")

# 4) Efectos sutiles en una sola pista (tiempos en el video editado) ---------------
EVENTOS = [  # (segundos, archivo, ganancia dB)  -- tiempos del reel (= voz + 0)
    (0.12, "whoosh/whoosh-corto-1.wav", -12),    # entrada del gancho
    (0.28, "pop/pop-3.wav", -13),                # el 5
    (2.0, "whoosh/whoosh-corto-2.wav", -15),     # fuera gancho
    (5.15, "pop/pop-1.wav", -13),                # OPORTUNIDADES
    (6.75, "whoosh/whoosh-medio-1.wav", -11),    # mosaico a la web
    (6.95, "click/tick-2.wav", -14),             # glitch
    (8.95, "pop/pop-doble.wav", -13),            # corte: desde cero
    (10.23, "pop/pop-2.wav", -13),               # bolsa de valores
    (11.1, "pop/pop-4.wav", -13),                # trading
    (11.67, "pop/pop-5.wav", -14),               # Python
    (12.15, "pop/pop-6.wav", -14),               # TradingView
    (12.79, "pop/pop-1.wav", -14),               # MetaTrader 5
    (13.70, "pop/pop-2.wav", -14),               # Excel
    (14.26, "pop/pop-burbuja.wav", -14),         # IA
    (15.5, "whoosh/whoosh-corto-3.wav", -13),    # alumno CIIP
    (17.4, "dinero/contador-rafaga.wav", -13),   # 50 %
    (18.12, "dinero/caja-registradora.wav", -10),# beneficio principal
    (19.94, "notificacion/ding-doble.wav", -13), # matricúlate ya
    (22.3, "whoosh/whoosh-largo-1.wav", -12),    # al cierre
    (22.75, "pop/pop-3.wav", -14),               # comparte
    (23.45, "pop/pop-2.wav", -14),               # para ayudar a más
    (24.0, "notificacion/ding-1.wav", -14),      # GENTE
]
ins, fx = [], []
for i, (t, f, db) in enumerate(EVENTOS):
    ins += ["-i", SFX / f]
    ms = int(t * 1000)
    fx.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={db}dB,adelay={ms}|{ms}[s{i}]")
mezcla = "".join(f"[s{i}]" for i in range(len(EVENTOS))) + f"amix=inputs={len(EVENTOS)}:normalize=0,apad=whole_dur={FADE_OUT},atrim=0:{FADE_OUT}[out]"
ff(*ins, "-filter_complex", ";".join(fx) + ";" + mezcla, "-map", "[out]", "-ar", "48000", "-ac", "2",
   V / "audio" / "efectos.wav")
print("OK", DUR)
