# Corrección de escala · seis piezas educativas · 9 de noviembre de 2026

Petición: el logo central se veía demasiado grande y la firma de CGB del pie apenas se distinguía. Se corrigen las seis piezas, conservando su narración, música, duración y sincronía. Los archivos anteriores permanecen en su carpeta original; los corregidos se entregan en identidad-educativa-escala-v2.

El centro pasa aproximadamente al 80% de sus dimensiones anteriores en CIIP y GEOMINA. BIOMEDIC se reduce cerca del 30% para igualar su ancho visible con las otras marcas. Todas conservan su proporción y se encuadran sin recortar el logo. El tamaño se valida sobre el contenido visible, no solo sobre la caja CSS.

La firma CGB anterior quedaba limitada a 68px de alto aunque su caja tuviera 230px de ancho: el PNG completo mide 1600×631. El nuevo contenedor permite 126px de alto, casi el doble, y conserva 48px de margen inferior. La franja del pie aumenta de 150 a 190px; la separación y el texto se recolocan para evitar solapamientos. La firma larga sigue siendo secundaria frente a «CGB» y a la institución.

Se revisan proporciones a 1920×1080 y reducciones a 640 y 390px de ancho. Los MP4 mantienen 16:9, H264 Baseline, yuv420p y AAC estéreo. La galería ajusta el reproductor al ancho y alto de la ventana mediante object-fit:contain: no estira ni recorta el video.

La pista AAC de cada pieza se copia exactamente de la versión educativa anterior y se verifica con hash de su flujo: no se vuelve a subir música ni a generar locución. Se comprueban decodificación completa, dimensiones y reproducción en navegador. Los JPG de revisión muestran inicio, mensaje y final, además de una vista de 390px. revision.json registra hashes y duración.

Los proyectos editables están en videos/2026-11-09-educativo-escala-v2-<marca>-<entrada|salida>/. El archivo escala-v2.css contiene los ajustes. Desde la raíz ejecutar escala_v2.py preparar, render y revisar dentro de producciones/2026-11-09-identidad-educativa/. Para reconstruir desde cero se necesitan los MP4 educativos originales, generables con producir.py de esta misma producción. No hacen falta nuevas llamadas de voz para esta corrección.
