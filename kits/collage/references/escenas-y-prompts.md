# Del guion a las escenas, las capas y los prompts

## 1. El guion que funciona en collage

- Frases cortas. Una idea por escena.
- En cada escena, algo que se pueda ver. No «tuvo una idea»: «sacó la libreta y empezó a dibujar». Si se puede ver, se puede animar.
- Cada escena tiene un texto en pantalla de 2 a 6 palabras (no el guion entero): el lugar, la fecha, la frase que hay que recordar.
- Unas 2,5 palabras por segundo si lleva voz.

## 2. Partir en escenas

Escenas de 2,5 a 4 segundos. Para cada una, en la tabla:
- qué se ve (encuadre y acción);
- el texto en pantalla y cuál es la palabra destacada;
- el recurso de cámara (avanza, gira, se mete en algo, se aleja);
- cómo pasa a la siguiente (iris desde un hueco, algo que tapa la lente, un objeto que lleva al siguiente, la cámara que se lanza).

Piensa la transición desde la historia: en el ejemplo, la cámara se mete en el trozo de cristal que limpia el conductor, y dentro está ella, que es quien va a inventar cómo limpiarlo.

## 3. Las capas de cada escena

| Capa | Qué es | Cómo se pide |
| --- | --- | --- |
| Fondo | El lugar, sin nadie delante | Plano completo, con espacio libre en el centro, «no people in the foreground» |
| Figura principal | Persona, vehículo, animal | «isolated on a plain flat chroma key green background (pure #00B140, evenly lit, no shadows on the background), clean sharp edges for cutout». Si la figura lleva algo verde: «chroma key blue background (pure #0047BB)» |
| Objetos | Lo que se pone delante para dar profundidad (una farola, un poste, una planta) o lo que cae, vuela o se dibuja | Igual que la figura: aislado sobre verde, como un croma |
| Materia que cambia | Lo que se transforma (un papel en blanco que se llena) | Dos versiones de la misma imagen, o una y Claude saca la otra |

Personas y objetos siempre enteros, con margen alrededor, para poder colocarlos a cualquier tamaño.

## 4. Plantilla de prompt de imagen

El prefijo va completo en cada prompt, para que se pueda copiar y pegar tal cual. Si la historia cambia de lugar o de año (un anuncio que pasa de 1958 a hoy), cambia solo esa parte del prefijo.

```
[PREFIJO DE ESTILO de la guía]. [Qué es, en una frase]. [Detalles: ropa, materiales, luz, gesto]. [Encuadre]. [Fondo: el lugar, o «Isolated on a plain flat chroma key green background (pure #00B140, evenly lit, no shadows on the background), clean sharp edges for cutout»]. No text, no letters, no watermark.
```

En Google Flow: Imagen · Nano Banana 2.1 · 9:16 · x2 (sale «0 puntos»). Descargar: clic derecho, Descargar, 2K.

## 5. Plantilla de prompt para las personas que se mueven

Se hace en Flow con la imagen de la persona sobre verde: clic derecho en la imagen, Animar (queda como primer fotograma). Pastilla: Vídeo · Omni 1.1 Flash · 720p · 6 s · x1 (unos 10 puntos).

```
Locked-off static camera, no camera movement, no zoom, same framing and same lighting for the whole shot. [Quién] stays in exactly the same position. [Un movimiento pequeño y natural: respira, parpadea, levanta la mirada, escribe una línea]. Only small, natural, subtle movements. The plain flat chroma green background stays perfectly flat, evenly lit and unchanged. No snow, no particles, no text, no music, no voice.
```

Descargar: clic derecho, Descargar, 720p (tamaño original).

## 6. Anuncios de un negocio real

- El aspecto «de archivo» es un estilo: si la historia es real, los datos (año de fundación, oficio) los da la persona; no inventes fechas ni hechos.
- Su logo y sus fotos reales (con su permiso) se ponen como capas recortadas; nunca se le pide a la ía que escriba el nombre.
- Última escena: el nombre, lo que ofrece y dónde encontrarlo, como texto del motor.

## 7. Ejemplo completo: Mary Anderson (Nueva York, 1902)

Guion de la prueba: «Nueva York, 1902. Una mujer vio lo que nadie miraba. Y dibujó el limpiaparabrisas.»

| # | Segundos | Qué se ve | Texto | Cámara y paso |
| --- | --- | --- | --- | --- |
| 1 | 0 a 3,8 | Calle nevada; el tranvía llega por las vías; el conductor limpia el cristal con la mano | «Invierno» · «Nueva York, *1902*» | Avanza por la calle; se mete en el hueco limpio del cristal: iris |
| 2 | 3,8 a 6,7 | Ella en el banco del tranvía, mira hacia fuera y escribe | «Una mujer vio / lo que nadie / *miraba.*» | Deriva lateral lenta; la luz de las farolas le cruza la cara; el marco de la ventana tapa la lente |
| 3 | 6,7 a 10 | La hoja cae sobre la mesa y el dibujo aparece barrido en arco | «Mary Anderson · patente de 1903» · «Y dibujó el / *limpiaparabrisas.*» | Empuje lento hacia la hoja |

Prompts (todos con el prefijo del estilo Archivo delante):
- **Calle:** «An empty snowy street in Manhattan at dusk: brick and cast-iron buildings on both sides, an elevated railway far in the distance, heavy falling snow, gas street lamps glowing amber, streetcar tracks curving through the snow toward the viewer, deep perspective. No people and no vehicles in the foreground, open space in the center of the frame. No text, no letters, no signs, no watermark.»
- **Tranvía:** «A single vintage 1902 electric streetcar seen from a front three-quarter angle, its front window completely covered in snow and ice, the motorman in a heavy wool coat and cap leaning out of the side window and wiping the glass with his bare hand, headlamp glowing amber, snow on the roof. The whole streetcar is visible with generous margin around it, isolated on a plain flat chroma key green background (pure #00B140, evenly lit, no shadows on the background), clean sharp edges for cutout, no ground, no street. No text, no letters, no numbers, no watermark.»
- **Ella:** «A young woman of about 35 in 1902 winter clothing, dark wool coat with a high collar, small felt hat with a ribbon, sitting on a wooden streetcar bench, looking sideways out of frame with a sharp, focused, thoughtful expression, holding a small notebook open on her lap and a pencil in her right hand. Waist-up portrait, isolated on a plain flat chroma key green background (pure #00B140, evenly lit, no shadows on the background), soft cold window light from the left, clean sharp edges for cutout. No text, no letters, no watermark.»
- **Patente:** «A single aged sheet of yellowed paper with a 1903 patent-style technical ink drawing of a hand-operated windshield wiper for a streetcar, fine black ink line work, cross-hatching, slightly crumpled paper with torn deckled edges and a coffee stain, seen flat from above, isolated on a plain flat chroma key green background (pure #00B140, evenly lit). Drawing only, absolutely no text, no letters, no numbers, no labels, no signature, no watermark.»
- **Mesa:** «Straight top-down view of an old dark walnut writing desk at night: a warm pool of light from a brass desk lamp falling on the center, deep shadows toward the edges. Along the edges only: a glass ink bottle, a wooden dip pen, brass drafting compasses, pencil shavings and reading glasses. The center of the desk is completely empty. No paper in the center, no text, no watermark.»
- **Farola (primer término):** «A single tall ornate cast-iron gas street lamp post from 1900s Manhattan, the whole post visible from the base to the top, its glass lantern glowing warm amber, a thin layer of snow on top. Isolated on a plain flat chroma key green background (pure #00B140, evenly lit, no shadows on the background), clean sharp edges for cutout. No text, no watermark.»
- **Movimiento de ella:** «… She breathes slowly and blinks, lifts her eyes slightly toward the left as if she has just noticed something important, holds that look for a moment, then lowers her gaze to the notebook and writes a short line with the pencil …»
- **Movimiento del conductor:** «… The streetcar stays completely still. Only the motorman moves: he wipes the frosted front window with his bare hand in small circular motions, clearing a patch in the frost, then pauses and peers through the cleared glass; a small puff of breath vapor in the cold …»
