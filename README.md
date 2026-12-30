# VideosCGB

## Aprendizaje compartido entre PCs

Tras clonar el repo, pide al agente «sincroniza aprendizajes» (skill `sincronizar-aprendizaje`): trae lo aprendido en otras PCs, analiza los chats de la tuya, mejora las guías y sube tus aportes. Los chats en bruto no salen de tu PC.

Producción local para CGB Academy y sus tres instituciones, CIIP LATAM, GEOMINA LATAM y BIOMEDIC LEARNING, con Codex o Claude Code.

## Elegir el modo de trabajo

Abre la carpeta VideosCGB y describe el resultado en español. Puedes pedir solo un guion o una vista previa. Si pides un video completo, el agente prepara el proyecto, ajusta las escenas, revisa las capturas y entrega el MP4 local.

| Ejemplo | Skill de Codex | Flujo |
| --- | --- | --- |
| «Hazme un video para CGB Academy» | `$videos-cgb` | Modo automático |
| «Haz un anuncio de CIIP LATAM» | `$hyperframes` | Promo, identidad o edición con presentador |
| «Explica en video cómo funciona la ventilación minera» | `$videos-explicativos-claude` | Kit explicativo Viegas, disponible también en Codex |
| «Anima esta historia con fotos por capas y cámara» | `$director-de-collage` | Remotion independiente |
| «Revisa mis anuncios activos de Meta» | `$campanas-meta` | Consulta y análisis de los originales |
| «Guarda esta corrección para próximas entradas» | `$aprendizaje-videos` | Memoria contextual de producción |
| «Revisa la composición y la mezcla» | `$hyperframes-cli` y `$media-use` | Diagnóstico y recursos de HyperFrames |

En Claude Code usa `/nombre`, por ejemplo `/videos-cgb`. Las guías se mantienen en [.agents/skills](.agents/skills/). Las entradas de [.claude/skills](.claude/skills/) enlazan las mismas instrucciones. Si ya tenías una conversación abierta antes de la actualización y no aparece el selector, abre una nueva en este repo. También puedes seguir directamente [AGENTS.md](AGENTS.md). No hace falta instalar estas skills globalmente.

Para consultar el motor, la marca y la skill sugeridos sin crear un proyecto ni usar servicios externos, ejecuta desde la raíz

```powershell
npm run modo -- "Explica cómo funciona un sensor para GEOMINA LATAM"
npm run modo -- "Anuncio de Meta para CIIP LATAM"
npm run modo -- "Historia en collage para BIOMEDIC LEARNING"
npm run test:skills
```

`modo` usa palabras clave y propone CGB y promo en caso de duda. El agente interpreta el contexto, comprueba la institución y respeta el alcance, los formatos y los proyectos existentes. Puedes indicar `--tipo promo` o `--tipo explicativo` y `--marca cgb|ciip|geomina|biomedic`. `--modo` es un alias de `--tipo`. La producción de collage se hace con [su guía de integración](kits/collage/INTEGRACION.md).

La base por defecto es `vertical-promo`, un esqueleto neutro sin decoración. `--plantilla promo-premium` se usa solo si se pide por nombre. `npm run nuevo` solo copia una plantilla de HyperFrames. Usa `npm run idea` para el flujo con brief y revisión.

## Repositorio independiente

Este repositorio contiene solo la carpeta VideosCGB. [Instalación y uso en otro equipo](docs/USAR-REPOSITORIO.md). Incluye proyectos editables y recursos; las credenciales, los datos privados de Meta y los MP4 exportados permanecen locales.

Los seis videos que regenera el comando `regenerar:seis` están en `videos/2026-11-07-meta-*-v2/`. [Documentación de la revisión visual V2](producciones/2026-11-07-meta-v2/README.md). Las galerías de `entregas/` requieren regenerar los MP4 después de clonar.

Tras instalar las dependencias, `npm run regenerar:seis` reconstruye los seis MP4, GIF, portadas y la galería usando los recursos incluidos, sin claves de IA. `npm run regenerar:seis -- --comprobar` verifica que no falte ningún recurso.

## Cyber Wow

[Pieza nueva y decisiones de oferta](producciones/2026-11-07-cyber-wow/README.md): dos voces, hasta 50% y 1.000 membresías gratuitas para las primeras 1.000 personas que se unan a la comunidad en Skool. Proyecto editable: `videos/2026-11-07-cyber-wow`. `npm run regenerar:cyber-wow` reconstruye su entrega con los recursos guardados, sin claves de IA; una voz o imagen nueva requiere el servicio correspondiente.

