# Revisión · v5 en plastilina (3D stop motion)

- **Pedido:** «me gusta, pero ahora quiero otra versión con otra animación, algo tipo 3D stop motion, bien animado, pulcro y con buenos colores». Voz y guion iguales a la v4.
- **Concepto:** un gabinete de madera con nueve cuartos en miniatura; la cámara viaja de cuarto en cuarto.
- **Técnica:** maquetas y papa modeladas por código en `3d/` (Blender 5.3 instalado en `D:/AI/blender-py`, Cycles con OptiX). 15 fotos por segundo, dos cuadros exactos de video por foto; bocas de reemplazo y huella de la plastilina que cambia apenas.
- **Rehacer:** `D:/AI/blender-py/venv/Scripts/python 3d/filma.py dev/final --rango 0 531 --m 48` (continúa donde quedó), después `mezcla.py` y `npm run producir`.
- **Corregido al revisar:** terrazas que se asomaban al cuarto vecino, campanas y monedas cruzando los títulos, sombrero tapando «Personal», sacos que parecían huellas de animal, parpadeo negro en el toldo, fondo final apagado.
