# Revisión · Canasta académica CIIP LATAM · v3

Pedido (2026-12-22): transiciones más simples, softwares mejor presentados y sin cajas, regalo que se abre, voz sin eco ni ruido. La v2 queda intacta.

## Cambios
- **Regalo:** `fuente/regalo.py` separa la foto en tapa, cuerpo e interior. La tapa se levanta y queda apoyada; Excel, Python y ChatGPT salen de dentro.
- **Softwares:** logos sueltos, sin cubos ni fichas. En el pasillo cada uno se arma por piezas y baja a una fila. SQL usa un cilindro de base de datos (no tiene logo oficial).
- **Transiciones:** un solo fundido de 0,14 s. Fuera cintas, cascada de regalos, iris, zoom y subida de cámara, y sus sonidos.
- **Voz:** `herramientas/limpiar-voz.py` y `assets/voz.sh` generan `assets/voz.wav`.

## Comprobado en el MP4
- 1080×1920, 30 fps, H.264 yuv420p, 32,2 s, AAC de 2 canales, −13,7 LUFS, pico −2,0 dB.
- Pausas de la mezcla 4–6 dB más bajas que en v2 con la voz al mismo nivel (la música sigue sonando en ellas). En la voz sola, la cola tras las palabras baja mucho más.
- Hojas de fotogramas: apertura, cinco softwares, cinco transiciones, canastas y cierre.
- Corregido tras el borrador: Power BI no aparecía (identificadores repetidos), ChatGPT tapaba la cara y los fundidos largos mostraban dos caras.

## Límites
- La voz se comprobó con mediciones; no hubo escucha humana ni nueva transcripción.
- Python cruza el mentón un instante (≈0,1 s) al salir de la caja. Los letreros pasan por delante del logo al caer.
- Oferta tomada de la grabación: 3 cursos a elegir entre 10, sin costo adicional.
