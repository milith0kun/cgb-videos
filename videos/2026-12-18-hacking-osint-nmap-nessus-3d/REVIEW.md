# Revisión · OSINT, Nmap y Nessus (30 s, 9:16)

- Motor: HyperFrames + Three.js (escena 3D fotograma a fotograma con bloom) y texto/audio en HTML. Fondo navy, cian de marca, ámbar/rojo solo en vulnerabilidades.
- Voz: ElevenLabs `eleven_v3` Angélica (75 palabras, ~480 caracteres). Pausas largas recortadas y +22 % de ritmo con `guion/ajustar_voz.py` (voz original en `assets/voz-original.mp3`). Nova-3 entendió el texto; «Nessus» sonó «Nesos» y «CIIP LATAM» «Ciplatam» (sin escucha humana).
- Técnica: 1080×1920, 30 fps, 30,0 s, yuv420p, AAC, −14,0 LUFS (pico −5,8 dBTP). `hyperframes check`: 0 errores.
- Fotogramas revisados: hook, OSINT (pasivo/info pública), Nmap (escaneo/puertos), Nessus (vulnerabilidades/criticidad/prioridad/corrección), cierre.
- Correcciones hechas: título del gancho tapaba el ojo (se bajó la escena); radar cortado en el borde; tarjetas cortadas por el globo; panel de Nmap y barras de riesgo pisaban la palabra clave (se subieron); lupa opaca; brillo excesivo (bloom y halo reducidos).
- Pendiente/opcional: escucha humana de la pronunciación; el cierre muestra «Inscríbete» sin URL.

## v2 · 35 s (pedido: contestar la pregunta y cerrar con «para evitarlos, aprende a usarlas»)
- Guion: gancho → «Tus dominios, tus puertos abiertos y tus fallas.» (tarjetas 3D que aparecen en cada palabra) → OSINT → Nmap → Nessus → «Para evitarlos, aprende a usarlas en vivo, en el Diplomado de Ciberseguridad de CIIP LATAM.»
- Voz: se conservó la voz aprobada (gancho y cuerpo) y se generaron solo los dos tramos nuevos (≈ 160 caracteres, eleven_v3 Angélica), unidos con `guion/ajustar_voz_v2.py`; Nova-3 confirma el texto y los tiempos.
- Técnica: 1080×1920, 30 fps, 35,0 s, yuv420p, −14,0 LUFS. v1 de 30 s queda en `renders/v1-30s/`.
- Entrega: `renders/2026-12-18-hacking-osint-nmap-nessus-3d-v2-final.mp4`.

## v3 · 35 s (pedido: «¿qué debes hacer? → usar OSINT, Nmap, Nessus → con nuestro programa protegerás tus…»)
- Guion: gancho → respuesta (tus dominios, puertos y fallas) → «¿Qué debes hacer? ¡Pues usar OSINT!» → Nmap → Nessus → «Con nuestro programa de CIIP LATAM, protegerás tus redes, sistemas y datos.»
- Voz: cuerpo aprobado + tramos nuevos eleven_v3 Angélica (pregunta y cierre), unidos con `guion/ajustar_voz_v3.py`. «Usar OSINT» salió como «Zar Osint» en Nova-3; con «Pues usar OSINT» se entiende bien. Sin escucha humana.
- Escena: título superior cambia a «¿QUÉ DEBES HACER?»; el cierre añade un escudo con check en el centro de los tres pilares y las palabras TUS REDES / TUS SISTEMAS / TUS DATOS en cada palabra.
- Corrección del check: etiquetas cortas se pisaban (TUS REDES quedaba visible bajo TUS DATOS); `lab()` ahora acorta las transiciones en rótulos breves.
- Técnica: 1080×1920, 30 fps, 35,0 s, yuv420p, −14,0 LUFS. Entrega: `renders/2026-12-18-hacking-osint-nmap-nessus-3d-v3-final.mp4`. v1 y v2 quedan en `renders/`.

## v4 · 40 s (pedido: más tiempo para que las palabras no suenen entrecortadas)
- Causa del efecto entrecortado: la voz natural dura 44,2 s y la había comprimido a 33,9 s (pausas recortadas a 0,15 s y ritmo ×1,22).
- Ahora: ritmo ×1,12 y solo se recortan pausas mayores a 0,5 s (que quedan en 0,3 s). La voz termina en 38,8 s; el video dura 40,0 s.
- Las escenas 3D, los rótulos y los efectos se reanclaron palabra por palabra con una tabla de anclas (`guion/ajustar_voz_v4.py`; tiempos crudos obtenidos con Nova-3 sobre la voz sin acelerar). Se comprobaron fotogramas en 14 palabras clave.
- Técnica: 1080×1920, 30 fps, 40,0 s, yuv420p, −14,0 LUFS. Entrega: `renders/2026-12-18-hacking-osint-nmap-nessus-3d-v4-final.mp4`.
