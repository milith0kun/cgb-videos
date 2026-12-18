# Composiciones de HyperFrames en VideosCGB

Usa el flujo de [AGENTS.md](../AGENTS.md) desde la raíz del repositorio. Esta guía se aplica a las dos plantillas de promoción y a las copias de trabajo en `videos/<id>/`.

## Antes de editar

Lee las skills locales `hyperframes`, `hyperframes-cli` y `media-use`. Si el agente no las muestra, abre cada `<nombre>/SKILL.md` en `node_modules/hyperframes/dist/skills/` desde la raíz. Revisa `hyperframes/references/format.md` y `hyperframes/references/motion.md`. Para tratar imágenes o grabaciones, consulta también `media-use/references/media-treatments.md`.

## Composición y sincronía

- Coordina las escenas desde `index.html` con `data-composition-src`, por ejemplo `data-composition-src="compositions/gancho.html"`. Reemplaza textos, subtítulos y tiempos de ejemplo. Ancla entradas, efectos y tramos sin subtítulos a `assets/transcript.json`.
- Antes de exportar un reel revisa la [zona segura de marca](../marca/MARCA.md). Ajusta la posición de los subtítulos de ejemplo en la copia de trabajo, especialmente en `promo-premium`. Verifica el borde inferior del texto y evita tapar los logos con la segunda línea.
- Indica `data-start` y `data-duration` en segundos locales y añade `class="clip"` a los elementos visuales temporizados. El carril de Studio se indica con `data-track-index` y el orden visual con `z-index`.
- Inicializa `window.__timelines` si falta. Registra en `window.__timelines[id]` una línea de tiempo GSAP raíz con `paused: true` por cada `data-composition-id`. Deja sin pausa las líneas anidadas que agregues manualmente. Cada fotograma debe reproducirse igual al saltar a él, sin depender del reloj, de valores aleatorios ni de peticiones de red.
- Para conservar el sonido de un video usa `data-has-audio="true"` sin `muted`. Para tomas mudas usa `muted`. Coloca la narración, música y efectos separados en elementos `<audio>` sin duplicar la pista original.

## Tomas de Google Flow

Los marcadores `FLOW:INICIO` / `FLOW:FIN` de `index.html` los rellena `npm run flow`. No los borres ni edites a mano lo que hay entre ellos.

## Revisión local

Después de editar HTML, ejecuta `npm run check` en la carpeta del proyecto, corrige los errores y revisa las advertencias. Inspecciona los instantes modificados con `npx hyperframes snapshot --at <segundos>`. Para una vista persistente usa `npx hyperframes preview --background`, verifica con `npx hyperframes preview --status` y detén la vista con `npx hyperframes preview --stop` al terminar la revisión.

Para producir, vuelve a la raíz y sigue la revisión de `npm run producir -- videos/<id> --revisar`. Abre las capturas, comprueba las transiciones y la legibilidad, y documenta la revisión en `REVIEW.md`. Exporta localmente solo si se pidió el video completo. Verifica el MP4 final y conserva las versiones previas.
