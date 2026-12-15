# VideosCGB: de una idea a un video

Trabaja en español. Cuando el usuario dé una idea y pida un video, realiza la producción completa y entrega el MP4 local, salvo que pida únicamente guion o vista previa. Codex interpreta la idea y escribe las escenas: `npm run idea` prepara recursos, no genera por sí solo un guion con IA. No hace falta otra clave de un modelo de texto.

**Aclaraciones expresas del usuario:** CGB Academy alberga tres instituciones: CIIP LATAM, GEOMINA LATAM y BIOMEDIC LEARNING. Identificar la institución correcta de cada programa y CGB Academy como organización que las alberga. Pronunciación confirmada: «sip latám» para CIIP LATAM; nunca «Látam». CGB Academy se dice «Cegebé Académi»: es el deletreo español dicho de corrido. El 7 de noviembre de 2026 el usuario rechazó «ce, ge, be» con comas porque sonaba a letras sueltas en inglés. Antes de aceptar una voz, comprobar con la transcripción de Nova-3 que se entienden la institución y «CGB Academy» (ver `marca/pronunciacion.json`). Los anuncios de Meta son referencias para analizar; **no reutilizar sus flyers ni sus videos como escenas de las nuevas piezas**. Escribir guiones y crear visuales originales; sí utilizar logos oficiales de instituciones y de herramientas. Emplear animaciones/bucles cuando aporten explicación, sin presentar un GIF como video generado por IA.

## Selección de modo y skills del proyecto

Para un pedido de video aplica el **Modo automático** de [CLAUDE.md](CLAUDE.md) y la guía pertinente. Los comandos se ejecutan desde la raíz. Codex usa `$nombre` y Claude Code `/nombre`. Si el selector no muestra la skill, abre directamente el `SKILL.md` enlazado. Las guías se comparten en `.agents/skills/`. Los paquetes en `kits/` y `node_modules/` son referencias técnicas y se adaptan a este flujo.

| Pedido | Guía y flujo |
| --- | --- |
| Idea abierta, guion o vista previa | [videos-cgb](.agents/skills/videos-cgb/SKILL.md) elige según la intención y se detiene en la etapa pedida |
| Promo, presentación, identidad o edición de una toma | [hyperframes](.agents/skills/hyperframes/SKILL.md), [hyperframes-cli](.agents/skills/hyperframes-cli/SKILL.md) y [media-use](.agents/skills/media-use/SKILL.md) |
| Enseñar un mecanismo o explicar un porqué | [videos-explicativos-claude](.agents/skills/videos-explicativos-claude/SKILL.md) con el kit Viegas, también en Codex |
| Historia en capas con cámara | [director-de-collage](.agents/skills/director-de-collage/SKILL.md) con Remotion y su flujo independiente de `idea` y `producir` |
| Campañas y variantes de Meta | [campanas-meta](.agents/skills/campanas-meta/SKILL.md) antes del guion, además del motor elegido |
| Inicio de guion, correcciones, aprobaciones y entrega | [aprendizaje-videos](.agents/skills/aprendizaje-videos/SKILL.md) y lectura completa de [la memoria](marca/aprendizajes.md) |

Para mantenimiento, diagnósticos y consultas sobre el repo limita el trabajo a la solicitud. La revisión de herramientas por sí sola no inicia una producción, una consulta a Meta ni una generación de voz.

## Recursos locales

**Legibilidad de marca (pedido permanente del usuario):** antes de entregar cualquier entrada o cierre, revisar el logo en capturas del MP4 exportado a tamaño completo y reducido. Ajustar su tamaño óptico, contraste y márgenes según la variante y la pantalla; una caja CSS grande no garantiza que el nombre se vea grande. Mantener proporciones, usar archivos oficiales y evitar recortes, superposiciones o decoración que dificulte la lectura. En conjuntos de tres instituciones, equilibrar la presencia de las tres marcas y verificar las seis piezas por separado.

**Entradas y salidas para formación:** cuando se usen dentro de talleres, cursos o diplomados, priorizar bienvenida, identidad y agradecimiento; no añadir CTA de venta. Mantener las piezas breves y reutilizables, con el logo legible desde el inicio, música claramente por debajo de la voz y textos anclados a palabras reales. La colección educativa del 9 de noviembre está en `producciones/2026-11-09-identidad-educativa/` y consta de seis piezas (una entrada y una salida por institución), según la aclaración del usuario.

**Corrección de escala educativa:** el usuario consideró demasiado grande el logo central y apenas visible la firma de CGB. La referencia corregida es `escala-v2.css` de esa producción: centro más contenido y pie CGB más visible, con prueba en 1080p y vistas de 640/390px. No volver a aumentar el centro por equiparar legibilidad con tamaño. La galería debe conservar proporciones y adaptarse a la ventana sin recortar.

