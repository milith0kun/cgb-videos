# GEOMINA · Perforación y Voladura 4.0 · remaster v7 con stickers (2026-12-23)

Fuente: `Downloads/1221 (3)(2).mp4`, su toma natural sin montar y la lámina `Iconos tecnológicos de voladura y minería.png` (14 stickers).

- Stickers: cada uno aparece en la mano o el dedo de la presentadora, en su palabra, y sale al cambiar el gesto (tabla `S` en `generar.py`; puntos de MediaPipe y puntos medidos a mano donde no ve la mano). Las seis herramientas se reúnen sobre ella al decir «con inteligencia artificial».
- Cámara: acercamientos, alejamientos y desplazamiento de la presentadora por gesto (`CAM` en `motor.js`).
- Fondo: clips mineros del usuario a color, uno por tema, con transiciones entre clips (`preparar.py`).
- Palabras clave en vez de subtítulos; logo GEOMINA LATAM arriba a la derecha durante todo el video.
- Recorte: `limpiar.py` recupera los dedos que el recorte anterior cortaba y quita restos de pared blanca.
- Entrada reducida de 2,2 s a 0,6 s; voz continua sin los cortes del montaje. Audio: voz y efectos, sin música (preferencia de la v3).

## Corregido en revisión
- Fondo apagado, titular más ancho que la pantalla, sticker sobre la frente, calendario tapando la mano, dedos cortados y llamada final muy breve.

## Supuestos
- Cierre de matrículas, últimos cupos y beneficio gratis: solo los dice la grabación. Los logos de software son los de la lámina del usuario.

## MP4 verificado
- `renders/2026-12-23-geomina-pervol-remaster-v7-stickers-final.mp4`: 1080×1920, 30 fps, yuv420p, 48,9 s, −14 LUFS. Revisadas hojas de fotogramas de todo el video; no se vio en movimiento ni se escuchó.
