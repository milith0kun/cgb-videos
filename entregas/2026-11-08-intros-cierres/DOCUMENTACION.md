# Tres conjuntos de entrada y cierre · 8 de noviembre de 2026

Alcance aplicado: una entrada mejorada y un cierre nuevo para cada institución (CIIP LATAM, GEOMINA LATAM y BIOMEDIC LEARNING). Se entregan seis piezas separadas y tres muestras cortas de entrada+cierre, sin contenido de un curso entre ellas. Los originales se conservan íntegros.

## Estudio de originales

- CIIP:11,243s,1920×1080/24fps,269fotogramas decodificados. Fondo desenfocado con espera prolongada antes del logo, logo por trazos y barrido final. Pista digital silenciosa. Los últimos14fotogramas son negros; se excluyen de la entrada nueva. Se utiliza5,30–10,15s:145fotogramas a30fps,4,85s aproximadamente.
- GEOMINA:4,183s,1920×1080/60fps,246fotogramas decodificados. Círculos de color revelan el logo y pasan a blanco. Pista digital silenciosa. Los primeros11fotogramas son negros; se utiliza0,20–4,10s:117fotogramas a30fps,3,90s.
- BIOMEDIC:5,48s,3840×2160/30fps,164fotogramas. Montaje de salud, transición cian y logo sobre blanco. Conserva sonido original a nivel bajo y se añade diseño sonoro. Corte0–5,20s:156fotogramas a30fps. Salida1080p sin recortar ni deformar las personas.

## Cambios y diseño sonoro

Se conserva el formato horizontal16:9 de los tres originales. No se fuerzan a vertical. Se eliminan esperas y cuadros negros donde corresponde y se normalizan entregas a1920×1080/30fps H264/AAC.

Se crean firmas sonoras originales por síntesis determinista (ondas, notas y barrido suave), distintas por institución: CIIP registro medio/tecnológico, GEOMINA notas más graves y BIOMEDIC registro más luminoso. Acentos al inicio y en la revelación del logo, envolventes suaves y salida sin corte brusco. BIOMEDIC mezcla su sonido original a0,22 antes del master; CIIP/GEOMINA reciben una pista completamente nueva porque la fuente era silenciosa. Master loudnorm con objetivo−14LUFS/pico−1,7dBTP; por la brevedad de los stingers las mediciones pueden variar alrededor del objetivo. Sin música comercial externa ni locución sintética/clonada. El audio se ha comprobado mediante medición/decodificación, no escucha humana.

## Cierres nuevos

Tres cierres animados de6s, cada uno con logo oficial, Montserrat, fondo claro, contraste navy/azul acero y texto propio. Los textos son propuestas editoriales, no lemas oficiales acreditados. CTA genérico «Conoce nuestros programas / Escríbenos para más información», sin inventar teléfonos, enlaces, avales o fechas. Movimiento de marca, entrada escalonada del texto, motivo circular suave y firma sonora de salida. Se utilizan variantes oficiales locales de los logos, sin redibujarlos.

## Revisión completa

Se extrajeron todos los fotogramas, sin muestreo:679de los originales y958de las piezas nuevas, total1637. El visor index.html permite seleccionar cada pieza, avanzar con deslizador/botones y ver su índice y tiempo. Las hojas agrupan100fotogramas para inspección rápida; sus celdas negras sobrantes son relleno y no se cuentan como video.

Los seis clips nuevos se decodificaron completos sin cuadros negros. Se inspeccionaron las hojas de los originales y los cierres exportados, logos, titulares y márgenes. revision.json registra recuentos, FPS, duración, negros y SHA256. Se conservan los fps nativos al inspeccionar originales; las entregas se estandarizan a30fps.

## Uso y reconstrucción

Entregas: *-intro.mp4 y *-cierre.mp4 son piezas independientes para montar al inicio/final de un video. *-entrada-y-cierre.mp4 es solamente la muestra de ambas juntas. Los cierres son editables en videos/2026-11-08-cierre-<ciip|geomina|biomedic>/index.html, con fuentes/logo/scripts locales.

Desde la raíz del repo, con npm ci y el entorno Python/FFmpeg disponibles, ejecutar .venv/Scripts/python producciones/2026-11-08-intros-cierres/producir.py; luego node producciones/2026-11-08-intros-cierres/galeria.mjs. No requiere claves de IA ni acceso al ZIP externo. Los originales de entrada están en originales/ de esta producción y config.json conserva cortes y sincronía. Si se modifica un cierre, crear una versión nueva o conservar el render anterior antes de volver a exportar: producir.py reutiliza renders existentes.

Las mejoras no requieren generación de imágenes: las identidades y animaciones de los originales son la referencia; se preservan los logos y se amplían con tipografía nativa y sonido original. No se ha publicado ni modificado ninguna campaña.
