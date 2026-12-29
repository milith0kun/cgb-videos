# Revisión · Arma tu canasta académica (CIIP LATAM, Navidad 2026)

- **Fuentes:** `VID_20261219_120858.mp4` (2,73–7,93 s y 8,40–21,07 s) + `VID_20261219_121022.mp4` (4,97–15,50 s). Fuera: conteo inicial, pausas, «Ya quedan» de rodaje y el cierre repetido de la primera toma.
- **Voz:** la original de la presentadora. En Excel → ChatGPT funciona como voz en off sobre el pasillo de la tienda. No se generó voz sintética.
- **Audio:** las grabaciones solo traían el canal izquierdo; ahora suena igual en ambos oídos. Reducción de ruido suave, menos graves de sala, más claridad, compresión. Música y efectos muy por debajo.
- **Fondos:** 4 escenarios 9:16 + canasta + regalo de Google Flow (Nano Banana 3, 0 créditos).
- **Integración:** recorte con `herramientas/recortar-pared-ia.py` desde el 4K a 1440×2560, color vivo, balance estabilizado por la pared, luz ambiental del escenario en el contorno, sombra, profundidad de campo; detrás del mostrador en «elige tus 3 cursos».
- **Transiciones:** cintas de regalo, viaje hacia el pasillo, cascada de cajas, iris desde la canasta, cámara que sube.
- **Sin subtítulos:** solo frases clave en letreros colgantes.
- **Supuestos:** oferta tomada de la grabación; CTA sin número ni URL.
- **Exportado:** `renders/2026-12-22-ciip-canasta-academica-v2-final.mp4` · 32,2 s · 1080×1920 · 30 fps · yuv420p · −13,7 LUFS · pico −2,9 dBTP · izquierda = derecha. Nova-3 no se usó (tiene costo): la voz se comprobó con Parakeet local. Sin escucha humana. Edición: `fuente/`; mezcla: `assets/mezcla.sh`.

## v2 · corrección del recorte (2026-12-22)

- **Pedido del usuario:** «el video está bien», pero la máscara cortaba mucho la pierna.
- **Causa:** la sombra de la pared tiene casi el tono del pantalón y el recorte por color se comía el costado izquierdo.
- **Cambio:** `herramientas/borde-pantalon.py` traza el borde real de la tela y `recortar-pared-ia.py --borde` lo usa. También se quitaron restos de pared entre brazos y cintura. Edición, textos y audio iguales a la v1 (`index.html` idéntico).
- **Revisado en el MP4:** 45 recortes de cintura y piernas entre 0 y 12,4 s, 36 entre 16,6 y 28,3 s, los fotogramas de 2,7 a 3,1 s uno por uno y la hoja completa. 1080×1920, 30 fps, yuv420p, 32,2 s, −13,7 LUFS, pico −2,9 dBTP.
- **Queda:** un filo claro muy leve junto al antebrazo derecho durante 1–2 fotogramas hacia 2,8 s, con la mano en movimiento.
- **Para rehacer el recorte:** `fuente/matte.sh` usa los intermedios de `videos/2026-12-22-ciip-canasta-academica/assets/work/`. Máximo 5 procesos: con 10 la PC (16 GB) se queda sin memoria.
