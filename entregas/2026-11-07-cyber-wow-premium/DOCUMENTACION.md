# Cyber Wow · revisión integral

Un único video solicitado. 7 de noviembre de 2026, Lima. Se preservan versiones anteriores. Esta edición reconstruye escenas, guion, narración y mezcla; no es otra campaña ni otra pieza de Skool.

## Oferta y marca

Hasta 50% en programas, diplomados y cursos especializados. 1.000 membresías gratuitas para las primeras 1.000 personas que se unan a la comunidad CGB Academy en Skool, según confirmación del usuario. Sin obligación de compra, fechas, duración o plazas restantes inventadas. El usuario indicó que no se necesita enlace.

Identidad CGB navy/cian, Montserrat y logos oficiales. La escena Skool/CGB es una ilustración conceptual generada en la revisión anterior; no una interfaz real ni una alianza comercial. Se añadió una fotografía editorial original con modelo ficticia. Ninguna imagen representa alumnos reales o testimonios.

## Qué cambió

- Oferta legible desde el primer fotograma y foto contextual nueva. Se quita la línea que cruzaba la cabeza de la modelo.
- Categorías grandes, una a la vez, sincronizadas a las palabras del audio.
- Visual Skool/CGB dentro de un marco propio; cifras y condición fuera de la imagen.
- Plano claro exclusivo para la condición de acceso.
- Cierre de contacto sin cubrir el rostro. Se retira la capa de subtítulos que persistía entre escenas: la narración relevante queda representada por los textos principales.
- Se sustituyen los barridos sólidos que tapaban el lienzo por un destello diagonal tenue. Entradas de texto, movimientos de imagen y cambio claro/oscuro dan ritmo sin esconder información.

## Voces y sonido

Nueva narración: Celeste, femenina, en la oferta/membresías/condición; Javier, masculino, en formación/contacto/cierre. Frases reducidas y velocidad moderada por toma (1.03 / 1.13 conservando tono), filtrado y compresión suave. Se descartaron pruebas Olivia/Aquila por confusiones de cifras y marca en la transcripción; no se afirma que ASR permita juzgar la interpretación humana. CGB se sintetiza Cegebé, con Academy en la forma que resultó inteligible.

Pop-2, 124 BPM, del catálogo local autorizado. Descenso durante la voz, recorte suave de medios de la música y descenso adicional gradual en los nombres de marca. La primera mezcla confundió Academy en el cierre; se corrigió la relación voz/música y la mezcla final reconoce CGB Academy dos veces. Efectos en cortes, sin saturar cada palabra.

Mediciones del MP4: −14.78 LUFS, −1.68 dBTP; voz fuente −18.82 LUFS y cama musical −28.03 LUFS. La música queda unos 9.2 dB por debajo de la voz antes del master y recupera presencia en pausas/cierre. Las mediciones son de FFmpeg 8.1 local, no de una escucha humana. Naturalidad, gusto musical e impacto comercial siguen siendo valoraciones que requieren escuchar o medir una campaña.

## Estructura

| Escena | Inicio | Duración | Narración |
|---|---:|---:|---|
| oferta | 0.00 s | 2.63 s | ¡Hasta cincuenta por ciento de descuento! |
| programas | 2.63 s | 5.55 s | CGB Academy. Programas, diplomados y cursos especializados. |
| membresias | 8.18 s | 3.80 s | Mil membresías gratuitas. En nuestra comunidad de Skool. |
| acceso | 11.98 s | 3.83 s | Para las primeras mil personas que se unan a nuestra comunidad. |
| mensaje | 15.81 s | 2.47 s | Escríbenos y conoce las ofertas. |
| cierre | 18.28 s | 5.43 s | CGB Academy. Tu siguiente paso. |

## Verificación

1080×1920, 30 fps, H264/AAC, 23.8 s. 712 fotogramas decodificados sin cuadros negros ni lienzos uniformes. Revisadas hojas a tamaño teléfono, escenas y cortes. Comprobación automática de recursos, texto, movimiento, contraste y sonido sin hallazgos en la revisión de 760 muestras. 21 pruebas del flujo/voz pasaron. La transcripción de la mezcla final confirma porcentaje, membresías, condición y marca. Evidencias en verificacion.json, revision-voz.json, fotogramas/ y transicion-*.jpg de la entrega.

Auditoría del entorno: Chrome, FFmpeg, FFprobe, Deepgram y generación de imágenes disponibles. El diagnóstico también enumera Whisper/Kokoro/MusicGen locales y Docker detenido como opcionales; no se necesitan para este flujo y no se instalaron. No se publicó ni modificó una campaña de Meta y no se prometen conversiones o rentabilidad sin medirla.

## Regenerar y modificar

Desde la raíz: npm run regenerar:cyber-wow-premium. Usa imágenes, fuentes, voces, música y SFX guardados: no necesita claves ni volver a generar IA. Si falta el render, lo crea; luego mezcla los eventos de audio del HTML y masteriza la entrega. Conserva los renders existentes.

Proyecto: videos/2026-11-07-cyber-wow-premium. Configuración/guion: produccion.json; fuentes de escenas: montar.mjs; narración y cama: audio.py; montaje/exportación/verificación: entregar.py. Para otra voz o texto, cambiar produccion.json, ejecutar audio.py (necesita Deepgram), montar.mjs, revisar capturas y exportar a una nueva versión. Para cambios solo de mezcla, entregar.py recompone el audio desde los eventos HTML sin recomprimir el video.

La foto se generó con ImageGen integrado. Prompt: fotografía publicitaria editorial 9:16 de mujer profesional latinoamericana ficticia con laptop y libreta, blazer navy, oficina de vidrio, luz natural lateral y acentos cian, espacio oscuro libre en tercio superior para oferta, piel y manos naturales, sin texto/logos/testimonios. Imagen seleccionada en assets/fotos/profesional-editorial.png; los prompts guardados describen la intención pero una nueva generación no es idéntica.
