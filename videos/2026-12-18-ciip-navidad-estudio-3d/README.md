# Navidad de CIIP LATAM · Proyecto de edición

La entrega se encuentra en `renders/`. El archivo terminado lleva el sufijo `-final.mp4`. El archivo de subtítulos completo está en `guion/locucion.srt`. La versión incrustada usa los títulos de la escena cuando coinciden con la narración para evitar repetir el mismo beneficio.

## Montaje

| Tiempo | Voz e imagen |
| --- | --- |
| 0–4 s | Una caja azul libera cintas y un copo de nieve con el símbolo de código. |
| 4–8 s | La etiqueta anuncia el precio preferencial por cierre de matrículas. |
| 8–13 s | Se despliegan un diploma y cuatro certificados. El contador llega a 350 horas académicas. |
| 13–18 s | La laptop muestra código y un flujo de trabajo con un agente de IA. Se muestran las ocho herramientas del folleto. |
| 18–23 s | Un calendario, libros, un curso digital, un chip y un diploma giran alrededor del 360. |
| 23–30 s | El nombre, el inicio y la llamada a matrícula aparecen con los logos oficiales. |

## Archivos editables

- `estudio/edicion.py` genera `index.html`, los siete archivos de `compositions/`, el SRT y la ficha de producción. Para conservar cambios, edita el generador antes de volver a ejecutarlo.
- `assets/estudio.mp4` contiene la animación 3D sin las capas de HyperFrames. En `estudio/`, el archivo `set.js` controla la cámara y la nieve. Los materiales y modelos están en `taller.js`, `piezas.js` y `portatil.js`. Las entradas de los objetos se definen en `objetos.js`.
- `estudio/voz.py` sincroniza la toma de ElevenLabs guardada en `assets/voz-original.mp3`. Se basa en la alineación original y conserva el registro de Nova-3. `estudio/partitura.py` sintetiza la pista estéreo con efectos.
- `COMPARATIVA.md` recoge las referencias y la hipótesis de prueba. `REVIEW.md` documenta las revisiones.

## Reproducción local

El montaje está listo para HyperFrames 0.9.19 en VideosCGB. Se puede usar la animación 3D existente para ajustar los rótulos sin calcular el escenario de nuevo. Para una nueva exportación, trabaja en otra carpeta de versión en `videos/` y conserva los renders entregados.

Si se necesita reconstruir el escenario, coloca este proyecto en `videos/` del repositorio VideosCGB. El render usa Playwright del repositorio, Chrome con WebGL 2 y FFmpeg. Desde la raíz y en PowerShell, ajusta la variable al nombre de la copia.

```powershell
$p = 'videos/2026-12-18-ciip-navidad-estudio-3d'
npm ci --prefix "$p/estudio" --ignore-scripts
$env:ANCHO = '1440'
node "$p/estudio/render.mjs" film
.venv/Scripts/python "$p/estudio/edicion.py"
npm run producir -- $p --revisar
```

La música se puede regenerar con NumPy y SciPy. La tipografía es Montserrat. El archivo de licencia está en `assets/fonts/OFL.txt`. El inventario de las marcas de software está en `assets/logos/fuentes.json`.
