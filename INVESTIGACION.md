# VideosCGB — Investigación de herramientas (nov 2026)

Objetivo: producir videos para CGB Academy (y sus marcas CIIP LATAM, GEOMINA LATAM,
BIOMEDIC LEARNING) con Claude Code, respetando el design system de
`BosetoCGBacademy/DESIGN.md` (Navy `#092A60`, Acero `#146287`, Cian `#4DC4D3`,
Montserrat/Inter) y los logos de `Material_Logo/`.

## Entorno local verificado

| Herramienta | Estado |
| --- | --- |
| Node.js | v25.8 ✅ (HyperFrames pide 22+) |
| FFmpeg | 8.1 full build ✅ |
| Python | 3.11 ✅ |
| GPU | GTX 1050 Ti 4 GB — sirve para renderizar y para Whisper small/medium; **no** para generar video IA localmente |

## 1. Motor de video (el "editor" que maneja Claude)

| | **HyperFrames** (HeyGen) | **Remotion** |
| --- | --- | --- |
| Lenguaje | HTML + CSS + GSAP | React/TSX |
| Licencia | Apache 2.0 — gratis siempre | Gratis hasta 3 personas en la empresa; si no, $25/mes por dev o $0.01/render (mín. $100/mes) |
| Skills | `/hyperframes`, `/hyperframes-cli`, `/hyperframes-registry` (~450 bloques), `/media-use`, `/slideshow`, `/figma` | 13 skills: `/remotion-best-practices`, `/remotion-create`, `/remotion-captions`, `/remotion-render`, `/remotion-maps`… |
| Instalación | `claude plugin marketplace add heygen-com/hyperframes` + `claude plugin install hyperframes@hyperframes` | `npx skills add remotion-dev/skills` |
| Madurez | Lanzado abr-2026 | Años de uso, mucha documentación |

**Recomendación: HyperFrames.** El design system de CGB ya está en CSS, la licencia es
libre sin importar el tamaño del equipo, y trae catálogo de bloques (captions, gráficos,
transiciones, mapas). Remotion queda como plan B si se necesita algo que HyperFrames no cubra.

## 2. Voz en off (TTS)

| Opción | Costo aprox. | Notas |
| --- | --- | --- |
| **ElevenLabs** | Creator ~$22/mes (~100k créditos ≈ 100 min) | Mejor calidad; clonación de voz (p. ej. la voz de un director o docente con su consentimiento) |
| **Azure Speech** | Capa gratis mensual, luego pago por carácter | Tiene voces **peruanas**: `es-PE-AlexNeural`, `es-PE-CamilaNeural` |
| Gemini TTS / OpenAI TTS | Pago por uso, barato | Buena calidad, voces más "neutras" |
| `edge-tts` (Python) | Gratis, no oficial | Solo para prototipos; usa las mismas voces de Azure |

## 3. Subtítulos animados

- **faster-whisper** local (corre en la 1050 Ti) → timestamps por palabra → captions
  kinéticos (formato Reels/TikTok). Costo: $0.
- Alternativa en la nube: Whisper vía OpenAI o Groq (centavos por hora de audio).

## 4. Opcionales (solo si el tipo de video lo pide)

| Necesidad | Opción | Costo aprox. |
| --- | --- | --- |
| Clips B-roll generados con IA | Veo 3.1 / Kling vía **fal.ai** (un solo API key, pago por uso) | ~$0.03–0.40 por segundo según modelo |
| Avatar presentador | HeyGen API | ~$1/min (Avatar III), más caro Avatar IV/V |
| Fotos/video de stock | Pexels API / Pixabay API | Gratis |
| Música | Pixabay Music, YouTube Audio Library / ElevenLabs Music | Gratis / pago |

> Sora 2: OpenAI cerró la app (abr-2026) y la API (sep-2026). No usar.

## 5. Stack mínimo propuesto (costo inicial ≈ $0)

1. HyperFrames + skills (motor y plantillas de marca)
2. Azure TTS o edge-tts para prototipar voz → ElevenLabs cuando se valide el formato
3. faster-whisper local para subtítulos
4. FFmpeg para mezcla y exportación final (9:16, 1:1, 16:9)

## API keys que harían falta (según lo que se elija)

- `ELEVENLABS_API_KEY` o `AZURE_SPEECH_KEY` + `AZURE_SPEECH_REGION`
- `FAL_KEY` (solo si se usa video IA)
- `HEYGEN_API_KEY` (solo si se usan avatares)
- `PEXELS_API_KEY` (gratis)

Guardar en `VideosCGB/.env` (nunca subir a git).

## Fuentes

- https://github.com/heygen-com/hyperframes
- https://github.com/remotion-dev/skills
- https://www.remotion.dev/docs/license/faq
- https://dev.to/skilaai/google-just-made-ai-video-50-cheaper-openai-killed-sora-heres-the-new-pricing-math-1ag4
- https://www.cometapi.com/ai-video-api-pricing/
- https://dev.to/techsifted/elevenlabs-pricing-2026-plans-credits-and-api-costs-explained-1549
- https://diyai.io/ai-tools/video-generation/heygen-pricing/
