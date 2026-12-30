"""Recorta los logos de la referencia y arma el fondo limpio sincronizado (assets/fondo.mp4)."""
import subprocess
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as nd

D = 'C:/Users/User/Downloads/'
REF = D + 'Gemini_Generated_Image_2858a4a389244513.jpeg'
# recortes medidos sobre la referencia a 2576 px de ancho (el archivo mide 2688)
LOGOS = {'jk': (200, 360, 800, 585), 'deswik': (985, 385, 1600, 560), 'ugdb': (1755, 405, 2390, 535),
         'shotplus': (395, 862, 605, 1070), 'powerbi-ref': (1195, 862, 1385, 1070), 'python-ref': (1970, 862, 2190, 1060)}
LOGOS = {n: tuple(round(v * 2688 / 2576) for v in c) for n, c in LOGOS.items()}
ref = Image.open(REF).convert('RGB')
for n, c in LOGOS.items():
    a = np.asarray(ref.crop(c), np.float32)
    borde = np.concatenate([a[:4].reshape(-1, 3), a[-4:].reshape(-1, 3), a[:, :4].reshape(-1, 3), a[:, -4:].reshape(-1, 3)])
    fondo = np.median(borde, 0)
    d = np.sqrt(((a - fondo) ** 2).sum(2))
    al = np.clip((d - 22) / 34, 0, 1)
    marcas, k = nd.label(al > 0.5)                                  # fuera motas sueltas
    tam = np.bincount(marcas.ravel())
    al *= nd.binary_dilation((tam[marcas] > 25) & (marcas > 0), iterations=2)
    rgb = np.clip((a - fondo * (1 - al[..., None])) / np.maximum(al[..., None], 0.05), 0, 255)
    im = Image.fromarray(np.dstack([rgb, al * 255]).astype(np.uint8), 'RGBA')
    im.crop(im.getbbox()).save(f'assets/logos/{n}.png')

# (desde, hasta, clip, segundo inicial, segundos útiles)
T = [(0.0, 7.0, '3e97d380', 0.0, 7.0), (7.0, 9.2, '06e96b30', 13.0, 1.9), (9.2, 12.9, '06e96b30', 5.0, 2.9),
     (12.9, 16.7, '304dd4e3', 0.0, 2.9), (16.7, 18.0, '06e96b30', 3.0, 1.9), (18.0, 19.15, '3e97d380', 7.0, 2.9),
     (19.15, 20.15, '06e96b30', 13.0, 1.9), (20.15, 21.6, '06e96b30', 8.0, 1.9), (21.6, 24.75, '304dd4e3', 15.1, 5.8),
     (24.75, 27.6, '040218f9', 8.0, 1.9), (27.6, 31.2, '040218f9', 10.0, 4.9), (31.2, 34.3, '040218f9', 4.0, 3.8),
     (34.3, 40.5, '06e96b30', 13.0, 1.95), (40.5, 45.4, '304dd4e3', 21.0, 3.9), (45.4, 48.65, '3e97d380', 4.0, 5.9),
     (48.65, 50.35, '304dd4e3', 13.0, 1.9)]
tmp = Path('assets/tmp'); tmp.mkdir(exist_ok=True)
def ff(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
lista = []
for i, (a, b, clip, ss, util) in enumerate(T):
    base = tmp / f'b{i}.mp4'
    ff('-ss', str(ss), '-t', str(util), '-i', f'{D}gemini_generated_video_{clip}.mp4', '-filter_complex',
       '[0:v]fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,gblur=sigma=1.6,'
       'eq=brightness=-0.07:contrast=1.08:saturation=0.9,colorbalance=rs=.06:rm=.04:bs=-.07:bm=-.04,setsar=1,split[x][y];[y]reverse[r];[x][r]concat=n=2:v=1',
       '-an', '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', str(base))
    ff('-stream_loop', '-1', '-i', str(base), '-frames:v', str(round(b * 30) - round(a * 30)), '-c:v', 'libx264', '-crf', '17',
       '-pix_fmt', 'yuv420p', '-g', '30', str(tmp / f's{i:02d}.mp4'))
    lista.append(f"file 's{i:02d}.mp4'")
(tmp / 'lista.txt').write_text('\n'.join(lista), encoding='utf-8')
ff('-f', 'concat', '-safe', '0', '-i', str(tmp / 'lista.txt'), '-c', 'copy', 'assets/fondo.mp4')
print('cortes', [t[0] for t in T[1:]])
