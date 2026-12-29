# Revisión · El topo despide el 2026 (v2, topo oficial)

Sustituye a `2026-12-24-geomina-topo-ano-nuevo` por dos correcciones del usuario: usar su topo oficial y un guion más natural, sin cortes ni prisa.

- **Mascota:** 14 poses creadas en Google Flow (0 créditos) con `marca/mascotas/05.png` como referencia. Cada una tiene una edición alineada con boca abierta y ojos cerrados (coincidencia ≥ 0,99). `dev/poses.py` recorta y prepara boca media, boca abierta y párpados; `assets/figura.js` las cambia como piezas de stop motion, a 12 pasos por segundo.
- **Voz:** una sola toma de 58,6 s, sin recortes; las escenas siguen sus tiempos reales. Nova-3 reconoce todas las frases y nombres.
- **Corregido en capturas:** halo blanco del pelaje, blanco dentro de los lentes, un ojo mezclado en la pose del detonador, colmillos en la pose de la taza y filo de luz demasiado marcado.
- **`hyperframes check`:** aprobado, 0 errores.
- **Límite:** la mezcla se comprobó con medidas (voz sobre música y −14 LUFS), no con escucha humana.
