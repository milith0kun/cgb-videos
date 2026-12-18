"""Masteriza el audio de un MP4 a −14 LUFS (pico −1 dBTP) con loudnorm en dos pasadas.

    npm run master -- videos/<id>/renders/<id>.mp4      → <id>-final.mp4 al lado

El video en yuv420p se copia sin recomprimir; otro formato se convierte. El audio se rehace (AAC 256k, 48 kHz).
"""
import json
import re
import subprocess
import sys
from pathlib import Path

OBJ = {"I": -14.0, "TP": -1.0, "LRA": 11.0}


def opciones_video(ent: Path) -> list[str]:
    """Copia el video si ya es yuv420p; si no (p. ej. yuvj420p del kit explicativo), lo convierte."""
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=pix_fmt",
                        "-of", "csv=p=0", str(ent)], capture_output=True, text=True, check=True)
    if r.stdout.strip() == "yuv420p":
        return ["-c:v", "copy"]
    return ["-vf", "scale=in_range=auto:out_range=tv,format=yuv420p", "-c:v", "libx264", "-profile:v", "high",
            "-crf", "16", "-preset", "slow", "-color_range", "tv"]


def main() -> None:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    ent = Path(sys.argv[1])
    sal = Path(sys.argv[2]) if len(sys.argv) > 2 else ent.with_name(ent.stem + "-final.mp4")
    filtro = f"loudnorm=I={OBJ['I']}:TP={OBJ['TP']}:LRA={OBJ['LRA']}"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(ent), "-vn", "-af", filtro + ":print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    m = json.loads(re.findall(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr)[-1])
    filtro2 = (f"{filtro}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
               f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(ent), "-map", "0:v", "-map", "0:a", *opciones_video(ent),
                    "-af", filtro2, "-ar", "48000", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", str(sal)], check=True)
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(sal), "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    i = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)[-1]
    tp = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r.stderr)[-1]
    print(f"✓ {sal}  ·  antes {float(m['input_i']):.1f} LUFS → ahora {i} LUFS · pico {tp} dBTP")


if __name__ == "__main__":
    main()
