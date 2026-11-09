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


## Videos de collage (Remotion)

Tercera opción para historias con imágenes por capas y movimientos de cámara. Leer primero `kits/collage/INTEGRACION.md`; después consultar las referencias originales del paquete. Crear cada producción en `videos/`, conservando las reglas de marca, voz y revisión de VideosCGB. El flujo collage es independiente de `idea`/`producir`. Instalación: `npm run collage:instalar`; comprobación: `npm run collage:comprobar`; estudio: `npm run collage:vista`.


## Modo automático: "hazme un video de…"

Cuando el usuario pida un video sin más detalle, produce de principio a fin sin interrogatorio. Decide con estos valores y avisa
de lo asumido en una línea. Pregunta solo por URL, precio, fecha o cifra que no tengas.

**1. Elige el motor por la intención**
- Explica un mecanismo o un porqué → **kit explicativo** (`kits/explicativos/`), 35–50 s, 90–120 palabras.
- Vende, anuncia o presenta una marca, programa o evento → **promo** (HyperFrames), 20–30 s, 40–60 palabras.
- Historia con fotos por capas y cámara → **collage**.
- Si dudas entre explicativo y promo, usa el kit para educar y HyperFrames para captar matrículas.

**2. Para un explicativo, lee antes de escribir (en este orden)**
1. `kits/explicativos/referencias/requisitos.md`: estructura, voz para el oído, movimiento, profundidad y temas sensibles.
2. `kits/explicativos/referencias/ganchos.md` y `calidad-visual.md`.
3. `kits/explicativos/ejemplos/malos-olores-lavabo/escena.html` y otro ejemplo del tema más parecido
   (`oidos-avion`, `torre-cohete`, `cristal-empanado`, `gripe-cada-ano`, `pantalla-plegable`, `aceite-ardiendo`).
   Cópialos como referencia de nivel, nunca los edites ni reutilices su contenido.

**3. Cómo se aplica el kit aquí (sustituye lo que el SKILL.md dice de ElevenLabs)**
- Sin entrevista: usa marca CGB, acento `#4DC4D3`, fondo `#061A3F`, sin CTA de venta (cierre que vuelve al gancho).
- Investiga y anota en `fuentes.md` una URL por cada dato. Lo que no tenga fuente no se dice.
- Escribe 3 ganchos de máx. 8 palabras, elige el más fuerte y cuéntalo en el resumen final.
- Escribe el plan de planos antes del HTML: una línea por idea con su palabra ancla y lo que se ve. Un cambio visual cada 2–4 s.
- Voz: Deepgram (`npm run voz -- <proyecto> --motor deepgram`), nunca `--prueba` en una entrega.
  Siglas según `marca/pronunciacion.json`; comprueba en la transcripción que se entienden.
- Dibuja el objeto real (sección en corte, zoom al detalle, materiales, partículas, cámara viva, fondo desenfocado
  y primer plano). No uses iconos genéricos ni rectángulos con texto.
- Todo anclado con `X.en('palabra')`. Nunca en segundos fijos.
- Sonidos con `X.sonido` en cada cambio, música baja (`estilo.json`), master −14 LUFS.

**4. Puertas de calidad (no se entrega sin pasarlas)**
1. `node kits/explicativos/scripts/render.mjs <proyecto> comprobar`: 0 anclas perdidas.
2. `... hoja 18` y **mira `resultados/hoja.jpg`**: nada tapado, vacío ni ilegible; la imagen coincide con lo que dice la voz.
3. `... gancho` y revisa `gancho.jpg` con la lista de `ganchos.md` (titular grande, imagen fuerte, movimiento antes de 0,5 s).
4. Render final y comprobación con FFprobe (1080×1920, duración = voz + cierre, audio presente) más captura del último fotograma.
5. Si algo falla, corrige y repite. Un check en verde no basta: hay que ver los fotogramas.

**5. Entrega**: ruta absoluta del MP4, gancho elegido, `fuentes.md`, leyenda corta y lista de lo asumido.

**Prohibido**: inventar datos, retratar personas reales, usar la voz del sistema para publicar, subir a HeyGen o a Meta,
y sobrescribir videos anteriores (crea otra versión).


## Aprendizaje continuo (obligatorio en todo video)

Usa la skill `.claude/skills/aprendizaje-videos/SKILL.md` y su memoria `marca/aprendizajes.md`:
1. **Antes** de cada guion, lee `marca/aprendizajes.md` y aplica reglas ✅ y ❌.
2. **Cuando el usuario corrija o apruebe**, registra la regla general en el momento.
3. **Al entregar**, marca lo aprobado como ✅ Validado, anota el historial y promueve a reglas firmes lo que se repita.
Si `/aprendizaje-videos` no está disponible como skill, lee ese SKILL.md directamente.
