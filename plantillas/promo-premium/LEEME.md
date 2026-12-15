# Plantilla promo-premium (Reel 9:16, ~20 s)

Promo del ecosistema CGB: gancho con foto real → marca (3 barras) → CIIP → GEOMINA → BIOMEDIC →
certificado → placa final. Voz Deepgram, música `corporate-2` del kit, efectos y subtítulos con palabras clave.

Para una producción nueva usa desde la raíz `npm run idea -- "<idea>" --marca cgb --tipo promo --plantilla promo-premium --nombre <slug>`. Edita solo la copia en `videos/<id>/`.

1. Escribe `guion/voz.txt` y genera la voz desde la raíz con `npm run voz -- videos/<id> videos/<id>/guion/voz.txt --motor deepgram`.
2. Vuelve a anclar los `data-start`/`data-duration` de `index.html` (escenas y efectos) a los tiempos de
   `assets/transcript.json`. Cada escena entra en la palabra que la nombra.
3. Revisa los tiempos internos de cada escena (etiquetas que aparecen en su palabra).
4. Genera música desde la raíz con `.venv/Scripts/python kits/explicativos/musica/biblioteca.py pista corporate-2 <duración> videos/<id>/assets/musica.wav`.
5. Ajusta `SIN_SUBS` en `compositions/subtitulos.html` si cambian los tramos con titular.
6. Cuando la producción esté lista, marca el brief y sigue la [revisión y exportación local](../../plantillas/HYPERFRAMES.md).
