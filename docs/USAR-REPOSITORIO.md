# Usar este repositorio

Este repositorio contiene exclusivamente VideosCGB: herramientas, plantillas, marcas, investigación pública y proyectos editables. No requiere copiar otros proyectos de CGB Academy.

## Instalar en Windows

Necesitas Node.js 22 o superior, Python 3.11 o superior, Git, Google Chrome y FFmpeg/FFprobe disponibles en PATH.

```powershell
npm ci
py -3.11 -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
if (-not (Test-Path -LiteralPath .env)) { Copy-Item -LiteralPath .env.example -Destination .env }
npm test
npm run doctor
```

Configura tus credenciales de voz en `.env`. Nunca las agregues al repositorio. Las claves no se descargan al clonar. Para conectar Meta, sigue `docs/CAMPANAS-META.md`; la configuración y el estudio privado de campañas permanecen locales.

## Comprobar skills y modos

Abre la raíz de VideosCGB. [La guía de uso](../README.md#elegir-el-modo-de-trabajo) indica los nombres para Codex y Claude Code. Las guías compartidas y los comandos de ambos agentes están en el repositorio. Los recursos de HyperFrames se resuelven desde la dependencia local instalada por `npm ci`.

```powershell
npm run test:skills
npm run modo -- "Explica cómo funciona un sensor para GEOMINA LATAM"
```

## Regenerar los seis videos V2

Después de instalar las dependencias:

```powershell
npm run regenerar:seis -- --comprobar
npm run regenerar:seis
```

El primer comando comprueba los recursos de los seis proyectos. El segundo exporta los MP4 que falten, verifica imagen y audio, crea los seis GIF, actualiza portadas y reconstruye la galería en `entregas/2026-11-07-meta-v2/index.html`. Conserva exportaciones existentes; para corregir diseños crea una versión nueva y adapta la configuración.

Esta reconstrucción usa las imágenes, voces, música, fuentes y logos guardados: no necesita claves de IA ni de Meta. Crear voces nuevas necesita configurar el servicio de voz. Crear imágenes nuevas necesita una herramienta de generación de imágenes disponible para el agente; no está incluida como modelo local. Los resultados generativos nuevos pueden variar aunque se use el mismo prompt.

## Continuar los seis videos

Los proyectos de este comando están en `videos/2026-11-07-meta-*-v2/`. Sus nombres son azure, bio, datos, trading, geo y software. Lee `AGENTS.md`, `CLAUDE.md`, `marca/MARCA.md` y `producciones/2026-11-07-meta-v2/README.md`.

Cada proyecto incluye imágenes, logos, fuentes, voz y composiciones editables. `compositions/herramientas.html` y `compositions/flujo.html` contienen las secciones renovadas. `index.html` organiza las escenas y el audio; `timeline.json` registra los tiempos. Conserva V2 y prepara una nueva versión para correcciones.

```powershell
npm run producir -- videos/<proyecto-nuevo> --revisar
# Abrir y examinar las capturas antes de exportar.
npm run producir -- videos/<proyecto-nuevo>
```

No ejecutes los scripts históricos `preparar.mjs` o `montar.mjs` sin revisar sus rutas: algunos crean carpetas o regeneran composiciones. Usa rutas relativas al repositorio; las rutas absolutas de informes históricos registran el equipo original.

## Qué no se versiona

Credenciales, `.meta/`, dependencias, entorno Python, cachés, temporales y exportaciones MP4/MOV/WebM. Los MP4 de las galerías se generan localmente: una galería clonada puede no mostrar videos hasta exportarlos. Los proyectos editables y sus recursos sí se incluyen.

Recursos de marca y del kit: uso conforme a sus licencias y autorizaciones originales. Mantén el repositorio privado; no presupongas que estos recursos permiten redistribución pública.
