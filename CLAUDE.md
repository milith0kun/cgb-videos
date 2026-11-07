# VideosCGB — producción de video para CGB Academy

Videos verticales (Reels/TikTok/Shorts) para CGB Academy y sus marcas CIIP LATAM, GEOMINA LATAM y
BIOMEDIC LEARNING. Responde siempre en español.

Hay **dos motores**, uno para cada tipo de video:

| Tipo | Motor | Carpeta |
| --- | --- | --- |
| **Promo / marca / anuncio** (fotos reales, logos, CTA) | HyperFrames (HTML + GSAP) | `videos/`, plantilla `plantillas/promo-premium` |
| **Explicativo educativo** ("¿cómo funciona…?", "¿por qué…?", ilustrado y animado) | Kit Viegas (SVG + `explica.js`) | `kits/explicativos/` (leer su `SKILL.md`) |

## Antes de escribir una composición

1. Skills de HyperFrames: si `/hyperframes` no está disponible, lee la copia que viene en
   `node_modules/hyperframes/dist/skills/<skill>/SKILL.md`. Empieza por `hyperframes/SKILL.md` y
   `hyperframes/references/format.md` y `motion.md`. No instales skills por tu cuenta.
2. Calidad y retención: lee `kits/explicativos/referencias/ganchos.md` y `calidad-visual.md`. Aplican también a los promos.
3. Marca: `marca/MARCA.md`. Paleta, tipografía (Montserrat) y logos no se improvisan.

## Nivel mínimo de un video (lo que separa "básico" de "profesional")

- El **frame 0** es la miniatura: titular grande con una palabra en cian y una imagen fuerte (foto real), sin logo ni fundido.
  Debe haber movimiento antes de 0,5 s y otro cambio antes de 2 s.
- Hay **un cambio visual cada 2–3 s**. Cada escena entra en la palabra que la nombra (usa los tiempos de `assets/transcript.json`).
- Se usan **fotos reales** de `../BosetoCGBacademy/src/assets/` (profesionales, categorías, programas) con
  `npx hyperframes remove-background` para los recortes. El blur y el tinte se aplican a la imagen con PIL, nunca con filtros CSS.
- **Capas siempre presentes:** bokeh, grano, viñeta y barra de progreso arriba.
- Se usan **3–5 tipos de transición** distintos (destello, barrido, iris, el objeto que se vuelve el mundo, cambio con desenfoque).
- **Subtítulos** de 1–3 palabras, grandes (76 px), con palabras clave en cian, en y ≈ 1390. No se muestran cuando el titular ya dice lo mismo.
- **Sonido:** voz + música de la biblioteca del kit (≈ 0.1 de volumen) + un efecto en cada cambio. El master final va a −14 LUFS.

## Flujo de un promo

1. `npm run nuevo -- <nombre> --marca <cgb|ciip|geomina|biomedic>` (copia `plantillas/promo-premium`).
2. Guion en `videos/<id>/guion/voz.txt`: 40–60 palabras, frases cortas, sin datos inventados.
3. `npm run voz -- videos/<id> videos/<id>/guion/voz.txt [--voz aura-2-celeste-es]`.
   Usa Deepgram Aura-2 para la voz y Nova-3 para los tiempos, alineados al texto del guion. Reescribe `PALABRAS` en `subtitulos.html`.
   Pronunciación de siglas: `marca/pronunciacion.json`.
4. Música: `.venv/Scripts/python kits/explicativos/musica/biblioteca.py pista corporate-2 <dur> videos/<id>/assets/musica.wav`
   (catálogo en `kits/explicativos/musica/catalogo.json`; efectos en `kits/explicativos/musica/sfx/`).
5. Ancla escenas y efectos a las palabras. Luego `npx hyperframes check` hasta que pase.
6. `npx hyperframes snapshot --at <18 tiempos>` → **mira los contact-sheets** y corrige lo tapado o vacío.
7. Render: `npx hyperframes render -o renders/<id>.mp4 --quality delivery`. Después `npm run master -- videos/<id>/renders/<id>.mp4`.

## Flujo de un explicativo (kit)

Sigue `kits/explicativos/SKILL.md`, con estos cambios:

- La voz sale de **Deepgram**, no de ElevenLabs: `npm run voz -- <proyecto>`. Detecta `escena.html` y escribe
  `voz/voz.wav` + `voz/timeline.json/js` en el formato del kit.
- Para colores de marca, sobrescribe `:root` en el `<style>` de la escena: `--acento: #4DC4D3`,
  `--fondo: #061A3F`, `--fondo2: #092A60`.
- Render: con la venv en el PATH (`render.mjs` llama a `python` para la mezcla):
  `set PATH=%CD%\.venv\Scripts;%PATH%` y luego `node kits/explicativos/scripts/render.mjs <proyecto> video --calidad final`.

## Reglas propias del proyecto

- La voz por defecto es `aura-2-celeste-es` (colombiana, enérgica): es la que mejor pronuncia CIIP, GEOMINA y BIOMEDIC.
  Las muestras de las 11 voces están en `muestras-voz/`.
- **No uses** `npm run publish` ni `hyperframes cloud` sin permiso: suben el video a HeyGen.
- No inventes URLs, precios, fechas, cifras ni nombres de diplomados: pídelos.
- No muestres datos personales: en el certificado se tapó el nombre real y se difuminó el QR.
- Cuida el disco D: (estuvo al 99 %). Borra renders viejos; `npx hyperframes clean` libera caché.
- Las licencias del kit Viegas (`kits/explicativos/LICENCIAS.md`) permiten usar música, efectos y código en
  proyectos propios y de clientes. Los videos de `ejemplos/` son solo referencia.
