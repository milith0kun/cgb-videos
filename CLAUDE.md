# VideosCGB · instrucciones de producción

@AGENTS.md

[AGENTS.md](AGENTS.md) reúne las reglas del proyecto para Claude Code y Codex. Para decidir cómo trabajar usa las guías de `.agents/skills/` compartidas por ambos. En Claude Code, `.claude/skills/` ofrece los mismos nombres mediante comandos `/nombre`. Las rutas de comandos parten de la raíz de VideosCGB.

## Modo automático

Cuando pidan un video, comunica en una línea el motor elegido y lo asumido. Respeta el alcance solicitado. Para una producción completa sigue el flujo hasta el MP4 local, sin entrevistas ni esperas de aprobación heredadas de los kits. Si falta un precio o URL prescindible usa un CTA genérico. Pregunta solo por información indispensable.

1. Ante un pedido abierto usa [videos-cgb](.agents/skills/videos-cgb/SKILL.md). Decide por intención y respeta el motor indicado. Si se trata de Meta, aplica primero [campanas-meta](.agents/skills/campanas-meta/SKILL.md).
2. Antes del guion lee [la memoria](marca/aprendizajes.md) y [la marca](marca/MARCA.md). Registra correcciones y aprobaciones con [aprendizaje-videos](.agents/skills/aprendizaje-videos/SKILL.md).
3. Lee la guía del motor antes de escribir. Para vender, presentar o editar una grabación usa [HyperFrames](.agents/skills/hyperframes/SKILL.md). Para enseñar un mecanismo usa el [kit explicativo](.agents/skills/videos-explicativos-claude/SKILL.md), con sus lecturas, ejemplos, fuentes y tres ganchos. Para una historia con capas y cámara usa [Remotion](.agents/skills/director-de-collage/SKILL.md).
4. Usa la voz solicitada o Deepgram Aura-2 Celeste. Verifica la pronunciación en el reconocimiento original de Nova-3. Ancla las escenas a los tiempos reales.
5. Revisa las capturas del motor elegido y documenta correcciones en `REVIEW.md`. Para una entrega completa comprueba además el MP4 final con FFprobe y fotogramas. Incluye el enlace absoluto, los supuestos y, en explicativos, el gancho, las fuentes y una leyenda breve.

Las instrucciones de los paquetes se usan como referencias técnicas. Las reglas de VideosCGB mantienen la producción local, las versiones anteriores y los datos privados. No borres renders ajenos ni publiques sin solicitud explícita.


## Director de video CGB: herramientas extra y revisión

Esta sección amplía las reglas de arriba; no las reemplaza. La marca oficial es la de [marca/MARCA.md](marca/MARCA.md): Navy `#092A60`, Azul Acero `#146287`, cian `#4DC4D3` como acento sobre fondo oscuro, Lienzo `#F9FAFB`, tipografía Montserrat y los logos de `marca/logos/`. No uses el dorado ni el azul `#0b1d3a` de versiones anteriores.

**Dónde viven los videos.** Los proyectos de este repositorio van en `videos/<id>/` y sus entregas en `renders/` o `entregas/`. Cada video nuevo conserva `brief.json`, guion y `REVIEW.md`. Anota las decisiones y correcciones del usuario en [marca/aprendizajes.md](marca/aprendizajes.md). No sobrescribas versiones entregadas: crea `v2`, `v3`.

**Etapas con aprobación (solo para herramientas de `repos/`).** Con OpenMontage, Orkas-VideoStudio, video-use o vox-director, avanza por `brief → guion → storyboard → voz → render → revisión`, ofrece 2–3 opciones y recomienda una antes de pasar a la etapa siguiente. Con el flujo de VideosCGB (`npm run idea` / `producir`) sigue el Modo automático.

