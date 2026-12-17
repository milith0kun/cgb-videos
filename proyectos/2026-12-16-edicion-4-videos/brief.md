# Brief de edición: 4 grabaciones de la presentadora CIIP LATAM

Fecha: 2026-12-16 · Marca: **CIIP LATAM** (parte de CGB Academy) · Estado: pendiente de aprobación

## Material de entrada (`entrada/`)
| Archivo | Duración | Qué se ve |
|---|---|---|
| `VID_20261216_122559.mp4` | 5,2 s | Presentadora de pie, mira a cámara, mueve las manos (toma muy corta, parece prueba o saludo) |
| `VID_20261216_122631.mp4` | 51,7 s | Habla a cámara con gestos, 7 pausas largas, termina con las manos atrás |
| `VID_20261216_122749.mp4` | 19,1 s | Saluda, mira su celular, termina caminando fuera de cuadro (movimiento borroso al final) |
| `VID_20261216_122819.mp4` | 24,8 s | Habla a cámara con gestos, cierre con dedos en alto |

Todas son verticales 9:16 (3840×2160 con rotación), 30 fps, audio AAC estéreo. Fondo de pared beige, polo azul marino con logo CIIP LATAM.

## Objetivo
Entregar cada grabación editada como video vertical 1080×1920 para redes y capacitación, con la identidad de CIIP LATAM, **sin inventar contenido**: solo se corta, se limpia y se viste con marca.

## Marca (de `marca/MARCA.md`)
- Paleta: Navy `#092A60`, Azul Acero `#146287`, Cian `#4DC4D3` (solo acento sobre fondo oscuro), Lienzo `#F9FAFB`, Blanco.
- Tipografía: Montserrat (`marca/fuentes/`), títulos 800/900, apoyo 600/700. Prohibidas Inter, Poppins, Outfit y serifas.
- Logos: `marca/logos/ciip/` (`ciip-horizontal-blanco.png` para esquina o cierre sobre navy; `ciip-vertical-color.png` sobre claro; `ciip-isotipo-*` como marca de agua). CGB Academy como organización que alberga: firma `marca/logos/cgb/cgb-horizontal-*.png` en el pie.
- Pronunciación confirmada: «sip latám» para CIIP LATAM, «Cegebé Académi» para CGB Academy. Los subtítulos llevan la escritura oficial.
- Zona segura vertical: texto importante entre y = 168 y y = 1330 px (la interfaz de la app cubre lo de abajo).

## Edición por video
1. **Transcribir** (ElevenLabs Scribe con video-use) y revisar el texto antes de cortar.
2. **Limpiar:** quitar muletillas, titubeos, tomas falsas y silencios mayores de 0,5 s; dejar respiros naturales de 0,2–0,3 s. No recortar palabras.
3. **Encuadre:** 9:16 a 1080×1920 con cámara estable; sin zoom que corte las manos.
4. **Color:** corrección suave (balance de blancos de la pared, piel natural, contraste moderado). Sin look estilizado.
5. **Audio:** voz limpia, volumen homogéneo a −14 LUFS.
6. **Subtítulos:** Montserrat 800, blanco sobre pastilla Navy, palabra activa en cian, dentro de la zona segura.
7. **Marca:** logo CIIP LATAM visible desde el primer segundo (esquina superior), entrada breve de 1–2 s y cierre de 2–3 s con logo blanco sobre navy y firma CGB Academy. En piezas formativas, sin CTA de venta.

## Revisión antes de entregar (obligatoria)
`ffprobe` (1080×1920, 30 fps, audio presente), fotogramas de inicio, mitad, cortes y final, comprobar logo legible a tamaño completo y reducido, subtítulos dentro de zona segura, ortografía y sincronía. Entrega en `salida/` como `v1`, nunca sobrescribir.

## Decisiones pendientes del usuario
- ¿Se publican por separado (4 piezas) o se unen en una sola (orden)?
- ¿Aplicar intro y cierre a las 4, o solo al primero y al último?
- ¿Las dos tomas muy cortas o con tropiezos (5 s y el final con celular) se descartan?
