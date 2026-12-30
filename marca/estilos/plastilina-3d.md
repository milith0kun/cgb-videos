# Estilo «plastilina» (como el minerito)

**Palabras clave:** «estilo plastilina», «como el minerito», «como el video de plastilina de GEOMINA».
**Guardado por el usuario** el 2026-12-24 («quiero que guardes este modelo de animación para hacer otros vídeos»). Se usa cuando lo pida; no es el predeterminado.
**Referencia:** `videos/2026-12-23-geomina-simblast-plastilina-v2/` (38,5 s). Capturas en `plantillas/plastilina-3d/referencia/`.
**Plantilla:** `plantillas/plastilina-3d/`.

## Qué lo define
1. **Plastilina suave en 3D real:** cabeza grande y lisa, ojos ovalados negros pequeños, manos redondeadas, objetos acolchados y mate, luz difusa, foco de miniatura. Cámara a 24 fps y poses a 12 por segundo.
2. **Gancho en los 3 primeros segundos:** acción física inmediata (el detonador a los 0,1 s y la explosión detrás), reacción exagerada del personaje y pregunta completa en pantalla antes del segundo 3.
3. **Las explosiones cambian de escena:** fuego breve, humo de algodón y rocas. La nube tapa el cuadro entero y al disiparse ya está lo siguiente.
4. **Sin deformidades:** ningún objeto se derrite ni se funde con otro. Los cambios son una explosión o un movimiento físico (rodar, caer, abrirse, bajar con cables).
5. **Una explosión justo antes de la oferta,** de la que salen los datos y el docente.
6. **Cartel liso y recto:** letra fina (Montserrat 600, casi sin relieve), logo arriba, fecha grande y foto del docente sin fondo. Las letras gruesas quedan solo para el gancho y el CTA.
7. **Personaje elevado y de cuerpo entero** sobre el botón, centrado bajo el cartel, sin tapar textos. Al final salta y lo pulsa.
8. **Humor visual que explica:** cada objeto representa lo que dice la voz (balanza = eficiencia y costo, monedas = gasto).
9. **Audio:** voz clara, música baja, explosiones y efectos en cada acción; −14 LUFS.

## Cómo hacer otro video
1. `npm run plastilina -- <slug> --marca geomina|ciip|biomedic|cgb` crea `videos/<fecha>-<slug>/` con logo y paleta.
2. Escribir el guion y `3d/contenido.js`: gancho, cartel, CTA, fondo (`mina` o `estudio`) y personaje (con o sin casco, colores de ropa, bata blanca).
3. Voz solo si la pide: poner el guion en `guion/voz.txt`, confirmar el gasto y ejecutar `python voz.py` (voz Diego enérgico) y `python preparar.py`. Luego anclar los tiempos con `palabra('...')` en `film.js` y `W("...")` en `audio.py`.
4. **Escribir las escenas centrales del tema** en `3d/film.js`. La base trae solo gancho, cartel y CTA. Objetos listos en `mundo.js`: balanza, moneda, laptop, camión, excavadora, perforadora, calculadora, calendario, lupa, plano, engranaje, detonador, botón. Ejemplo completo: `plantillas/plastilina-3d/ejemplo/film-geomina-v2.js`.
5. Capturas: `node 3d/render.mjs foto 16 0.5 2 5` y `python hoja.py revision/h.jpg 5 revision/foto-*`.
6. Borrador: `node 3d/render.mjs film 4 0 0 revision/borrador.mp4`. Final con 48 muestras (≈1 s por fotograma en la RTX 3050): dividirlo en dos tramos simultáneos (`film 48 0 462 assets/p1.mp4`, `film 48 462 924 assets/p2.mp4`) y unirlos.
7. `python audio.py`, unir con FFmpeg (`-c:v copy -c:a aac -b:a 256k`) y revisar el MP4.

Se conserva el lenguaje visual. Gancho, historia, objetos y textos se hacen nuevos para cada tema; la explosión se cambia por otra acción cuando no tenga sentido (por ejemplo, en salud).

## Errores ya resueltos
- Foto del docente sobre blanco: `recortar-objeto --opaco` agujereó la frente y la camisa. Quitar solo el blanco conectado al borde y revisar el recorte ampliado.
- Montserrat variable en 3D: necesita unir contornos (`skia-pathops`), o la P y la R salen con muescas. Las fuentes de la plantilla ya están corregidas.
- Nada de rocas ni humo delante del cartel (`atras:1`) ni del lema final.
- Comprobar que ningún objeto aparezca o desaparezca a la vista.
