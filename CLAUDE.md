# VideosCGB · instrucciones de producción

@AGENTS.md

[AGENTS.md](AGENTS.md) reúne las reglas del proyecto para Antigravity, Claude Code y Codex. Para decidir cómo trabajar usa las guías de `.agents/skills/` compartidas por todos. En Claude Code, `.claude/skills/` ofrece los mismos nombres mediante comandos `/nombre`. Las rutas de comandos parten de la raíz de VideosCGB.

## Modo automático

Cuando pidan un video, comunica en una línea el motor elegido y lo asumido. Respeta el alcance solicitado. Para una producción completa sigue el flujo hasta el MP4 local, sin entrevistas ni esperas de aprobación heredadas de los kits. Si falta un precio o URL prescindible usa un CTA genérico. Pregunta solo por información indispensable.

**No preguntar (pedido permanente del usuario, 2026-12-18):** no cierres cada paso con preguntas ni pidas confirmación de lo que el usuario ya ordenó. Elige por defecto, ejecuta hasta terminar y reporta al final. Solo pregunta antes de: gastar créditos de pago (ElevenLabs, fal, Veo…), publicar o subir a un servicio externo, enviar mensajes, borrar datos de forma permanente, aceptar términos o cuando falte un dato sin el cual no se puede avanzar.

1. Ante un pedido abierto usa [videos-cgb](.agents/skills/videos-cgb/SKILL.md). Decide por intención y respeta el motor indicado. Si se trata de Meta, aplica primero [campanas-meta](.agents/skills/campanas-meta/SKILL.md).
2. Antes del guion lee [los criterios de edición](marca/criterios-de-edicion.md), [los estilos ya probados](marca/estilos-de-edicion.md), [la memoria](marca/aprendizajes.md) y [la marca](marca/MARCA.md). Registra correcciones y aprobaciones con [aprendizaje-videos](.agents/skills/aprendizaje-videos/SKILL.md).
3. Lee la guía del motor antes de escribir. Para vender, presentar o editar una grabación usa [HyperFrames](.agents/skills/hyperframes/SKILL.md). Para enseñar un mecanismo usa el [kit explicativo](.agents/skills/videos-explicativos-claude/SKILL.md), con sus lecturas, ejemplos, fuentes y tres ganchos. Para una historia con capas y cámara usa [Remotion](.agents/skills/director-de-collage/SKILL.md).
4. Deepgram se usa **solo para transcribir** (Nova-3), nunca para generar voz. Genera voz si el usuario la pide, con el motor que indique; las promos y videos de talleres llevan voz desde la primera versión (ElevenLabs, corrección del 2026-12-28), avisando cuántos caracteres se gastarán. Verifica la pronunciación en el reconocimiento original de Nova-3. Ancla las escenas a los tiempos reales.
5. Revisa las capturas del motor elegido y documenta correcciones en `REVIEW.md`. Para una entrega completa comprueba además el MP4 final con FFprobe y fotogramas. Incluye el enlace absoluto, los supuestos y, en explicativos, el gancho, las fuentes y una leyenda breve.

Las instrucciones de los paquetes se usan como referencias técnicas. Las reglas de VideosCGB mantienen la producción local, las versiones anteriores y los datos privados. No borres renders ajenos ni publiques sin solicitud explícita.


## Director de video CGB: herramientas extra y revisión

Esta sección amplía las reglas de arriba; no las reemplaza. La marca oficial es la de [marca/MARCA.md](marca/MARCA.md): Navy `#092A60`, Azul Acero `#146287`, cian `#4DC4D3` como acento sobre fondo oscuro, Lienzo `#F9FAFB`, tipografía Montserrat y los logos de `marca/logos/`. No uses el dorado ni el azul `#0b1d3a` de versiones anteriores.

**Dónde viven los videos.** Los proyectos de este repositorio van en `videos/<id>/` y sus entregas en `renders/` o `entregas/`. Cada video nuevo conserva `brief.json`, guion y `REVIEW.md`. Anota las decisiones y correcciones del usuario en [marca/aprendizajes.md](marca/aprendizajes.md). No sobrescribas versiones entregadas: crea `v2`, `v3`.

