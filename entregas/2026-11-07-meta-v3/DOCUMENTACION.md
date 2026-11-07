# Seis videos — versión 3 (7 de noviembre de 2026)

Corrige lo señalado al revisar la V2. La V2 se conserva intacta en `entregas/2026-11-07-meta-v2` y en los proyectos `-v2`.

## Correcciones

1. **Foto cortada sobre la cara (los seis).** En la escena del programa, un panel navy de 700 px tapaba la parte de arriba de la foto. Ahora la foto va en una ventana bajo el titular, con un fundido suave, y el encuadre de cada imagen se calculó para que la cara quede completa. En «aplicación» el degradado es más corto, para que no oscurezca la cara.
2. **Herramientas.** Las tarjetas son nuevas, más altas y legibles:
   - **Contenido:** cada una tiene el logo en una placa, el nombre y la función.
   - **Sincronía:** cada tarjeta entra cuando la voz nombra la herramienta y se ilumina en ese momento. Antes de eso, un contorno marca su lugar.
   - **Deswik:** su logo, de texto blanco, va sobre fondo navy; en la V2 era invisible.
   - **n8n y Deswik:** no repiten el nombre, porque su logo ya lo incluye.
   - **Leapfrog Geo:** aparece como rótulo de texto, porque no hay logo oficial en el proyecto.
3. **Efectos que no encajaban con la imagen.** Se eliminaron la elipse, la órbita, los cables y los trazos que flotaban sobre el modelo. El brillo ahora está recortado a la silueta del propio modelo, y lo acompañan un reflejo de suelo y un movimiento de cámara. Las etapas usan una línea de progreso con nodos que se activan cuando la voz dice cada etapa.
4. **Orden de escenas.** En Azure y GEOMINA se intercambiaron flujo y herramientas, porque la voz hablaba de una mientras se veía la otra. Las etiquetas de las etapas usan ahora las palabras de la voz.
5. **Cierre.** La institución y CGB Academy aparecen grandes y centradas, en el momento en que la voz las nombra, con un brillo y un golpe sonoro suave.
6. **Pronunciación.** La frase final se regeneró en los seis videos:
   - **CGB Academy:** ahora se dice «Cegebé Académi», de corrido. Antes se dictaba «ce, ge, be», con pausas, y Nova-3 lo transcribía como «CyBic».
   - **n8n (video 06):** se regeneró como «n ocho n». Antes se oía «NON».
   - **Leapfrog Geo (video 05):** se regeneró como «Lip Frog Yío». Antes se oía «Lift Rock, Gio».
   - **Resto de la voz:** no cambió.
7. **Subtítulos.** Un subtítulo ya no termina en «y», «de», «con» u otro conector, y no cruza una coma ni un punto.

## Verificación

- **Formato:** los seis MP4 tienen 1080×1920, 30 fps y H.264/AAC. Duran entre 26,5 y 28,5 s y se decodificaron completos.
- **Audio:** −14 LUFS, con picos de −1,0 dBTP.
- **Validación:** HyperFrames dio `check` sin errores en los seis.
- **Capturas:** se revisaron las de cada escena y las del MP4 final; están en `*-revision.jpg`, `REVISION-SECCIONES.jpg` y `COMPARATIVA-V2-V3.jpg`.
- **Transcripción:** `verificacion.json` incluye la transcripción Nova-3 de cada audio final. Los seis cierres se transcriben como «<institución>, una institución de CGB Academy.».

**Límite:** la pronunciación se validó con transcripción automática, no con escucha humana. Leapfrog Geo es la menos segura, porque Nova-3 en español transcribe mal ese nombre en cualquier variante. Conviene escuchar los videos 05 y 06.

## Fuentes y edición

- **Scripts:** `producciones/2026-11-07-meta-v3/`.
  - `voz-v3.py` regenera y empalma frases.
  - `montar-v3.mjs` monta las escenas.
  - `entregar-v3.py` verifica y prepara la entrega.
  - `logs/` guarda los informes de voz y de render.
- **Proyectos editables:** `videos/2026-11-07-meta-<clave>-v3`.
- **Pronunciación:** `marca/pronunciacion.json`.

No se publicó ni se modificó ningún anuncio o campaña. Los guiones y la información comercial son los mismos de la V2.
