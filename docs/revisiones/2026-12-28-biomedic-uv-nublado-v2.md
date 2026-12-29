# Revisión · ¿Nublado y sin bloqueador? · BIOMEDIC LEARNING · v2
Entrega: `renders/2026-12-28-biomedic-uv-nublado-v2-final.mp4` (máxima calidad) y `…-v2-redes.mp4` (45,9 MB). 46,7 s, 1080×1920, 30 fps, yuv420p, −14 LUFS.
## Corte
Cinco tomas del 26/12; corte propio con ffmpeg (`fuente/prepara.py`), sin Scribe ni video-use para no gastar créditos. Transcripción local con Parakeet. Se exporta con `render` + `master.py`, no con `producir`. En la toma 132959 cada persona está en un canal distinto (él, derecho; ella, izquierdo).
## Corregido al revisar
- Piel anaranjada: gradación suavizada. Textos al borde: reducidos. Velo inferior demasiado oscuro. «Repetición» sobre el cabello. Repisa flotante tras la montaña.
- Fondo navy visible unos fotogramas en cuatro transiciones: el iris termina antes del corte y los empujes no superan el margen del encuadre.
## Verificado en el MP4 final
Hoja de 47 fotogramas, transiciones a 15 cuadros por segundo, voz transcrita de nuevo, labios a ±26 ms, `hyperframes check` sin errores.
## Avisos aceptados
Subtítulos de 1,2 s por el ritmo natural del habla.

## v2 · solo audio (la imagen se copió de la v1 sin recodificar)
- «Y» repetida en 0:30: la palabra estaba partida entre dos tramos con un silencio en medio. Ahora cada frase va en un solo tramo con bordes en silencios reales.
- Quitadas dos sílabas sueltas (tras «mayor» y «salió»), respiraciones entre frases y los efectos con ruido sobre palabras; música y efectos más bajos bajo la voz.
- Sin la voz del chico al inicio. El usuario pondrá la suya: hueco de 0,3 a 4,2 s con la música rebajada. Los subtítulos de esa parte siguen en la imagen.
- El volumen se ajusta en `fuente/mezcla.py`; no se usa `master.py`.
- «En» duplicado («estudiando en… en Biomedic»): la segunda toma repetía la preposición; se quitó.
