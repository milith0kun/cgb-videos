# VideosCGB

Videos verticales de CGB Academy (y de CIIP, GEOMINA y BIOMEDIC) hechos con Codex o Claude Code.

## Repositorio independiente

Este repositorio contiene solo la carpeta VideosCGB. [Instalación y uso en otro equipo](docs/USAR-REPOSITORIO.md). Incluye proyectos editables y recursos; las credenciales, los datos privados de Meta y los MP4 exportados permanecen locales.

Los seis videos más recientes están en `videos/2026-11-07-meta-*-v2/`. [Documentación de la revisión visual V2](producciones/2026-11-07-meta-v2/README.md). Las galerías de `entregas/` requieren regenerar los MP4 después de clonar.

Tras instalar las dependencias, `npm run regenerar:seis` reconstruye los seis MP4, GIF, portadas y la galería usando los recursos incluidos, sin claves de IA. `npm run regenerar:seis -- --comprobar` verifica que no falte ningún recurso.

## Cyber Wow

[Pieza nueva y decisiones de oferta](producciones/2026-11-07-cyber-wow/README.md): dos voces, hasta 50% y 1.000 membresías gratuitas para las primeras 1.000 personas que se unan a la comunidad en Skool. Proyecto editable: `videos/2026-11-07-cyber-wow`. `npm run regenerar:cyber-wow` reconstruye su entrega con los recursos guardados, sin claves de IA; una voz o imagen nueva requiere el servicio correspondiente.

## Trabajar campañas reales de Meta

La conexión autorizada de CGB Leads está configurada localmente. [Guía de campañas Meta](docs/CAMPANAS-META.md). `npm run meta:activas` consulta las efectivamente activas; `npm run meta:recuperar -- <ID> --descargar` trae anuncios, copy, métricas, flyers y videos disponibles.

Antes de crear variantes se revisan los originales y se escribe el estudio de campaña, como exige la regla permanente de `AGENTS.md`. [Primera consulta: seis campañas y sus estudios](.meta/2026-11-07/ESTUDIO-CREATIVO.md). Los datos y medios se guardan en `.meta/` y las credenciales en `.env.meta`: ambos son privados y están excluidos de Git y de las entregas.

## Campaña de cursos — 7 de noviembre de 2026

[Abrir la entrega y sus tres videos](entregas/2026-11-07-campana-cursos/README.md): CIIP (pipeline de datos), GEOMINA (minería predictiva) y BIOMEDIC (bioinformática e IA). Incluye MP4, portadas, guiones, fuentes y mediciones del archivo final.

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

`npm test` comprueba preparación de proyectos y regresiones de voz. `npm run test:render` comprueba la creación real de capturas con Chrome y FFmpeg. `npm run doctor` comprueba las dependencias de HyperFrames. Las voces de pago usan las credenciales del `.env`; elegir Deepgram explícitamente con `--motor deepgram`.

## Qué hay instalado

| Componente | Para qué | Dónde |
| --- | --- | --- |
| HyperFrames 0.9.19 | Motor de promos (HTML → MP4) | `node_modules/` |
| Kit "videos explicativos" (Viegas Estudio) | Motor de explicativos, música por código, 60 efectos, guías de retención | `kits/explicativos/` |
| Deepgram Aura-2 + Nova-3 | Voz en off + tiempos por palabra | clave en `.env` |
| edge-tts | Voz gratis de respaldo | `.venv/` |
| numpy, scipy, Pillow | Música generada y tratamiento de imágenes | `.venv/` |
| Playwright 1.65 | Render del kit explicativo | `node_modules/` |
| FFmpeg 8.1 · Chrome | Render y mezcla | sistema |
| Montserrat · 46 logos | Identidad de marca | `marca/` |

## Pendiente (lo haces tú)

1. **Cambiar la voz (opcional):** escucha `muestras-voz/` (11 voces de Deepgram). Por defecto se usa `aura-2-celeste-es`.
2. **Skills de HyperFrames** (opcional, Claude no puede instalarlas por permisos):

   ```bash
   npx skills add heygen-com/hyperframes -s hyperframes -s hyperframes-cli -s hyperframes-registry -s media-use -a claude-code -y --copy
   ```

## Uso rápido

```bash
npm run nuevo -- promo-diplomado-x --marca geomina     # crea videos/<fecha>-promo-diplomado-x
npm run voz -- videos/<id> videos/<id>/guion/voz.txt   # voz Deepgram + subtítulos
npm run voces                                          # lista de voces
npm run muestras-voz -- "Texto de prueba"              # una muestra por voz
cd videos/<id> && npm run dev                          # vista previa
npx hyperframes render -o renders/<id>.mp4 --quality delivery
npm run master -- videos/<id>/renders/<id>.mp4         # audio a −14 LUFS
```

O pídeselo a Claude: *"Haz un reel de 20 s para el diplomado X de GEOMINA con este guion…"* o
*"Haz un video explicativo de cómo funciona la voladura en minería"*.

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
