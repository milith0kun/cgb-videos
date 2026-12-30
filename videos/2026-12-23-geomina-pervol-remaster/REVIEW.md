# GEOMINA · Perforación y Voladura 4.0 · remaster (2026-12-23)

- Fuente: `Downloads/1221 (3)(2).mp4` (50,3 s). Se conserva su línea de tiempo (3 tramos, desfases 2,2 / 2,1 / 2,033 s medidos por correlación de audio).
- Presentadora: recorte de la toma original sin montar (`natural.mp4`, mismo audio), reutilizado de `2026-12-22-geomina-pervol-dinamico` (`persona.webm`). Sin halo del montaje. No hubo transcripción ni corte nuevos.
- Fondos: clips originales limpios del usuario (`gemini_generated_video_3e97d380, 06e96b30, 040218f9, 304dd4e3`), graduados (`preparar.py`).
- Manos: MediaPipe 0.10.21 en un entorno temporal aparte (`manos.py` -> `manos.json`).
- Logos: recortados de la referencia del usuario; Python y Power BI desde `marca/software/`.
- Íconos 3D: Three.js local en paleta de voladura (`icons3d/`).
- Composición: `generar.py` + `motor.js` (HyperFrames). Audio: `audio.py` (voz original limpia, música `cinematic-1` propia del kit, efectos sintetizados).
- Exportación: `exportar.sh` (render y masterizado; no pasó por `npm run producir`, que exige un corte nuevo de video-use).
- `hyperframes check`: 0 errores. Avisos: texto de las cápsulas pequeño mientras vuelan y última palabra del subtítulo con poco tiempo.

## Corregido en revisión
- Recortes de logos mal medidos; detalle de las cápsulas ilegible; logos e íconos que salían de la mano cruzando el rostro.

## Pendiente
- Validación del usuario y escucha de la mezcla.

## MP4 verificado
- `renders/2026-12-23-geomina-pervol-remaster-final.mp4`: 1080×1920, 30 fps, yuv420p, 50,4 s, −14,0 LUFS, pico −1,5 dBFS. Revisada una hoja de 24 fotogramas; no se vio en movimiento ni se escuchó.
