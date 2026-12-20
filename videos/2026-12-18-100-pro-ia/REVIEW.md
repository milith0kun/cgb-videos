# Revisión · 100 pro IA (CIIP LATAM, cursos Express)
- Fuente: `C:\Users\user\Desktop\videos sin edit\100 pro ia.mp4` (4K, 86 s, con ensayos y tropiezos). Corte desde la grabación en bruto: 7 tramos limpios → 35,03 s (`corte.json`), entrada y cierre de marca → 38,1 s.
- Transcripción local (Parakeet, sin costo): «props» = prompts, «Cid/sí» = CIIP.
- Recorte: `herramientas/recortar-verde.py` (clave por dominancia de verde + despill + región), sin IA ni costo.
- Transiciones: barrido de luz cian en 5 cortes + golpe de cámara + persona que cambia de lado; gráficos animados en su palabra.
- Verificación: 1080×1920, 30 fps, yuv420p, −13 LUFS; capturas en cada escena sin textos cortados.
- Supuestos: CTA genérico (sin URL ni precio); íconos dibujados en código (opcional: imágenes de Flow).

## v2–v5
- v2: imágenes de Flow (cronómetro, regalo, laptop, libro, celular; 0 créditos, 2048 px) recortadas con `recortar-fondo-claro.py`.
- v3: gráficos con movimiento continuo, fondo dinámico por escena, piso con rejilla y piernas que salen del cuadro (la chica ya no flota).
- v4: fondo 9:16 generado en Flow (oficina de aprendizaje, 0 créditos) con cámara lenta, atenuado.
- v5 (publicable): la persona se recorta desde el 4K original a 1440×2560 (`recortar-verde.py --ancho 1440 --segmentos corte.json`, descontaminación de borde, reducción de ruido, nitidez y color suaves, contorno de luz cian) y se renderiza en calidad `delivery` con fotogramas PNG: H.264, yuv420p, 1080×1920, 30 fps, 7,5 Mbps, −13 LUFS, pico −1,1 dBFS.
- v6: paleta equilibrada. Escenas oscuras (navy) alternadas con claras (Lienzo, fondo de oficina luminoso) en 4.23–11.98, 16.98–25.73 y 30.18–35.03 s; logo, textos e iconos cambian de color según el fondo (navy/acero sobre claro, blanco/cian sobre oscuro). Render delivery, −13 LUFS.
- v7: fondo en video real (Flow, oficina con avance de cámara, 8 s en ida y vuelta, ~38 s) con tono oscuro/claro por escena; celular, regalo y laptop como clips de video de Flow sin fondo (herramientas/recortar-objeto-video.py, bordes suavizados); libro sigue siendo imagen (el recorte del clip salió con bordes irregulares); cierre sobre el fondo en movimiento. Gasto Flow: ~87 créditos (fondo 24, 4 clips 9 c/u, 3 regeneraciones 9 c/u). Flow ignoró «objeto pequeño con margen»: los clips salieron con el objeto cortado por el borde.
