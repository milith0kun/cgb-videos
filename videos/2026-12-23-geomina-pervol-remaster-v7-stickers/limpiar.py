"""Recupera los dedos que el recorte cortaba (desde la toma natural) y quita los restos de pared blanca y las motas claras del cabello. En paralelo por tramos.
uso: limpiar.py            -> assets/persona-limpia.webm
     limpiar.py prueba.png t1,t2,...  -> hoja de prueba"""
import subprocess, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy import ndimage as nd
W, HH, N, P = 1080, 1920, 1449, 10
def dedos(f, g):
    a, o = f[440:1640], g[440:1640].astype(np.float32); al = a[..., 3]
    rg = o[..., 0] - o[..., 1]; piel = (al > 128) & (rg > 32) & (o[..., 0] > 120)
    peq = nd.binary_opening(piel[::6, ::6], iterations=1); cerca = nd.binary_dilation(peq, iterations=22)
    cerca = np.kron(cerca, np.ones((6, 6), bool))[:al.shape[0], :al.shape[1]]
    sc = np.clip((rg - 21) / 15, 0, 1) * (o[..., 0] > 110) * cerca
    lab, n = nd.label(sc > .25)
    if n: ok = np.zeros(n + 1, bool); ok[np.unique(lab[piel])] = True; ok[0] = False; sc = sc * nd.binary_dilation(ok[lab], iterations=2)
    m = sc * 255 > al
    k = np.maximum(sc[m], .15)[:, None]; pared = np.array([222, 220, 216], np.float32)
    a[m, :3] = np.clip((o[m] - (1 - k) * pared) / k, 0, 255).astype(np.uint8); al[m] = (sc[m] * 255).astype(np.uint8)
    return f
def arregla(f, g):
    xs = np.where(f[560:, :, 3].max(0) > 20)[0]; x0, x1 = max(0, xs[0] - 20), min(W, xs[-1] + 20)
    a = f[540:, x0:x1]; rgb = a[..., :3].astype(np.int16); al = a[..., 3]
    mx, mn = rgb.max(2), rgb.min(2); s = mx - mn; vis = al > 20
    H = a.shape[0]; pant = np.arange(H)[:, None] > 1290 - 540      # el pantalón beige exige un blanco más neutro
    pared = vis & np.where(pant, (mn > 165) & (s < 28), (mn > 140) & (s < 34))
    lab, n = nd.label(pared)
    if n:
        fuera = nd.binary_dilation(al < 60, iterations=4); toca = np.zeros(n + 1, bool); toca[np.unique(lab[fuera & pared])] = True
        tam = np.bincount(lab.ravel(), minlength=n + 1)
        for i, sl in enumerate(nd.find_objects(lab), 1):
            y, x = (sl[0].start + sl[0].stop) / 2 + 540, (sl[1].start + sl[1].stop) / 2 + x0
            cara, pecho = 390 < x < 710 and 640 < y < 960, 470 < x < 860 and 955 < y < 1230   # ojos, dientes; micrófono y logo
            if pecho: toca[i] = False
            elif not cara and tam[i] > 40: toca[i] = True
            if y > 1290 and (tam[i] < 60 or y > 1600): toca[i] = False
        toca[0] = False
        q = nd.binary_dilation(toca[lab], iterations=2) & np.where(pant, s < 36, s < 52) & (mn > 90)
        al[q] = 0
    h = a[:460]; hs, hl = s[:460], mx[:460]
    m = nd.binary_dilation(h[..., 3] < 40, iterations=16) & (h[..., 3] > 0) & (hs < 48) & (hl > 80)
    h[m, :3] = (h[m, :3] * 0.12 + np.array([30, 21, 23]) * .88).astype(np.uint8)
    return dedos(f, g)
def lee(a, n):
    return subprocess.Popen(['ffmpeg', '-v', 'error', '-c:v', 'libvpx-vp9', '-threads', '2', '-ss', f'{max(0, a / 30 - .005):.4f}', '-i', 'assets/persona.webm', '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], stdout=subprocess.PIPE)
def lee_nat(a, n):
    return subprocess.Popen(['ffmpeg', '-v', 'error', '-threads', '2', '-ss', f'{max(0, a / 30 - .005):.4f}', '-i', 'assets/natural.mp4', '-frames:v', str(n), '-vf', 'scale=994:1766,pad=1080:1920:43:154', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
def tramo(k):
    a, b = N * k // P, N * (k + 1) // P; e = lee(a, b - a); z = lee_nat(a, b - a)
    s = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{HH}', '-r', '30', '-i', '-', '-c:v', 'ffv1', '-pix_fmt', 'yuva420p', f'assets/tmp/p{k}.mkv'], stdin=subprocess.PIPE)
    n = 0
    while len(d := e.stdout.read(W * HH * 4)) == W * HH * 4:
        s.stdin.write(arregla(np.frombuffer(d, np.uint8).reshape(HH, W, 4).copy(), np.frombuffer(z.stdout.read(W * HH * 3), np.uint8).reshape(HH, W, 3)).tobytes()); n += 1
    s.stdin.close(); s.wait(); return n
def muestra(t):
    f = arregla(np.frombuffer(lee(int(t * 30), 1).stdout.read(), np.uint8).reshape(HH, W, 4).copy(), np.frombuffer(lee_nat(int(t * 30), 1).stdout.read(), np.uint8).reshape(HH, W, 3)).astype(float)
    al = f[..., 3:] / 255; return (f[..., :3] * al + np.array([10, 74, 102]) * (1 - al)).astype(np.uint8)[460:1660:2, 40:1040:2]
if __name__ == '__main__':
    with ProcessPoolExecutor(P) as ex:
        if len(sys.argv) > 1:
            from PIL import Image
            r = list(ex.map(muestra, [float(x) for x in sys.argv[2].split(',')])); Image.fromarray(np.vstack([np.hstack(r[i:i + 5]) for i in range(0, len(r), 5)])).save(sys.argv[1])
        else:
            print(sum(ex.map(tramo, range(P))), 'fotogramas')
            open('assets/tmp/p.txt', 'w').write('\n'.join(f"file 'p{k}.mkv'" for k in range(P)))
            subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i assets/tmp/p.txt -c:v libvpx-vp9 -pix_fmt yuva420p -b:v 0 -crf 17 -deadline realtime -cpu-used 7 -row-mt 1 -tile-columns 2 -threads 10 -g 30 -auto-alt-ref 0 assets/persona-limpia.webm', shell=True, check=True)
