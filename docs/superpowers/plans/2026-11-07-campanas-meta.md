# Campañas Meta como fuente de producción

**Objetivo:** reutilizar las credenciales autorizadas de CGB Leads para consultar campañas, métricas y creatividades, recuperar sus materiales y alimentar variantes de video en VideosCGB.

**Arquitectura:** cliente Python exclusivamente de lectura, credenciales seleccionadas en `.env.meta` ignorado, datos y medios en `.meta/` también ignorado. Solo se copian token de Marketing, cuenta y token de página opcional; no se copian base de datos, WhatsApp ni conversiones. Los informes no incluyen tokens o URLs firmadas de medios.

**Tecnologías:** requests, python-dotenv, Meta Marketing API v26.0 (versión del SDK oficial consultada), FFmpeg para inspección.

- [x] Pruebas previas: copia selectiva, paginación, redacción de secretos, extracción de medios estáticos/dinámicos y métricas sin doble conteo.
- [x] Implementar `herramientas/meta_campanas.py`: conectar, listar y recuperar campañas con anuncios, textos y métricas.
- [x] Probar credenciales reales con consultas GET y registrar todas las campañas efectivamente activas: seis campañas y ocho anuncios.
- [x] Recuperar referencias de flyers/videos y descargar los medios disponibles sin alterar anuncios: 22 imágenes/miniaturas y tres archivos de video; un original adicional no accesible, registrado.
- [x] Documentar limitaciones de acceso y un protocolo para revisar las secuencias completas por fotogramas y transcripción, conservar la oferta y crear variantes medibles. Se examinaron los originales disponibles y se guardaron seis estudios con 36 propuestas aún no renderizadas.
- [x] Guardar la instrucción permanente en AGENTS.md y ejecutar pruebas de regresión.

No se modifican las fuentes ni la configuración de CGB Leads. No se publican anuncios ni se cambia gasto. El resultado creativo se plantea como hipótesis de prueba y se compara por costo de resultado y calidad; no se promete una mejora sin datos posteriores.
