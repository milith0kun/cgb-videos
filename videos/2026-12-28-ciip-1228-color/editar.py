"""Color por tramos, nitidez, logo CIIP LATAM y cierre.

Uso: python editar.py <video-original> <salida.mp4>   (desde la raíz de VideosCGB o cualquier carpeta)
"""
import json
import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
LOGOS = RAIZ / "marca" / "logos" / "ciip"
FPS = 30
CIERRE = 2.6      # segundos de la placa final
FUNDIDO = 0.4

# (cuadro inicial, cuadro final, ganancia RGB, gamma, brillo)
TRAMOS = [
    (0, 381, (0.978, 1.035, 1.040), 1.06, 0.000),    # escritorio de lado
    (381, 559, (1.022, 1.062, 1.066), 1.00, 0.004),  # silla con guirnalda
    (559, 799, (0.968, 0.972, 0.968), 0.88, -0.006), # pasillo (estaba sobreexpuesto)
    (799, 1168, (0.990, 1.068, 1.072), 1.09, 0.004), # escritorio de frente (oscuro y rosado)
    (1168, None, (0.970, 1.000, 1.030), 1.02, 0.000),# giro final (muy cálido)
]


def filtro(total: float) -> str:
    partes = [f"[0:v]split={len(TRAMOS)}" + "".join(f"[i{n}]" for n in range(len(TRAMOS)))]
    for n, (a, b, (r, g, bl), gamma, brillo) in enumerate(TRAMOS):
        fin = f":end_frame={b}" if b else ""
        partes.append(
            f"[i{n}]trim=start_frame={a}{fin},setpts=PTS-STARTPTS,format=gbrp,"
            f"colorchannelmixer=rr={r}:gg={g}:bb={bl},format=yuv444p,"
            f"eq=gamma={gamma}:brightness={brillo}[t{n}]"
        )
    partes.append(
        "".join(f"[t{n}]" for n in range(len(TRAMOS))) + f"concat=n={len(TRAMOS)}:v=1:a=0,"
        # limpieza, contraste suave, sombras hacia el navy de marca y viveza moderada
        "hqdn3d=1.6:1.4:4:4,"
        "curves=master='0/0 0.10/0.094 0.25/0.245 0.55/0.578 0.80/0.838 1/1',"
        "format=gbrp,colorbalance=rs=-0.018:bs=0.030:bm=0.006,vibrance=intensity=0.14,format=yuv444p,"
        "unsharp=5:5:0.65:5:5:0.0,"
        f"tpad=stop_mode=clone:stop_duration={FUNDIDO},fps={FPS},settb=AVTB,format=yuv420p[base]"
    )
    # halo blanco suave: el texto navy se lee también sobre la puerta y la cortina
    partes.append("[1:v]scale=390:-1:flags=lanczos,format=rgba,pad=450:ih+60:30:30:color=black@0,split[m0][m1]")
    partes.append("[m1]lutrgb=r=255:g=255:b=255,gblur=sigma=11,colorchannelmixer=aa=2[halo]")
    partes.append("[halo][m0]overlay=format=auto,format=rgba[marca]")
    partes.append("[base][marca]overlay=x=W-w-10:y=70:format=auto,format=yuv420p,settb=AVTB[conlogo]")
    partes.append("[3:v]scale=760:-1:flags=lanczos,format=rgba[logofin]")
    partes.append("[2:v][logofin]overlay=x=(W-w)/2:y=(H-h)/2-60:format=auto,fps=30,format=yuv420p,settb=AVTB[placa]")
    partes.append(f"[conlogo][placa]xfade=transition=fade:duration={FUNDIDO}:offset={total}[v]")
    return ";".join(partes)


def medir(origen: str, cadena: str) -> dict:
    sal = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", origen, "-vn", "-af",
         cadena + ",loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
        capture_output=True, text=True, encoding="utf-8", errors="replace", check=True,
    ).stderr
    return json.loads(re.findall(r"\{[^{}]+\}", sal)[-1])


def main() -> None:
    origen, salida = sys.argv[1], Path(sys.argv[2])
    if salida.exists():
        sys.exit(f"Ya existe {salida}: usa otra versión.")
    salida.parent.mkdir(parents=True, exist_ok=True)
    total = float(subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", origen],
        capture_output=True, text=True, check=True,
    ).stdout)
    # el original llega saturado (-8 LUFS, +1,5 dBFS)
    previa = "adeclip,highpass=f=70"
    m = medir(origen, previa)
    audio = (
        f"[0:a]{previa},loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:"
        f"measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
        f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,"
        f"aresample=48000,apad=whole_dur={total + CIERRE:.3f}[a]"
    )
    subprocess.run([
        "ffmpeg", "-v", "error", "-i", origen,
        "-i", str(LOGOS / "ciip-horizontal-color.png"),
        "-f", "lavfi", "-i", f"color=c=0x092A60:s=1080x1920:r={FPS}:d={CIERRE}",
        "-i", str(LOGOS / "ciip-vertical-cian-blanco.png"),
        "-filter_complex", filtro(total) + ";" + audio,
        "-map", "[v]", "-map", "[a]",
        "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-profile:v", "high", "-pix_fmt", "yuv420p",
        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(salida),
    ], check=True)


if __name__ == "__main__":
    main()
