# Cyber Wow CGB Academy

Pieza nueva para una campaña todavía no creada. Producción: 7 de noviembre de 2026, Lima. Objetivo creativo: explicar la oferta y motivar una consulta; no se garantiza rentabilidad sin medición de campaña.

## Fuente de la oferta

Texto e imagen entregados por el usuario: descuentos de hasta el 50% en programas, diplomados y cursos especializados, y 1.000 membresías gratuitas. Aclaración posterior del usuario: las membresías son para las primeras personas que entren a la comunidad en Skool; la estrategia posterior de la página corresponde a otra campaña.

La pieza aclara «primeras 1.000 personas que se unan a nuestra comunidad en Skool». No las condiciona a comprar. La duración de la membresía, vigencia comercial y programas incluidos no se indicaron y no se inventan. El CTA único es escribir para consultar ofertas y acceso; no se inventan teléfono, enlace, fecha límite ni disponibilidad restante. No hay cuenta regresiva ni testimonios.

La imagen adjunta es referencia estética (navy, cian y acento magenta), no un anuncio activo analizado en Meta. No se llama a una campaña inexistente ni se modifica Meta.

## Dirección y guion

Tres ganchos considerados: «Hasta 50% en tu formación» (elegido, oferta directa); «Tu siguiente paso entra en oferta» (beneficio); «Cyber Wow también es aprender más» (contexto). Se eligió la cifra confirmada para comunicar la oferta desde el primer fotograma.

Secuencia: descuento → alcance formativo → membresías con condición Skool → contexto humano → consulta por mensaje → cierre de marca. Voces: Celeste femenina y Luciano masculina, Deepgram Aura-2. Se normalizan las tomas antes de unirlas para evitar saltos de volumen. La mezcla final se mide cerca de −14 LUFS.

La fonética institucional usa la configuración vigente: «Cegebé Académi», deletreo español de corrido. Cyber Wow = «Sáiber Uáu» y Skool = «skul». Las transcripciones originales se guardan por toma en `assets/voz/`; los subtítulos conservan la escritura oficial. Nova-3 reconoce CGB Academy en ambas voces; Skool se transcribe como school, su homófono. La transcripción y medición no equivalen a escucha humana.

Se corrigió la última toma masculina porque la primera mezcla reconocía «Academic». Se conservó «Cegebé» y se dejó Academy con su grafía original para Luciano. La nueva comprobación con música reconoce «Aprovecha el Cyber Wow de CGB Academy». El cierre se extendió y la duración total pasó a 32,16 s.

## Recursos

Tres imágenes originales de ImageGen: kit educativo, regalo simbólico de acceso digital y profesionales ficticios colaborando. No representan productos físicos que se regalan, docentes, alumnos, testimonios o instalaciones reales. Se añaden logos auténticos de CGB, Montserrat, ilustraciones y texto editables, cámara, barridos y revelados; las imágenes no se presentan como video generado por IA.

Música: synthwave-2 del kit autorizado. Efectos discretos de la misma biblioteca. Voz como reloj; tiempos en `timeline.json`. Los planos con oferta y cierre expresan el contenido hablado en titulares, evitando duplicar subtítulos. En el desarrollo hay subtítulos cortos dentro de la zona segura.

## Editar y reconstruir

Proyecto: `videos/2026-11-07-cyber-wow`. `montar.mjs` documenta y genera el montaje inicial; las imágenes definitivas quedan dentro del proyecto. Para exportar de nuevo en una copia del repo no hace falta generar imágenes o voz: usar `npm run producir -- videos/2026-11-07-cyber-wow`, después de revisar capturas y siempre conservando versiones anteriores.

`voz.py` genera las tomas que hayan cambiado y reutiliza las que coincidan con el guion, la voz y la fonética. Generar tomas nuevas requiere la clave local de Deepgram. Las claves nunca forman parte de la entrega ni del repositorio. `revisar-voz.py` transcribe la mezcla final mediante el servicio y exige reconocer CGB Academy en apertura y cierre.

Con dependencias instaladas, `npm run regenerar:cyber-wow` reconstruye MP4, GIF, portadas, revisión de fotogramas y página de entrega usando los recursos guardados, sin claves de IA. Conserva los renders existentes; para modificar una pieza exportada crea o conserva una versión anterior antes de regenerar.

La campaña requiere configurar el destino de mensajes/enlace de Skool y las condiciones comerciales al publicarse. Este trabajo entrega la creatividad; no crea ni activa anuncios y no presupone conversiones o rentabilidad.
