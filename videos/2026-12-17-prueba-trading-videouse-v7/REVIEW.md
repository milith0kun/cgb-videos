# Prueba: grabación CIIP LATAM con video-use (2026-12-17)

- Corte: video-use (EDL en fuentes/2026-12-16-ciip-trading/edit/edl.json). Gancho de 122631 («deslizas») + cuerpo de 122819 con la oferta y «Matricúlate ya». Sin pausas, ensayos ni tropiezos («50 de--»).
- Transcripción: ElevenLabs Scribe (2 tomas). Marcas corregidas: «CIB Latam» → «CIIP LATAM».
- Hallazgo: `grade auto` de video-use falla en Windows (ruta con `C:\` dentro de un filtro de FFmpeg); se usó el preset neutral_punch.
- Corrección durante la revisión: el logo claro no se leía sobre la pared crema; se pasó a la versión navy.
- Verificado: 1080×1920, yuv420p, −14 LUFS, 21,5 s; 18 capturas y hoja del MP4 final revisadas.
- Pendiente de diseño (no incluido en la prueba): gráficos sincronizados con las 5 herramientas y el 50 %. Sin validación del usuario.

## Versión 2: diseño completo (2026-12-17)
- Añadido: herramientas (Python, TradingView, MetaTrader 5, Excel, IA) con su palabra; «Para alumnos de CIIP LATAM» junto al 50 % (cuenta hasta 50); velas ilustrativas que crecen con la voz, sin precios; degradado navy al pie; zoom sobre el corte (7,14 s) y golpes en la oferta; efectos de sonido; cierre con CIIP LATAM + CGB.
- Revisión de capturas: se corrigió el logo (desaparecía del gancho), el tamaño de las velas, los rótulos de herramientas pegados, la condición que rozaba el cabello y la línea de tendencia que se adelantaba.
- `hyperframes check` sin avisos. Fuentes ≥ 28 px.
- Pendiente: tres tomas de Google Flow opcionales (feed-scroll, pantallas-mercado, bolsa-ciudad) descritas en FLOW-PROMPTS.md. Sin validación del usuario.

## Versión 3: con tomas de Google Flow (2026-12-17)
- Tres clips generados en Flow (Omni 1.2 Flash, vertical 9:16, 4 s, 720×1280, 12 créditos cada uno, 36 en total): feed del teléfono (0,55–2,0 s), monitores con gráficos (4,0–5,5 s) y ciudad financiera al atardecer (8,2–9,6 s). Sin texto legible, tonos azul y cian.
- Corregido en la revisión: los subtítulos quedaban tapados por el clip (capas: presentador < Flow < logo y gráficos < subtítulos < cierre) y el logo navy se perdía sobre las imágenes oscuras (se apaga mientras dura cada corte).
- `hyperframes check` sin avisos; MP4 1080×1920 yuv420p, −14 LUFS, 21,5 s. Fotogramas del gancho, de los dos cortes y del cierre revisados.
- Las imágenes de Flow son generadas por IA y ilustrativas: no muestran resultados ni precios reales.
- Sin validación del usuario.
# Versión 4: rediseño didáctico (2026-12-17)

Cambio de enfoque tras la corrección del usuario sobre v2 y v3.
- Presentadora recortada sin fondo (`npm run recortar`), compuesta en un contenedor que se mueve: abajo en el gancho, pequeña abajo a la izquierda en las herramientas, abajo a la derecha en la oferta, al centro en la llamada.
- Tema «BOLSA / TRADING» gigante arriba desde el primer fotograma. Herramientas con logo y uso de una línea, cada una en su palabra. Oferta con su condición y el 50 % contando hasta 50. Cortinas de marca como transición en 6,95, 13,35 y 17,85 s.
- Tomas de Flow solo como fondo difuminado (teléfono, monitores, ciudad), sin tapar a la persona. Subtítulos ocultos donde el contenido repite lo mismo.
- Eliminado: velas decorativas y cortes de Flow a pantalla completa.
- Texto de los usos de cada herramienta («Análisis y automatización», «Lectura de gráficos», «Plataforma de trading», «Datos y seguimiento», «Apoyo en el análisis»): redacción propia y genérica, no viene de la grabación. Confirmar antes de publicar.
- Verificado: `hyperframes check` sin avisos; MP4 1080×1920, yuv420p, 30 fps, −14 LUFS, 21,5 s; 12 fotogramas revisados. Sin validación del usuario.

# Versión 5: fondos y estilo (2026-12-17)
- Fondos nuevos generados en Flow para cada parte (8 s, 24 créditos cada uno, 72 en total): ondas de luz y datos en el gancho, escritorio de estudio con laptop y gráficos en las herramientas, luces azul y cian en la oferta y el cierre. Ninguna parte queda en un solo color.
- Imágenes de Flow sin fondo (gratuitas): birrete y toro de vidrio. El modelo de recorte de personas falla con vidrio; se separaron del fondo blanco por luminancia conservando la transparencia.
- Logo CIIP LATAM presente en todo el video salvo la llamada final (grande en el gancho, 380 px arriba después).
- Texto: herramientas en paneles de vidrio numerados, título con degradado y barra, 50 % con degradado y brillo, condición con barra lateral, beneficios con check.
- Verificado: check sin avisos; 1080×1920, yuv420p, −14 LUFS, 21,5 s. Sin validación del usuario.

# Versión 7 (2026-12-17)
- Pantalla con clips de Flow (16:9, 4 s, 12 créditos cada uno, 72 en total): gráfico bursátil con «Bolsa de valores», y uno por herramienta en su palabra (código Python, plataforma de gráficos, plataforma de trading, hoja de cálculo, IA). Logos oficiales en fila; se enciende el que se nombra.
- Fuera el gráfico dibujado. Fondos en movimiento en oferta y cierre (monitores atenuados). «¡Matricúlate ya!» con aire sobre la cabeza (persona a 0,84).
- Subtítulos abajo, fijos. Sin validación del usuario.
