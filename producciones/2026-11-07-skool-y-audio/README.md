# Skool con identidad CGB y nueva mezcla de voces

Producción: 7 de noviembre de 2026, Lima. Se conservan Cyber Wow V1 y sus recursos. Esta revisión entrega una imagen de identidad, una pieza de comunidad en Skool y Cyber Wow V2 con nuevas voces y música más presente.

## Indicación y alcance

El usuario pidió una imagen de Skool con la identidad CGB Academy, sin enlace. No se requiere URL, QR ni una captura de la comunidad. La imagen conceptual utiliza el logo auténtico de CGB y el wordmark de Skool conservando su geometría y colores; «nuestra comunidad en» explica la relación. No representa una alianza comercial ni inventa una interfaz, mensajes, miembros o testimonios de Skool.

La oferta confirmada por el usuario se conserva: 1.000 membresías gratuitas para las primeras 1.000 personas que se unan a la comunidad. La pieza específica de Skool no anuncia descuentos de cursos. Cyber Wow V2 conserva hasta 50% y el beneficio de membresía. No se inventan duración de membresía, vigencia, cifras restantes o contenidos concretos de la comunidad.

## Imagen

`imagen.mjs` genera el PNG 1080×1350 con identidad CGB/Skool, una ilustración original de aprendizaje compartido y texto editable. El modelo y la fotografía de tres profesionales se crearon con ImageGen. Personas y espacios ficticios; no alumnos, docentes o instalaciones reales.

El wordmark de Skool proviene del encabezado de su [centro de ayuda oficial](https://help.skool.com/), archivo público `https://assets.skool.com/skool/865705082bc74ebaa758a9309a586430.png`. Procedencia y SHA256 en `marca/software/skool.fuente.json`. No se redibuja ni se cambia su color. Las piezas de video usan la misma identidad, el modelo y los logos como elementos animables.

## Voces y ritmo

Se sustituyeron Celeste y Luciano por Gloria y Javier. Se probaron también Olivia y Aquila; la selección busca un registro más conversacional, sujeto a la valoración auditiva del usuario. Se aplica atempo 1.10 conservando el tono y se acortan las separaciones entre turnos. No se recortan automáticamente los extremos de las tomas: esa prueba eliminaba partes de palabras y fue descartada.

La nueva pieza Skool dura 21,7s. Cyber Wow V2 dura 28,1s frente a 32,2s de V1. Los tiempos se alinean de nuevo sobre el audio procesado; no se reutilizan subtítulos con tiempos antiguos. CGB se sintetiza como «Cegebé», manteniendo el deletreo español continuo. Skool se pronuncia como school; la transcripción puede escribir School o SKUI, mientras la pantalla conserva el nombre oficial.

`audio.py` guarda tomas, fonética, transcripciones y claves de caché por guion/voz/ritmo. Los cambios de texto o voz regeneran solo las tomas afectadas. El audio se comprueba mediante transcripción y medición, no por escucha humana; no se afirma realismo o interpretación perfecta por una prueba automática.

## Música

House-2 del kit autorizado reemplaza la cama synthwave de V1. Se mezcla con mayor presencia y un descenso automático controlado por la voz; recupera nivel en pausas y continúa hasta el cierre. La cama nueva mide −28,1/−28,6 LUFS antes del master frente a −39,7 LUFS efectivos de la música anterior: unos 11dB más de presencia. Está aproximadamente 9dB por debajo de la voz en sus archivos fuente. Las mediciones detalladas están en `verificacion.json`.

Masters finales: alrededor de −14 LUFS, con pico real inferior a −1 dBTP. No se limita a subir todo el volumen del MP4: se modifica la relación entre voz y música.

## Proyectos editables

- `videos/2026-11-07-skool-cgb`
- `videos/2026-11-07-cyber-wow-v2`

Configuración: `produccion.json`. Montajes: `montar-skool.mjs` y `montar-cyber.mjs`. La imagen final también queda en `assets/fotos/identidad-skool-cgb.png` del proyecto Skool. Montserrat, logos y todos los medios quedan dentro de los proyectos. Para exportar se usa el procedimiento de `AGENTS.md`, conservando versiones previas.

`entregar.py` prepara MP4, GIF, portadas, hojas de todos los fotogramas, mediciones y página de entrega sin usar IA. `asr-final.py` comprueba la mezcla con Deepgram y requiere la clave local; no es necesario para reconstruir el MP4 con las voces guardadas. Ninguna clave o dato privado de Meta se incluye en la entrega.

## Revisión y campaña

Se verifican recursos locales, zonas seguras, todos los fotogramas decodificados, formato, duración y audio. También se examinan escenas y transiciones a tamaño de teléfono. Las escenas sin subtítulos duplicados conservan en pantalla la oferta y la condición completas.

No se creó, publicó o modificó campaña de Meta ni se cambió presupuesto. La creatividad no permite afirmar mejoras de conversiones o rentabilidad sin una prueba real.

## Reconstrucción con recursos guardados

Desde la raíz del repositorio, después de instalar las dependencias descritas en docs/USAR-REPOSITORIO.md:

```powershell
node producciones/2026-11-07-skool-y-audio/imagen.mjs
npm run producir -- videos/2026-11-07-skool-cgb
npm run producir -- videos/2026-11-07-cyber-wow-v2
.venv/Scripts/python producciones/2026-11-07-skool-y-audio/entregar.py
```

Los dos comandos producir se ejecutan cuando aún no existen los renders; si ya existen, se conservan y se puede ejecutar directamente entregar.py. No hace falta llamar a generación de imágenes o voz para reconstruir estas versiones.
