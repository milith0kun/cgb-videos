# Integración visual con el video de la presentadora

Corrección autorizada: el bloque parecía otro anuncio. Se retira la barra de progreso, la numeración de módulos y los diagramas esquemáticos repetidos. Se usa un fondo navy continuo, logo oficial CGB blanco siempre visible, subtítulos amarillos del estilo del original y fotografías de la misma presentadora obtenidas del video aportado por el usuario.

Son fotogramas estáticos, no una grabación nueva de la presentadora ni animación de sus labios. La voz continúa siendo IA provisional (Celeste) con el último guion aprobado. Se mantienen oferta, diálogo, punto de inserción antes del CTA y duración. Al recibir la voz humana, sustituir el audio y alinear tiempos de animaciones/subtítulos de nuevo.

Se revisaron hojas de capturas, se corrigió el encuadre del segundo retrato para no cortar el rostro y se quitó un retrato con decoración promocional ajena al proyecto final. Se retiene el original íntegro salvo su primer fotograma negro ya retirado en V1.

Fuentes: el video del usuario y el temario adjunto, sin investigación externa ni campañas nuevas. Logo oficial de marca/logos/cgb/. La fuente de video1080p compartida es videos/2026-11-07-ia-que-aprenderas/assets/fuente/presentadora.mp4 (ya versionada), no depende de Downloads ni rutas externas.

Regenerar: npm run producir -- videos/2026-11-07-ia-que-aprenderas-v2 si aún no hay render; después .venv/Scripts/python producciones/2026-11-07-ia-que-aprenderas-v2/unir.py. Fuentes guardadas; no se necesitan claves para reconstruir esta versión. montar.mjs permite editar diseño y sigue timeline.json/transcript.json de la voz provisional.

## Composición final elegida

Se descartó la prueba con un retrato pequeño en un recuadro porque seguía pareciendo una pieza separada. La versión elegida utiliza fotogramas de la misma presentadora a pantalla completa, sin alterar labios ni generar otra persona. Se selecciona el plano de pared clara antes de aparecer decoraciones de Programa360. Fondo de contraste navy sobre la parte superior e inferior; rostro visible entre el encabezado y el contenido. Logo CGB oficial en la esquina, títulos grandes y subtítulos amarillos. Sin contador, barra superior ni láminas claras/oscuras alternadas.

El render revisado es renders/2026-11-07-ia-que-aprenderas-v2-coherente-v2.mp4; unir.py lo prefiere si existe y, si no, acepta la exportación estándar. Se conserva la voz provisional y el guion aprobados. La variante del recuadro queda como prueba interna, no como entrega adicional.

Se seleccionó finalmente el fotograma del segundo18, de pared clara, sin iconos promocionales junto al rostro. Los otros fotogramas probados se descartaron. El fondo inferior navy oculta los subtítulos originales del fotograma para no duplicar mensajes. La presentadora del nuevo bloque es una imagen fija; no se simula movimiento de labios ni se afirma que haya grabado las palabras nuevas.

Verificación del integrado final:68,714s, 1080×1920/30fps, 2059fotogramas decodificados sin cuadros negros. Bloque de39,567 a63,967s, cierre original conservado. Revisada captura real del MP4 final: logo visible, rostro sin textos encima, sin barra de progreso y sin símbolos de ofertas anteriores junto al rostro. Master aproximadamente−14LUFS, pico−1,6dBTP.
