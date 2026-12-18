# Revisión · v3 Navidad CIIP LATAM: la gotita habla y se mueve, sin subtítulos

Pedido del usuario: que la gotita hable y se mueva; eliminar los subtítulos. Misma voz y guion que v1/v2.

## Qué cambió frente a la v2
- Sin subtítulos (se quitó la composición completa).
- Boca animada por la envolvente real de la voz (30 muestras/s): abre y cierra, con lengua; el gesto original queda tapado con un parche del color del pelaje.
- Parpadeos con párpados suaves, cabeceos en 21 palabras clave, balanceo continuo, compresión sutil del cuerpo al hablar y la mano abierta gesticula con la voz.
## Comprobaciones
- `hyperframes check`: 0 errores. MP4 1080×1920, `yuv420p`, 29,0 s, −14,0 LUFS. Cuadros de la cara revisados en 8 instantes.
## Límites
- Animación procedural sobre una imagen fija: no hay cambio real de pose ni labios por fonema; es apertura según volumen. Para movimiento realista haría falta generar clips de la gotita en Flow o similar (la referencia no se pudo subir desde el navegador integrado).
