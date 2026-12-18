# Plan de edición — video Cyber Wow CGB Academy

## Estado

**Preproducción y análisis de fuente.** Aún no se ha editado ni exportado un video nuevo. El MP4 recibido se conserva intacto en `assets/fuente/video-original.mp4`; `audio-original.wav` es su audio separado, mono PCM a 48 kHz. La carpeta `analisis/` contiene la transcripción automática y los fotogramas de revisión.

## Fuente revisada

- Archivo recibido: `WhatsApp Video 2026-11-13 at 12.02.11 PM.mp4`.
- Duración: **12,16 s**. Video vertical **480 × 864**, H.264, aproximadamente 44 fps; audio AAC estéreo a 48 kHz.
- La relación del original ya es 9:16. La resolución es baja para una entrega 1080 × 1920; ampliar dimensiones no recupera detalle perdido. Conservar una textura natural y evitar sobreenfoque.
- Se examinaron 12 fotogramas, uno por segundo, del primer al último segundo. Ver `contact-sheet.jpg` y los archivos en `fotogramas/`.
- Se extrajo y transcribió el audio con Nova-3. **La transcripción automática no sustituye una escucha humana.** Nova-3 interpreta el nombre de la marca como «CGV Academy»; se espera CGB Academy, pero la pronunciación real debe comprobarse antes de cerrar el montaje.

## Contenido reconocido en el audio

> «Espera, antes de seguir buscando más ofertas, CGB Academy tiene algo para ti, está regalando mil membresías solo por el Cyber Wow, así que no te lo pierdas y regístrate ahora.»

Tiempos reconocidos (segundos):

| Tiempo | Frase / palabras | Función |
|---|---|---|
| 1,44–4,00 | «Espera, antes de seguir buscando más ofertas» | Gancho hablado |
| 4,32–6,08 | «CGB Academy tiene algo para ti» | Identificación y promesa |
| 6,08–9,04 | «Está regalando mil membresías solo por el Cyber Wow» | Oferta principal |
| 9,04–11,20 | «Así que no te lo pierdas y regístrate ahora» | Urgencia y acción |

Los límites son automáticos y pueden variar unos fotogramas. Consultar `transcripcion.json` para el tiempo por palabra.

## Lectura visual de los fotogramas

- Un presentador masculino entra desde una puerta de madera y habla a cámara; acompaña el discurso con gestos.
- La escena es real y directa, pero el fondo doméstico claro y el encuadre amplio no aportan por sí solos una identidad de campaña.
- El primer fotograma muestra la puerta sin el presentador; conviene empezar cuando ya aparece y sincronizar la voz desde «Espera».
- Hay material para acercamientos moderados en los gestos. Evitar tapar su rostro, manos o torso con títulos y tarjetas.
- El archivo es vertical y los subtítulos/llamada deben respetar las zonas seguras de Reels, especialmente el área inferior de interfaz.

## Propuesta de montaje

**Formato:** pieza vertical 9:16, duración objetivo de **10,5–11 s**, manteniendo la voz original. El recorte tentativo comienza alrededor de 1,35–1,44 s y termina alrededor de 11,5 s; confirmar los cortes escuchando y mirando los fotogramas inmediatamente antes y después. No acelerar la voz.

| Tiempo aprox. del montaje | Voz | Imagen y movimiento | Texto en pantalla |
|---|---|---|---|
| 0,0–2,6 s | «Espera, antes de seguir buscando más ofertas» | Abrir directamente sobre el presentador ya visible. Dos encuadres digitales hechos desde la misma toma (rostro al gancho y plano medio al continuar), con corte sobre el gesto y subtítulos palabra a palabra. | **¡ESPERA!**; subtítulo breve sincronizado |
| 2,6–4,7 s | «CGB Academy tiene algo para ti» | Rótulo de marca con el logo horizontal oficial; una línea de luz revela la marca junto al presentador. Si el recorte de fondo pasa una prueba de bordes, separar al presentador y probar un fondo de estudio CGB; si se ven halos o recortes, conservar la puerta y mejorar solo el encuadre/color. | **CGB Academy** / «Tiene algo para ti» |
| 4,7–6,1 s | «Está regalando…» | Primera imagen generada: laptop en un entorno digital de comunidad, con nodos y luz navy/cian. Parallax suave de 2–3 planos; el gesto del presentador motiva el paso a esta escena. Logo y palabra Skool van superpuestos como elementos tipográficos reales, nunca escritos dentro de la imagen generada. | **Cyber Wow** + marca legible |
| 6,1–7,7 s | «mil membresías… solo por el Cyber Wow» | Segunda imagen generada: tarjetas/pases digitales de membresía en profundidad. Las tarjetas se reúnen y revelan el contador tipográfico **1.000**; transición de morph o giro breve, escogida del catálogo de HyperFrames. | **1.000 membresías gratuitas** |
| 7,7–10,3 s | «No te lo pierdas y regístrate ahora» | Regreso al presentador sobre su gesto de cierre; tarjeta de acción compacta y logo oficial CGB Academy en el cierre, todo dentro de zona segura de Reels. Un flash editorial breve solo si ayuda a motivar el cambio al bloque de oferta; no mantener destellos decorativos. | **Regístrate ahora** + destino únicamente cuando esté confirmado |

