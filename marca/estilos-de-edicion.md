# Estilos y métodos de edición probados

Qué se hizo, cómo y cómo le fue. Sale de los chats de Claude Code y de las revisiones (`REVIEW.md`) de cada proyecto hasta el 29/12/2026. Las reglas derivadas de sus correcciones están en [criterios-de-edicion.md](criterios-de-edicion.md). Las notas de cada pieza reciente, en [docs/revisiones](../docs/revisiones/).

**Esto es un registro, no un catálogo de plantillas.** Sirve para saber qué funciona y cómo se resolvió, y para *no repetir* un mundo visual ya usado.

Estado: ✅ aprobado o «está bien» · 🔁 corregido hasta quedar · ❌ rechazado · ⏳ sin opinión registrada.

## 1. Presentador grabado
| Estilo | Cómo se hizo | Pieza | Estado |
| --- | --- | --- | --- |
| Recorte + una imagen de Flow sin fondo por frase | Cada objeto entra en su palabra; fondo real atenuado; logos saliendo de monitores | `2026-12-18-ciip-trading-anuncio` | ✅ |
| Sketch cómico + explicativo | Gris y trombón en «nada», rayón al entrar ella; luego fondos temáticos, gráfico en vivo, cerebro holográfico | `2026-12-21-ciip-trading-sketch` (v2→v5) | 🔁 ✅ |
| Plano de cintura + gráficos sobre el casco | Fondos fotográficos de mina por frase; 16 cambios de plano, golpes de cámara, partículas detrás | `2026-12-23-geomina-pervol-3-herramientas` v3 | 🔁 |
| Voz en off sobre mundo 3D | Centro de datos que baja a una mina; chasquido como disparador | `2026-12-28-geomina-ia-cobre` v3 | 🔁 |
| Comedia con objeto narrador | Tostada 3D que se quema, repetición en cámara lenta, iris de caricatura | `2026-12-28-biomedic-uv-nublado` | 🔁 («el video está bien») |
| Tienda navideña con mostrador | Ella detrás de un mostrador real, letreros colgantes, cajas 3D, destello dorado como transición | `2026-12-22-ciip-canasta-academica` v4 | 🔁 ⏳ |
| Stickers 3D donde señala («como el vídeo de 6 minutos») | [estilos/video-de-6-minutos.md](estilos/video-de-6-minutos.md) | `geomina-pervol-remaster-v7-stickers` | ✅ («me gustó») |
| Letras de cartel, halo difuso y colores de marca sobre su toma | Serif pequeña + palabra gigante, abajo; luz alrededor del cuadro | `geomina-1228-dinamico` v2→v11 | ✅ v7 («está perfecto») |
| Cortes de Flow tapando a la persona, velas decorativas | Sin relación con lo que decía | trading v2 y v3 (17/12) | ❌ |

## 2. Clase o taller grabado (Zoom)
- ✅ Pantalla real completa y sincronizada, solo zooms; foto del docente del flyer al lado; nombre del taller fijo; cierre «Esto y mucho más vimos en el taller» (`geomina-jk-1` v3). Promoción final: portada con animación corta y una frase (v5).
- ❌ Rediseñar la pantalla con títulos y focos, o explicar todo el programa al final.
- Docente: la miniatura mide 240×135. Real-ESRGAN x4plus mezclado al 72 % con el original, centrado por tramo; pequeño y sin recuadro.

