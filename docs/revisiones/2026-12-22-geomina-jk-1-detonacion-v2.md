# Revisión · v2 (1-detonacion)

Pedido del usuario sobre la v1: más profesional, docente menos pixelado y en un solo lugar; lo dinámico debe ser la pantalla.

- **Docente:** la cámara original mide 240×135 px. Reescalado con Real-ESRGAN x4plus (local) mezclado al 72 % con el original para no alterar la cara; más pequeño, sin recuadro, y centrado por tramo en el mismo punto (`mejorar.py`, `centrar.py`).
- **Pantalla:** ventana fija; dentro se mueven la cámara, los barridos, el foco y las señales. Acercamiento máximo 2,5×.
- **Diseño:** logo y nombre permanentes, una sola franja de títulos, línea de avance y subtítulos fijos (`diseno2.py`).
- **Corregido en capturas:** barrido detenido sobre la pantalla, bordes visibles de la cámara, resto del logo antiguo, saltos de posición del rostro y luz del final del clip 2.
- **Duración:** 39,2 s. Mismos cortes y voz que la v1. Sin escucha humana.
- **MP4 final verificado:** 1080×1920, yuv420p, AAC, -13,8 LUFS, sin negros; 18 fotogramas revisados.
