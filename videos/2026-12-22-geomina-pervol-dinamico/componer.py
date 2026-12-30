"""Deja a la presentadora integrada en la mina: assets/persona.webm (transparente, ya escalada).

    python componer.py prueba <carpeta> 1 14 27     # fotogramas compuestos de muestra
    python componer.py                              # video completo

Parte de assets/natural.mp4 (pared blanca) y assets/natural-alpha.webm. Limpia el contorno,
quita el tinte de la pared en el borde, iguala la luz de cada toma y suma un reflejo del fondo.
"""
import subprocess
import sys

import numpy as np
from PIL import Image
from scipy import ndimage as nd

from fondo import GUION

W, H, ESCALA = 1080, 1920, 0.92
NAT, ALFA, MINA = 'assets/natural.mp4', 'assets/natural-alpha.webm', 'assets/mina.mp4'
LUZ = {'perforadora': (0.97, 0.99, 1.02), 'voladura': (1.07, 0.97, 0.89),
       'tunel': (1.03, 0.97, 0.92), 'tajo': (1.05, 0.99, 0.91)}


def lector(ruta, pix, ss=None):
    cmd = ['ffmpeg', '-v', 'error'] + (['-ss', str(ss)] if ss is not None else [])
    if ruta.endswith('.webm'):
        cmd += ['-c:v', 'libvpx-vp9']
    cmd += ['-i', ruta] + (['-frames:v', '1'] if ss is not None else []) + ['-f', 'rawvideo', '-pix_fmt', pix, '-']
    return subprocess.Popen(cmd, stdout=subprocess.PIPE)


def leer(p, canales):
    b = p.stdout.read(W * H * canales)
    return None if len(b) < W * H * canales else np.frombuffer(b, np.uint8).reshape(H, W, canales)