## Trabajar campañas reales de Meta

La conexión autorizada de CGB Leads está configurada localmente. [Guía de campañas Meta](docs/CAMPANAS-META.md). `npm run meta:activas` consulta las efectivamente activas; `npm run meta:recuperar -- <ID> --descargar` trae anuncios, copy, métricas, flyers y videos disponibles.

Antes de crear variantes se revisan los originales y se escribe el estudio de campaña, como exige la regla permanente de `AGENTS.md`. [Primera consulta: seis campañas y sus estudios](.meta/2026-11-07/ESTUDIO-CREATIVO.md). Los datos y medios se guardan en `.meta/` y las credenciales en `.env.meta`: ambos son privados y están excluidos de Git y de las entregas.

## Campaña de cursos — 7 de noviembre de 2026

Las entregas anteriores se borraron el 2026-12-17. Los proyectos editables siguen en `videos/`.

[Investigación oficial documentada](investigacion/2026-11-07-catalogo/README.md): catálogo completo de 123 programas consultados en 11 páginas públicas, fichas de los tres programas, capturas de la web, seis imágenes generadas y criterios para no anunciar precios o fechas desactualizados.

## Crear desde una idea

Abre este proyecto y pídele al agente, por ejemplo:

> Crea un reel de 25 segundos para GEOMINA sobre la importancia de la ventilación minera. Usa los logos oficiales, voz en español y termina invitando a conocer la formación de GEOMINA.

`AGENTS.md` contiene el flujo para Codex: idea → guion → voz → escenas sincronizadas → música y efectos → revisión visual → MP4 masterizado. El agente redacta y diseña; no necesitas una clave adicional de IA de texto.

También puedes preparar la carpeta desde terminal:

```powershell
npm run idea -- "La importancia de la ventilación minera" --marca geomina --tipo explicativo
npm run idea -- "Presentación de los programas de CIIP" --marca ciip --tipo promo
```

Esto guarda `PROMPT.md` y `brief.json`, y prepara recursos. **La carpeta inicial todavía requiere que el agente escriba el guion y adapte las escenas.** No exporta una plantilla de ejemplo como si fuera la idea nueva. Al terminar esa adaptación, el agente marca el brief como `listo` y ejecuta:

```powershell
npm run producir -- videos/<id> --revisar
# Revisar las capturas; corregir antes de continuar.
npm run producir -- videos/<id>
```

La entrega queda en `videos/<id>/renders/<id>-final.mp4`. La herramienta conserva exportaciones existentes y rechaza sobrescribirlas. Sirve para promos y explicativos. Las fechas de carpetas usan la hora de Perú.

## Logos y fotografías incluidos

- `marca/originales/`: los cuatro paquetes completos de logos de `BosetoCGBacademy`, con 46 archivos y un inventario de procedencia y hashes SHA256.
- `marca/logos/`: las versiones optimizadas para video que ya estaban disponibles.
- `marca/recursos/`: 21 fotografías y recursos de profesionales y categorías, copiados del mismo proyecto.

Las copias son locales: los videos nuevos no necesitan encontrar esos archivos en otro proyecto.

## Equipo y comprobaciones

La instalación actual incluye Node, HyperFrames, Python, Chrome y FFmpeg. Para reconstruir las dependencias: `npm ci`, crear `.venv` con Python e instalar `requirements.txt`. Copiar `.env.example` a `.env` solo si este no existe y configurar la voz elegida. Nunca reemplazar un `.env` existente ni publicar claves.

`npm test` comprueba detección de modos, entradas y referencias de skills, preparación de proyectos, voz y Meta con pruebas locales. `npm run test:render` comprueba la creación real de capturas con Chrome y FFmpeg. `npm run doctor` comprueba las dependencias de HyperFrames. Las voces de pago usan las credenciales del `.env`; elegir Deepgram explícitamente con `--motor deepgram`.

## Qué hay instalado

