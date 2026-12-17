---
name: hyperframes
description: "Crea y edita promociones, anuncios, reels, entradas o cierres institucionales y montajes de presentadores con HyperFrames en VideosCGB. Incluye HTML, GSAP, subtítulos y superposiciones."
---

# HyperFrames en VideosCGB

Desde la raíz, sigue [AGENTS.md](../../../AGENTS.md) y [plantillas/HYPERFRAMES.md](../../../plantillas/HYPERFRAMES.md). Lee el contrato local [HyperFrames](../../../node_modules/hyperframes/dist/skills/hyperframes/SKILL.md), [formato](../../../node_modules/hyperframes/dist/skills/hyperframes/references/format.md), [movimiento](../../../node_modules/hyperframes/dist/skills/hyperframes/references/motion.md), [hyperframes-cli](../hyperframes-cli/SKILL.md) y [media-use](../media-use/SKILL.md). Aplica las adaptaciones CGB a la guía del proveedor.

- Antes del guion lee [aprendizaje-videos](../aprendizaje-videos/SKILL.md), [ganchos](../../../kits/explicativos/referencias/ganchos.md) y [calidad visual](../../../kits/explicativos/referencias/calidad-visual.md). Si hay campaña de Meta, analiza los originales antes de escribir.
- Promoción vertical habitual de 20–30 s y 40–60 palabras. Usa `npm run idea -- "<idea>" --marca <marca> --tipo promo --nombre <slug>`. Una sola marca usa `vertical-promo`. Reserva `--plantilla promo-premium` para el ecosistema completo. Reemplaza todo el contenido de ejemplo.
- En una promo de captación abre con una imagen y un titular legibles, movimiento antes de 0,5 s y otro cambio antes de 2 s. Varía la puesta en escena cada 2–3 s. Usa profundidad, texturas y transiciones cuando ayuden. Sitúa los subtítulos breves en la zona segura de la marca y evita duplicar el titular.
- Para formación prioriza el logo desde el inicio y el agradecimiento, sin venta. Sigue la escala corregida de [identidad educativa](../../../producciones/2026-11-09-identidad-educativa/ESCALA-V2.md). En una grabación real respeta la voz y la toma solicitadas. En una revisión del presentador de Cyber Wow conserva las indicaciones de ese caso en la memoria.
- Sincroniza el guion `guion/voz.txt`, subtítulos, animaciones y sonido. Revisa las 18 capturas, los momentos entre escenas y el último fotograma del MP4 según [AGENTS.md](../../../AGENTS.md).

## Edición con presentador: composición limpia (regla del usuario, 2026-12-16)

Para ediciones sobre grabaciones reales no uses componentes predeterminados de otras skills. Aplica las reglas de «Composición limpia» de [CLAUDE.md](../../../CLAUDE.md): sin cajas ni píldoras detrás de logos o textos, logo grande desde el inicio, subtítulos sin caja en y=1215–1330, gráficos inferiores animados de verdad o eliminados, y revisión de fotogramas ampliados antes de entregar. Referencia: `videos/2026-12-16-ciip-anuncio-v3/`.
