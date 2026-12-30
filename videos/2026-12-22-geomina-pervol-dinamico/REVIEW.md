# GEOMINA · Perforación y Voladura 4.0 (presentadora, edición dinámica)

- Entrega: `renders/2026-12-22-geomina-pervol-dinamico-final.mp4` · 51,8 s · 1080×1920 · 30 fps · yuv420p · −14,0 LUFS · pico −4,6 dBFS.
- Fuente: `1221 (3).mp4` (48,3 s, ya montado con fondos). Se conserva entero y con su fondo; corte registrado con video-use usando Nova-3 (sin gasto de Scribe).
- Capas: video original < malla de taladros y ondas < persona recortada < titulares con ícono, logos de software < logo < subtítulos < barridos y destellos < cierre.
- Logos de software: recortados del video del anuncio activo de Meta (GEOM | PERVOL) y `marca/software/python.svg`.
- Sin Google Flow (no había sesión iniciada en el panel).
- Corregido en revisión: degradado inferior que tapaba a la persona, palabras gigantes detrás ilegibles, regalo sobre el logo, subtítulos solapados.
- Supuestos: cierre de matrículas, últimos cupos y beneficio gratis salen solo de la grabación. 350 h y 10 certificados salen del anuncio. La ficha web dice «Grabado, S/ 800» y el anuncio «en vivo»: no se muestra modalidad ni precio.
- Pendiente: validación del usuario y escucha humana de la mezcla.

## v3 (2026-12-22) · entorno minero y recorte nuevo

Pedido: presentadora en un entorno minero, íconos donde ella señala, sin líneas blancas ni rastros del recorte. El usuario entregó la toma sin montar (`1221 (3)(1).mp4`, copiada como `assets/natural.mp4`).

- Recorte: matte del modelo local más corrección por color en el pantalón, limpieza de pared y sombra, y reflejo suave del fondo (`componer.py`).
- Fondo: tomas de mina en movimiento del material del usuario (perforadora, voladura, túnel, tajo), según lo que se dice (`fondo.py`).
- Íconos y logos de software junto a sus manos (`generar.py`).
- Salida: `renders/2026-12-22-geomina-pervol-dinamico-v3-final.mp4`, 1080×1920, yuv420p, 51,8 s, −14,0 LUFS. `hyperframes check`: 0 errores. Revisada la hoja de fotogramas; no se escuchó de oído.
- Límites: en el lado izquierdo del pantalón el contorno puede verse algo irregular al ampliar; el video no muestra precio ni modalidad.

## v4 (2026-12-22) · íconos 3D, más cámara y color parejo

- Íconos y tarjetas de software en 3D propios (Three.js local, `icons3d/`), en hojas de 48 cuadros (`assets/i3d/`).
- Acercamientos y alejamientos en cada cambio de plano, con fondo en paralaje.
- Color: se quitaron el tinte por toma, el reflejo del fondo y los destellos; velo y barridos pasan detrás de la presentadora.
- Salida: `renders/2026-12-22-geomina-pervol-dinamico-v4-final.mp4`, 1080×1920, yuv420p, 51,8 s, −14,0 LUFS, `check` sin errores. Revisados fotogramas; no se escuchó de oído.

## v5 (2026-12-22) · zoom a cada punto señalado

- Cada ícono se ubica junto a la punta del dedo (medida en fotogramas con cuadrícula) y la cámara hace zoom a ese punto; entre gestos se aleja.
- Cada software aparece mientras se nombra y los seis juntos al alejar la cámara (31,9 s).
- Salida: `renders/2026-12-22-geomina-pervol-dinamico-v5-final.mp4`, 1080×1920, yuv420p, 51,8 s, −14,0 LUFS, `check` sin errores. Revisados fotogramas; no se vio en movimiento ni se escuchó.

## v6 (2026-12-22) · un solo texto e íconos sobre el dedo

- Pedido: quitar títulos duplicados y subtítulos, dejar solo palabras importantes, íconos justo sobre el dedo y sin repetidos (la v5 repetía el ícono bajo el título).
- Se quitaron subtítulos, antetítulos, ícono del título y las copias sueltas; queda una palabra clave arriba. Cada gesto tiene un ícono distinto.
- `seguir.py` sigue la punta del dedo cuadro a cuadro (`manos.json`). En gestos hacia la cámara el ícono va al lado para no tapar la cara.
- Sin íconos en gestos donde no señala (beneficio, sector minero). Los seis programas juntos solo aparecen en el cierre.
- Salida: `renders/2026-12-22-geomina-pervol-dinamico-v6-final.mp4`, 1080×1920, yuv420p, 51,8 s, −14,0 LUFS, `check` sin errores. Revisados fotogramas; no se vio en movimiento ni se escuchó.
