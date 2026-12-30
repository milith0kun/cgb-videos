# Revisión · Saludo navideño, tres escuelas

- **Base:** video del usuario intacto (24 fps, mismos movimientos), ampliado de 720 a 1080 px. Color comparado con el original en RGB: coincide.
- **Capas:** velo del tono del fondo tras los textos, luz cálida solo arriba, copos, polvo dorado y destellos en un canvas. Las partículas se apagan sobre las mascotas.
- **Audio original:** pista musical continua (-14,2 LUFS, rango 0,5 LU), sustituida por «Noche de paz» (dominio público) en arreglo propio de piano, celesta y cuerdas. No se comprobó por transcripción si contenía voz.
- **Tipografía:** Montserrat y French Script MT (manuscrita, incluida con Office/Windows).

## Corregido
- Título final reducido para dejar margen lateral; logo CGB ampliado a 270 px.
- Copos sobre los cuerpos; confeti que asomaba de golpe en el corte de 10,75 s.
- Cada logo final queda sobre su mascota: topo GEOMINA, gotita CIIP, búho BIOMEDIC.

## Comprobado (versión sin voz)
- `check`: 0 errores y 0 advertencias. MP4: 1080x1920, 24 fps, 14,5 s, yuv420p, -14,0 LUFS, pico -1,1 dBTP.
- 15 fotogramas del MP4 y dos ampliados; ningún texto tapa rostros.

## Pendiente
- Voz: `audio/montar_voz.py generar 1` y `montar 1`; después `estado: listo` y `npm run producir`.
