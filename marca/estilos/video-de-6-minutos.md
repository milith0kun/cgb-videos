# Estilo «el vídeo de 6 minutos»

**Palabra clave:** «como el vídeo de 6 minutos» (o «estilo 6 minutos»). Es solo el nombre que le puso el usuario: no indica la duración, que depende de cada grabación.
**Aprobado por el usuario** el 2026-12-23 («me gustó»). Es uno de los tipos de estilo disponibles, no el predeterminado: se usa cuando lo pida.
**Referencia:** `videos/2026-12-23-geomina-pervol-remaster-v7-stickers/` (48,9 s). Código: `generar.py`, `motor.js`, `preparar.py`, `limpiar.py`, `audio.py`.

## Qué lo define
1. **Stickers donde la persona señala (regla principal).** Cada elemento nace en la mano o la punta del dedo, en su palabra, sigue la mano y sale al cambiar el gesto. Nunca sobre el rostro. Si señala arriba con ambas manos, va centrado sobre su cabeza.
2. **Íconos 3D tipo sticker** con placa petróleo, borde cian de neón, texto blanco en cursiva y detalles amarillos. Si el usuario entrega su lámina, se usa tal cual. Ancho 420–470 px.
3. **Cámara dinámica:** acercamiento o alejamiento en cada gesto (escala 1,0–1,34; persona 0,74–1,0), giro leve, movimientos de 0,2–0,5 s, y la persona se desplaza al lado contrario del sticker.
4. **Fondos reales del tema, a color y vivos,** uno por idea (cada 1–3 s), con transiciones entre clips (zoom, círculo, barrido, destello), desenfoque breve en el corte y contramovimiento. Velo ligero solo arriba.
5. **Palabras clave, sin subtítulos:** dos líneas en Montserrat 900 cursiva, blanca (76 px) y amarilla `#FFD21F` (108 px), con trazo petróleo `#06303F` y filo cian. Entran en su palabra; no se repite lo que ya dice el sticker.
6. **Logo** blanco de la institución arriba a la derecha, 400 px, todo el video.
7. **Efectos con motivo:** chispas y sacudida en voladuras, vibración, monedas, confeti en el regalo.
8. **Gancho desde el fotograma 0:** sticker grande al centro que vuela a la mano; la persona aparece antes de 1 s.
9. **Resumen:** las herramientas nombradas se reúnen en cuadrícula sobre la persona.
10. **Audio:** voz limpia y efectos, sin música; −14 LUFS.

## Cómo repetirlo
- Partir de la toma natural sin montar. Medir manos con MediaPipe y fijar a mano los puntos que no detecte; revisar una hoja con los puntos (`hoja_manos.py`).
- Pasar el recorte por `limpiar.py` (dedos completos, sin pared blanca). Sus zonas y umbrales están ajustados a esa toma: revisarlos en otra.
- Se conserva el lenguaje visual; textos, íconos, fondos, tiempos y cámara se hacen nuevos para cada grabación e institución.
