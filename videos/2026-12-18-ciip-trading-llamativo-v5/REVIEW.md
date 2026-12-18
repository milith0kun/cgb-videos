# v5 · Versión llamativa sin IA (2026-12-18)

Pedido del usuario: «que sea llamativo, nada de IA, usar los recursos del proyecto».
Base: corte de video-use de la v4 (`2026-12-17-prueba-trading-videouse-v7`), misma voz real y mismos tiempos.

## Qué cambió
- Fuera las 8 tomas de Google Flow (fondos y pantalla de tecnologías). No se usan las fotos de `marca/recursos/` (tienen aspecto generado y texto ficticio).
- Recursos usados: grabación real recortada, logos oficiales CIIP LATAM y CGB, logos de Python, TradingView (copia blanca del logo oficial), MetaTrader 5, Excel e IA, Montserrat, efectos del kit y pista `house-1` sintetizada localmente.
- Gancho: teléfono dibujado en código; el feed se desliza en «deslizas», cambia a una clase con gráfico de velas que se dibuja con «aprendiendo» y marca la ruptura en «identificar oportunidades». Golpe de cámara, destello y «¿QUÉ ESPERAS?» sobre la cabeza.
- Texto cinético: APRENDE DESDE CERO → BOLSA → DE VALORES → Y TRADING, cada palabra en su sílaba con sacudida.
- Herramientas: fila de cinco que se enciende y la nombrada en grande con onda cian.
- Oferta: condición en «CIIP», 50 % que cuenta y golpea con destello y «cha-ching», «de descuento» y «+ beneficios especiales».
- Cierre nuevo con barrido cian, CIIP LATAM, CTA y firma CGB.

## Correcciones durante la revisión
- El destello blanco y los aros cian se pintaban desde el fotograma 0 (`fromTo` con render inmediato): el gancho salía lavado y aparecían círculos sueltos. Corregido con `immediateRender: false`.
- «BOLSA Y TRADING» se partía en dos líneas en el teléfono: 28 px sin salto.
- El 50 % con degradado se veía gris: blanco sólido con brillo cian.
- Marca de agua «50%» adelantaba la cifra: eliminada.
- «¡MATRICÚLATE» rozaba los bordes: 118 px.

## Verificación
- `hyperframes check` aprobado (1 aviso de lint por imágenes repetidas fila/grande, intencional).
- MP4: 1080×1920, H.264 High, yuv420p, 30 fps, AAC, 21,5 s, −14,0 LUFS, pico −1,0 dBTP.
- Revisadas 19 capturas de `--revisar` y la hoja del MP4 final: logo legible desde el fotograma 0, subtítulos fijos abajo, textos sin tapar la cara.
- Sin validación del usuario.
