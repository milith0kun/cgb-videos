# Intros y cierres con voz · versión 2

Corrección solicitada: las versiones anteriores solo tenían diseño sonoro. Esta versión incorpora locución sintética femenina Deepgram Aura-2 Celeste, conservando imágenes, duración y resolución. Las primeras entregas se mantienen en su carpeta original.

Entradas: «CIIP LATAM», «GEOMINA LATAM» y «BIOMEDIC LEARNING». CIIP se genera como «sip latám»; GEOMINA como «Jeomína latám»; BIOMEDIC LEARNING como «Biomédic Lérning». La grafía de las marcas no cambia en pantalla.

Cierres:
- CIIP: «Conocimiento que se aplica. Conoce nuestros programas.»
- GEOMINA: «Tu siguiente paso empieza aquí. Conoce nuestros programas.»
- BIOMEDIC: «Formación para seguir creciendo. Conoce nuestros programas.»

La música/efectos de la primera versión bajan a 0,18 de amplitud antes de mezclar con la voz. El master es de aproximadamente −14 LUFS y pico −1 dBTP. La voz empieza al revelarse el logo en las entradas y a 0,45 s en los cierres. Se retira solo silencio exterior y se ajusta velocidad únicamente si hace falta, con límite de 1,18.

Verificación: decodificación completa de los seis MP4, revisión visual y nueva transcripción Nova-3 del audio mezclado final. Todas las frases se reconocen completas y terminan antes del final del video; CIIP se reconoce fonéticamente como «Ciplatam». No equivale a una validación humana del acento. revision-voz.json registra tiempos, guiones, transcripciones, velocidades y SHA256.

Reconstrucción desde el repositorio: primero regenerar la versión sin voz si no está disponible (ver la documentación de esa producción); después ejecutar `.venv/Scripts/python producciones/2026-11-08-intros-cierres/locucion.py`. Los WAV y transcripciones se conservan en `producciones/2026-11-08-intros-cierres/locuciones/`; se reutilizan sin una llamada nueva. Para regenerar voz desde cero se necesita DEEPGRAM_API_KEY local, nunca incluida en esta entrega.

Los archivos *-intro.mp4 y *-cierre.mp4 se montan por separado al comienzo y al final de otros videos. Los *-entrada-y-cierre.mp4 son muestras, sin contenido intermedio.
