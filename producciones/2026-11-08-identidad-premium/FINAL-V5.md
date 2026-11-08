# Seis piezas institucionales finales · versión 5

Entrega exacta: tres entradas y tres cierres, uno de cada tipo para CIIP LATAM, GEOMINA LATAM y BIOMEDIC LEARNING. No se añaden muestras concatenadas a este paquete para evitar confundirlas con las seis piezas que se montarán en otros videos. Los originales y las versiones anteriores se conservan.

## Criterio de marca y mensaje

La entrada identifica la institución y su propuesta; el cierre deja una idea y una invitación concreta: «Conoce nuestros programas». No se inventan contactos, fechas, cifras ni promesas. Los lemas son propuestas editoriales. CGB Academy aparece como organización que alberga las instituciones, en un nivel visual secundario.

Se conserva el formato horizontal aprobado, 1920×1080 a 30fps. El tamaño se revisa por el contenido visible del logo, no solo por las dimensiones de su caja: en la versión anterior CIIP quedaba limitado por la altura del logotipo horizontal. La caja de entrada pasa a 1200×420 y la del cierre a 600×640. El panel de cierre aumenta a 760px, con margen exterior de 96px para el logo. No se deforma, redibuja ni recorta ninguna marca.

Los títulos de cierre se mantienen en dos líneas y se adaptan al espacio que deja el panel. Se reduce la decoración detrás del logo y se separan título, invitación y firma. CGB también aumenta su tamaño. La comprobación incluye el encuadre final y vista reducida; el texto diminuto integrado en algunos logos no puede mantener la misma legibilidad que el nombre principal al reducir todo el video a una pantalla pequeña.

## Audio y compatibilidad

Se copia exactamente la pista AAC de la versión 4, comprobada por hash de su flujo de audio. Se mantienen la voz natural a velocidad original y el piano discreto; no se vuelve a subir la música. La voz es sintética Aura-2 Gloria, no una grabación humana. Las fuentes de mezcla estaban niveladas por separado a −18 LUFS para voz y −38 para música antes del master. Las comprobaciones previas de voz y niveles están en la documentación de v4.

Exportación H264 Baseline, yuv420p, AAC-LC estéreo y cabecera al inicio, para facilitar la apertura. Los seis MP4 se decodifican completos. `revision.json` registra dimensiones, perfil, duración y SHA256. `revision-visual.jpg` permite comparar los seis encuadres. La revisión humana del usuario sigue siendo necesaria para valorar subjetivamente la voz y la música.

## Editables y reconstrucción

Los seis proyectos nuevos están en `videos/2026-11-08-final-<ciip|geomina|biomedic>-<intro|cierre>/`. La producción conserva el guion y la sincronía aprobados; la pista de audio proviene de `entregas/2026-11-08-identidad-audio-v4/`. Para reconstruir la v4, usar `corregir_audio.py` tras generar los visuales y locuciones v3.

Desde la raíz ejecutar:

1. `.venv/Scripts/python producciones/2026-11-08-identidad-premium/finales_v5.py preparar`
2. `.venv/Scripts/python producciones/2026-11-08-identidad-premium/finales_v5.py render`
3. `.venv/Scripts/python producciones/2026-11-08-identidad-premium/finales_v5.py revisar`

La etapa de render reutiliza un visual existente. Al cambiar el diseño, crear otra versión antes de volver a exportar. No se han publicado campañas ni modificado sus ajustes.
