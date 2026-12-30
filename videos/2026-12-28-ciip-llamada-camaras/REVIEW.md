# Revisión

- Entrega: `renders/ciip-llamada-camaras-final.mp4`, 44,1 s, 1080×1920, 30 fps, yuv420p, -13,4 LUFS, pico -1,4 dBFS.
- Edición: `editar.py` (cámara virtual, color, reducción de ruido, enfoque suave, cierre).
- Voz en off sobre tomas de oficina: 20,4-22,8 s, 24,4-27,2 s y 31,35-34,2 s.
- Audio original a -8,5 LUFS y +2 dBFS (saturado): recuperado en parte con `adeclip` y masterizado.
- Corregido tras ver fotogramas: web encima del logo en el cierre, logo contra monitor, cabello bajo el logo, disolvencias que duplicaban a la persona (ahora cortes directos).
- No revisado: escucha humana y contenido de lo que se dice (sin transcripción).

## v2 · voz en off del guion (2026-12-28)

- Entrega: `renders/ciip-llamada-camaras-v2-final.mp4`, 45,9 s, -12,9 LUFS, pico -1,5 dBFS. La v1 se conserva.
- Narradora Angélica (eleven_v3) y voz del encapuchado convertida a Renata (speech-to-speech), gasto aprobado (~230 créditos).
- Se conservan el timbre y las reacciones de ella. Pausa de 1,8 s con acercamiento sobre su mirada antes de la pared.
- Guiones: `voces.py` (generación) y `mezclar.py` (montaje).
- No revisado: escucha humana ni pronunciación con Nova-3 (no se aprobó ese gasto). No se transcribió lo que dice el chico: la conversión conserva sus palabras.

## v3 · palabras clave con resplandor (2026-12-28)

- Entrega: `renders/ciip-llamada-camaras-v3-final.mp4` (`palabras.py`), 45,9 s, audio igual que la v2.
- Solo en la primera parte (hasta 19 s), tomadas del guion. Tiempos estimados dentro de cada frase.
- Pendiente: palabras de la explicación en la pared; falta transcribirla o que el usuario pase el texto.

## v4 · palabras clave en todo el video (2026-12-28)

- Entrega: `renders/ciip-llamada-camaras-v4-final.mp4`, 46,7 s, -12,9 LUFS, pico -1,5 dBFS.
- Explicación transcrita con ElevenLabs Scribe (gasto aprobado): `audio/pared.json`.
- Corregido: la tarjeta de cierre tapaba «La voz de mi mamá, no» desde la v1.
- Orden actual: `editar.py` → `mezclar.py original base salida` → `palabras.py entrada` (intermedios fuera del proyecto).
- No revisado: escucha humana.
