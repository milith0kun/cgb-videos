# Plantilla promo-premium (Reel 9:16, ~20 s)

Promo del ecosistema CGB: gancho con foto real → marca (3 barras) → CIIP → GEOMINA → BIOMEDIC →
certificado → placa final. Voz Deepgram, música `corporate-2` del kit, efectos y subtítulos con palabras clave.

Para reutilizarla:
1. Cambia `guion/voz.txt` y vuelve a generar la voz (`npm run voz`).
2. Vuelve a anclar los `data-start`/`data-duration` de `index.html` (escenas y efectos) a los tiempos de
   `assets/transcript.json`. Cada escena entra en la palabra que la nombra.
3. Revisa los tiempos internos de cada escena (etiquetas que aparecen en su palabra).
4. Música: `.venv/Scripts/python kits/explicativos/musica/biblioteca.py pista corporate-2 <duración> assets/musica.wav`
5. Ajusta `SIN_SUBS` en `compositions/subtitulos.html` si cambian los tramos con titular.
6. `npx hyperframes check` → snapshot → render → `npm run master -- <mp4>`.
