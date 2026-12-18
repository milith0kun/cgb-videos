"""Recorta a la persona de un video (fondo transparente) para componerla a un lado del contenido.

    npm run recortar -- videos/<id>/assets/presentador.mp4 videos/<id>/assets/presentador-alpha.webm

Usa `hyperframes remove-background` (modelo local u2net_human_seg, ~6 fotogramas/s en CPU) y afina el borde
(erosión de 1 px y desenfoque ligero) para quitar el halo claro que deja una pared clara. No usa servicios de pago.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def main() -> None:
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    entrada, salida = Path(sys.argv[1]), Path(sys.argv[2])
    if not entrada.is_file():
        sys.exit(f"No existe: {entrada}")
    with tempfile.TemporaryDirectory() as tmp:
        crudo = Path(tmp) / "crudo.webm"
        subprocess.run(["npx", "hyperframes", "remove-background", str(entrada), "-o", str(crudo), "--quality", "best"],
                       cwd=RAIZ, check=True, shell=True)
        filtro = "[0:v]format=rgba,split[a][b];[a]alphaextract,erosion,gblur=sigma=0.9[m];[b]format=yuv420p[c];[c][m]alphamerge"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-c:v", "libvpx-vp9", "-i", str(crudo), "-filter_complex", filtro,
                        "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-auto-alt-ref", "0", "-b:v", "0", "-crf", "18", "-an",
                        str(salida)], check=True)
    print(f"✓ {salida}")


if __name__ == "__main__":
    main()
