# Verificación del flujo idea → video

- Logos: 46 originales copiados; SHA256 de las 46 copias coincide con su origen.
- Recursos adicionales: 21 imágenes locales de categorías y profesionales.
- `npm test`: 3 pruebas Node y 3 Python aprobadas (preparación, argumentos, bloqueo de proyectos incompletos, archivo de guion inexistente y elección de voz).
- `npm run test:render`: prueba real de hoja de capturas aprobada. Se corrigió el fallo de Fontconfig en Windows especificando la fuente local del kit.
- Python: requests, dotenv, edge_tts, numpy, scipy y Pillow importados correctamente.
- Promo: copia aislada del video existente en `_tmp/verificacion-flujo`. Check sin errores/advertencias, 28/28 contrastes aprobados, capturas examinadas y render/master completados. FFprobe: H.264, 1080×1920, 30 fps, AAC, 21,6 s. Audio final medido: −13,9 LUFS.
- Explicativo: escena de diagnóstico de 4,8 s en `_tmp/diagnostico-motor-explicativo`, con tono sintético en lugar de voz de pago. Comprobación sin anclas perdidas, hoja examinada, mezcla y exportación completadas. 288 cuadros a 60 fps, 1080×1920; master medido: −13,8 LUFS.

Las pruebas no generaron nuevas voces por API ni modificaron los videos originales. La disponibilidad o saldo de proveedores externos no se verificó con llamadas de pago. Las credenciales existentes se conservaron.

El CLI `idea` prepara el brief y los recursos. Codex redacta el guion y adapta las escenas con las instrucciones de `AGENTS.md`; `producir` termina un proyecto adaptado. No se presenta la copia de una plantilla como una interpretación automática del prompt.
