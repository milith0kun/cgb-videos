# Revisión — 2026-12-18-ciip-trading-hibrido-v1 (Opción 1 híbrida)

## Resumen
- **Campaña objetivo:** `120252838550530503` (`CIIP | TRADING-IA | WEN | 261125 | C04 | GENERAL`).
- **Fuente:** `drive-download-20261217T152451Z-1-001.zip` (idéntico a `fuentes/2026-12-16-ciip-trading/`), corte de `video-use` en `fuentes/2026-12-16-ciip-trading/edit/edl.json` (18,87 s, `neutral_punch`).
- **Enfoque híbrido (entorno detectado: `antigravity`):**
  - **Antigravity (`image-generator`, 0 créditos):** 5 imágenes `16:9` limpias y sin texto en `assets/imagenes/` (`python.jpg`, `tradingview.jpg`, `metatrader.jpg`, `excel.jpg`, `ia.jpg`).
  - **Google Flow (0 créditos adicionales gastados):** se reutilizaron los 3 clips de Flow ya generados para este programa (`fondo-estudio.mp4`, `pantallas-mercado.mp4`, `bolsa.mp4`). Cuenta conectada verificada: `Edmil J... (Ultra)`.
  - **Local:** recorte de presentadora (`presentador-alpha.webm`), logos oficiales de CIIP LATAM, CGB Academy y 5 herramientas, música `upbeat-2` (`-16 LUFS` base) y efectos locales.

## Correcciones aplicadas tras revisar las 18 capturas iniciales
1. **StaticGuard `#persona`:** se eliminó `transform` del CSS y se fijó posición inicial con `gsap.set("#persona", ...)` para evitar conflicto con los tweens de GSAP.
2. **Separación logo / encabezado:** se subió `#logo` a `top: 76px` (`width: 420px`) para garantizar >45 px libres respecto a `#gancho-bloque` y `#herr-encabezado`.
3. **Cortina fuera de cuadro:** se movió `#cortina` a `left: -1950px` para que el borde inclinado cian no asome en la esquina superior izquierda en reposo.
4. **Oferta sin `0%` prematuro:** se ocultó `#oferta-cifra-wrap` y `#oferta-desc` hasta `15.42 s` (cuando la presentadora dice «50%») para contar limpiamente hasta `50%`.
5. **Contraste de TradingView:** se invirtió a blanco `#sw-tradingview img` para legibilidad sobre fondo navy.
6. **Tipografía y lectura:** se subieron etiquetas de software y pie institucional a `28 px` y se dejó una línea estable en `#herr-uso-fijo`.

## Verificación del MP4 final
- **Archivo:** `renders/2026-12-18-ciip-trading-hibrido-v1-final.mp4`
- **Especificaciones:** `1080×1920`, `30 fps`, `yuv420p`, `22.0 s`, `-14.0 LUFS`, pico `-0.9 dBTP`.
- **Revisión visual:** inspeccionada la hoja `renders/2026-12-18-ciip-trading-hibrido-v1-final-fotogramas.jpg` (inicio, preguntas, pantalla 16:9 con clip Flow + imágenes Antigravity, logos, oferta 50 %, subtítulos fijos abajo y cierre CIIP + CGB legibles a tamaño reducido).

## Por validar por el usuario
- Vigencia del «50 % de descuento para alumnos de CIIP LATAM» (dicho en la grabación; no figura en la web pública).
- Aprobación visual y auditiva del MP4 final.
