# Guía — Entorno de generación de videos con IA (CGB Capacitaciones)

Instalado y probado el 16‑12‑2026 en `C:\Users\User\Videos\Cgb VIdeos Claude`.
Esta carpeta es el repositorio `milith0kun/cgb-videos` (privado) más las herramientas de `repos/`. El `CLAUDE.md` y `AGENTS.md` convierten a Claude en el **director de video CGB**: producción automática con `npm run idea` y `npm run producir` (videos en `videos/`), etapas con aprobación para las herramientas de `repos/` y revisión de cada render. La marca oficial está en `marca/MARCA.md` (Navy `#092A60`, Azul Acero `#146287`, cian `#4DC4D3`, Montserrat).

## 1. Cómo pedir un video

Abre Claude Code **en esta carpeta** y escribe en español. Ejemplos:

1. *"Nuevo video: inducción de seguridad industrial para operarios, 60 s, horizontal, con voz en off de mujer. Empieza por el brief y dame opciones de estilo."*
2. *"Tengo la grabación de la clase de Excel en `assets/clases/excel.mp4`: quita silencios y muletillas, ponle subtítulos y el logo de CGB, y déjame un borrador en CapCut."*
3. *"Haz una intro animada de 10 s para el curso de Liderazgo, estilo motion graphics como los de awesome-opus5-5-videos, en vertical 9:16 para Reels."*

Para retomar uno: *"Sigamos con el video de inducción de seguridad"*. Claude lee el `brief.json`, el guion y `REVIEW.md` de ese video en `videos/` y `marca/aprendizajes.md` antes de seguir.

## 2. Qué herramienta se usa para cada cosa

| Necesidad | Herramienta |
|---|---|
| Proyecto completo (guion, storyboard, avatar, documental, doblaje) | **OpenMontage** |
| Animación / motion graphics | **HyperFrames** o **Remotion** (inspiración: `repos/awesome-opus5-5-videos/prompts`) |
| Explicador con voz e iconos sincronizados por palabra | **explainroo** |
| Editar grabaciones reales de clases | **video-use** |
| Video con plan editable por escenas y verificación antes de entregar | **Orkas-VideoStudio** |
| Explicador estilo collage Vox | **vox-director** (necesita una key de Atlas Cloud, de pago) |
| Voz | **ElevenLabs** (conectado). Alternativas gratis: Kokoro (explainroo) y Piper (OpenMontage) |
| Clips realistas | **Google Flow, manual**: guarda los clips en `assets/flow/` |
| Retoque final | **CapCut** (borrador creado por el MCP `capcut`) |

## 3. Qué quedó instalado

### Herramientas del sistema
| Herramienta | Versión | Notas |
|---|---|---|
| Git | 2.56.0 | ya estaba |
| Node.js | 24.20.0 (revisar) | OpenMontage pide ≥ 26.12.1; si falla, actualizar Node |
| Python | 3.12.10 | ya estaba |
| uv / uvx | 0.13.16 | instalado |
| FFmpeg | 9.0.1 | ya estaba |
| eSpeak NG | 1.52.0 | instalado (voz Kokoro en español para explainroo) |
| pnpm | 10.28.2 | vía corepack, en `tools/bin` (solo para este proyecto) |
| CapCut escritorio | 10.0.0.4298 | ya estaba |

### Repos (`repos/`)
| Repo | Enlace | Estrellas aprox. | Para qué |
|---|---|---|---|
| awesome-opus5-5-videos | https://github.com/yihui-dev/awesome-opus5-5-videos | — | 703 prompts de videos hechos con código |
| OpenMontage | https://github.com/OpenMontageInc/OpenMontage | 81k | Producción completa con aprobaciones |
| HyperFrames (skills) | https://github.com/heygen-com/hyperframes | 85k | Video con HTML/CSS/GSAP |
| Remotion (skills) | https://github.com/remotion-dev/skills | 7k | Video con React |
| video-use | https://github.com/browser-use/video-use | 31k | Edición de metraje real |
| Orkas-VideoStudio | https://github.com/Orkas-AI/Orkas-VideoStudio | — | Plan por escenas + verificación (CLI `ovs` + MCP) |
| explainroo 0.6.2 | https://github.com/vincentsch/explainroo | 1.3k (n.º 1 en la lista de abajo) | Explicadores narrados |
| vox-director | https://github.com/Alisa0808/vox-director | 2.9k | Explicadores estilo collage Vox (Atlas Cloud) |
| VectCutAPI | https://github.com/sun-guannan/VectCutAPI | — | Puente a CapCut |
| ElevenLabs MCP | https://github.com/elevenlabs/elevenlabs-mcp | — | Voz |
| awesome-claude-video-skills | https://github.com/brajendrak00068/awesome-claude-video-skills | — | Ranking de skills de video (referencia) |

### Skills de Claude Code (solo este proyecto)
8 skills propias de VideosCGB (`videos-cgb`, `hyperframes`, `hyperframes-cli`, `media-use`, `videos-explicativos-claude`, `director-de-collage`, `campanas-meta`, `aprendizaje-videos`), más HyperFrames, Remotion, ElevenLabs, Orkas (`video-studio`, `stage-*`), `video-use`, `explainroo` y `vox-director`. 61 en total. La copia real está en `.agents/skills/` y `.claude/skills/` las enlaza. **No ejecutes `npx hyperframes skills update`**: sobrescribiría las versiones adaptadas a CGB.