def procesar(rgb, a, fondo, t):
    solido = a > 120
    mx = rgb.max(2).astype(np.int16)
    s = (mx - rgb.min(2)) * 255 // np.maximum(mx, 1)
    pared = (s < 42) & (mx > 150)          # la pared es clara y sin color
    prof = nd.distance_transform_edt(solido)
    paso = ~solido | (pared & (prof <= 14))
    quitar = nd.binary_propagation(~solido, structure=np.ones((3, 3)), mask=paso) & solido
    huecos = solido & (prof <= 42) & (s < 34) & (mx > 118)   # pared entre mechones
    huecos[1040:] = False
    limpio = solido & ~quitar & ~huecos

    # Pantalón: el modelo lo pierde en algunos tramos (beige junto a pared clara), pero el color
    # lo separa bien de la pared, así que de la cintura abajo manda el color.
    Y0 = 1040
    g = nd.uniform_filter(rgb.astype(np.float32), (5, 5, 1))      # promedio: quita el grano
    llave = ((g[..., 0] - g[..., 2] > 20) & (g[..., 1] - g[..., 2] > 0.075 * g.max(2))) | (mx < 112)
    llave = nd.binary_opening(llave, iterations=2) | (llave & limpio)
    junto = np.zeros((H, W), bool)
    junto[Y0:] = llave[Y0:]
    junto[:Y0] = limpio[:Y0]
    # La sombra bajo el polo deja una rendija entre polo y pantalón: se cose en vertical.
    junto[980:1500] |= nd.binary_closing(junto[980:1500], structure=np.ones((41, 1)))
    marcas, _ = nd.label(junto)
    cuerpo_ids = np.unique(marcas[:Y0][limpio[:Y0]])
    junto = np.isin(marcas, cuerpo_ids[cuerpo_ids > 0])
    junto = nd.binary_closing(junto, iterations=3) | junto
    hoyos, n = nd.label(nd.binary_fill_holes(junto) & ~junto)      # solo agujeros chicos;
    if n:                                                            # el hueco brazo-torso queda abierto
        tam = np.bincount(hoyos.ravel())
        junto[Y0:] |= ((tam[hoyos] < 2500) & (hoyos > 0))[Y0:]
    # Sombra de contacto en la pared: borde apagado y poco amarillo.
    sombra = (g.max(2) < 188) & (g.max(2) > 112) & (g[..., 1] - g[..., 2] < 0.108 * g.max(2))
    sombra &= nd.distance_transform_edt(junto) <= 32
    sombra[:Y0] = False
    junto &= ~sombra
    pared_baja = (g.max(2) > 185) & ((g.max(2) - g.min(2)) * 255 < 24 * g.max(2))   # restos de pared clara
    pared_baja[:1080] = False
    pared_baja &= nd.distance_transform_edt(junto) <= 45
    junto &= ~pared_baja
    suave = nd.gaussian_filter(junto[Y0 - 20:].astype(np.float32), 9) > 0.6
    junto[Y0:] = suave[20:]
    limpio = junto
    limpio = nd.binary_erosion(nd.binary_opening(limpio), iterations=1)

    # El borde toma el color de dentro de la persona, sin el blanco de la pared.
    nucleo = nd.binary_erosion(limpio, iterations=4)
    _, (iy, ix) = nd.distance_transform_edt(~nucleo, return_indices=True)
    hondo = nd.distance_transform_edt(limpio)
    w = (np.clip((6 - hondo) / 5, 0, 1) * limpio)[..., None].astype(np.float32)
    dentro = rgb[iy, ix].astype(np.float32)
    color = rgb.astype(np.float32)
    mas_claro = (color.mean(2) > dentro.mean(2))[..., None]
    color = color * (1 - w * 0.85 * mas_claro) + dentro * (w * 0.85 * mas_claro)

    color = np.clip((color - 128) * 1.03 + 128, 0, 255)          # mismo color en todo el video
    alfa = nd.gaussian_filter(limpio.astype(np.float32), 0.9)

    # Se coloca un poco más pequeña, apoyada abajo al centro, para que quepan títulos e íconos.
    pw, ph = round(W * ESCALA), round(H * ESCALA)
    pre = np.clip(color, 0, 255) * alfa[..., None]
    chico = np.dstack([np.asarray(Image.fromarray(np.clip(pre[..., c], 0, 255).astype(np.uint8)).resize((pw, ph), Image.LANCZOS),
                                  np.float32) for c in range(3)])
    am = np.asarray(Image.fromarray((alfa * 255).astype(np.uint8)).resize((pw, ph), Image.LANCZOS), np.float32) / 255
    rgb2, a2 = np.zeros((H, W, 3), np.float32), np.zeros((H, W), np.float32)
    x0, y0 = (W - pw) // 2, H - ph
    a2[y0:, x0:x0 + pw] = am
    rgb2[y0:, x0:x0 + pw] = np.clip(chico / np.maximum(am, 1e-3)[..., None], 0, 255)

    return np.clip(rgb2, 0, 255).astype(np.uint8), (a2 * 255).astype(np.uint8)


def prueba(carpeta, tiempos):
    for t in tiempos:
        rgb = leer(lector(NAT, 'rgb24', t), 3)
        a = leer(lector(ALFA, 'rgba', t), 4)[..., 3]
        fondo = leer(lector(MINA, 'rgb24', t), 3)
        p, al = procesar(rgb, a, fondo, t)
        m = al[..., None] / 255.0
        Image.fromarray((p * m + fondo * (1 - m)).astype(np.uint8)).save(f'{carpeta}/comp-{t:g}.jpg', quality=92)


def completo():
    nat, alf, fon = lector(NAT, 'rgb24'), lector(ALFA, 'rgba'), lector(MINA, 'rgb24')
    sal = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', '30',
                            '-i', '-', '-c:v', 'libvpx-vp9', '-pix_fmt', 'yuva420p', '-auto-alt-ref', '0', '-b:v', '0',
                            '-crf', '18', '-deadline', 'good', '-cpu-used', '4', '-row-mt', '1', '-g', '30',
                            'assets/persona.webm'], stdin=subprocess.PIPE)
    n = 0
    while True:
        rgb, rgba, fondo = leer(nat, 3), leer(alf, 4), leer(fon, 3)
        if rgb is None or rgba is None or fondo is None:
            break
        p, al = procesar(rgb, rgba[..., 3], fondo, n / 30)
        sal.stdin.write(np.dstack([p, al]).tobytes())
        n += 1
    sal.stdin.close()
    if sal.wait():
        sys.exit('ffmpeg falló')
    print('fotogramas', n)


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'prueba':
        prueba(sys.argv[2], [float(x) for x in sys.argv[3:]])
    else:
        completo()