- `marca/MARCA.md`: paleta, Montserrat y uso de logos.
- `marca/originales/`: copia íntegra de los cuatro paquetes de BosetoCGBacademy. `inventario.json` registra origen y SHA256.
- `marca/logos/<cgb|ciip|geomina|biomedic>/`: 46 PNG optimizados, transparentes, listos para video. No dibujes ni deformes logos.
- `marca/recursos/`: profesionales y categorías copiados de BosetoCGBacademy; `inventario.json` registra origen. Mira las imágenes antes de elegirlas. Los certificados reales requieren anonimizar datos personales y QR.
- `kits/explicativos/musica/`: música generable localmente y efectos. `LICENCIAS.md` contiene las condiciones del kit.
- `.env`: credenciales existentes. Nunca leas su contenido en la salida ni copies claves a brief, logs, HTML o documentación.
- `investigacion/2026-11-07-catalogo/`: investigación oficial fechada, inventario de 123 programas, fichas públicas y tres campañas de referencia. No tratar este inventario como disponibilidad comercial actual: reconfirmar siempre fechas, precios, vacantes y versiones del curso en cgbacademy.com.
- `entregas/2026-11-07-campana-cursos/`: tres MP4 verificados y documentación para consultar el nivel visual alcanzado. Sus proyectos editables están en `videos/2026-11-07-ciip-pipeline-profesional`, `videos/2026-11-07-geomina-mineria-predictiva` y `videos/2026-11-07-biomedic-bioinformatica-ia`.

## Producción de promos y explicativos

1. Identifica marca, objetivo y tipo. Si faltan: CGB, vertical 1080×1920, promo de 20–30 s o explicativo de 35–50 s según la intención. Pregunta solo por información indispensable; sin URL o precio confirmado usa un CTA genérico. No inventes fechas, cursos, cifras, avales ni promesas.
2. Puedes consultar la sugerencia local con `npm run modo -- "<idea>"` sin crear archivos. Para preparar la producción ejecuta `npm run idea -- "<idea>" --marca <marca> --tipo promo|explicativo --nombre <slug>`. Conserva el prompt en `PROMPT.md` y los hechos/supuestos en `brief.json`. Si el nombre existe, usa otra versión; no sobrescribas un trabajo anterior.
3. Lee `CLAUDE.md` como guía de producción (también aplicable a Codex) y `marca/MARCA.md`. Para promos lee las copias locales `node_modules/hyperframes/dist/skills/hyperframes/SKILL.md`, `references/format.md`, `references/motion.md`, `hyperframes-cli/SKILL.md` y `media-use/SKILL.md`. Para explicativos lee `kits/explicativos/SKILL.md` y sus referencias. Usa las herramientas locales de voz y música ya elegidas por el usuario.
4. Escribe el guion: promo en `guion/voz.txt`, explicativo en `voz.txt`. Estructura gancho → desarrollo visual → beneficio o explicación → cierre. Usa `--plantilla promo-premium` solo para el ecosistema completo de las cuatro marcas. Las de una marca individual usan `vertical-promo`. Reescribe TODO texto de ejemplo; copiar una plantilla no completa el video.
5. Genera voz con `npm run voz -- <proyecto> <ruta-guion> --motor deepgram` (Aura-2 Celeste). Explicativos aceptan `npm run voz -- <proyecto> --motor deepgram` después de crear `escena.html`. Si se pidió otra voz o motor, respétalo; no sustituyas silenciosamente un motor fallido. Usa `--motor edge --voz es-PE-CamilaNeural` solo cuando se haya pedido voz de prueba.
   Para la pronunciación usa el reconocimiento original de Nova-3 junto al MP3 (`assets/voz.nova3.json` o `voz/voz.nova3.json`). Los archivos alineados recuperan la ortografía del guion y sirven para sincronizar.
6. Escribe/adapta composiciones al guion real. Ancla entradas a `assets/transcript.json` o `voz/timeline.json`, ajusta duración total a audio + cierre, escenas, animaciones internas, música, efectos y tramos `SIN_SUBS`. No estires únicamente la duración del contenedor: dejaría animaciones y sonido desincronizados. Fotos y fuentes quedan dentro del proyecto. No reutilices subtítulos antiguos ni guiones heredados.
7. Añade música y efectos. Ejemplo: `.venv/Scripts/python kits/explicativos/musica/biblioteca.py pista corporate-2 <segundos> <proyecto>/assets/musica.wav`. Para explicativos utiliza el formato de eventos de sonido del kit. Voz clara, música baja, master −14 LUFS.
8. Cuando guion/voz/escenas estén terminados cambia `brief.json.estado` a `listo`. Ejecuta `npm run producir -- <proyecto> --revisar`. En promos revisa los 18 tiempos. En explicativos exige cero anclas perdidas y abre `resultados/hoja.jpg` (18 capturas) y `resultados/gancho.jpg`. **Inspecciona las imágenes**. Comprueba inicio, transiciones, logos, textos, sincronía, cierre y zonas seguras. Corrige y repite. Documenta la revisión en `REVIEW.md`.
9. Al crear un video solicitado, ejecuta `npm run producir -- <proyecto>` tras revisar capturas. Exporta y masteriza localmente. Verifica duración, resolución, audio y último fotograma con FFprobe y capturas; entrega `renders/<id>-final.mp4` con enlace absoluto.

