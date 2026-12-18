# Revisión final · Collage de capas corregido

## Resultado

Entrega: renders/cgb-collage-capas-corregido-final.mp4. H.264 1080×1920,60fps,1560fotogramas; AAC estéreo48kHz; contenedor26.10s y23.8MB. Master: −14.0LUFS y pico−1.0dBTP. Informe en renders/verificacion.json.

Se mantiene el collage del kit: Mundo/L, fondos distantes, grupos recortados transparentes, contexto de primer término, partículas, cámara e iris. Sin marcos ni fichas de fotografías. El experimento de fichas fue rechazado por el usuario y se conserva solo en experimentos/fichas; nunca se exportó como entrega.

## Correcciones de origen

Los recortes anteriores usaban perspectivas distintas para zapatos y piso; las sombras añadidas no lo corregían. Los objetos se ampliaban demasiado y aparecían fuera de su disciplina.

Ahora cada grupo RGBA conserva profesional, herramienta y apoyo físico: ingeniera+plano+mesa/patas/piso, geólogo+muestra en mano+rodilla/bota/grava+roca/libreta, investigadora+microscopio/bancada+taburete/pies/suelo. El fondo se separó de la misma referencia para conservar perspectiva y luz. Seis capas en CAPAS.json. Grupos con54–60%de transparencia. No se agrandan los instrumentos independientemente ni se usa el microscopio en minería.

Taller continuo0–9.6s; iris desde prototipo a mina, muestra en mano a laboratorio y ocular a conjunto. Conjunto final de actividades recortadas con fondos de papel, sin tarjetas. La ingeniera se reajustó para entrar completa y no ocultar la muestra del minero.

## Verificación

- TypeScript sin errores.
- Geometría de1560fotogramas:1675cámaras finitas, escala máxima del grupo1.050×delencuadre,115fotogramas de iris con origen en pantalla y profundidad mínima1560px. El cálculo no sustituye revisión visual.
- Generadas200muestras cada0.2s y cada0.05s alrededor de límites; abiertos los10mosaicos. Tras el ajuste del conjunto se abrieron muestras17/18/19.5/20.8s nuevas. Se revisaron además planos individuales ampliados.
- Auditoría visual independiente: herramientas a escala y en uso; apoyos reales; collage full-bleed sin fichas. Ribete coloreado de transparencia casi todo alfa1 e imperceptible sobre navy; no se apreció halo en el render.
- Del MP4 masterizado se extrajeron y abrieron siete escenas y doce momentos de transición. Se comprobó el último fotograma a1080px y390px: las cuatro marcas completas y legibles, proporciones intactas y presencia equilibrada.
- Voz y cuatro logos con SHA256 idéntico a la versión anterior antes del montaje. Se conserva narración, música y efectos; no se publicaron contenidos.

Revisión por imágenes, transcripción y medición técnica del audio; no se afirma escucha humana completa. Las personas y lugares son ilustrativos generados, no docentes ni instalaciones reales.
