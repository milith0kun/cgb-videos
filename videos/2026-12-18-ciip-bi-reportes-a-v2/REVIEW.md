# Revisión · BI variante A v2 (problema → solución)

Campaña: CIIP BUSINESS-INTELLIGENCE `120253120779830503` (objetivo: conversaciones de WhatsApp). Estudio en `.meta/2026-12-18/120253120779830503/ESTUDIO-CREATIVO.md`.
Rehecha tras el comentario del usuario sobre la v1: «la voz parece robot, no tiene dinamismo, faltan recursos generados con video y música».

## Qué cambió frente a la v1

| Aspecto | v1 | v2 |
|---|---|---|
| Voz | ElevenLabs `multilingual_v2`, Renata, sin ajustes · 2,0 palabras/s · 28,6 s | ElevenLabs `eleven_v3`, Angélica (mexicana, tono de anuncio), etiquetas de emoción, pausas recortadas a 0,25 s y +18 % de ritmo · 2,2 palabras/s · 23,6 s |
| Imagen | Todo dibujado en código | 5 clips de Google Flow 9:16 a pantalla completa (manos tecleando de noche, pilas de reportes, monitor con tablero, equipo frente a la pantalla, fin de jornada al atardecer) |
| Ritmo | Escenas de 5–8 s | Corte cada 2–5 s con destello, barrido cian, zoom de entrada y golpe de cámara |
| Texto | Titulares estáticos | Tipografía cinética anclada a cada palabra: COPIAS/PEGAS/REVISAS, contador SEMANA 1→52, «¡BASTA!», cadena SQL → Python → Power BI con datos viajando, 0→550 |
| Música | `tech-2` plana | `house-2` (energía 4) + 29 efectos en los cortes y golpes |
| Duración | 32,1 s | 27,0 s |

## Comprobaciones

- Nova-3 entendió el guion completo, incluido «CIIP LATAM» (lo transcribe «CIP LATAM», sonido correcto «sip latám»); «Python» lo oye como «Payton».
- `hyperframes check`: aprobado, 0 errores. Queda un aviso: el `img` del logo CIIP se repite (arriba y en la llamada).
- MP4 final: 1080×1920, H.264 High, `yuv420p`, 30 fps, 27,008 s, AAC, −14,0 LUFS, pico −4,1 dBTP, sin silencios de ≥0,4 s.
- Se revisó la hoja de 12 fotogramas del MP4 y 26 capturas de la composición. Los clips se mueven en el render (fotogramas consecutivos distintos).

## Correcciones durante la revisión

1. «SEMANA 52» se partía en dos líneas y chocaba con «lo mismo»: 150 px y sin salto de línea.
2. «¡BASTA!» se cortaba por la derecha: bajó a 210 px.
3. «Power BI» se partía en dos líneas: nodos de 280 px; las líneas de conexión se recalcularon.
4. «se actualiza solo» aparecía también en los subtítulos: subtítulos ocultos desde 14,6 s.
5. «información!» se montaba sobre el ícono del chat: 76 px en una línea.
6. Los `<video>` sin `id` se iban a congelar en el render (`media_missing_id`): se añadieron `clip-1`…`clip-6`.
7. `data-layout-ignore` en `#textos` hacía que `check` diera por quietos tramos con animación: se quitó.
8. La primera descarga de «Manos tecleando» trajo el clip de las pilas: se volvió a bajar y se verificó con una captura.

## Gasto

- Google Flow (cuenta Edmil J…, plan Ultra): 5 videos de 4 s = **60 créditos**.
- ElevenLabs: ≈ 410 caracteres (una generación con `eleven_v3`).
- Deepgram Nova-3: una verificación.

## Supuestos y límites

- Cifras de la campaña y la ficha: 550 horas académicas, clases en vivo, 5 certificados. No se citan fechas, precio ni avales.
- Los clips de Flow son ilustrativos: no muestran rostros reconocibles y lo que se ve en sus pantallas no son datos reales.
- La aceleración del 18 % se aplicó con `atempo` sobre el MP3 (conserva el tono). Los originales están en `assets/voz-original.mp3` y `assets/transcript-original.json`.
- No se publicó ni modificó ningún anuncio.
