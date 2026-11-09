# Identidad para formación · seis piezas nuevas · 9 de noviembre de 2026

El usuario aclaró seis videos en total: una entrada y una salida para cada institución. Esta colección está pensada para insertarse en talleres, cursos y diplomados. Se conservan todas las versiones anteriores.

## Objetivo y decisiones

La función cambia respecto de los anuncios: la entrada identifica y da la bienvenida; la salida agradece. Se retira «Conoce nuestros programas» y cualquier invitación comercial. No se anuncian certificados, avales, cifras ni resultados. El texto sirve tanto para una clase como para un curso completo, sin prometer una siguiente sesión.

Sistema visual claro y editorial: fondo #F9FAFB, Montserrat, navy #092A60 y acero #146287. El cian queda en el pie oscuro. Logos horizontales oficiales, íntegros y sin deformar; la variante navy de CIIP favorece contraste. Los nombres están visibles desde el primer fotograma, sin esperar a un barrido. Se equilibró el tamaño óptico: CIIP aumenta frente a la primera prueba, GEOMINA se reduce ligeramente y la firma CGB crece. CGB Academy aparece como organización que alberga las tres instituciones.

Un marco de lectura discreto y una sola revelación del mensaje evitan distracciones. El logo termina su movimiento de asentamiento antes de un segundo y permanece estable. El titular y la despedida se anclan a los tiempos de la voz. El último mensaje mantiene al menos dos segundos desde el comienzo de su aparición. El diseño es deliberadamente breve y sobrio para acompañar al docente.

## Guiones y voz

Entradas GEOMINA y BIOMEDIC: «Te damos la bienvenida a [institución]. Aprendamos para aplicar.» Entrada CIIP: «Te damos la bienvenida a CIIP LATAM. Aprendamos juntos.» La primera frase final de CIIP se sustituyó tras resultar ambigua en la transcripción de la mezcla.

Salidas: «Gracias por aprender con [institución]. Hasta pronto.»

Se compararon tomas Aura-2 Gloria y Olivia. Se eligió Gloria por claridad de nombres en la comprobación Nova-3 de esta frase; una toma candidata omitía CIIP. También se descartaron tomas de GEOMINA y BIOMEDIC en las que el reconocimiento no conservaba bien el nombre. Las grafías fonéticas se ajustan solo al contexto de estas locuciones: CIIP «sip latám», GEOMINA «Geo mina latám», BIOMEDIC entrada «Biomédic Lérning» y salida «Bio médic lérning». En pantalla se conserva siempre la escritura oficial.

La voz es sintética y se genera en frases completas. No se acelera, no se clonan personas ni se pegan sílabas. Se conserva un margen alrededor de la primera y última palabra. Las muestras y tomas descartadas se guardan en la producción; los seis WAV elegidos y sus tiempos están en los proyectos editables.

## Sonido y límites de la revisión

La voz se nivela por separado a −18 LUFS y el piano a −40 LUFS antes de mezclarlos, una diferencia de 22 LU para mantener el fondo discreto. El piano proviene de piano-2 del kit autorizado. Un gesto sonoro suave, filtrado y bajo acompaña la aparición del titular; su pico se coloca aproximadamente un fotograma después del inicio visual. No hay campanillas por cada texto ni música que suba entre frases. El master global apunta a −14 LUFS y pico −1 dBTP.

Se comprueban transcripción del MP4 mezclado, duración, decodificación de todos los fotogramas, ausencia de negro, perfil, estéreo y niveles. Se inspeccionan capturas completas y reducidas y se prueba reproducción en navegador. Las métricas y transcripciones no sustituyen una valoración auditiva humana ni garantizan percepción de naturalidad o resultados educativos. La claridad y la continuidad de marca son criterios de diseño, no resultados de un estudio con alumnos.

## Uso

Se entregan exactamente seis MP4 independientes, horizontal 1920×1080/30fps, H264 Baseline, yuv420p y AAC-LC estéreo. Insertar la ENTRADA antes de la clase y la SALIDA al terminar; no superponer otra narración a estas piezas. No contienen nombre, número o duración de una clase concreta para poder reutilizarlas.

El visor index.html permite reproducirlas y recorrer todos sus fotogramas. revision.json registra hashes, tiempos, transcripciones y medición de audio. revision-visual.jpg resume inicio, aparición del mensaje y final. El ZIP incluye seis videos y el visor con los fotogramas.

## Editables y reconstrucción

Proyectos: videos/2026-11-09-educativo-<ciip|geomina|biomedic>-<entrada|salida>/.

Desde la raíz del repositorio:

1. `.venv/Scripts/python producciones/2026-11-09-identidad-educativa/producir.py preparar`
2. `.venv/Scripts/python producciones/2026-11-09-identidad-educativa/producir.py render`
3. `.venv/Scripts/python producciones/2026-11-09-identidad-educativa/revisar.py`

Los audios, transcripciones y renders ya existentes se reutilizan. Para cambios de texto, voz o diseño, crear una nueva versión y generar sus recursos correspondientes; no reutilizar una toma cuyo guion cambió. Deepgram necesita la clave local únicamente cuando falta una voz o transcripción. Nunca se guarda una clave en las entregas. Música y efectos siguen la licencia de kits/explicativos/LICENCIAS.md; Montserrat conserva OFL.txt. No se publican campañas ni medios externos.