**Aprendizaje continuo** — Antes de cada guion lee `marca/aprendizajes.md`. Registra las correcciones y aprobaciones del usuario en su contexto y, al entregar, actualiza el historial. Solo marca como validado lo que el usuario haya aprobado.

## Restricciones prácticas

- No publicar ni subir a HeyGen sin solicitud del usuario.
- No borrar videos o renders ajenos. Conserva archivos existentes y crea versiones nuevas.
- No editar `ejemplos/` del kit para producir: son referencias; el proyecto va en `videos/`.
- No declarar terminado por pasar un check: hay que ver capturas y comprobar el MP4 final.
- Para vista previa persistente de HyperFrames usar `preview --background` y verificar `preview --status`.
- Las fechas de carpetas son de `America/Lima`.

## Regla permanente: creatividades de campañas de Meta

El usuario pidió expresamente que el trabajo sobre campañas de Meta parta de sus anuncios reales. En cada solicitud de crear o mejorar piezas para Meta:

1. Ejecutar `npm run meta:activas` y consultar la campaña indicada por nombre o ID. No asumir que una campaña histórica sigue activa. Si pide consultar las activas, mostrar las efectivamente activas; no elegir ni modificar presupuesto por cuenta propia.
2. Recuperar anuncios, textos, creatividades, flyers, videos y métricas con `npm run meta:recuperar -- <ID> --descargar`. Si pide estudiar todas las activas, usar `--todas-activas --descargar`. Mantener datos privados en `.meta/` y credenciales en `.env.meta`, ambos excluidos de Git y de entregas.
3. **Abrir los flyers y revisar los videos antes de escribir variantes.** Extraer una secuencia que cubra inicio, desarrollo, transiciones y cierre; obtener transcripción completa cuando haya voz y esté disponible el servicio. Describir exactamente lo examinado: fotogramas y transcripción no equivalen a escucha humana. Una miniatura no sustituye al original. Registrar cualquier medio inaccesible.
4. Documentar en un `ESTUDIO-CREATIVO.md` de la campaña: oferta, curso, público inferido de los mensajes, gancho inicial, estructura, prueba, CTA, formato, duración, legibilidad, materiales, métricas y límites. Separar hechos de hipótesis; contrastar precios, fechas y condiciones con la ficha actual o la información de la campaña. No inventar cambios de oferta ni promesas.
5. Crear versiones nuevas que mejoren problemas concretos observados: primer segundo, claridad, demostración, ritmo, formato, subtítulos y cierre. No limitarse a reemplazar un logo o animar el mismo flyer. Usar los recursos oficiales, imágenes nuevas cuando aporten contexto y gráficos fieles a la oferta.
6. Si pide variaciones, construir una matriz finita con conceptos distintos y ejecutarla: como referencia, tres conceptos (problema/solución, caso aplicado, demostración del resultado formativo) × dos ganchos = **seis versiones por campaña**, ajustadas a su solicitud. Añadir duraciones y formatos de placements cuando lo requiera; no generar combinaciones repetidas sin una hipótesis distinta. Para una petición de un solo video, hacer ese video.
7. Entregar MP4, proyectos, fuentes, comparativa original/variante y una ficha por variante con su hipótesis de prueba. Comparar con la métrica del objetivo real: conversación, lead o venta atribuida. No sumar alias de acciones equivalentes ni tratar leads como matrículas. CTR o retención no bastan para prometer más ventas; no declarar una mejora de rendimiento antes de medirla.
8. No subir, activar, editar ni reemplazar anuncios; no modificar campañas o gasto salvo instrucción explícita. El conector disponible solo hace GET y descarga medios.

Documentación operativa: `docs/CAMPANAS-META.md`. La conexión utiliza únicamente los campos de publicidad autorizados de CGB Leads; no copiar su `.env` completo ni exponer claves en informes, comandos o chats.

## Comprobaciones

`npm test` comprueba las skills, la selección de modo, la preparación de proyectos y las regresiones de voz. `npm run test:render` verifica la revisión visual automatizada. `npm run doctor` comprueba HyperFrames. Python: `requirements.txt`; Node: `npm ci`. La instalación local ya existe; no reinstales ni publiques para cada video.


## Videos de collage (Remotion)

Tercera opción para historias con imágenes por capas y movimientos de cámara. Leer primero `kits/collage/INTEGRACION.md`; después consultar las referencias originales del paquete. Crear cada producción en `videos/`, conservando las reglas de marca, voz y revisión de VideosCGB. El flujo collage es independiente de `idea`/`producir`. Instalación: `npm run collage:instalar`; comprobación: `npm run collage:comprobar`; estudio: `npm run collage:vista`.
