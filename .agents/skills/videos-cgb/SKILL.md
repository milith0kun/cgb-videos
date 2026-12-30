---
name: videos-cgb
description: "Elige el flujo de VideosCGB ante una idea de video, reel, spot, pieza institucional o edición de una grabación. Distingue guion, vista previa y MP4 cuando el usuario no indica motor."
---

# Modo automático de VideosCGB

Trabaja desde la raíz de VideosCGB. Lee [AGENTS.md](../../../AGENTS.md) y «Modo automático» en [CLAUDE.md](../../../CLAUDE.md). Sigue la intención incluso si el usuario escribe de manera informal. Si pide mantener el repo, diagnosticar herramientas o revisar qué modos existen, limita el trabajo a esa consulta.

1. Distingue el resultado solicitado. Un guion, un estudio, una lista de ideas o una vista previa se entregan en esa etapa. Al pedir un video completo, lleva la idea hasta el MP4 local. Indica en una línea el motor y los supuestos relevantes.
2. Si el encargo es para una campaña de Meta, primero aplica [campanas-meta](../campanas-meta/SKILL.md). Para cualquier guion usa [aprendizaje-videos](../aprendizaje-videos/SKILL.md) y [marca/MARCA.md](../../../marca/MARCA.md).
3. Elige por objetivo. Mostrar un mecanismo o contestar un porqué usa [videos-explicativos-claude](../videos-explicativos-claude/SKILL.md). Una historia en capas con cámara usa [director-de-collage](../director-de-collage/SKILL.md). Si el usuario manda grabaciones de una persona hablando (sueltas o en un ZIP de Drive), sigue [edicion-presentador](../edicion-presentador/SKILL.md) empezando por su análisis de opciones. Captación, presentación e identidad usan [hyperframes](../hyperframes/SKILL.md). Respeta la indicación explícita y el flujo de un proyecto existente.
4. Para consultar la sugerencia sin crear archivos, usa `npm run modo -- "<idea>"`. La CLI solo detecta indicios. Pasa marca y tipo de forma explícita a `npm run idea` para promos y explicativos. Los collages siguen el flujo independiente de Remotion.

**Estilos guardados por el usuario** (solo cuando los pida): «estilo plastilina» o «como el minerito» → [marca/estilos/plastilina-3d.md](../../../marca/estilos/plastilina-3d.md), con plantilla propia (`npm run plastilina`). «Como el vídeo de 6 minutos» → [marca/estilos/video-de-6-minutos.md](../../../marca/estilos/video-de-6-minutos.md).

No deduzcas la institución solo por el tema. Revisa la ficha del programa si se necesita. Distingue el conjunto de CGB con sus tres instituciones de una pieza de una sola marca. No inventes oferta ni agregues un CTA comercial a una bienvenida formativa.

Antes de guionizar o editar, lee también [los criterios de edición](../../../marca/criterios-de-edicion.md) y [los estilos ya probados](../../../marca/estilos-de-edicion.md), para no repetir un mundo visual.
