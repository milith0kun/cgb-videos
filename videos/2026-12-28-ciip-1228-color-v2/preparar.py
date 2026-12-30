"""Fondo con el color ya corregido (sin logo ni placa) y arreglos del renderizador de íconos."""
import subprocess, sys
from pathlib import Path
sys.path.insert(0, '../2026-12-28-ciip-1228-color')
import editar
ORIGEN = sys.argv[1]
partes = editar.filtro(40.471995).split(';')[:7]
assert partes[-1].endswith('[base]')
cadena = ';'.join(partes).replace('tpad=stop_mode=clone:stop_duration=0.4,', '')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', ORIGEN, '-filter_complex', cadena, '-map', '[base]', '-an',
                '-c:v', 'libx264', '-preset', 'fast', '-crf', '15', '-g', '30', '-pix_fmt', 'yuv420p',
                '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', 'assets/fondo.mp4'], check=True)
print('fondo listo')
