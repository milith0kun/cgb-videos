# Revisión · Canasta académica CIIP LATAM · v4

Pedido (2026-12-22): transiciones simples pero bonitas (un destello), softwares como iconos con gracia, voz sin partes recortadas y un poco más de dinamismo. v1, v2 y v3 quedan intactas.

## Cambios
- **Transiciones:** una luz dorada cruza en diagonal (0,46 s) y descubre la escena nueva, con chispas y un brillo sonoro suave (`assets/sfx/destello.wav`, sintetizado).
- **Softwares:** iconos tipo app con volumen, reflejo y luz de su color. Llegan girando, el logo se arma dentro, les cruza un brillo y saltan a la fila. SQL usa un cilindro de base de datos (no tiene logo oficial).
- **Voz:** la v3 bajaba hasta unos 33 dB entre palabras y cortaba los finales. Ahora la ganancia cae de forma gradual y las uniones entre tomas se solapan. Parámetros en `assets/voz.sh`; originales en `D:/Movido desde C/Escritorio (de C)/`.
- **Dinamismo:** golpes de cámara en 13 palabras clave y pasillo que avanza y gira con cada software.

## Comprobado en el MP4
- 1080×1920, 30 fps, H.264 yuv420p, 32,2 s, AAC de 2 canales, −13,7 LUFS, pico −2,0 dB.
- Voz sola: caídas de más de 15 dB en 20 ms: v2 2, v3 26, v4 7. Percentil 10 del nivel: v2 −18,9, v3 −43,6, v4 −33,2 dB.
- Fotogramas: apertura, regalo, cinco iconos, cinco transiciones, canastas y cierre.

## Límites
- La voz se comprobó con mediciones; no hubo escucha humana ni nueva transcripción. Queda algo más de ambiente que en v3 a cambio de no cortar palabras.
- Los letreros pasan un instante por delante del logo al caer.
- Oferta tomada de la grabación: 3 cursos a elegir entre 10, sin costo adicional.
