---
name: edicion-presentador
description: "Edita grabaciones de una persona hablando (anuncios, reels, clases) en VideosCGB: analiza las tomas en bruto, cruza la campaña activa de Meta (conexión CGB Leads) y la ficha de cgbacademy.com, corta con video-use, recorta a la persona, ilustra cada frase con imágenes de Google Flow sin fondo y exporta con HyperFrames. Úsala cuando el usuario mande videos para editar."
---

# Edición de grabaciones con presentador

**Referencia aprobada** («está mucho mejor», 2026-12-18): `videos/2026-12-18-ciip-trading-anuncio/`, con su `REVIEW.md`, `flow-prompts/` y el análisis `fuentes/2026-12-16-ciip-trading/OPCIONES.md`. Úsala como **método**, no como plantilla: cada video se diseña para su grabación.

**Estilos guardados por el usuario** (solo cuando los pida por su palabra clave): «como el vídeo de 6 minutos» → [marca/estilos/video-de-6-minutos.md](../../../marca/estilos/video-de-6-minutos.md). Tiene prioridad sobre el diseño descrito abajo.

## Reglas de trabajo (pedido expreso del usuario)

- **Antes de editar** lee `marca/criterios-de-edicion.md` (correcciones acumuladas). Si `repos/video-use` no está en la PC, corta con `grabacion analizar` y `grabacion montar`.
- **El repo es su editor.** Cuando manda grabaciones y pide el video, se hace todo el flujo hasta el MP4, **sin preguntar** lo que el proyecto ya define: motor, estilo, fuente de imágenes, voz, música y estructura. Solo se pregunta un dato indispensable que no exista en la grabación, en Meta ni en la web.
- **Siempre desde las tomas en bruto.** Nunca se parte del diseño de una versión anterior (v2, v5…). Un corte o una transcripción ya hechos se reutilizan solo si salen del mismo análisis de las tomas, y se dice.
- **Confirmar solo gastos de pago**: Scribe/ElevenLabs, Deepgram nuevo y clips de video de Flow. Las imágenes de Flow son gratis y no se preguntan.
- **«Nada de IA»** significa nada de clips de video IA que tapen a la persona ni fondos exagerados. Las **imágenes sin fondo que ilustran cada frase** son lo que el usuario quiere.

## 0. Análisis (escribe `fuentes/<fecha>-<tema>/OPCIONES.md`)

1. **Inventario.** Si llega un ZIP, compara nombre y tamaño con lo que ya hay en `fuentes/`; si son las mismas tomas no lo vuelvas a extraer. `ffprobe` por toma: duración, resolución, fps y audio.
2. **Qué dijo.** Transcripción Nova-3 por toma (`.venv/Scripts/python herramientas/transcribir-deepgram.py <carpeta>/analisis <tomas…>`; reutiliza la que exista). Por toma anota: el guion, las frases limpias, los tropiezos («50 de--»), los ensayos, las indicaciones de rodaje y lo que falta («Matricúlate ya»). Descarta las pruebas de micrófono y el detrás de cámaras.
3. **Mejor corte.** Combina lo mejor de cada toma: el gancho de una y el cuerpo limpio de otra, cortando en límites de palabra.
4. **Meta.** `npm run meta:activas` y `npm run meta:recuperar -- <ID> --descargar` de la campaña del tema. Anota el objetivo real (conversación por WhatsApp, lead), el costo por resultado de cada anuncio, el texto, el CTA, el teléfono o enlace, y cómo es el video actual (míralo en una hoja de fotogramas).
5. **Ficha oficial.** cgbacademy.com se carga con JavaScript: busca el slug en `investigacion/2026-11-07-catalogo/catalogo-completo.json` y lee la página con Playwright usando `chromium.launch({ channel: "chrome" })`. Confirma el nombre del programa, las horas, los certificados, la modalidad, el inicio y las herramientas. Lo que solo dice la grabación (p. ej. un descuento) se marca como **supuesto**.
6. **Opciones.** De 2 a 4, con objetivo, tomas y tiempos, gancho literal, duración, evidencia e hipótesis. Si el usuario ya pidió el video, produce la recomendada sin esperar.

## 1. Proyecto, corte y persona

