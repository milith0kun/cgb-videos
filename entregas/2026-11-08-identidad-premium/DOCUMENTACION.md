# Identidad audiovisual · versión 3 · 8 de noviembre de 2026

Solicitud: dar más naturalidad a la voz y mejorar música, transiciones y presentación de CIIP LATAM, GEOMINA LATAM y BIOMEDIC LEARNING. Se conservan las versiones anteriores. Se crean seis piezas nuevas, entrada y cierre por institución, y tres muestras de ambas juntas.

## Dirección de marca

Sistema compartido de Montserrat, navy #092A60, lienzo #F9FAFB, azul acero #146287 y cian #4DC4D3. Logos oficiales locales, sin redibujar ni deformar. Firma discreta de CGB Academy, organización que alberga las tres instituciones. Entradas oscuras con revelación por barrido; cierres claros con panel lateral de marca y jerarquía de texto más marcada. CIIP usa geometría angular, GEOMINA líneas estratificadas y BIOMEDIC curvas suaves. Son motivos decorativos, no diagramas técnicos ni logos nuevos.

Los lemas son propuestas editoriales; no se presentan como lemas oficiales. No hay datos comerciales, precios, fechas ni promesas de rentabilidad. El cierre invita a conocer programas y escribir para más información, sin inventar contactos.

## Voz, música y sincronía

Locución sintética Aura-2 Gloria, en frases completas y con su velocidad original (1,0). Se prepararon muestras de Gloria, Olivia y Javier para comparar registros; sus archivos permanecen en esta producción. No se afirma que la voz sea una grabación humana. Se eligió una voz distinta de Celeste y se dejó espacio al final de cada frase. «CIIP LATAM» se genera como «sip latám», «GEOMINA LATAM» como «Jeomína latám» y «BIOMEDIC LEARNING» como «Biomédic Lérning».

Música: `pianoambient-2`, piano y ambiente del kit local autorizado; sustituye la firma anterior de notas electrónicas. Entrada y salida suaves y reducción automática de la música durante la voz. Un barrido sonoro discreto de la biblioteca coincide con la transición gráfica. No se añaden campanillas a cada texto. El master apunta a −14 LUFS y techo −1 dBTP.

Las entradas del titular y de «Conoce nuestros programas» se anclan a los tiempos Nova-3 de cada locución. La duración se ajusta a la frase y su respiración final; no se acelera la voz ni se recortan palabras para que quepa.

## Guion

- CIIP, entrada: «Con CIIP LATAM, convierte lo que aprendes en acción». Cierre: «Da el siguiente paso. Conoce nuestros programas».
- GEOMINA, entrada: «Con GEOMINA LATAM, impulsa tu siguiente paso profesional». Cierre: «Tu próximo desafío empieza aquí. Conoce nuestros programas».
- BIOMEDIC, entrada: «BIOMEDIC LEARNING. Conocimiento para seguir creciendo». Cierre: «Aprende hoy y sigue creciendo. Conoce nuestros programas».

## Entrega y revisión

Horizontal 1920×1080/30fps, H264/AAC. Las piezas `*-intro.mp4` y `*-cierre.mp4` se usan por separado en otros videos. Las `*-muestra.mp4` muestran ambas seguidas sin contenido intermedio. `index.html` permite reproducir las seis piezas y recorrer todos sus fotogramas. Los contactos agrupan cien fotogramas; las celdas sobrantes son relleno.

Se revisan capturas antes de exportar, se decodifican los seis MP4 completos, se comprueban duración y ausencia de cuadros negros y se transcribe nuevamente el audio mezclado final. El visor y la revisión visual comprueban composición, logos, márgenes, tipografía y estados finales. La voz/música se verifican por transcripción y medición; no se afirma una escucha humana ni que las métricas puedan garantizar naturalidad subjetiva. Los archivos `revision.json` y `*.nova.json` guardan la evidencia.

## Reconstrucción

Desde la raíz del repositorio:

1. `.venv/Scripts/python producciones/2026-11-08-identidad-premium/producir.py preparar`
2. `.venv/Scripts/python producciones/2026-11-08-identidad-premium/producir.py render`
3. `.venv/Scripts/python producciones/2026-11-08-identidad-premium/revisar.py`

Los seis proyectos editables están en `videos/2026-11-08-premium-<institución>-<intro|cierre>/`. `escena.html` es la plantilla de esta producción; `plan.json` contiene las duraciones y sincronías. Los WAV existentes se reutilizan; se requiere la clave local de Deepgram únicamente al regenerar voz o transcripciones que falten. Nunca se incorpora una clave al proyecto. La música y los efectos provienen del kit local, cuyo permiso está en `kits/explicativos/LICENCIAS.md`.

El render visual se reutiliza si existe. Para cambiar el diseño, conservar primero el proyecto anterior como una versión y generar un render nuevo. No se han publicado ni modificado campañas.
