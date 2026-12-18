#!/usr/bin/env python
"""Recorta el fondo blanco/gris claro de imágenes de objeto (p. ej. las de Google Flow con «fondo blanco liso»).

Uso:  .venv/Scripts/python -I herramientas/recortar-fondo-claro.py <entrada.jpg> <salida.png> [ancho-max=1200]

Quita por conexión con el borde todo lo claro y neutro, así los grises interiores de la pantalla o del objeto se
conservan. Suaviza el filo y recorta al contenido. Existe porque `npm run recortar-objeto` dejó el fondo como capa
semitransparente en algunas imágenes (recuadro visible sobre fondos oscuros): comprueba siempre el alfa.
"""
import sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi

entrada, salida = sys.argv[1], sys.argv[2]
ancho = int(sys.argv[3]) if len(sys.argv) > 3 else 1200
im = Image.open(entrada).convert("RGB")
a = np.asarray(im).astype(int)
bg = (a.min(2) > 185) & ((a.max(2) - a.min(2)) < 28)
lab, _ = ndi.label(bg)
borde = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
fondo = np.isin(lab, list(borde))
fg = ndi.binary_fill_holes(ndi.binary_opening(~fondo, iterations=2))
alfa = Image.fromarray((fg * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(1.6))
alfa = alfa.point(lambda v: 0 if v < 40 else (255 if v > 215 else int((v - 40) * 255 / 175)))
out = im.convert("RGBA")
out.putalpha(alfa)
out = out.crop(out.getbbox())
out.thumbnail((ancho, ancho))
out.save(salida)
print("OK", salida, out.size)