| Componente | Para qué | Dónde |
| --- | --- | --- |
| HyperFrames 0.9.19 | Motor de promos (HTML → MP4) | `node_modules/` |
| Kit "videos explicativos" (Viegas Estudio) | Motor de explicativos, música por código, 60 efectos, guías de retención | `kits/explicativos/` |
| Deepgram Aura-2 + Nova-3 | Voz en off + tiempos por palabra | clave en `.env` |
| edge-tts | Voz de prueba bajo petición | `.venv/` |
| numpy, scipy, Pillow | Música generada y tratamiento de imágenes | `.venv/` |
| Playwright 1.65 | Render del kit explicativo | `node_modules/` |
| FFmpeg 8.1 · Chrome | Render y mezcla | sistema |
| Montserrat · 46 logos | Identidad de marca | `marca/` |

## Voz y verificación

Para una promo, tras escribir el guion, ejecuta `npm run voz -- videos/<id> videos/<id>/guion/voz.txt --motor deepgram`. El mismo comando funciona en la copia del estudio de collage. Para un explicativo crea `escena.html` y `voz.txt` y usa `npm run voz -- videos/<id> --motor deepgram`.

- Deepgram usa Aura-2 Celeste de forma predeterminada. `npm run voces` muestra las opciones. El motor explícito tiene prioridad y una voz incompatible produce un error. Para pruebas solicitadas se puede elegir `--motor edge --voz es-PE-CamilaNeural`.
- Comprueba cómo se entendieron los nombres en `assets/voz.nova3.json` para promos o `voz/voz.nova3.json` para explicativos y collages. Estas transcripciones se generan con las nuevas locuciones de Deepgram. `assets/transcript.json` y `voz/timeline.json` conservan la ortografía del guion para sincronizar.
- Para promos y explicativos usa `npm run producir -- videos/<id> --revisar`. Examina las 18 capturas y, en explicativos, también `resultados/gancho.jpg` antes de exportar. Para collage revisa los fotogramas de Remotion según su guía.

## Videos de referencia

- `videos/000-prueba-cgb/`: primer intento, el básico (11.5 s).
- `videos/2026-11-07-promo-ecosistema-cgb/`: promo premium (21.5 s). El archivo final es
  `renders/promo-ecosistema-cgb-final.mp4`.

## Cyber Wow: edición integral actual

Un único video con la oferta y la comunidad Skool. Proyecto editable: `videos/2026-11-07-cyber-wow-premium/`. Entrega: `entregas/2026-11-07-cyber-wow-premium/cyber-wow-cgb.mp4` (se genera localmente). Reconstrucción sin claves: `npm run regenerar:cyber-wow-premium`. Auditoría, recursos y modificaciones en `producciones/2026-11-07-cyber-wow-premium/README.md`. Las ediciones anteriores se conservan como historial.

## Qué aprenderás · versión con grabación real

La edición actual está en `videos/2026-11-07-ia-voz-real/` y se reconstruye con `npm run regenerar:ia-voz-real`. Sustituye la voz IA provisional y la foto fija por la grabación del usuario y animaciones sincronizadas. Entrega local: `entregas/2026-11-07-ia-voz-real/video-integrado-voz-real.mp4`. Documentación y revisión: `producciones/2026-11-07-ia-voz-real/README.md`.

### Revisión visual actual: fondo blanco

La última revisión del bloque con voz real está en `videos/2026-11-07-ia-voz-real-blanco/`. Añade diseño blanco e imágenes originales de software/automatización; el audio es idéntico al de la revisión anterior. Regenerar: `npm run regenerar:ia-blanco`. Entrega: `entregas/2026-11-07-ia-voz-real-blanco/video-integrado-voz-real.mp4`.

### Revisión actual de automatización, aplicación y nube

La versión más reciente es `videos/2026-11-07-ia-voz-real-blanco-v2/`, con tres recursos originales nuevos y la misma voz real. Regenerar con `npm run regenerar:ia-blanco-v2`. Entrega local en `entregas/2026-11-07-ia-voz-real-blanco-v2/video-integrado-voz-real.mp4`; vista de las tres secciones en `revision-secciones.jpg`.


## Videos de collage (Remotion)

Tercera opción para historias con imágenes por capas y movimientos de cámara. Leer primero `kits/collage/INTEGRACION.md`; después consultar las referencias originales del paquete. Crear cada producción en `videos/`, conservando las reglas de marca, voz y revisión de VideosCGB. El flujo collage es independiente de `idea`/`producir`. Instalación: `npm run collage:instalar`; comprobación: `npm run collage:comprobar`; estudio: `npm run collage:vista`.
