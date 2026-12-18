"""Quita el fondo blanco de una imagen generada (objetos de vidrio, iconos 3D) conservando la transparencia.

    npm run recortar-objeto -- imagen.jpg salida.png [--opaco]

--opaco: para objetos sólidos (personas, muebles, cajas, celulares). Elimina el halo gris de la sombra y del
suelo que dejan las imágenes de Flow sobre fondo blanco. Sin la opción se conserva la transparencia suave
(objetos de vidrio, lupas, iconos 3D).

El recorte de personas (npm run recortar) falla con objetos translúcidos; aquí el alfa sale de cuánto se aparta
cada píxel del blanco y el color se des-multiplica contra blanco.
"""
import sys
import numpy as np
from PIL import Image

args = [a for a in sys.argv[1:] if a != "--opaco"]
opaco = "--opaco" in sys.argv
if len(args) != 2:
    sys.exit(__doc__)
a = np.asarray(Image.open(args[0]).convert("RGB")).astype(np.float32) / 255
d = 1 - a
al = np.clip(d.max(axis=2) * 1.9, 0, 1)
al[al < 0.06] = 0
col = np.where(al[..., None] > 0, 1 - d / np.maximum(al[..., None], 1e-3), 0)
if opaco:
    al = np.clip((al - 0.45) / 0.45, 0, 1)
img = Image.fromarray((np.dstack([np.clip(col, 0, 1), al]) * 255).astype(np.uint8), "RGBA")
caja = img.getchannel("A").point(lambda v: 255 if v > 20 else 0).getbbox()
img.crop(caja).save(args[1])
print(f"OK {args[1]}")
