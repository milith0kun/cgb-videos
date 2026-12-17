"""Prepara los medios de la v2: video base sin audio, voz limpia, música con ducking y efectos.

Salida en videos/2026-12-16-ciip-anuncio-v2/assets/. No toca los originales.
"""
import subprocess
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
V = RAIZ / "videos" / "2026-12-16-ciip-anuncio-v2" / "assets"
ENT = RAIZ / "entrada" / "VID_20261216_122819.mp4"
SFX = RAIZ / "kits" / "explicativos" / "musica" / "sfx"
TRAMOS = [(0.85, 9.80), (11.20, 23.55)]
DUR = sum(b - a for a, b in TRAMOS)  # 21.30
FADE_OUT = DUR + 3.5


def ff(*args):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, args)], check=True)


# 1) Video base 1080x1920 yuv420p, sin audio, con fotograma clave cada segundo
vt = "".join(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];" for i, (a, b) in enumerate(TRAMOS))
fv = (vt + "[v0][v1]concat=n=2:v=1:a=0,scale=1080:1920:flags=lanczos,fps=30,"
      "colorbalance=rs=-0.035:gs=-0.005:bs=0.035:rm=-0.02:bm=0.02,"
      "eq=contrast=1.06:saturation=1.04:gamma=0.98,format=yuv420p[vout]")
ff("-i", ENT, "-filter_complex", fv, "-map", "[vout]", "-an", "-c:v", "libx264", "-profile:v", "high",
   "-pix_fmt", "yuv420p", "-crf", "14", "-preset", "slow", "-g", "30", "-keyint_min", "30",
   "-movflags", "+faststart", V / "base.mp4")

# 2) Voz limpia (-14 LUFS), mismos cortes
at = "".join(
    f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={b - a - 0.03:.3f}:d=0.03[a{i}];"
    for i, (a, b) in enumerate(TRAMOS))
fa = at + "[a0][a1]concat=n=2:v=0:a=1,highpass=f=80,afftdn=nr=10:nf=-45,loudnorm=I=-14:TP=-1.5:LRA=9[aout]"
ff("-i", ENT, "-filter_complex", fa, "-map", "[aout]", "-ar", "48000", "-ac", "2", V / "audio" / "voz.wav")

# 3) Música: baja con la voz (sidechain) y sube en el cierre; fundido final
fm = (
    f"[0:a]volume=0.33,atrim=0:{FADE_OUT},asetpts=PTS-STARTPTS[m];"
    "[1:a]apad=whole_dur=" + f"{FADE_OUT}" + "[v];"
    "[m][v]sidechaincompress=threshold=0.015:ratio=9:attack=15:release=450:makeup=1[d];"
    f"[d]afade=t=in:d=0.6,afade=t=out:st={FADE_OUT - 1.2:.2f}:d=1.2[out]"
)
ff("-i", V / "audio" / "musica-cruda.wav", "-i", V / "audio" / "voz.wav", "-filter_complex", fm,
   "-map", "[out]", "-ar", "48000", "-ac", "2", V / "audio" / "musica.wav")

# 4) Efectos sutiles en una sola pista (tiempos en el video editado) ---------------
EVENTOS = [  # (segundos, archivo, ganancia dB)
    (0.45, "swoosh/swoosh-texto-1.wav", -14),   # tercio inferior
    (5.15, "pop/pop-3.wav", -15),               # oportunidades de inversión
    (8.95, "whoosh/whoosh-corto-1.wav", -13),   # corte
    (10.23, "swoosh/swoosh-texto-2.wav", -14),  # bolsa de valores
    (11.19, "pop/pop-1.wav", -15),              # trading
    (11.67, "pop/pop-2.wav", -16),              # Python
    (12.15, "pop/pop-4.wav", -16),              # TradingView
    (12.79, "pop/pop-5.wav", -16),              # MetaTrader 5
    (13.70, "pop/pop-6.wav", -16),              # Excel
    (14.26, "pop/pop-burbuja.wav", -16),        # IA
    (17.40, "dinero/contador-rafaga.wav", -15), # 50 %
    (18.12, "feedback/correcto-1.wav", -15),    # sello
    (19.94, "click/click-mecanico.wav", -14),   # matricúlate ya
    (21.05, "whoosh/whoosh-largo-1.wav", -12),  # transición al cierre
    (21.75, "notificacion/ding-doble.wav", -14),# cierre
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
