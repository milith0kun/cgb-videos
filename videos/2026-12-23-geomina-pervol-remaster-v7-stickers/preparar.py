"""Stickers sueltos desde la lámina PNG del usuario y fondo minero con transiciones (assets/fondo.mp4)."""
import subprocess
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as nd
D = 'C:/Users/User/Downloads/'
im = Image.open(D + 'Iconos tecnológicos de voladura y minería.png').convert('RGBA'); a = np.array(im)
def separa(y0, y1, nombres):
    m = a[y0:y1, :, 3] > 90
    lab, n = nd.label(nd.binary_erosion(m, iterations=7))
    cajas = sorted([(s[1].start, s[1].stop, i + 1) for i, s in enumerate(nd.find_objects(lab)) if (lab[s] == i + 1).sum() > 15000])
    assert len(cajas) == len(nombres), cajas
    dueños = np.zeros_like(lab); ids = [c[2] for c in cajas]
    d = np.stack([nd.distance_transform_edt(lab != i) for i in ids]); cerca = d.argmin(0)
    for k, nom in enumerate(nombres):
        t = a[y0:y1].copy(); t[cerca != k, 3] = 0
        ys, xs = np.where(t[..., 3] > 24); t = t[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
        i = Image.fromarray(t); i = i.resize((i.width * 2, i.height * 2), Image.LANCZOS); i.save(f'assets/stickers/{nom}.png'); print(nom, i.size)
separa(0, 402, ['hey', 'cierre', 'cupos', 'mallas', 'simulacion', 'vibraciones', 'costos', 'beneficio'])
separa(402, 724, ['jk', 'deswik', 'ugdb', 'shotplus', 'powerbi', 'python'])

H, FIN = .6, 48.25
A, B, C, E = '3e97d380', '06e96b30', '040218f9', '304dd4e3'
# (inicio en segundos de voz, clip, segundo inicial, segundos útiles, transición de entrada)
T = [(-H, A, 0, 3.4, ''), (2.32, B, .2, 2.6, 'zoomin'), (3.18, B, 5.15, 1.75, 'fadewhite'), (4.8, A, 4, 3, 'smoothup'),
     (6.75, B, 13.1, 1.8, 'circleopen'), (7.8, E, 21.1, 3.8, 'smoothleft'), (10.3, E, 15.1, 2.2, 'diagtl'), (12.05, B, 3.1, 1.8, 'zoomin'),
     (14.1, E, 5.1, 2.4, 'fadewhite'), (15.65, A, 7, 2.9, 'smoothup'), (16.8, B, 13.1, 1.8, 'circleclose'), (17.45, B, 8.1, 1.8, 'smoothright'),
     (19.05, C, 6.1, 1.8, 'radial'), (20.45, B, 11.1, 1.8, 'zoomin'), (22.45, E, 17.2, 2.7, 'diagbr'), (25.4, B, 10.1, .8, 'zoomin'),
     (26.65, C, 8.1, 1.8, 'smoothleft'), (27.62, C, 14.1, .8, 'smoothleft'), (28.27, C, 10.1, 1.8, 'smoothleft'), (29.08, C, 6.1, 1.8, 'smoothright'),
     (29.88, C, 4.1, 1.8, 'smoothright'), (32.25, B, .1, 2.8, 'circleopen'), (34.02, B, 13.2, 1.7, 'zoomin'), (36.5, E, 22, 2.9, 'smoothup'),
     (38.85, E, 15.1, 4.5, 'diagtl'), (41.2, B, 3.1, 1.8, 'zoomin'), (43.2, A, 1, 4, 'circleopen'), (44.95, E, 5.1, 2.6, 'fadewhite'), (46.0, A, 5, 4.8, 'smoothup')]
X = .3
def ff(*x): subprocess.run(['ffmpeg', '-v', 'error', '-y', *x], check=True)
ent, fc, prev = [], '', '[0:v]'
for i, (n, c, ss, util, tr) in enumerate(T):
    sig = T[i + 1][0] if i + 1 < len(T) else FIN + .2
    fr = round((sig - n + (X if i else X / 2) + .1) * 30); base = f'assets/tmp/b{i}.mp4'
    ff('-ss', str(ss), '-t', str(util), '-i', f'{D}gemini_generated_video_{c}.mp4', '-filter_complex',
       '[0:v]fps=30,scale=1080:1920:flags=lanczos,gblur=sigma=1.8,eq=contrast=1.06:saturation=1.12:gamma=1.08,colorbalance=rs=-.05:bs=.07:gs=.02:rh=.03,setsar=1,split[x][y];[y]reverse[r];[x][r]concat=n=2:v=1',
       '-an', '-c:v', 'libx264', '-crf', '15', '-pix_fmt', 'yuv420p', base)
    ff('-stream_loop', '-1', '-i', base, '-frames:v', str(fr), '-vf', 'setpts=N/30/TB', '-r', '30', '-c:v', 'libx264', '-crf', '15', '-pix_fmt', 'yuv420p', f'assets/tmp/s{i}.mp4')
    ent += ['-i', f'assets/tmp/s{i}.mp4']
    if i:
        fc += f'{prev}[{i}:v]xfade=transition={tr}:duration={X}:offset={n + H - X / 2:.3f}[v{i}];'; prev = f'[v{i}]'
ff(*ent, '-filter_complex', fc[:-1], '-map', prev, '-t', str(H + FIN), '-c:v', 'libx264', '-crf', '16', '-g', '30', '-pix_fmt', 'yuv420p', 'assets/fondo.mp4')
