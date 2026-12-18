---
name: director-de-collage
description: "Dirige collages en Remotion para VideosCGB. Úsala para animar fotos por capas con cámara y profundidad, preparar escenas y recortes, extraer una guía de estilo o montar una historia en collage."
---

# Director de collage en VideosCGB

Primero lee [INTEGRACION.md](../../../kits/collage/INTEGRACION.md) y las referencias de [estilo](../../../kits/collage/references/estilo-archivo.md), [escenas](../../../kits/collage/references/escenas-y-prompts.md) y [animación](../../../kits/collage/references/animar.md). El [kit original](../../../kits/collage/SKILL.md) aporta criterios creativos. Antigravity, Codex y Claude pueden montar el video; en Antigravity (`npm run entorno`) genera las imágenes y capas base directamente con `image-generator` (y recórtalas con `npm run recortar-objeto` o el script del kit). Respeta el alcance solicitado, desde una guía o plan de capas hasta la producción local completa.

Para un montaje, aplica [AGENTS.md](../../../AGENTS.md) y [aprendizaje-videos](../aprendizaje-videos/SKILL.md). Copia el estudio a una carpeta nueva de `videos/` como indica la integración. Usa el flujo independiente de Remotion. No pases el proyecto por `idea` ni por `producir`.

Con `src/Collage.tsx`, `src/Root.tsx` y el paquete Remotion, ejecuta desde la raíz `npm run voz -- videos/<id> videos/<id>/guion/voz.txt --motor deepgram`. Copia `voz/voz.wav` a `public/voz/` dentro del proyecto e integra el audio y los tiempos de `voz/timeline.json` en la composición. Revisa escala, apoyos y planos intermedios además del inicio y el cierre. Exporta y masteriza según la integración cuando se haya solicitado un video.
