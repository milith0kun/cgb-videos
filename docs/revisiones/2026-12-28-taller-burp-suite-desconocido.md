# Revisión · Un desconocido te escribe · Taller Burp Suite (CIIP LATAM)
- Concepto: mensaje de un desconocido que ya sabe tus datos → la web de la tienda tenía una falla (cambiar el número del pedido) → alguien la encuentra antes con Burp Suite e IA → invitación.
- Datos: flyer enviado por el usuario. Diego, la tienda, los pedidos y direcciones son ficticios (`tutienda.example`). La ventana de «Petición interceptada» es ilustrativa, no una captura real.
- Sin voz ni subtítulos: no se pidió voz; los títulos cuentan la historia. Logo de CIIP desde la invitación y firma de CGB al cierre.
- Motor 3D: `assets/motor.js` se genera con `dev/arma.py` desde «El cero que faltaba»; escenarios y personajes nuevos en `assets/escena.js`. Flow no se usó (sin sesión).
## Corregido
- Textos tapados («14», escudo, «asistida por», boletos), títulos al borde, manta y manos, ladrón sin antifaz, tarjetas sobre el título, mesas que cortaban a los personajes.
- Cámara baja de 7,3 a 15 s: un movimiento terminaba 0,02 s después del cambio de escena. Solo se vio en el MP4; `dev/hoja.mjs` ahora recorre la línea de tiempo en orden.
- `master.py` dejó picos de +8,8 dBTP en esta mezcla sin voz: el nivel se ajusta en `mezcla.py` y el audio se une sin `loudnorm`.
## Avisos aceptados
- `check`: 0 errores. «dead_stretch» no ve lo que se mueve dentro del lienzo 3D.
