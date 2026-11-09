# Qué aprenderás · versión condensada de aproximadamente 60 segundos

Petición: acelerar un poco y recortar el apartado añadido al video de la presentadora para que el conjunto sea más ágil. Se conserva la versión blanca v2 de 72,501 s y se prepara una nueva edición. Solo se condensa el bloque añadido; la intervención original y su llamada a escribir permanecen a velocidad normal.

## Resultado y criterio

La duración prevista es 59,967 s. El apartado añadido pasa de 28,235 s a 15,733 s. Se elimina la pregunta narrada —queda como título visual— y la frase introductoria genérica. Se conserva el núcleo completo sobre automatización, agentes de IA, bases de datos, aplicaciones web, RPA/Power Platform y despliegue. El final se deja en «Aplica todo esto en un proyecto final» y se retira su reformulación «tu propio producto digital funcional».

La duración es una decisión editorial, no una predicción de finalización. Un video más corto reduce tiempo requerido, pero no garantiza retención; la mejora real tendría que compararse con datos de reproducciones completas.

## Voz real, cortes y velocidad

Fuente: assets/voz.mp3 de la edición blanca v2, derivada de la grabación real enviada por el usuario. Se conserva una copia completa en assets/fuente/voz-real-completa.mp3 del nuevo proyecto. No se genera TTS ni se clona una voz.

Tramos conservados de esa pista: 7,36–21,15 s y 21,67–24,42 s. Los cortes de entrada dejan margen antes de las palabras y usan fundidos de 12–18 ms para evitar clics. El corte final cae en un valle de energía anterior al ataque de «tu», que comienza cerca de 24,46–24,48 s. La revisión de reconocimiento comprueba que el bloque termina en «proyecto final» sin una palabra cortada.

Solo la voz del apartado se reproduce a 1,08× mediante atempo, conservando el tono. Los subtítulos y cambios visuales se recalculan desde los tiempos originales con esos mismos cortes y velocidad. La cola tras el habla es de aproximadamente 0,4 s. El resto del video permanece a 1×.

## Presentación

Tres escenas agrupadas: automatización/agentes/datos; aplicaciones/RPA/Power Platform; despliegue/proyecto final. Los títulos cambian dentro de la escena con las palabras correspondientes. La aplicación permanece como referencia visual de la solución digital y reaparece como proyecto final. Se reutilizan las ilustraciones conceptuales ya generadas y aprobadas, sin presentarlas como pantallas de productos reales. Fondo claro, Montserrat, CGB legible y subtítulos de hasta tres palabras.

Se retiraron estados iniciales ocultos únicamente con tl.set a tiempo cero: el estado CSS de los elementos alternativos evita un salto o superposición en el primer fotograma. Se revisa ese cuadro además de los cambios de escena.

La composición final usa tres escenas internas dentro de un único index.html, con CSS global y una línea de tiempo principal explícitamente registrada. Esta estructura mantiene la presentación consistente entre vista previa y exportación. Se compara el MP4 real con las capturas y se comprueba también una zona de encuadre del primer fotograma.

## Montaje completo y comprobación

Fuente de la presentadora: videos/2026-11-07-ia-que-aprenderas/assets/fuente/presentadora.mp4. Se mantiene el tramo 0,0333–39,6 s, entra el bloque corto y vuelve el tramo original 39,6–44,2667 s. El único fotograma omitido del comienzo ya se omitía en la edición previa por ser negro.

La voz y el piano del apartado se nivelan por separado a −18 y −40 LUFS antes de mezclarse. La unión iguala los segmentos y aplica el master de −14 LUFS/pico −1 dBTP. Se comprueban los 1080×1920/30fps, audio, duración exacta, decodificación completa sin cuadros negros, transcripción del bloque en el MP4 final y fotogramas alrededor de las uniones. Las imágenes y medidas no equivalen a escucha humana. montaje.json guarda la duración real exportada, límites, métricas y SHA256.

## Reconstrucción

Proyecto nuevo: videos/2026-11-09-ia-que-aprenderas-corto/. Desde la raíz:

1. `.venv/Scripts/python producciones/2026-11-09-ia-que-aprenderas-corto/producir.py preparar`
2. `.venv/Scripts/python producciones/2026-11-09-ia-que-aprenderas-corto/producir.py render`
3. `.venv/Scripts/python producciones/2026-11-09-ia-que-aprenderas-corto/producir.py unir`
4. `.venv/Scripts/python producciones/2026-11-09-ia-que-aprenderas-corto/revisar.py`

Generar y montar no requiere servicios de IA; la última comprobación de transcripción utiliza la clave local de Deepgram, que nunca se incluye en los archivos. Se mantienen fuente, imágenes y guion anterior. No se publica ni modifica ninguna campaña.
