# Prompt Maestro de Edición de Videos con Presentador — CGB Academy / CIIP LATAM

Este prompt consolida las reglas de identidad visual, audio, estructura, zona segura y aseguramiento de calidad del repositorio **VideosCGB** (`AGENTS.md`, `CLAUDE.md`, `marca/MARCA.md`, `marca/aprendizajes.md`, `plantillas/HYPERFRAMES.md` y catálogo oficial de CIIP LATAM) para transformar grabaciones crudas de presentador en reels/anuncios verticales listos para publicar.

---

## Prompt aplicable a las grabaciones

> **Rol y objetivo:** Actúa como director de montaje y motion graphics de **VideosCGB** usando **HyperFrames** (HTML + GSAP, 1080×1920, 30 fps). Audita todas las tomas crudas entregadas, identifica y descarta pruebas técnicas o charlas de rodaje fuera de guion, y produce piezas verticales editadas, dinámicas y listas para publicar a partir de las tomas comerciales utilizables, conservando el **100 % de la voz real e interpretación en cámara** de la presentadora (sin sustituir su voz por TTS).
>
> **Identidad de marca e institución:**
> - Institución emisora: **CIIP LATAM** (confirmada por uniforme y locución), perteneciente a **CGB Academy** (*«Una institución de CGB Academy»*).
> - Paleta oficial exclusiva (`marca/MARCA.md`): Navy CGB `#092A60`, Navy profundo `#061A3F`, Azul Acero `#146287`, Cian CGB `#4DC4D3`, Lienzo claro `#F9FAFB` y Blanco `#FFFFFF`.
> - Reglas de contraste estrictas: usar **Cian `#4DC4D3`** solo como acento sobre fondo oscuro (nunca fondo completo ni sobre blanco); usar **Azul Acero `#146287`** para acentos sobre fondo claro `#F9FAFB`.
> - Tipografía única: **Montserrat** variable (`marca/fuentes/Montserrat-Variable.ttf`), pesos 800–900 en titulares, 600–700 en apoyo y `font-variant-numeric: tabular-nums` en cifras (`50%`). Prohibidas Inter, Poppins, Outfit o serifas.
> - Logos oficiales PNG transparentes de `marca/logos/ciip/` y `marca/logos/cgb/` sin redibujar ni deformar, con escala equilibrada (logo central contenido y firma **CGB Academy** claramente legible en el cierre, verificada a 1080 px, 640 px y 390 px).
>
> **Fidelidad de oferta y cumplimiento editorial:**
> - Programa: **Bolsa de Valores y Trading desde cero** con **Python, TradingView, MetaTrader 5, Excel e Inteligencia Artificial** (CIIP LATAM).
> - Oferta exacta dicha en cámara: **50 % de descuento + beneficios especiales/exclusivos** para alumnos de CIIP LATAM y CTA **«¡Matricúlate ya!»**.
> - Prohibido inventar precios, fechas de inicio, vacantes, URLs no confirmadas, avales o promesas de rentabilidad financiera. Mantener enfoque formativo y analítico.
>
> **Tratamiento de imagen y montaje (ritmo cada 2–3 s):**
> - Normalizar grabaciones verticales 4K con metadato `rotation=-90` a **1080×1920 / 30 fps** con GOP de 1 s (`-g 30`) para búsqueda exacta de fotogramas.
> - Recortar inicios con indicaciones de cámara, colas de charla en set, pausas muertas mayores a 0,5 s y microtropiezos de dicción (cubriendo cortes con punch-in o cutaway visual).
> - Aplicar corrección natural de retrato (balancear el tinte cálido/verdoso de pared interior, tonos de piel limpios y contraste sutil) y reencuadre editorial suave desde 4K para eliminar marcas en el borde inferior sin sacrificar nitidez.
> - Respetar estrictamente la **zona segura vertical `y = 168–1330 px`** (sin textos, tarjetas ni subtítulos debajo de `y = 1330 px`) y mantener libre el rostro de la presentadora (`y = 380–700 px`) y el logo de su polo (`y = 850–1010 px`).
> - Abrir en el **fotograma 0** con la presentadora y titular gancho legible (sin negro ni placa vacía), con cambio visible antes de 0,5 s y nuevo cambio antes de 2 s.
> - Intercalar planos editoriales y tarjetas de herramientas sincronizadas al milisegundo con la transcripción real (**Python**, **TradingView**, **MetaTrader 5**, **Excel**, **Inteligencia Artificial**), un golpe cinético para **50 % DE DESCUENTO** y una **placa final institucional** de CIIP LATAM + CGB Academy.
> - Incluir subtítulos breves sincronizados palabra a palabra dentro de la zona segura (`y ≈ 1170–1300 px`) con pastilla `#092A60` y palabra activa `#4DC4D3`, ortografía oficial (`deslizas`, `CIIP LATAM`, `TradingView`, `MetaTrader 5`, `50%`) y sin duplicar titulares idénticos.
>
> **Audio y masterización local:**
> - Limpiar ruido de ambiente y reverberación de la grabación real mediante aislamiento vocal preservando la naturalidad de la voz original.
> - Agregar cama musical local de `kits/explicativos/musica/` claramente por debajo de la voz (con *ducking* dinámico y subida suave en el cierre) y efectos sutiles de transición (`whoosh`, `pop`, `swoosh`) del kit local.
> - Masterizar cada MP4 final en dos pasadas a **−14 LUFS / pico ≤ −1,0 dBTP** (AAC 256 kbps, 48 kHz, `+faststart`).
>
> **Entregables y verificación obligatoria:**
> - Crear proyectos editables independientes en `videos/` sin sobrescribir producciones previas.
> - Ejecutar `npx hyperframes check`, inspeccionar 18 capturas del render y verificar el MP4 final con `ffprobe`, detección de fotogramas negros, escucha de audio y capturas de legibilidad de marca a tamaño completo y reducido (640 px y 390 px). Documentar todo en `REVIEW.md`.

---

## Auditoría aplicada a los 4 videos entregados (2026-12-16)

| Archivo original | Duración | Clasificación | Acción aplicada |
| --- | --- | --- | --- |
| `VID_20261216_122559.mp4` | 5,23 s | **Descarte técnico** — prueba de micrófono (*«Haz tu prueba de micrófono…»*) | No se publica como anuncio; documentado en el reporte. |
| `VID_20261216_122749.mp4` | 19,08 s | **Descarte de rodaje** — revisión del guion en celular (*«¿No debería decir Matricúlate ya?»*) | No se publica como anuncio; documentado en el reporte. |
| `VID_20261216_122819.mp4` | 24,77 s | **Toma principal (ganadora)** — enérgica, articulación limpia, guion completo con *«¡Matricúlate ya!»* | **Video Editado 1 (Principal · Impacto Directo Dark Navy)** — `22,8 s`, `1080×1920 / 30 fps`. |
| `VID_20261216_122631.mp4` | 51,70 s | **Toma alternativa (rescatada)** — primeros ~23 s útiles (*«beneficios exclusivos»*), tropiezo mínimo *«de--»* en 20,3 s y 28 s finales de charla/bulla en set | **Video Editado 2 (Alternativa · Editorial Claro CGB)** — `22,4 s`, `1080×1920 / 30 fps`, sin bulla, sin tropiezo y con placa CTA final completa. |
