# v8 «feed»: llamativo y sin IA (2026-12-18)

Pedido: «edítalo para que pueda ser llamativo, nada de IA y usar los recursos del proyecto». Mismo corte de video-use que v7 (fuente: `fuentes/2026-12-16-ciip-trading/edit/edl.json`); el diseño es nuevo, no se reutilizó el de v7.

## Recursos
- Sí: grabación real (con fondo), recorte de la misma grabación (solo en la oferta), logos oficiales CIIP LATAM y CGB, logos de Python, TradingView, MetaTrader 5, Excel e icono de IA (ya en el proyecto), Montserrat, música `upbeat-2` y efectos del kit local.
- No: ninguna toma de Google Flow (se quitaron `assets/flow` y `assets/tec`). Las fotos de `marca/recursos/` (categorías y profesionales) no se usaron porque se ven generadas por IA (texto sin sentido en pantallas).

## Estructura (idea tomada del gancho «mientras tú deslizas la pantalla»)
1. 0–2,2 s: la presentadora dentro de un celular; en «deslizas» el feed se desliza y vuelve a entrar.
2. 2,2–6,9 s: sale a pantalla completa (logo navy sobre la pared); golpes de zoom en «oportunidades» y «¿Qué estás esperando?», pregunta grande sobre la cabeza.
3. 6,9–13,3 s: pantalla partida; arriba «APRENDE DESDE CERO» y cada herramienta entra como una publicación en su palabra, con fila de progreso.
4. 13,3–17,8 s: oferta sobre fondo de marca con el recorte; 50 % que cuenta, destello y sacudida.
5. 17,8–18,9 s: vuelve a pantalla completa con «¡MATRICÚLATE YA!»; cierre de 3 s con CIIP LATAM, CGB y cgbacademy.com.

## Revisión
- `hyperframes check`: sin errores (queda el aviso informativo de imágenes repetidas en la fila de herramientas).
- Corregido: logo ausente en el celular al inicio (animación posterior lo ocultaba desde el fotograma 0); contraste de «POR SER ALUMNO DE» y «%» sobre el fondo iluminado; tarjetas de MetaTrader 5 y Excel superpuestas; restos de la grabación al entrar la oferta; líneas del cierre demasiado breves (cierre alargado a 3 s).
- MP4: 1080×1920, 30 fps, yuv420p, AAC, 21,9 s, −14 LUFS, pico −1,1 dBTP. Hoja de fotogramas del MP4 revisada. Primer render guardado en `renders/borrador-1/`.

## Por confirmar
- Vigencia del 50 % (dicho en la grabación; no confirmado en la web).
- cgbacademy.com como dirección del cierre (página principal indicada por el usuario).
- Sin validación del usuario.