## 3. Animación sin presentador
| Estilo | Técnica | Pieza | Estado |
| --- | --- | --- | --- |
| Objetos 3D en vidrio sobre azul, palabras clave ancladas a la voz | Three.js; logos sobre placas; pregunta gancho visible | `ciberseguridad-nube-3d` v1, v6, v7 | ✅ |
| Plastilina 3D («como el minerito») | [estilos/plastilina-3d.md](estilos/plastilina-3d.md), `npm run plastilina` | `geomina-simblast-plastilina-v2` | ✅ (guardado a pedido) |
| Sistema esquema educativo | Mapa completo, cámara por nodo, «entra → sale», sin subtítulos | `n8n-automatiza-clientes` v3 | ⏳ (voz aprobada) |
| Comedia de entrevista 3D | Jefa y robot en Three.js, pantalla partida, tres voces, silencio en el chiste | `taller-uipath-candidato` | ✅ |
| Problema convertido en personaje | El cero se escapa y reaparece en la fecha | `taller-uipath-cero` v2 | ✅ |
| Problema cotidiano + fotos de Flow con objetos 3D | Mismo cuarto de noche, amanecer y mañana; sombras sobre el piso de la foto | `taller-uipath-agentes` v5 | ⏳ (guion aprobado) |
| Recorrido en primera persona | Hotel donde una llave abre todo; datos presentados dentro del mundo | `taller-burp-suite-hotel` | ⏳ |
| Ilustración 2D con personaje | Papa narradora, contorno grueso, idea explicada con monedas fijas | `geomina-papa-oro` v4 | ✅ («me gusta») |
| Stop motion de plastilina (Blender) | Gabinete de cuartos en miniatura; 15 fotos por segundo | `geomina-papa-oro` v5 | ✅ («está bien, sí») |
| Tráiler de atraco 3D | Bóveda, plano, rueda de sospechosos, voz David | `geomina-papa-golpe` | ⏳ |
| Mascota oficial en stop motion | Poses de Flow con la imagen oficial; solo cambian boca y ojos | `geomina-topo-ano-nuevo` v2 | 🔁 (guion y voz aprobados) |
| Mascota remodelada en 3D por código | Cambió sus proporciones | topo v1 (24/12) | ❌ |
| Problema, demostración y oferta para Meta | Tres conceptos distintos con rebotes y empujes | `ciip-bi-*` v2 | ⏳ |
| Comparativa de 1:1 a 16:9 | Lados construidos con píxeles del propio video | `ciip-trading-horizontal` | ⏳ |

## 4. Método que funciona
1. **Entender:** tomas en bruto (nunca una versión anterior), flyer, ficha web y campaña. Marcar supuestos.
2. **Guion:** si es promo o taller, guion y voces a elegir antes de producir.
3. **Voz primero, escenas después:** una sola toma; se recortan silencios y las escenas se anclan a sus palabras. Comprobar con Nova-3 o Parakeet (local y gratis).
4. **Corte:** un tramo de voz por frase, bordes en silencios reales. Sin créditos: Parakeet + `ffmpeg`.
5. **Mundo visual nuevo** para cada pieza.
6. **Previa completa antes del render** largo, recorriendo la línea de tiempo en orden (saltar entre tiempos oculta choques).
7. **Mirar el MP4:** hoja de fotogramas, transiciones cuadro a cuadro, 1080 px y 390 px, audio por canal.
8. **Correcciones:** tocar solo lo pedido, en versión nueva. Si solo cambia el audio, copiar la imagen sin recodificar.

## 5. Ajustes que ya dieron resultado
- **Voz ElevenLabs `eleven_v3`:** ritmo ×1,08–1,12 y pausas a 0,2–0,25 s en anuncios; `stability 0` para tono conversado. «Python» → «pái ton». `.env` puede fijar otro modelo y leer en voz alta las etiquetas.
- **Audio:** −14 LUFS, pico ≤ −1 dBTP; voz unos 10 dB sobre la música; mono duplicado a dos canales. En mezclas sin voz, revisar el pico tras `master.py`.
- **Limpieza de voz:** `limpiar-voz.py --fuerza .5 --piso .32 --pausa 4 --caida 260 --suelta .35`.
- **Bajar de Flow en el navegador integrado:** el menú puede abrir un «Guardar» que el agente no ve. Imágenes: pedir la miniatura con `=s2048` y enlace `download`; videos: clic derecho → Descargar → 720p, uno por uno, y esperar 1–2 min antes de darlos por fallidos.
- **Imágenes de Flow:** 0 créditos; para referencia, botón «+» y `file_upload` en el input temporal. Los videos cuestan créditos.
- **Blender:** `D:/AI/blender-py` (Cycles + OptiX). Three.js: pasar Montserrat por `fuente-sin-solapes.py` antes de extruir.

## 6. Fallos técnicos que se repiten
- GSAP `fromTo` pinta el origen antes de tiempo (`immediateRender: false`) o revierte la opacidad al buscar fotogramas (ponerla también en el destino).
- `<video>` sin `id` se congela en el render.
- `id` repetidos entre SVG y página hacen desaparecer logos.
- Rebotes y golpes de cámara que pisan logo o títulos; golpes relativos superpuestos dan saltos.
- La descarga de Flow por título puede traer otro clip: revisar con hoja de fotogramas.
- El audio del celular trae saltos de tiempo: medir desfase contra el original.
