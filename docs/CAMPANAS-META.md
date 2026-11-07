# Meta Ads → estudio creativo → variantes de video

Instrucción del usuario registrada el 7 de noviembre de 2026: consultar las campañas reales, abrir sus flyers y revisar sus videos antes de producir mejores versiones y variaciones. Este flujo forma parte de `AGENTS.md`, para que se aplique también en futuras conversaciones del proyecto.

## Conexión privada

Se reutilizan las credenciales autorizadas de `../CGB Leads/.env.local`, copiando exclusivamente `META_MARKETING_TOKEN`, `META_AD_ACCOUNT_ID` y, si está presente, `META_PAGE_TOKEN`/`META_PAGE_ID`. Se guardan en `.env.meta`, excluido de Git. No se copian MongoDB, WhatsApp, CAPI, secretos de aplicación ni otras integraciones. CGB Leads no se modifica.

```powershell
npm run meta:conectar
npm run meta:activas
npm run meta:recuperar -- <ID> --descargar
npm run meta:recuperar -- --todas-activas --descargar
npm run test:meta
```

La API usa únicamente GET. El token se envía en la cabecera de autorización de Graph, no en URLs ni a los CDN. Los archivos de informes omiten tokens, paginación y firmas temporales de medios. Las descargas solo aceptan HTTPS de los CDN de Meta previstos y validan cada redirección. Límite por archivo: 30 MB para imágenes y 250 MB para videos. Los archivos incompletos no se presentan como recuperados.

La versión es v26.0, contrastada con el [SDK oficial de Meta](https://github.com/meta/facebook-python-business-sdk/blob/main/facebook_business/apiconfig.py). Campos de [creatividades](https://github.com/meta/facebook-python-business-sdk/blob/main/facebook_business/adobjects/adcreative.py) y [métricas](https://github.com/meta/facebook-python-business-sdk/blob/main/facebook_business/adobjects/adsinsights.py) contrastados con el mismo SDK. Las páginas de referencia de developers.facebook.com devolvieron 429 durante la investigación; se usaron esas fuentes primarias alternativas y llamadas reales de lectura.

## Qué se conserva

En `.meta/AAAA-MM-DD/`:

- `campanas-activas.json` y `CAMPANAS-ACTIVAS.md`: campañas cuyo `effective_status` es `ACTIVE`, cuenta y periodo.
- `<ID>/campana.json`: anuncios y estados, conjuntos y optimización, textos originales, creatividades estáticas/dinámicas, resultados y retención de video cuando Meta los permite.
- `<ID>/RESUMEN.md`: índice de anuncios y materiales.
- `<ID>/materiales/`: flyers, imágenes, miniaturas y videos originales accesibles. Cada descarga conserva tamaño, MIME y SHA256.

Los nombres y formatos que devuelve Meta son referencia, no prueba de que el contenido de un archivo se haya examinado. Un video puede tener varias variantes de formato y permisos diferentes. Una fuente inaccesible debe figurar como tal, aunque haya miniaturas.

El periodo por defecto son los últimos 14 días completos, excluyendo hoy, con fechas calculadas en Perú y resultados en la zona horaria configurada de la cuenta. `--dias` permite entre 1 y 90 días. Las consultas se paginan y fallan claramente si quedan incompletas.

## Estudio antes de producir

1. Revisar cada anuncio efectivo, sus copies, destino, flyer y piezas dinámicas. Abrir el flyer original de mayor resolución; no inferir condiciones a partir del nombre del archivo.
2. Leer características del video con FFprobe; extraer fotogramas periódicos que cubran toda su duración y los cortes relevantes. Revisar también el primer segundo y el cierre a resolución completa. Transcribir el audio completo con la conexión Deepgram ya existente cuando corresponda. Conservar tanto la transcripción como la limitación de no haber realizado escucha humana.
3. Registrar exactamente curso, oferta, fechas, precio, condiciones, promesas, CTA y marcas presentes. Reconfirmar vigencia comercial antes de incorporarlos a una pieza nueva.
4. Relacionar esos elementos con las métricas del anuncio en el mismo periodo: impresiones, frecuencia, clics de enlace, conversaciones/leads y costo del resultado. Revisar reproducciones, cuartiles, ThruPlay y tiempo medio cuando existan. No tratar reproducciones iniciadas como reproducciones de tres segundos ni comparar retención de duraciones distintas sin contexto.
5. Escribir observaciones verificables y luego hipótesis: «el flyer concentra mucho texto» es observable; «simplificarlo reducirá el CPL» requiere una prueba. Un costo bajo por conversación no demuestra mayor matrícula ni mayor calidad del lead.

Las acciones equivalentes de leads o mensajes se eligen por prioridad, no se suman como si fueran conversiones diferentes. `null` indica costo por resultado no calculable cuando no hay resultados. Los datos atribuidos por Meta pueden diferir del CRM; el conector no descarga contactos personales ni calcula ROAS con matrículas que no ha consultado.

## Variaciones útiles

La matriz inicial para una campaña puede contener tres conceptos × dos ganchos: problema/solución, caso aplicado y demostración de lo que se aprende. Cada versión debe tener una hipótesis distinta, identidad propia, CTA coherente y duración deliberada. Si el usuario pide todas las variantes, concretar una matriz y completarla, conservando calidad y evitando duplicados meramente cosméticos.

Conservar una fila por entrega: campaña, anuncio de referencia, observación original, hipótesis, versión, gancho, duración, formato, CTA, fuente y archivo final. Las variantes quedan en proyectos nuevos de `videos/`; no se sobrescriben originales de Meta. Mantener validación, revisión visual y master de audio del flujo habitual.

## Evaluación posterior

Antes de una prueba, dejar anotados objetivo, ventana de comparación, presupuesto autorizado, atribución y criterio de decisión. Mantener controladas oferta y audiencia en la medida posible. Usar costo y calidad del resultado real junto con las señales de consumo del video. No proclamar ganadores por unas pocas conversiones ni por una mejora de CTR aislada. La publicación y cualquier cambio de gasto son una tarea aparte que requiere una instrucción explícita del usuario.