| Tipo de video | Flujo |
|---|---|
| Grabación de una persona hablando | Skill `edicion-presentador`: análisis de tomas + Meta + ficha, video-use, persona recortada e imágenes de Flow sin fondo por frase (referencia aprobada: `videos/2026-12-18-ciip-trading-anuncio/`) |
| Promos, anuncios, entradas y cierres | HyperFrames con `npm run idea` y `npm run producir` |
| Explicar un mecanismo con SVG narrado | Kit explicativo (`/videos-explicativos-claude`) |
| Historia en capas con cámara | Remotion (`/director-de-collage`) |
| Imágenes nuevas o editadas | Detectado por `npm run entorno`: en **Antigravity** usa el subagente nativo `image-generator` (en `assets/imagenes/`); en **Claude Code / Codex** usa Google Flow (`npm run flow:imagenes` y `flow:bajar-imagenes`, gratis). Recorte de fondo con `npm run recortar-objeto` (`--opaco` para objetos sólidos) |
| Clips de video que la grabación no tiene | Google Flow con la cuenta del usuario desde su Chrome de depuración: `flow.json`, `npm run flow`, `flow:generar`, `flow:bajar` y `assets/flow/` (ver AGENTS.md). Aprobar cada gasto una vez; ante un captcha, parar y avisar |
| Voz | En promos y talleres, siempre; en el resto, solo si la pide (ElevenLabs con `--motor elevenlabs --voz <id>`). Deepgram únicamente transcribe (Nova-3), no se usa para voz |

OpenMontage, explainroo, video-use, Orkas-VideoStudio, vox-director y CapCut no están instalados en esta PC: no los propongas salvo que el usuario pida instalarlos ([GUIA.md](GUIA.md)).

**Revisión obligatoria tras cada render:** `ffprobe` (duración, resolución, fps, audio y `pix_fmt` = `yuv420p`; si sale `yuv444p` re-exporta con `-pix_fmt yuv420p -profile:v high`), 3–4 fotogramas (inicio, mitad, momentos clave, final), lista de problemas (texto cortado, contraste, ortografía, sincronía, logo legible a tamaño reducido, silencios) y correcciones antes de entregar. Entrega con ruta, duración, qué se revisó y qué queda opcional.

**Claves y gasto.** Las claves están en `.env`: nunca las muestres, copies ni pidas en el chat. Antes de gastar créditos de pago (ElevenLabs, Deepgram, Veo, Atlas…) di cuánto texto o clips vas a generar y espera el sí. No instales herramientas que automaticen Google Flow ni resuelvan captchas. Para ejecutar con las claves del `.env` usa `powershell -NoProfile -ExecutionPolicy Bypass -File tools\run-with-env.ps1 <comando>`.

Ver [GUIA.md](GUIA.md) para instalación, rutas y ejemplos.

## Prioridad de skills (decisión del 2026-12-16)

La base de VideosCGB son **solo** las skills propias del repo: `videos-cgb`, `hyperframes`, `hyperframes-cli`, `media-use`, `videos-explicativos-claude`, `director-de-collage`, `campanas-meta`, `aprendizaje-videos` y `sincronizar-aprendizaje` (pedida por el usuario el 2026-12-29). Son las únicas que deciden el estilo, la marca y el flujo.

El 2026-12-17 el usuario pidió quitar las demás skills y los presets de estilo porque los videos salían con un aspecto genérico. No las reinstales (tampoco con `npx hyperframes skills update`). No copies componentes ni plantillas predeterminadas (cajas, píldoras, tercios, sellos, barras decorativas) ni repitas el diseño de un video anterior: cada pieza se diseña para su grabación y su guion.

## Composición limpia (reglas fijas para ediciones con presentador)

- Pocas capas: video + un solo grupo de gráficos + subtítulos + cierre. Sin cajas, píldoras ni paneles detrás de logos o textos: el logo y las herramientas van directos sobre la imagen.
- Logo de marca grande y legible (≈ 430–480 px de ancho en 1080). En reels de presentador y promos sociales aparece cuando se nombra la marca o al final; en formación e identidad, desde el primer fotograma; se oculta cuando un título ocupa su zona, nunca se superpone.
- Subtítulos sin caja: Montserrat 800, ≈ 60 px, trazo navy y degradado navy al pie, fijos en la franja inferior (desde y≈1500, nunca en el centro ni moviéndose por plano). Máximo 2 líneas, palabra activa en cian.
- Elementos inferiores solo si explican lo que se está diciendo, con animación real ligada a la voz. Si no aportan, se quitan. Nunca decoración estática.
- Los textos de arriba (títulos, herramientas, sello) viven entre y=150 y y=360 y no tapan la cara. Revisar siempre fotogramas ampliados.
