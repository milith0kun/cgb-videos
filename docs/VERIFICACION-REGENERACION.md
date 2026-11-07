# Regeneración comprobada desde una copia limpia

7 de noviembre de 2026, Lima.

Se creó un clon local limpio del repositorio, sin `.env`, `.env.meta`, `.meta/`, dependencias ni renders heredados. Se instalaron las dependencias con `npm ci`, un entorno Python nuevo y `pip install -r requirements.txt`. Chrome y FFmpeg/FFprobe estaban instalados en Windows.

Se ejecutó `npm run regenerar:seis` desde el clon. Los seis proyectos V2 exportaron sus MP4, se decodificaron completos sin errores y se reconstruyeron seis GIF, portadas, fotogramas de revisión y la galería. Los recursos de las composiciones no tenían archivos faltantes ni rutas externas. Se examinaron los doce fotogramas de las secciones renovadas extraídos de los nuevos MP4.

Las 21 pruebas automatizadas también pasaron en el clon: cinco de Node y dieciséis de Python.

| Archivo | Duración | Formato |
|---|---:|---|
| Azure | 28,0 s | 1080×1920, 30 fps, H.264/AAC |
| Bioinformática | 27,6 s | 1080×1920, 30 fps, H.264/AAC |
| Ingeniería de datos | 27,5 s | 1080×1920, 30 fps, H.264/AAC |
| Trading | 28,5 s | 1080×1920, 30 fps, H.264/AAC |
| Minería | 27,7 s | 1080×1920, 30 fps, H.264/AAC |
| Automatización | 28,7 s | 1080×1920, 30 fps, H.264/AAC |

La reconstrucción usa las voces, imágenes, música, fuentes y logos incluidos. No llama a un servicio generativo ni a Meta. Cambiar voces o generar imágenes nuevas requiere los servicios correspondientes; la reconstrucción de los recursos existentes no necesita claves. El audio se valida mediante medición, no por escucha humana.

Instrucciones de instalación y repetición: [USAR-REPOSITORIO.md](USAR-REPOSITORIO.md).
