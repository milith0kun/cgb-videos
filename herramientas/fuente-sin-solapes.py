"""Une los contornos superpuestos de una TTF para usarla en texto 3D (TTFLoader + ExtrudeGeometry).
Las variables de Google (Montserrat) traen trazos montados: al extruir, los huecos de R, B, a… salen rellenos.
Uso: python herramientas/fuente-sin-solapes.py entrada.ttf salida.ttf"""
import sys
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont
from fontTools.pens.areaPen import AreaPen
from fontTools.pens.ttGlyphPen import TTGlyphPen

ent, sal = sys.argv[1:3]
K = 3000  # píxeles por em
f = TTFont(ent); upm = f['head'].unitsPerEm; gs = f.getGlyphSet(); cmap = f.getBestCmap(); pil = ImageFont.truetype(ent, K)
CH = [chr(c) for c in cmap if 33 <= c < 127 or c in map(ord, 'áéíóúüñÁÉÍÓÚÜÑ¿¡')]
nuevos = {}
for ch in CH:
    g = cmap[ord(ch)]; ap = AreaPen(gs); gs[g].draw(ap); firmada = abs(ap.value) * (K / upm) ** 2
    im = Image.new('L', (K * 2, K * 2)); ImageDraw.Draw(im).text((K // 2, K * 3 // 2), ch, 255, font=pil, anchor='ls')
    a = np.asarray(im); real = a.sum() / 255
    if abs(firmada - real) / real < .002: continue
    cs, h = cv2.findContours((a > 127).astype('uint8'), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    p = TTGlyphPen(None)
    for c, hh in zip(cs, h[0]):
        if cv2.contourArea(c) < 400: continue
        q = cv2.approxPolyDP(c, 1.3, True)[:, 0].astype(float); q = np.c_[(q[:, 0] - K // 2 + .5), (K * 3 // 2 - q[:, 1] - .5)] * upm / K
        s = np.sum(q[:, 0] * np.roll(q[:, 1], -1) - np.roll(q[:, 0], -1) * q[:, 1])  # >0 antihorario
        if (hh[3] < 0) == (s > 0): q = q[::-1]
        q = [tuple(int(round(v)) for v in x) for x in q]; p.moveTo(q[0]); [p.lineTo(x) for x in q[1:]]; p.closePath()
    nuevos[g] = (ch, p.glyph())
for g, (ch, gl) in nuevos.items():
    gl.recalcBounds(f['glyf']); f['glyf'][g] = gl; f['hmtx'][g] = (f['hmtx'][g][0], gl.xMin)
for t in ('gvar', 'fvar', 'HVAR', 'MVAR'):
    if t in f: del f[t]
f.save(sal); print(len(nuevos), 'glifos unidos:', ''.join(c for c, _ in nuevos.values()))
