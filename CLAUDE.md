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
