# Qué aprenderás · diseño blanco con voz real

El usuario aprobó la manera de mostrar los conceptos y pidió un estilo más profesional con fondos blancos e imágenes generadas de software. Se conserva exactamente la narración real, sus tiempos y la mezcla de la edición ia-voz-real.

## Cambio visual

Fondo blanco, títulos navy y acentos azul acero (sin amarillo/cian de bajo contraste sobre blanco). Logo CGB navy oficial. Subtítulos blancos en una pastilla navy de ancho ajustado al texto. Marcos de aplicaciones claros, sombras suaves y movimientos contenidos. Se mantiene el flujo conceptual de automatización, aplicación y despliegue, sin retrato congelado ni barra de progreso.

Se generaron dos ilustraciones con ImageGen integrada: software-profesional.png y automatizacion-profesional.png, guardadas dentro de assets/fotos. La primera muestra una laptop con ventanas de software; la segunda, procesamiento, datos y automatización. Se incorporan en las escenas de ideas, agentes/datos y producto final con acercamientos suaves; los pasos intermedios mantienen animación nativa sincronizada a la grabación. No se afirma que sean videos generados ni capturas reales de productos comerciales. Los prompts completos quedan en prompts-imagenes.json.

Se revisó el espacio entre titulares, imágenes y subtítulos. Se redujo el tamaño/altura de las imágenes para separar el borde superior del título y el inferior de los subtítulos. Se corrigió el contraste del texto APP sobre su fondo azul y de los indicadores de acción.

## Voz y montaje

No se genera voz nueva, no se cambia velocidad ni se edita el guion. Se mantiene el diálogo original de la presentadora, el punto de inserción cerca de39,567s y el cierre original después del nuevo bloque. Solo la sección añadida cambia a diseño blanco. La fuente original compartida permanece en videos/2026-11-07-ia-que-aprenderas/assets/fuente/presentadora.mp4.

## Regenerar

npm run regenerar:ia-blanco desde la raíz reconstruye este video con los recursos guardados, sin claves de IA. El proyecto editable está en videos/2026-11-07-ia-voz-real-blanco; montar.mjs produce el diseño según timeline.json/transcript.json; unir.py ensambla y verifica el video completo. Las versiones anteriores se conservan.

Verificación:72,501s, 1080×1920/30fps, 2175fotogramas decodificados sin cuadros negros. Se inspeccionaron capturas del bloque y del video completo. El hash del audio decodificado coincide exactamente con la versión anterior de voz real: el cambio es visual. Master aproximadamente−13,9LUFS/pico−1,8dBTP. Recursos sin dependencias externas.
