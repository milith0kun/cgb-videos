# Validación de la entrega

Fecha: 7 de noviembre de 2026.

| Video | Duración del archivo | Resolución / fps | Contraste en check | Audio final | Pico real |
|---|---:|---|---|---:|---:|
| CIIP | 30,6 s | 1080×1920 / 30 | 30/30 textos aprobados | −14,1 LUFS | −1,6 dBTP |
| GEOMINA | 31,5 s | 1080×1920 / 30 | 29/29 textos aprobados | −14,0 LUFS | −1,6 dBTP |
| BIOMEDIC | 29,3 s | 1080×1920 / 30 | 31/31 textos aprobados | −14,2 LUFS | −1,6 dBTP |

Los tres checks finales de HyperFrames terminaron sin errores ni advertencias en lint, runtime, layout, movimiento, craft y audio. El layout se muestreó en nueve momentos por video. Se revisaron adicionalmente las capturas de todos los planos, imágenes del MP4 exportado y el último fotograma de cada archivo. Los hashes de las tres copias de entrega coinciden con `verificacion.json`.

Se decodificó completamente cada MP4 con FFmpeg sin errores; todos contienen video H.264 y audio AAC. Se dejó margen adicional de pico en el master para compensar la codificación AAC. El audio fue medido y cotejado con la narración y los tiempos; queda pendiente una escucha humana final.

Las siete pruebas existentes de preparación del proyecto, voz y capturas de Windows también pasaron. La disponibilidad comercial futura de los programas requiere reconfirmación con CGB Academy; esa condición no afecta a la integridad técnica de los videos.

Revisión editorial y visual por pieza: `videos/<id>/REVIEW.md`. Fuentes, límites de las afirmaciones, guiones, anclas y licencias de recursos se conservan en los proyectos y en la investigación.
