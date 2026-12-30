"""Arma assets/mina.mp4 (48,3 s): tomas de mina en movimiento sincronizadas con lo que se dice."""
import subprocess
from pathlib import Path

ORIGEN = 'C:/Users/User/Downloads/gemini_generated_video_304dd4e3.mp4'
TOMAS = {'perforadora': (0.05, 2.45), 'voladura': (5.05, 7.45), 'tunel': (13.05, 15.10), 'tajo': (21.05, 24.85)}
# (desde, hasta, toma)
GUION = [(0.0, 3.2, 'perforadora'), (3.2, 4.8, 'voladura'), (4.8, 10.7, 'tajo'), (10.7, 12.4, 'tunel'),
         (12.4, 14.0, 'perforadora'), (14.0, 15.8, 'voladura'), (15.8, 17.0, 'tajo'), (17.0, 19.1, 'tunel'),
         (19.1, 23.4, 'perforadora'), (23.4, 28.2, 'tajo'), (28.2, 32.4, 'tunel'), (32.4, 39.0, 'perforadora'),
         (39.0, 45.0, 'tajo'), (45.0, 46.7, 'voladura'), (46.7, 48.3333, 'perforadora')]


def ff(*a):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)


def armar():
    tmp = Path('assets/tmp-fondo')
    tmp.mkdir(exist_ok=True)
    for nombre, (a, b) in TOMAS.items():
        # Ida y vuelta: permite alargar la toma sin saltos.
        ff('-ss', str(a), '-t', str(b - a), '-i', ORIGEN, '-filter_complex',
           '[0:v]fps=30,scale=1080:1920:flags=lanczos,gblur=sigma=1.4,setsar=1,split[x][y];[y]reverse[r];[x][r]concat=n=2:v=1',
           '-an', '-c:v', 'libx264', '-crf', '15', '-pix_fmt', 'yuv420p', str(tmp / f'{nombre}.mp4'))
    lista = []
    for i, (a, b, nombre) in enumerate(GUION):
        n = round(b * 30) - round(a * 30)
        ff('-stream_loop', '-1', '-i', str(tmp / f'{nombre}.mp4'), '-frames:v', str(n),
           '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', '-g', '30', str(tmp / f's{i:02d}.mp4'))
        lista.append(f"file 's{i:02d}.mp4'")
    (tmp / 'lista.txt').write_text('\n'.join(lista), encoding='utf-8')
    ff('-f', 'concat', '-safe', '0', '-i', str(tmp / 'lista.txt'), '-c', 'copy', 'assets/mina.mp4')
    print('ok')


if __name__ == '__main__':
    armar()