### Dirección de arte definida

Hay tres propuestas visuales independientes para que el usuario defina el estilo antes de continuar: `assets/estilo/opcion-01-editorial-clara.png`, `assets/estilo/opcion-02-cinematica-3d.png` y `assets/estilo/opcion-03-comunidad-humana.png`. Comparar y corregir con `ESTILO-VISUAL.md`; ninguna opción está aprobada todavía. La primera exploración quedó marcada como rechazada y no se usará.

### Cuántos recursos visuales se prepararán

- **Dos imágenes generadas distintas**, no una: comunidad digital en laptop y tarjetas de membresía. Se diseñarán sin texto y sin logos embebidos para evitar errores; el logo oficial CGB y el rótulo «Skool» se componen después con tipografía nítida.
- **Tres tratamientos de la toma original**: apertura de rostro, plano medio y regreso al CTA. Se comparará un recorte con separación de fondo; el corte de fondo solo se usa si los bordes del presentador quedan limpios en movimiento.
- **Movimiento**: seguimiento digital moderado, capas con parallax, aparición de contador y tarjetas, subtítulos por palabra y dos transiciones con motivo (gesto/morph y, si hace falta, flash editorial). Sin zoom permanente, loops genéricos ni lluvia de efectos.
- **Marca**: usar `marca/logos/cgb/cgb-horizontal-color.png` o `cgb-horizontal-blanco.png` según contraste, preservando proporción y márgenes. El logo no se genera con IA ni se integra dentro de las imágenes generadas.
- **Audio**: música tech optimista muy baja, voz humana al frente, efectos suaves solo en el contador y el cambio de escena. No acelerar la voz.

## Tratamiento de audio

- Conservar la interpretación humana original como voz principal; no reemplazarla por TTS.
- Limpiar ruido con moderación, sin artefactos ni voz metálica; normalizar la voz y mantenerla al frente.
- Añadir música breve de energía tecnológica, muy por debajo de la voz, y efectos discretos sincronizados con el contador y una transición. No tapar consonantes ni saturar el cierre.
- Comprobar manualmente la pronunciación de **CGB Academy** y el empalme del inicio/final. La transcripción identifica «CGV», por lo que este punto queda pendiente.

## Afirmaciones y datos que requieren confirmación antes de exportar

1. Confirmar que la oferta sigue vigente durante la fecha de publicación del Cyber Wow.
2. Usar la condición conocida por el usuario: las membresías son para las primeras 1.000 personas que ingresen a Skool; confirmar si debe expresarse en esta pieza y cómo se accede.
3. Confirmar CTA final (URL, perfil o instrucción de acceso). La voz dice «regístrate ahora», pero no da un destino.
4. Confirmar si el presentador realmente dice «CGB Academy» y si la toma puede recortarse desde 1,35–1,44 s sin cortar el ataque de «Espera».

No añadir descuentos, porcentajes, cursos, fechas, resultados ni condiciones que no estén confirmados.

## Recursos y ruta del proyecto

- Fuente intacta: `assets/fuente/video-original.mp4`
- Audio extraído: `assets/fuente/audio-original.wav`
- Hoja de fotogramas: `analisis/contact-sheet.jpg`
- Fotogramas individuales: `analisis/fotogramas/`
- Transcripción: `analisis/transcripcion.txt` y `analisis/transcripcion.json`
- Script reproducible de transcripción con el servicio ya configurado: `analisis/transcribir.py`
- Propuestas visuales y criterios: `ESTILO-VISUAL.md` y `assets/estilo/opcion-01-editorial-clara.png`, `assets/estilo/opcion-02-cinematica-3d.png`, `assets/estilo/opcion-03-comunidad-humana.png`

## Puertas de calidad para la siguiente fase

- Revisar el corte contra voz e imagen; confirmar CGB Academy por oído.
- Comprobar marca, contador de membresías, subtítulos y CTA a 1080p y en una vista móvil reducida.
- Revisar cada cambio y el cierre en el MP4 exportado, no solo en la previsualización.
- Confirmar voz inteligible, música baja, ausencia de cortes/solapamientos y condiciones exactas de la oferta.

