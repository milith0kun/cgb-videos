# Automatización, aplicación y nube renovadas

El usuario pidió mejorar las tres secciones que seguían siendo demasiado básicas. Se mantiene la composición blanca, el logo CGB, los subtítulos y exactamente el audio real de la edición anterior.

## Nuevos recursos

ImageGen integrada generó tres ilustraciones originales, guardadas en assets/fotos: automatizacion-realista.png (flujo de documentos y procesamiento), aplicacion-realista.png (aplicación web y móvil en monitor/teléfono) y nube-realista.png (servidores, laptop y nube conectada). Prompts completos en prompts-imagenes.json. Son ilustraciones conceptuales con materiales realistas, no capturas de interfaces reales ni sistemas desplegados. No se inventan marcas, resultados o métricas.

Se sustituyen los cuadros Entrada/IA/Acción y el esquema de APP/nube plano. La app nueva aparece al decir aplicaciones web y vuelve en el proyecto final, dando continuidad. En RPA se mantiene la automatización hasta el momento en que la grabación menciona desplegar; entonces cambian título e imagen a la nube. Acercamientos y desplazamientos suaves acompañan cada frase. No se afirma generación de video3D: son imágenes generadas animadas en el montaje.

Se conservan márgenes entre títulos, ilustraciones y subtítulos. La primera prueba de RPA tenía una entrada lenta con opacidad reducida; se corrigió para mantener la imagen nítida y se conserva ese render como prueba interna.

## Reproducción

npm run regenerar:ia-blanco-v2 desde la raíz. Usa la grabación real y medios guardados, sin claves de IA. Proyecto editable: videos/2026-11-07-ia-voz-real-blanco-v2. montar.mjs produce las escenas; unir.py integra el bloque antes del CTA original. La fuente de la presentadora se comparte desde el proyecto original versionado. Las versiones anteriores se conservan.

Verificación final:72,501s, 1080×1920/30fps, 2175fotogramas decodificados sin cuadros negros. El hash del audio decodificado coincide exactamente con la versión blanca anterior. Capturas revisadas de automatización47,5s, app53,2s y nube59,4s, junto a la revisión general. Se conserva toda la grabación real y el CTA original.