1. `npm run idea -- "<idea>" --marca <marca> --tipo grabacion --nombre <tema>`. La fecha la pone `idea`: no la repitas en `--nombre`.
2. Corte con video-use (`repos/video-use`): Scribe solo de las tomas que se van a usar, `edl.json` con los tramos elegidos y su motivo, color `neutral_punch`. `npm run grabacion -- video-use videos/<id> fuentes/<…>/edit/edl.json` pone transcript y subtítulos y ajusta a 30 fps.
3. `npm run recortar -- videos/<id>/assets/presentador.mp4 videos/<id>/assets/presentador-alpha.webm` en segundo plano (≈2 min) mientras se preparan las imágenes.

## 2. Imágenes de Flow que ilustran cada frase

1. Abre `assets/transcript.json` y haz una **tabla frase → imagen**: un objeto concreto por idea dicha (celular para «deslizas la pantalla», persona de espaldas con laptop para «otras personas aprendiendo», lupa sobre un gráfico al alza para «identificar oportunidades», reloj de arena para «¿qué estás esperando?», estación de trading para «bolsa de valores y trading», regalo para «beneficios»). Añade un **fondo 9:16** de un lugar real y sobrio, desenfocado (p. ej. una oficina de trading de noche).
2. Un `.txt` por imagen en `videos/<id>/flow-prompts/`. Objetos: «Genera una imagen cuadrada 1:1: <objeto>. Fondo blanco liso y uniforme, objeto completo y centrado con margen, iluminación de estudio suave, fotorrealista, tonos azul marino y cian, sin texto, sin números legibles, sin logotipos, sin marcas.» Personas siempre de espaldas, sin rostro.
3. Chrome de depuración con Flow abierto (`curl http://127.0.0.1:9222/json/version`). `npm run flow:imagenes -- <proyecto-flow> flow-prompts/*.txt` envía los prompts de uno en uno, nunca aprueba gastos y espera a que cada uno termine. Cada prompt da 4 variantes.
4. `npm run flow:bajar-imagenes -- <proyecto-flow> fuentes/<…>/flow/imagenes-<fecha> 28` baja los originales (2048 px) y arma `hoja.jpg`. **Abre la hoja y elige** una por idea. Descarta las de otras sesiones y los símbolos decorativos (toro, birrete).
5. Recorte: `npm run recortar-objeto -- img.jpg videos/<id>/assets/imagenes/<nombre>.png --opaco` para objetos sólidos (personas, muebles, cajas, celulares); sin `--opaco` para vidrio y lupas. Revisa los recortes sobre fondo navy antes de usarlos. El fondo va como JPG 1080×1920.

## 3. Composición (HyperFrames)

Capas: fondo de Flow atenuado (`brightness(0.42) blur(3px)`, con cámara lenta) + velo navy < tema detrás de la persona < persona < escena (objetos y textos) < logo < subtítulos < cierre. Un solo grupo de gráficos (`compositions/escena.html`).

- **Gancho:** tema grande («BOLSA DE VALORES / Y TRADING») bajo el logo, legible desde el fotograma 0. La persona a un lado (escala ≈0,75) y en el otro las imágenes de cada frase, **cada una entrando en su palabra exacta** y con una animación que la explica (el celular sube como al deslizar, la lupa entra y brilla en «oportunidades», el reloj gira en «esperando»).
- **Explicación:** persona pequeña abajo a un lado (0,6); objeto principal arriba. Las herramientas nombradas salen de la imagen (los logos oficiales de `assets/software/` brotan de los monitores hacia una fila) y su nombre aparece grande junto a ella.
- **Oferta:** condición + cifra que cuenta + «de descuento»; el objeto de beneficios entra en su palabra.
- **Llamada:** persona al centro (≈0,86), «¡MATRICÚLATE YA!» arriba sin tocar la cabeza; el logo se aparta.
- **Cierre (≈3,5 s):** datos confirmados de la ficha (horas, certificados, modalidad, inicio), CTA de la campaña (WhatsApp de los anuncios activos), logo de la institución y firma CGB.
- Cortinas de marca en cada cambio de plano; persona que se desplaza, nunca saltos. Subtítulos fijos abajo (y≈1500) y ocultos (`SIN_SUBS`) donde la pantalla dice lo mismo. Efectos en su palabra; música local (`biblioteca.py pista tech-2 <s>`).
- GSAP: en todo `fromTo` que no empiece en 0 usa `immediateRender: false`, o se pinta desde el fotograma 0 (destellos y aros visibles todo el video).

