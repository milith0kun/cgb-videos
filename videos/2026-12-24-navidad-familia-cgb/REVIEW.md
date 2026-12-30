# Revisión
- Base: `fuentes/original.mp4` (0–3,6 s); después, mundo 3D propio con los bailes de las mascotas. Música: «We Wish You a Merry Christmas» (dominio público), arreglo propio; cortes al compás.
- Corregido: suelo blanco en los recortes, renglones pisados, guirnaldas y esfera tras textos y logos, estrellas junto a los logos del cierre, gorro del topo que se iba a la mano.
- MP4 final: 1080x1920, 24 fps, 26,25 s, yuv420p, -13,9 LUFS, pico -1,9 dBTP. Revisados 158 fotogramas (6 por segundo) y el cierre a 390 px. El audio se midió; no hubo escucha humana.
- Rehacer: `3d/recortes.py topo|gotita|buho`, `audio/partitura.py`, `node 3d/render.mjs film 8 0 0 assets/imagen.mp4`.
