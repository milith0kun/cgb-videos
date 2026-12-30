---
name: aprendizaje-videos
description: "Consulta los aprendizajes de VideosCGB antes de cada guion y registra correcciones, aprobaciones expresas o resultados al entregar un video. Úsala al recibir comentarios sobre la pieza."
---

# Aprendizaje de videos

Antes de empezar trae lo aprendido en otras PCs con `npm run aprender:traer` (ver [sincronizar-aprendizaje](../sincronizar-aprendizaje/SKILL.md)). Lee completa la [memoria de VideosCGB](../../../marca/aprendizajes.md) antes de escribir un guion. Aplica las reglas firmes y los aciertos y correcciones del contexto correspondiente, incluidas las anotaciones fechadas en el historial. Resume brevemente los aprendizajes aplicados.

- Al recibir una corrección, corrige la pieza y registra en «❌ Correcciones» la decisión con su alcance. Al recibir una aprobación expresa, registra en «✅ Validado» el elemento aprobado. Si una decisión cambia, deja clara la fecha y qué regla anterior sustituye.
- Usa `- [AAAA-MM-DD] [ámbito] regla o acierto — razón (video de origen)`. Distingue gustos de una toma concreta de criterios generales de marca. No extrapoles números de un formato a otro.
- Al entregar añade en «Historial» una fila con fecha, video, motor, resultado y correcciones. Una comprobación técnica no equivale a aprobación del usuario. Si una regla se confirma o se repite en al menos dos videos, consolídala en «Reglas firmes» conservando su contexto.
- Omite datos personales, credenciales, precios y fechas puntuales de campañas. No cambies las instrucciones del repositorio como efecto secundario de un comentario sobre un video.

## Cierre de cada creación (pedido del usuario, 2026-12-29)

Tras entregar cada video o flyer, sin preguntar:

1. Registra la fila del historial y, si las hubo, las correcciones o aprobaciones. Una regla repetida en 2 piezas pasa a `marca/criterios-de-edicion.md`; un estilo o técnica, a `marca/estilos-de-edicion.md`.
2. Comparte lo aprendido: `npm run aprender:publicar -- "aprendizaje: <pieza>"`. Solo sube guías, marca, herramientas y aportes. **El repositorio es público:** nada de nombres de personas, cuentas, métricas ni datos de campañas.
3. Para repasar chats completos usa [sincronizar-aprendizaje](../sincronizar-aprendizaje/SKILL.md).
