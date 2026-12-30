"""Quita el borde blanco grabado alrededor de la presentadora.

    python quitar_halo.py prueba <carpeta> 1 7 26 40     # fotogramas de muestra
    python quitar_halo.py                                 # video completo

Genera assets/presentador-alpha-v2.webm (persona sin halo) y assets/fondo-limpio.mp4
(el video original con el halo rellenado con el fondo vecino).
"""
import subprocess
import sys

import numpy as np
from PIL import Image
from scipy import ndimage as nd

W, H = 1080, 1920
ORIG, ALPHA = 'assets/presentador.mp4', 'assets/presentador-alpha.webm'


def lector(ruta, pix, ss=None, n=None):
    cmd = ['ffmpeg', '-v', 'error']
    if ss is not None:
        cmd += ['-ss', str(ss)]
    if ruta.endswith('.webm'):
        cmd += ['-c:v', 'libvpx-vp9']
    cmd += ['-i', ruta]
    if n:
        cmd += ['-frames:v', str(n)]
    cmd += ['-f', 'rawvideo', '-pix_fmt', pix, '-']
    return subprocess.Popen(cmd, stdout=subprocess.PIPE)


def leer(p, canales):
    b = p.stdout.read(W * H * canales)
    return None if len(b) < W * H * canales else np.frombuffer(b, np.uint8).reshape(H, W, canales)


def limpiar(rgb, a):
    solido = a > 100
    mx = rgb.max(2).astype(np.int16)
    s = (mx - rgb.min(2)) * 255 // np.maximum(mx, 1)
    # El halo es claro y sin color; la piel y el pantalón beige tienen más saturación.
    claro = (s < 52) & (mx > 72)
    prof = nd.distance_transform_edt(solido)
    # Desde fuera hacia dentro, solo a través de píxeles de halo y como mucho 26 px.
    claro[1270:] = False  # el pantalón es claro: ahí no se pela
    paso = ~solido | (claro & (prof <= 26))
    quitar = nd.binary_propagation(~solido, structure=np.ones((3, 3)), mask=paso) & solido
    # Huecos claros entre mechones, cerca del contorno y por encima de los hombros.
    mechon = solido & (prof <= 22) & (s < 48) & (mx > 105)
    mechon[1050:] = False
    limpio = solido & ~quitar & ~mechon
    limpio = nd.binary_opening(limpio, iterations=2)
    limpio = nd.binary_erosion(limpio, iterations=2)
    alfa = nd.gaussian_filter(limpio.astype(np.float32) * 255, 1.0)
    return np.minimum(alfa, a).astype(np.uint8)


def rellenar_fondo(rgb, a):
    # Solo la franja del halo: lo que la persona deja de cubrir más 5 px por fuera.
    persona = limpiar(rgb, a) > 128
    fuera = nd.distance_transform_edt(a <= 20) <= 5
    zona = fuera & ~nd.binary_erosion(persona, iterations=2)
    # Relleno por promedio del fondo vecino (a 1/4 de tamaño, de la escala fina a la gruesa).
    h, w = H // 4, W // 4
    chico = rgb[:h * 4, :w * 4].reshape(h, 4, w, 4, 3).mean((1, 3), dtype=np.float32)
    saber = (~nd.binary_dilation((zona | (a > 20))[::4, ::4], iterations=1)).astype(np.float32)
    relleno, falta = np.zeros_like(chico), np.ones((h, w), bool)
    for sigma in (1.2, 3, 8, 20, 60):
        peso = nd.gaussian_filter(saber, sigma)
        ok = falta & (peso > 0.04)
        for c in range(3):
            color = nd.gaussian_filter(chico[..., c] * saber, sigma)
            relleno[..., c][ok] = color[ok] / peso[ok]
        falta &= ~ok
    grande = np.repeat(np.repeat(relleno, 4, 0), 4, 1)
    grande = nd.uniform_filter(grande, size=(7, 7, 1))
    mezcla = nd.gaussian_filter(zona.astype(np.float32), 1.5)[..., None]
    return np.clip(rgb * (1 - mezcla) + grande * mezcla, 0, 255).astype(np.uint8)


def prueba(carpeta, tiempos):
    filas = []
    for t in tiempos:
        rgb = leer(lector(ORIG, 'rgb24', t, 1), 3)
        a = leer(lector(ALPHA, 'rgba', t, 1), 4)[..., 3]
        al = limpiar(rgb, a)
        p = (al / 255.0)[..., None]
        comp = (rgb * p + rellenar_fondo(rgb, a) * (1 - p)).astype(np.uint8)
        filas.append(np.hstack([rgb, comp])[380:1400])
        Image.fromarray(filas[-1]).save(f'{carpeta}/halo-{t:g}.jpg', quality=92)


def salida(ruta, pix, extra):
    return subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', pix, '-s', f'{W}x{H}',
                             '-r', '30', '-i', '-', *extra, ruta], stdin=subprocess.PIPE)


def completo():
    vo, va = lector(ORIG, 'rgb24'), lector(ALPHA, 'rgba')
    fondo = salida('assets/fondo-limpio.mp4', 'rgb24',
                   ['-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', '-g', '30'])
    persona = salida('assets/presentador-alpha-v2.webm', 'rgba',
                     ['-c:v', 'libvpx-vp9', '-pix_fmt', 'yuva420p', '-auto-alt-ref', '0', '-b:v', '0', '-crf', '20',
                      '-deadline', 'good', '-cpu-used', '4', '-row-mt', '1', '-g', '30'])
    n = 0
    while True:
        rgb, rgba = leer(vo, 3), leer(va, 4)
        if rgb is None or rgba is None:
            break
        a = rgba[..., 3]
        fondo.stdin.write(rellenar_fondo(rgb, a).tobytes())
        persona.stdin.write(np.dstack([rgb, limpiar(rgb, a)]).tobytes())
        n += 1
    for p in (fondo, persona):
        p.stdin.close()
        if p.wait():
            sys.exit('ffmpeg falló')
    print('fotogramas', n)


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'prueba':
        prueba(sys.argv[2], [float(x) for x in sys.argv[3:]])
    else:
        completo()
