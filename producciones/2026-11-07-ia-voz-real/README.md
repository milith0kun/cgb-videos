# Qué aprenderás · grabación real y animación correlativa

El usuario envió WhatsApp Video2026-11-07 at1.22.22PM.mp4 para usar su audio. La pista visual muestra un ambiente sin presentadora; se utiliza solo la grabación de voz. Se elimina la voz sintética de las versiones previas. El nuevo proyecto no llama a TTS y su HTML usa únicamente voz.mp3 derivado de la grabación y música-duck.wav.

## Tratamiento y sincronización

Se conserva el WAV original en assets/voz-real/grabacion-original.wav. Se retiran0,24s iniciales y la cola posterior a27,825s, conservando margen antes/después de la primera/última palabra. No se cambia la velocidad ni se clona la voz. Filtrado de graves/agudos, reducción leve de ruido y compresión suave; transcripción Nova-3 sobre la pista procesada para obtener tiempos reales. La comprobación de transcripción y niveles no equivale a escucha humana.

La voz dura27,585s y el bloque incluye0,65s de cierre. Sus límites y frases se recalculan desde esta grabación, no desde la voz IA. Subtítulos de1–3palabras limitados al ancho y la escena correspondiente. La transición a desplegar está ubicada alrededor de18,4s del audio; no comienza junto con RPA.

## Presentación nueva

Se retiran el retrato congelado, la pantalla partida, los contadores y la barra superior. Animaciones vectoriales y composiciones con profundidad muestran una idea que se transforma, una tarea automatizada, un agente que consulta datos, una aplicación que se construye, un flujo que se ejecuta/despliega y los elementos integrados en un producto final. Son visualizaciones conceptuales del aprendizaje, no capturas de sistemas reales ni resultados prometidos.

Se conservan CGB, Montserrat, navy/cian y los subtítulos amarillos del original. Los logos oficiales CGB/Python se usan como recursos, sin redibujarlos. La música tech-2 baja durante la narración y se limpia la zona media para dejar espacio a la voz. No se usa la parte visual de la grabación del usuario ni se añaden testimonios o imágenes de otra persona.

## Montaje completo

El diálogo de la presentadora se mantiene hasta el corte original39,6s, después del regalo sorpresa; entra la animación con la voz real y retorna el cierre «Escríbenos ahora». Solo se retira el primer fotograma negro del original, antes del habla. El archivo final es uno solo: video-integrado-voz-real.mp4. No se publican campañas ni se cambian ofertas.

## Reproducir y modificar

Desde la raíz: npm run regenerar:ia-voz-real. Imágenes, voz, música, fuentes y SVG se guardan localmente. No requiere servicios de IA para regenerar el video. La fuente de presentadora se comparte desde videos/2026-11-07-ia-que-aprenderas/assets/fuente/presentadora.mp4, ya versionada.

Proyecto editable: videos/2026-11-07-ia-voz-real. montar.mjs compone escenas/subtítulos desde timeline.json y assets/transcript.json. unir.py une el bloque y la fuente original, iguala sonido y masteriza. La transcripción original y la de la pista procesada quedan guardadas. La revisión del render y los resultados de decodificación se documentan en montaje.json y las capturas de entrega.

## Verificación final

72,501s, 1080×1920/30fps, 2175fotogramas decodificados sin cuadros negros. Bloque real desde39,567 hasta67,833s; retorno al CTA original. Master alrededor de−14LUFS/pico−1,8dBTP. Nova-3 sobre la mezcla exportada reconoce inicio, automatización, agentes, datos, web, RPA, despliegue y final sin omitir frases. Revisadas hojas del conjunto y capturas de automatización/aplicación/despliegue. La narración nueva procede de la grabación, sin llamadas a TTS.
