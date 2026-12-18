---
name: media-use
description: "Prepara recursos de imagen, video, voz, música y efectos para composiciones de HyperFrames en VideosCGB. Úsala para recortes, tratamiento de tomas reales y mezcla local."
---

# Recursos para HyperFrames

Lee [media-use del paquete](../../../node_modules/hyperframes/dist/skills/media-use/SKILL.md) y, si editas el aspecto de una imagen o grabación, [tratamientos](../../../node_modules/hyperframes/dist/skills/media-use/references/media-treatments.md). Sigue [marca/MARCA.md](../../../marca/MARCA.md) y [AGENTS.md](../../../AGENTS.md) desde la raíz.

Revisa los recursos locales de `marca/recursos/` antes de elegir. Si necesitas generar o editar imágenes nuevas, consulta `npm run entorno`: en **Antigravity** usa el subagente nativo `image-generator` guardando en `assets/imagenes/` (y `npm run recortar-objeto` si necesitas transparencia); en **Codex o Claude Code** usa Google Flow. Para clips de video en movimiento usa Google Flow. Conserva proporciones y logos oficiales. Copia fotos y fuentes al proyecto. Anonimiza datos y QR. El material de anuncios originales sirve para análisis. En montajes con grabación proporcionada conserva la toma y el audio pedidos.

Para locución nueva usa el motor solicitado o Deepgram Aura-2 Celeste y verifica las marcas en el reconocimiento original de Nova-3. Para música y efectos usa `kits/explicativos/musica/` y sus [licencias](../../../kits/explicativos/LICENCIAS.md). Mantén la voz clara, la música baja y el master a −14 LUFS. Evita servicios de publicación y cambios de proveedor por defecto del paquete.