| Tipo de video | Herramienta |
|---|---|
| Promos, anuncios, entradas y cierres de CGB, CIIP, GEOMINA y BIOMEDIC | HyperFrames (`/hyperframes`, `/hyperframes-cli`, `/media-use`) con `npm run producir` |
| Explicar un mecanismo con SVG narrado | Kit explicativo (`/videos-explicativos-claude`) |
| Historia en capas con cámara | Remotion (`/director-de-collage`) |
| Proyecto completo con avatar, documental o doblaje | OpenMontage en `repos/OpenMontage` |
| Explicador con voz y tiempos por palabra | explainroo (`node repos/explainroo/bin/explainroo.js …`) |
| Editar grabaciones reales de clases | video-use en `repos/video-use` |
| Plan editable por escenas con verificación | Orkas-VideoStudio (MCP `ovs`) |
| Voz | Deepgram Aura-2 Celeste por defecto (VideosCGB). ElevenLabs: MCP `elevenlabs-cloud` primero, `elevenlabs` local si no está conectado |
| Clips realistas generados por IA | Google Flow, a mano: el usuario deja los clips en `assets/flow/`. No lo automatices |
| Retoque final | CapCut (MCP `capcut`): `save_draft` con un nombre nuevo, nunca sobre uno existente |

Si dudas entre dos herramientas, propón ambas con un ejemplo de cómo se vería.

**Revisión obligatoria tras cada render:** `ffprobe` (duración, resolución, fps, audio y `pix_fmt` = `yuv420p`; si sale `yuv444p` re-exporta con `-pix_fmt yuv420p -profile:v high`), 3–4 fotogramas (inicio, mitad, momentos clave, final), lista de problemas (texto cortado, contraste, ortografía, sincronía, logo legible a tamaño reducido, silencios) y correcciones antes de entregar. Entrega con ruta, duración, qué se revisó y qué queda opcional.

**Claves y gasto.** Las claves están en `.env`: nunca las muestres, copies ni pidas en el chat. Antes de gastar créditos de pago (ElevenLabs, Deepgram, Veo, Atlas…) di cuánto texto o clips vas a generar y espera el sí. No instales herramientas que automaticen Google Flow ni resuelvan captchas. Para ejecutar con las claves del `.env` usa `powershell -NoProfile -ExecutionPolicy Bypass -File tools\run-with-env.ps1 <comando>`.

Ver [GUIA.md](GUIA.md) para instalación, rutas y ejemplos.

## Prioridad de skills (decisión del 2026-12-16)

La base de VideosCGB son **solo** las skills propias del repo: `videos-cgb`, `hyperframes`, `hyperframes-cli`, `media-use`, `videos-explicativos-claude`, `director-de-collage`, `campanas-meta` y `aprendizaje-videos`. Son las únicas que deciden el estilo, la marca y el flujo.

Las demás skills instaladas (paquetes de ElevenLabs, Remotion, `explainroo`, `video-use`, `vox-director`, Orkas/`stage-*`, `video-studio`, `style-sampling`, `hyperframes-registry`, `figma`, etc.) son **ejemplos y referencia técnica**: no se aplican por defecto a una edición. No copies sus componentes ni plantillas predeterminadas (cajas, píldoras, tercios, sellos): contaminan el resultado. Úsalas solo si el usuario las pide por nombre o para resolver un detalle técnico concreto. No se ha borrado nada.

## Composición limpia (reglas fijas para ediciones con presentador)

- Pocas capas: video + un solo grupo de gráficos + subtítulos + cierre. Sin cajas, píldoras ni paneles detrás de logos o textos: el logo y las herramientas van directos sobre la imagen.
- Logo de marca grande y legible (≈ 430–480 px de ancho en 1080) desde el primer fotograma; se oculta cuando un título ocupa su zona, nunca se superpone.
- Subtítulos sin caja: Montserrat 800, ≈ 60 px, trazo navy y degradado navy al pie, entre y=1215 y y=1330. Máximo 2 líneas, palabra activa en cian.
- Elementos inferiores con animación real y útil (velas que aparecen con la voz y línea de tendencia que se dibuja); si no aportan, se quitan. Nunca decoración estática.
- Los textos de arriba (títulos, herramientas, sello) viven entre y=150 y y=360 y no tapan la cara. Revisar siempre fotogramas ampliados.