## 4. Revisión y entrega

1. `npx hyperframes check` sin errores; `snapshot --at` en cada frase con imagen, en las transiciones, las herramientas, la oferta, la llamada y el cierre. **Abre las capturas** y busca: textos que rozan el cabello o se parten mal, objetos que tapan brazos o cara, halos de recorte y bordes.
2. `brief.json` con hechos confirmados y pendientes, `estado: "listo"`, `npm run producir -- videos/<id>`. Revisa la hoja de fotogramas del MP4 final.
3. `REVIEW.md`: corte, recursos (proyecto de Flow, créditos = 0 en imágenes), correcciones, verificación y supuestos. Actualiza `marca/aprendizajes.md`.
4. Entrega en el chat: ruta, análisis breve (tomas, Meta, ficha), tabla frase → imagen, revisión y supuestos.

## No repetir (rechazado por el usuario)

- Plantillas, presets o el diseño de un video anterior (16 y 17/12).
- Clips de Flow a pantalla completa que tapan a la presentadora y velas decorativas sin relación con lo dicho (v2 y v3).
- Fondo azul liso con solo texto y gráficos en código: «regular» (v5).
- Preguntar la fuente de las imágenes o el estilo, o partir de una versión previa (v5).

## 6. Aprendizajes de ejecución (anuncio de trading CIIP, 2026-12-18; mejóralos en cada video)

- **Flow es obligatorio en lo que se nombra.** Cada herramienta, concepto u oferta que la presentadora dice lleva su imagen de Flow recortada, anclada a la palabra. El usuario reclamó («¿no debería haber Google Flow aquí?») cuando una lista solo tenía logos. Los logos oficiales acompañan a la imagen, no la reemplazan.
- **Flow desde el navegador integrado (rápido y gratis).** Si la pestaña muestra la home de Flow, escribe el prompt en la caja «Create an ad, short film, moodboard» y envía: crea un proyecto nuevo y genera con Nano Banana 3 **2 imágenes por prompt, 0 créditos**. Los siguientes prompts van en la caja del chat (haz clic en ella antes de `type`: si no tiene foco el texto se pierde; confirma con captura antes de Enter). Espera ~20 s por prompt y no envíes otro mientras uno corre. Evita tocar el engranaje «Agent settings». Después `npm run flow:bajar-imagenes -- <proyecto-flow-id> videos/<id>/assets/flow-herr 10` y mira `hoja.jpg` para elegir.
- **Recorte de objetos: comprueba el alfa.** `recortar-objeto` dejó el fondo semitransparente en 3 de 5 imágenes (recuadro tenue sobre fondo oscuro). Usa `.venv/Scripts/python -I herramientas/recortar-fondo-claro.py in.jpg out.png` (quita lo claro conectado al borde) y verifica en una captura sobre el fondo real.
- **Lista de herramientas que enseña.** Fila = logo (130 px) + nombre (58 px, cian la activa) + uso de una línea (≥ 28 px), que entra en su palabra; las anteriores se atenúan; en «inteligencia artificial» se encienden todas. A la izquierda entra la imagen de Flow de esa herramienta y sale la anterior. Ancho de la lista ≤ 590 px con margen ≥ 25 px al borde; la imagen (≈ 420 px) nunca toca la lista.
- **Cifras: de golpe.** El 50 % entra completo; un contador desde 0 muestra cifras falsas («37 %»).
- **Presentadora:** en el tramo de la lista va a la izquierda (escala 0,56, x −310) para no tapar logos ni imágenes.
- **ZIP repetido.** Si el ZIP ya está en `fuentes/`, compara tamaños, reutiliza el corte y el recorte de la persona y trabaja en una carpeta nueva (`-v2`, `-v3`): no repitas transcripción ni recorte (2 min) ni gastes créditos.
- **Revisión:** `hyperframes check` sin avisos (type floor 28 px, desbordes), capturas en cada herramienta, y la hoja del MP4 final. Un recuadro, un choque o un texto en el borde se corrige antes de entregar.
