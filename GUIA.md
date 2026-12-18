# Guía — VideosCGB (CGB Academy)

Repositorio `milith0kun/cgb-videos` (privado), en `D:\Proyectos\CGB Academy\VideosCGB`. `CLAUDE.md` y `AGENTS.md` convierten a Antigravity, Claude Code y Codex en el director de video CGB. La marca oficial está en `marca/MARCA.md` (Navy `#092A60`, Azul Acero `#146287`, cian `#4DC4D3`, Montserrat). Estado revisado el 18‑12‑2026.

## 1. Cómo pedir un video

Abre Claude Code **en esta carpeta** y escribe en español. Ejemplos:

1. *"Promo de 25 s para el diplomado de GEOMINA, vertical, con voz."* → HyperFrames (`npm run idea` y `npm run producir`).
2. *"Te paso estas grabaciones de la presentadora: edítalas como anuncio."* → skill `edicion-presentador` (video-use, persona sin fondo, Google Flow y HyperFrames).
3. *"Explica cómo funciona un oleoducto en 40 s."* → kit explicativo.

Para retomar uno: *"Sigamos con el video de …"*. Claude lee el `brief.json`, el guion y `REVIEW.md` de ese video en `videos/` y `marca/aprendizajes.md` antes de seguir.

## 2. Qué herramienta se usa para cada cosa

| Necesidad | Herramienta |
|---|---|
| Promos, anuncios, entradas y cierres | **HyperFrames** (`npm run idea`, `npm run producir`) |
| Editar grabaciones de una persona hablando | **video-use** para el corte + skill **edicion-presentador** |
| Explicar un mecanismo con SVG narrado | **Kit explicativo** (`kits/explicativos/`) |
| Historia con fotos por capas y cámara | **Remotion** (`kits/collage/`) |
| Voz | **Deepgram Aura-2 Celeste** por defecto; **ElevenLabs** cuando se pida (`npm run voz -- … --motor elevenlabs --voz <id>`) |
| Imágenes nuevas (fondos estáticos, objetos, capas de collage) | Detectado con `npm run entorno`: **Antigravity (`image-generator`)** en `assets/imagenes/`; en Claude/Codex, **Google Flow** |
| Clips de video que la grabación no tiene | **Google Flow** con tu cuenta (`npm run flow:generar` / `flow:bajar`) |
| Persona u objeto sin fondo | `npm run recortar` / `npm run recortar-objeto` |

## 2b. Instalar en otra PC (Windows)

1. Clona el repositorio y abre una terminal en la carpeta.
2. Ejecuta `powershell -NoProfile -ExecutionPolicy Bypass -File instalar.ps1`. Instala (con winget) Git, Node, Python 3.11 y FFmpeg si faltan; después `npm ci`, el `.venv`, video-use y el servidor de Google Flow en las versiones probadas, el estudio de collage, y ejecuta `hyperframes doctor` y `npm test`. Se puede repetir sin riesgo.
3. Completa `.env` (se crea desde `.env.example`) con las claves de Deepgram y ElevenLabs, y ejecuta `npm run meta:conectar` si vas a consultar Meta. Las claves nunca se suben.
4. Para imágenes y clips de Google Flow: abre el Chrome de depuración (`npm run start-browser --prefix repos\flow-candidatos\gflow-mitanshp5`) e inicia sesión en flow.google.com.

El repositorio no incluye videos generados, renders, grabaciones originales ni `repos/`: se crean o descargan al trabajar.

## 3. Qué hay instalado

### Herramientas del sistema
Node.js, Python (`.venv` del proyecto), FFmpeg/FFprobe 8.1, HyperFrames 0.9.19 local (`node_modules`) y Chrome de HyperFrames. `npm run doctor` lo comprueba.

