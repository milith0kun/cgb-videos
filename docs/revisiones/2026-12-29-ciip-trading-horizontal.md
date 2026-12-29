# CIIP · Bolsa de Valores y Trading · versión horizontal

- **Pedido:** pasar `kkk.mp4` (1:1, 2160×2160, 23,97 s) a horizontal sin estirar y construir los lados vacíos con el mismo estilo, sin cambiar nada.
- **Solución:** el cuadrado queda centrado a su tamaño en un lienzo 3840×2160. Cabecera y pie prolongan su degradado y la franja blanca llega al borde derecho. Los fondos se extienden con píxeles del propio video, reflejados en las juntas de los paneles o copiados en su perspectiva, y siguen el movimiento de cámara. Audio copiado sin recodificar.
- **Sin gasto ni servicios externos.** No se encontraron los clips de fondo originales en el equipo.
- **Retoque dentro del cuadrado:** solo los filos negros del borde (unos 6 px por lado; hasta 26 px durante la transición de 17,3–18,2 s), que en horizontal se verían como líneas verticales.
- **Heredado del original:** los 4 últimos fotogramas salen sin fondo ni bandas (presentadora sobre negro).
- **Proceso:** `herramientas/`: `track.py` (movimiento), `placas.py` y `lados.py` (lados), `montar.py` (`previa` / `final`).
- **Estado:** pendiente de aprobación.
