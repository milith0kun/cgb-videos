# Revisión del anuncio navideño de CIIP LATAM

## Decisiones y fuentes

- Una pieza vertical, con cortes en los segundos 4, 8, 13, 18 y 23. El texto y la voz siguen las seis escenas de PROMPT.md.
- El folleto de primer inicio respalda la fecha, las clases en vivo, la carga académica y las certificaciones (portada y página 3). La página 20 recoge el Programa 360 para nuevos estudiantes. El precio preferencial por cierre viene del pedido. Se conserva sin monto ni ahorro atribuido.
- [Ficha oficial de CIIP LATAM en CGB Academy](https://cgbacademy.com/catalogo/cursos/programa-de-alta-especializacion-ingenieria-de-software-y-automatizacion-inteligente-con-ia-2gwy) y COMPARATIVA.md. Las piezas de Meta se examinaron por fotogramas, texto y transcripción. Ningún anuncio se usó como escena.
- El modelo de diploma y los cuatro certificados son ilustraciones sin personas, QR, firmas ni datos personales. El ejemplo de Python y el flujo de automatización en la pantalla son didácticos. El origen de las ocho marcas figura en assets/logos/fuentes.json.
- La fotografía navideña de fondo es un recurso de Flow ya disponible en el proyecto de Navidad de CIIP del 18 de diciembre. El plató, las cajas, los lazos, los objetos y la cámara se animaron para esta pieza en Three.js. El render 3D se calculó a 1440 × 2560 px y redujo a 1080 × 1920. Se añadió la tipografía con HyperFrames.
- Se usó la toma original de Angélica (ElevenLabs, eleven_v3) del proyecto navidad-regalos-software-ia, con las mismas seis frases. Se ajustó cada tramo conservando la altura de voz. El reconocimiento original de Nova-3 recoge «Ciplatam» al cierre. La audición del archivo completo permite distinguir «sip latám». CGB Academy se presenta en pantalla. La locución solicitada solo nombra a CIIP LATAM.
- La música y los efectos son originales, sintetizados a 120 pulsos por minuto. Se usaron los recursos disponibles sin nueva generación de voz o Flow.

## Revisión visual previa

Se inspeccionaron las 18 posiciones de HyperFrames y la captura adicional del cierre en dos pasadas. También se inspeccionaron 24 capturas de movimientos y uniones. Ver revision/segunda.jpg y revision/tiempos.jpg.

Se corrigieron la intersección entre las esferas y los logos, las cintas que cruzaban el precio, el brillo del primer titular, la distancia de la firma, la continuidad del contador y el espacio del destello del botón. Se reparten los subtítulos por escena en la línea de tiempo. Las frases ya cubiertas por un titular se omiten en la franja inferior. El SRT contiene la narración íntegra.

Las certificaciones indican su condición de aprobación. Las horas llegan a 350 antes de oír «horas académicas». En el cierre se mantiene la fecha de inicio, la identidad de CIIP LATAM junto a CGB Academy y el botón de matrícula.


## Validación del archivo entregado

El MP4 final pesa 56 478 457 bytes. Tiene 900 fotogramas H.264 yuv420p a 30 fps, 1080 × 1920, 30,000 segundos exactos de audio y video. Audio AAC de dos canales a 48 kHz, volumen integrado de −14,02 LUFS y pico real de −3,89 dBTP. El registro reproducible está en `revision/control.json`.

Se revisó el audio extraído del MP4 durante los 30 segundos. La voz queda al frente, los cambios de escena tienen efecto de barrido y la despedida se oye completa. Se inspeccionó la hoja final de 12 fotogramas y se revisaron la apertura y el último fotograma a 1080, 640 y 390 px de ancho, además de la escena de software a tamaño reducido. Las dos firmas se distinguen. Los descriptores pequeños de los logos oficiales pierden detalle en vista móvil. No se detectaron fotogramas negros, congelaciones de 0,36 segundos ni silencios de 0,30 segundos.

HyperFrames registró cero errores y 26 de 26 comprobaciones de contraste aprobadas. Las dos advertencias son de organización de la línea de tiempo por tener cuatro grupos de subtítulos en cada una de dos pistas. Se comprobó su aparición en pantalla sin solapamiento.

No se publicó la pieza ni se modificó pauta publicitaria. La validación del usuario queda pendiente.

