# Video original + Qué aprenderás · voz provisional

El usuario autorizó usar una voz de IA con el último guion aprobado y reemplazarla cuando envíe su grabación. Se conserva el diálogo de la presentadora y se inserta el bloque justo antes de «Escríbenos ahora», no después del cierre. La voz nueva es Aura-2 Celeste, no un clon de la presentadora.

El bloque provisional dura24,4s. Fuente original44,27s. Se retira únicamente el primer fotograma negro del original (1/30s, antes de comenzar el habla); no se eliminan frases de la presentadora. La condición y las promociones existentes proceden del original, sin ampliar lo ofrecido. El temario procede de la imagen adjunta y el usuario confirmó la relación con lo aprendido dentro del programa. No se atribuye explícitamente todo el temario a Programa360 ni se añaden350horas/fechas al nuevo guion.

Seis bloques gráficos corresponden a las frases del último guion; no son un listado numerado literal de los seis módulos del folleto. Los nombres de herramientas mostrados proceden del temario del usuario. Textos, diagramas y herramientas son editables, con colores navy/cian y Montserrat. El diálogo original conserva sus propios logos/subtítulos.

## Archivos

- videos/2026-11-07-ia-que-aprenderas/assets/fuente/presentadora.mp4: copia1080p de la fuente4K, sin reemplazarla.
- produccion.json: seis segmentos del último guion, voces y pronunciación.
- audio.py: genera voz provisional y alineación; no ejecutar cuando ya se haya recibido la voz humana sin adaptar el flujo.
- montar.mjs: monta las seis escenas a partir de timeline.json.
- unir.py: inserta el render del bloque en el video original y masteriza el resultado.
- entregas/2026-11-07-ia-que-aprenderas/guion-para-grabar.txt: texto humano definitivo solicitado.

## Reemplazar al recibir la grabación

Guardar el audio original del usuario en una ruta nueva. Convertir a48kHz sin recortar palabras, transcribir con Nova-3 y alinear al guion aprobado. Sustituir assets/voz.wav y voz.mp3; recalcular assets/transcript.json y timeline.json según las frases y pausas reales. Regenerar la música a la nueva duración y ajustar su descenso bajo la grabación. Ejecutar montar.mjs y revisar escenas/cortes. Exportar una versión nueva del bloque y ejecutar unir.py con ese render, recalculando el retorno al CTA automáticamente. No basta con poner el audio nuevo encima de los tiempos de la voz sintética.

## Regenerar el provisional guardado

Con dependencias instaladas, npm run producir -- videos/2026-11-07-ia-que-aprenderas reconstruye el bloque si no hay render. Después .venv/Scripts/python producciones/2026-11-07-ia-que-aprenderas/unir.py produce el video completo. Imágenes/fuentes/voces/fuente1080p locales; no hacen falta claves de IA salvo para nueva voz o nueva transcripción.

## Comprobación del integrado provisional

68,709s, 1080×1920/30fps, 2059fotogramas decodificados sin cuadros negros. El bloque va de39,567 a63,967s; luego retorna el CTA original. Revisadas capturas del montaje completo y las uniones. Master aproximadamente−14LUFS y pico−1,6dBTP. Transcripción por toma de la voz sintética confirma el último guion. Las celdas negras sobrantes de la hoja de revisión son relleno, no fotogramas del video. La fuente1080p se incluye como excepción explícita a la exclusión de MP4 para poder reconstruir el montaje; las exportaciones siguen excluidas.