### Cómo se conecta con GitHub
Git usa Git Credential Manager con la cuenta `milith0kun` (HTTPS). `gh` (GitHub CLI) no tiene sesión iniciada: solo hace falta para crear repos o PRs desde la terminal (`gh auth login`). El remoto `origin` es `https://github.com/milith0kun/cgb-videos.git`. No se hace push sin pedirlo. `.env`, `repos/` y los videos pesados no se suben.

### Servidores MCP (`.mcp.json`)
| Servidor | Estado |
|---|---|
| `elevenlabs-cloud` | MCP alojado oficial (https://api.us.elevenlabs.io/v1/mcp). Se conecta iniciando sesión en el navegador, sin key: en Claude Code escribe `/mcp`, elige `elevenlabs-cloud` y pulsa Authenticate. **Hasta el 31‑12‑2026 sus generaciones cuestan la mitad de créditos.** Se agregaron también las skills oficiales de ElevenLabs |
| `elevenlabs` | ✅ 27 herramientas (local, respaldo). Arranca con `tools/run-with-env.ps1`, que lee la key del `.env` de la raíz |
| `ovs` (Orkas) | instalado; `ovs doctor` OK |
| `capcut` | ✅ 11 herramientas |

La primera vez que abras Claude Code en esta carpeta te pedirá aprobar estos servidores.

### Claves
- Están en el `.env` de la raíz, que solo tocas tú. `.gitignore` lo excluye.
- Las herramientas lo leen mediante `tools\run-with-env.ps1`. Así lo hacen el MCP de ElevenLabs, OpenMontage y video-use (los tres comprobados). Ejemplo:
  `powershell -NoProfile -ExecutionPolicy Bypass -File tools\run-with-env.ps1 uv run python helpers\transcribe.py ...`
- No copies la key a `repos/OpenMontage/.env` ni a ningún otro sitio.

### Estructura
```
Cgb VIdeos Claude/
├── CLAUDE.md  AGENTS.md ← reglas del director de video (del repo + herramientas extra)
├── GUIA.md            ← esta guía
├── marca/             ← MARCA.md, logos de 4 marcas, Montserrat, pronunciación, aprendizajes
├── videos/  entregas/  producciones/  ← videos del repo (renders .mp4 no se suben)
├── herramientas/  kits/  plantillas/  ← scripts npm, kits explicativo y collage
├── .agents/skills/    ← skills (una sola copia); .claude/skills/ las enlaza
├── .mcp.json  .env (tuyo)  .env.example  .gitignore
├── tools/             ← run-with-env.ps1, bin/ (pnpm, ovs)
├── repos/             ← repos clonados (no se suben a GitHub)
├── pruebas/           ← pruebas de instalación
└── _respaldo-local-2026-12-16/ ← CLAUDE.md y .gitignore anteriores (no se suben)
```

## 4. Pruebas hechas
| Prueba | Resultado | Ruta |
|---|---|---|
| HyperFrames, 10 s, 1920x1080 | ✅ | `pruebas/cgb-capacitaciones-10s.mp4` |
| Borrador de CapCut (VectCutAPI) | ✅ creado; falta abrirlo en CapCut | CapCut → "CGB_Prueba_VectCutAPI" |
| Voz ElevenLabs en español (Matilda, multilingual v2) | ✅ 4,6 s | `pruebas/voz-prueba-elevenlabs.mp3` |
| explainroo, explicador con voz Kokoro en español | ✅ 16 s, con subtítulos .srt/.vtt | `pruebas/explainroo-cgb-15s.mp4` |
| video-use: gradación de color + línea de tiempo | ✅ | `pruebas/video-use/` |
| Orkas `ovs doctor` | ✅ ok | — |

## 5. Pendiente o a tener en cuenta
1. **CapCut**: abre CapCut y comprueba que carga el borrador "CGB_Prueba_VectCutAPI".
2. **Voces de la biblioteca de ElevenLabs** (por ejemplo "Luis – Latin Spanish", pensada para capacitación): hay que añadirlas a "Mis voces" en tu cuenta antes de usarlas desde la API. Claude te pedirá permiso antes de hacerlo.
3. **explainroo** pone una marca de agua pequeña "explainroo.com". Se quita con `"watermark": false` en `video.json`.
4. **vox-director** solo funciona con una key de Atlas Cloud (de pago). Si la consigues, añade `ATLASCLOUD_API_KEY=` a tu `.env`.
5. **Google Flow** queda sin integración automática, a propósito: las herramientas que lo automatizan resuelven el reCAPTCHA y ponen en riesgo tu cuenta.
6. Otras keys opcionales (Veo, Sora, FAL…) van en el `.env` de la raíz.
7. **Formato de entrega:** todo render final debe ir en H.264 `yuv420p` (`-pix_fmt yuv420p -profile:v high -movflags +faststart`). Con `yuv444p` muchos reproductores no abren el MP4. Comprueba con `ffprobe -show_entries stream=pix_fmt` antes de entregar.