### Repos (`repos/`, no se suben)
| Repo | Para qué |
|---|---|
| video-use (https://github.com/browser-use/video-use) | Transcripción con ElevenLabs Scribe, EDL y corte de grabaciones |
| OpenMontage | Referencia; no forma parte del flujo |
| flow-candidatos/gflow-mitanshp5 | Servidor MCP `google-flow` y Playwright para los scripts de `herramientas/flow-navegador/` |

### Skills de Claude Code (solo este proyecto)
9 skills propias de VideosCGB (`videos-cgb`, `edicion-presentador`, `hyperframes`, `hyperframes-cli`, `media-use`, `videos-explicativos-claude`, `director-de-collage`, `campanas-meta`, `aprendizaje-videos`). Las demás se quitaron el 2026-12-17 para evitar estilos genéricos. **No ejecutes `npx hyperframes skills update`**: sobrescribiría las versiones adaptadas a CGB.

### Cómo se conecta con GitHub
Git usa Git Credential Manager con la cuenta `milith0kun` (HTTPS). El remoto `origin` es `https://github.com/milith0kun/cgb-videos.git`. No se hace push sin pedirlo. `.env`, `repos/`, `fuentes/` y los videos pesados no se suben.

### Servidores MCP (`.mcp.json`)
| Servidor | Estado |
|---|---|
| `elevenlabs-cloud` | MCP alojado oficial. Se conecta iniciando sesión (en Claude Code: `/mcp` → `elevenlabs-cloud` → Authenticate). Opcional: la voz del flujo usa la API directamente |
| `google-flow` | Conecta con el Chrome de depuración (puerto 9222). Sirve para descargar; la creación de proyectos se hace con `npm run flow:generar` |

### Claves
- Están en el `.env` de la raíz, que solo tocas tú. `.gitignore` lo excluye.
- Las herramientas lo leen mediante `tools\run-with-env.ps1`. Ejemplo:
  `powershell -NoProfile -ExecutionPolicy Bypass -File tools\run-with-env.ps1 <comando>`
- No copies la key a ningún otro sitio.

### Estructura
```
VideosCGB/
├── CLAUDE.md  AGENTS.md ← reglas del director de video (del repo + herramientas extra)
├── GUIA.md            ← esta guía
├── marca/             ← MARCA.md, logos de 4 marcas, Montserrat, pronunciación, aprendizajes
├── videos/  entregas/  producciones/  ← videos del repo (renders .mp4 no se suben)
├── herramientas/  kits/  plantillas/  ← scripts npm, kits explicativo y collage
├── .agents/skills/    ← skills (una sola copia); .claude/skills/ las enlaza
├── .mcp.json  .env (tuyo)  .env.example  .gitignore
├── tools/             ← run-with-env.ps1
├── repos/             ← repos clonados (no se suben a GitHub)
└── fuentes/           ← grabaciones originales y cortes de video-use (no se suben)
```

## 4. Comprobación automática (2026-12-18)
| Prueba | Resultado |
|---|---|
| `npm test` (flujo, skills, voz, grabación) | ✅ 18 Node + 26 Python |
| `npm run test:render` (hojas de revisión) | ✅ 4 |
| `npm run collage:comprobar` | ✅ |
| `npm run doctor` | ✅ (faltan solo extras opcionales: whisper, Kokoro, MusicGen, Docker) |
| Grabación de punta a punta: `idea` → `grabacion video-use` → `producir --revisar` → `producir` | ✅ 1080×1920, yuv420p, −14 LUFS, 21,5 s |
| Controles: brief sin «listo», plantilla de grabación sin diseñar, JSON con BOM | ✅ bloquean o se leen correctamente |

## 5. Pendiente o a tener en cuenta
1. **Voces de la biblioteca de ElevenLabs** (por ejemplo "Luis – Latin Spanish"): hay que añadirlas a "Mis voces" en tu cuenta antes de usarlas desde la API. Claude te pedirá permiso antes de hacerlo.
2. **Google Flow** se usa con tu cuenta desde el Chrome de depuración (puerto 9222) con `npm run flow:generar` / `flow:bajar`. Cada gasto se aprueba una vez; si sale un captcha, se detiene y te avisa. Ver AGENTS.md.
3. Otras keys opcionales (Veo, Sora, FAL…) van en el `.env` de la raíz.
4. **Formato de entrega:** todo render final debe ir en H.264 `yuv420p` (`-pix_fmt yuv420p -profile:v high -movflags +faststart`). Con `yuv444p` muchos reproductores no abren el MP4. Comprueba con `ffprobe -show_entries stream=pix_fmt` antes de entregar.
