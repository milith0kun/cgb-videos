# Animar y montar en la app de escritorio de Claude

Este paso necesita la app de escritorio de Claude con acceso a una carpeta del ordenador (para crear archivos y ejecutar programas). Con el plan básico llega para un reel, aunque puede ir justo; con un plan superior, sobrado. Depende de la duración y de las rondas de cambios.

## 1. Preparar el estudio (una sola vez)

Lo que tiene que hacer Claude, explicado en llano a la persona:
1. Crear una carpeta `Estudio collage` y copiar dentro el contenido de `assets/estudio` de esta skill.
2. Comprobar que el ordenador tiene **Node.js** (el motor que ejecuta el programa de animación), **ffmpeg** (para leer y cortar vídeos) y **uv** (para el recorte de imágenes). Instalar lo que falte, explicando qué es cada cosa y pidiendo permiso antes de instalar.
3. Dentro de la carpeta, `npm install` (descarga el programa de animación, Remotion; tarda unos minutos la primera vez).
4. Abrir la vista previa con `npm run vista`: tiene que salir el cartel «Listo para animar».

Texto que la persona puede pegar tal cual: «Usa la skill Director de Collage y prepárame el estudio de animación en mi carpeta Documentos. Instala lo que falte y explícame qué es cada cosa antes de instalarla.»

## 2. Meter el material

- Imágenes descargadas de Flow en `public/img/`. Las de fondo, tal cual. Las que van sobre verde (o azul), recortadas con el croma:
  `uv run --with "rembg[cpu]" --with opencv-python-headless --with numpy --with pillow --with scipy python herramientas/recortar_croma.py public/img public/img/foto.jpg`
  Es un recorte mixto: el recorte automático dice dónde está la figura y el croma limpia el borde (pelo, mangas, huecos entre los brazos). Quita también el tinte verde que se queda pegado al borde. Detecta solo si el fondo es verde o azul.
- Clips de personas sobre verde: `uv run --with "rembg[cpu]" --with opencv-python-headless --with numpy --with pillow --with scipy python herramientas/recortar_croma.py --clip clip.mp4 public/clips/nombre 6` (deja `info.json` con cuántos fotogramas hay y su tamaño).
- Fotos que no están sobre verde (fotos reales, de archivo): `herramientas/recortar.py`, y si se come algo claro, `herramientas/recortar_por_color.py`.
- Voz en `public/voz/` y efectos en `public/sfx/`. Música solo con licencia.
- Mira cada recorte sobre un color fuerte antes de seguir.

## 3. Escribir las escenas con el motor

Todo está en `src/motor/collage.tsx` y el modelo completo en `ejemplo/Ejemplo.tsx`. Se escribe en `src/Collage.tsx`:
- Una función de cámara por escena: `(t) => ({ x, y, z, giro, fd, ap })`. Usa `lin` para ir de un valor a otro, `pend` para que gire y se asiente con vaivén y `tiembla` para el pulso de cámara en mano.
- Un `<Mundo cam={...}>` por escena, con cada capa en su `<L p={[x, y, z]}>` (z grande = lejos). Fondo lejos (z 2000 a 2600) y a gran tamaño; figura principal en medio; objetos de primer término cerca (z 100 a 600) para que crucen con paralaje.
- Para que el fondo case con el suelo: coloca la foto de fondo de modo que su horizonte caiga en y = 0 y pon las figuras con los pies en una y fija (la altura de la cámara, por ejemplo 700).
- Partículas a tres distancias con `<Particulas>` (lejos, medio y muy cerca).
- Personas con `<Clip nombre n t t0 w h>`, siempre con la proporción de `info.json`.
- Transiciones: `<Iris desde hasta centro={proyecta(punto, cam)}>` para abrir la escena siguiente desde un hueco; `barrido(t, segundo)` para que algo cruce y tape la lente. El cambio de escena va en el pico del movimiento, nunca con la cámara parada.
- Desenfoque de movimiento: `usarMovimiento(cam, camaraDe(t - 1/30))` y `<FiltroMovimiento>` envolviendo las escenas.
- Textos fuera de la cámara: `<Antetitulo>` y una `<Linea>` por renglón (así decides dónde se corta). Tercio de arriba, a la izquierda, a 92 px del borde, sin tapar caras. Si hay voz, cada línea entra cuando se dice.
- Encima de todo, `<Textura t={t} />`. Efectos con `<Efectos>`, colocados por su golpe.
- 60 fotogramas por segundo para que la cámara vaya fluida; los clips de personas van a su ritmo (24).

**Recordatorio de cámara:** el ojo está 1500 px por detrás de su plano. Para meterse en algo que está en z, la cámara llega a z + 1200 o más. Si el empuje no se nota, es que se queda corto.

## 4. Los cuatro recursos que más se notan (y cómo los pide la persona)

| Recurso | Qué es | Frase para pedirlo |
| --- | --- | --- |
| Profundidad | Lo de delante nítido, lo de atrás desenfocado | «Pon cada capa a su distancia y desenfoca lo que esté lejos» |
| Transición con sentido | Entrar por un hueco, algo que tapa la lente, un objeto que lleva al siguiente | «Que la cámara se meta en [el hueco] y dentro aparezca la escena siguiente» |
| Algo que siempre se mueve | Nieve, polvo, una luz que cruza | «Añade [nieve] a tres distancias y una luz que le cruce la cara» |
| Letras con la voz | Palabra a palabra, con la palabra clave destacada | «Que el texto entre palabra a palabra y [palabra] en cursiva» |

## 5. Control de calidad antes de enseñar nada

1. Fotogramas de control: `npm run fotogramas -- 0.5 2 3.5 5 7 9` (salen en `salida/control/`). Míralos todos.
2. Revisa: ningún texto encima de otro ni sobre una cara; ninguna letra asomando antes de entrar; nada flotando (pies en el suelo); los bordes de los recortes limpios; la cámara se mueve en todas las escenas; cada transición se entiende.
3. Arregla los tres peores puntos y vuelve a sacar fotogramas.
4. Abre la vista previa (`npm run vista`) y pide a la persona que la vea entera. **No exportes sin su sí.**

## Si algo falla

- Un movimiento de cámara no se nota: hay que acercarse más. El ojo de la cámara va 1500 px por detrás de su plano: para meterse en algo que está en z, la cámara tiene que llegar a z + 1200.
- Asoman trozos de letras antes de entrar: revisa los fotogramas; la pieza `Linea` oculta la palabra mientras espera.

## 6. Exportar

`npm run exportar` deja `salida/collage.mp4` (H.264, se abre en cualquier reproductor y se sube a cualquier red). Para horizontal: cambia `width`/`height` en `src/Root.tsx` y `W`/`H` en el motor, y recoloca los textos.

## 7. Si la persona pide cambios

Los cambios se piden como a un editor («el empujón al cristal, más fuerte»; «que la hoja caiga más despacio»). Se cambia solo eso, se sacan fotogramas de ese tramo y se vuelve a la vista previa. No hace falta generar imágenes otra vez salvo que cambie lo que se ve.
