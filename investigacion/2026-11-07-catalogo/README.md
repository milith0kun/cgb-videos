# Investigación oficial y campaña de tres videos

Consulta: **7 de noviembre de 2026, hora de Perú**. Sitio oficial: [CGB Academy](https://cgbacademy.com/). Investigación de páginas públicas, sin entrar al campus ni descargar clases privadas.

## Hallazgos del catálogo vigente

Se recorrieron las **11 páginas** del [catálogo oficial](https://cgbacademy.com/catalogo): **123 programas**, repartidos en **68 de Ciip Latam, 36 de Geomina y 19 de Biomedic**. La modalidad publicada es en vivo para 98 y grabada para 25. Es una fotografía del catálogo consultado, no una garantía de matrícula abierta o de próximas fechas.

El buscador todavía muestra una versión anterior de la portada, con 12 programas y fechas de julio/agosto. Para esta campaña se priorizaron las fichas actuales y los datos públicos entregados por el sitio. CIIP usa la ruta `/ciip-latam`; `/ciip` devuelve 404.

Archivos reutilizables:

- `catalogo-completo.csv`: inventario de 123 programas, escuela, categoría, modalidad, precios y fechas publicados, URL y fecha de consulta.
- `catalogo-completo.json`: mismo inventario estructurado.
- `inicio.json`, `ciip-latam.json`, `geomina.json`, `biomedic.json`, `catalogo.json`: datos de las páginas públicas.
- `catalogo_cursos_*.json`: fichas públicas de los tres programas elegidos.
- `web-*.png` y `web-*.txt`: capturas y texto visible de las fichas consultadas.
- `produccion.json`: guiones, anclas de sincronización y decisiones editoriales de los tres videos.

## Tres piezas elegidas

| Video | Fuente primaria | Ángulo editorial | Contenido confirmado |
|---|---|---|---|
| CIIP: Tu primer pipeline en la nube | [Ficha del curso](https://cgbacademy.com/catalogo/cursos/ingenieria-de-datos-con-claude-ai-lb6e) | Del reporte al flujo de datos | Python, SQL, Databricks; asistencia con IA; ingesta, limpieza, transformación; pipeline, dashboard, calidad y gobernanza como objetivos de aprendizaje. |
| GEOMINA: Minería Predictiva 4.0 | [Ficha del programa](https://cgbacademy.com/catalogo/cursos/mineria-predictiva-40-machine-learning-automatizacion-y-digital-twins-2yfj) | Del dato operacional a la simulación | Producción, flota, mantenimiento; Power BI, Python, Machine Learning y gemelos digitales; modelos para anomalías y escenarios. |
| BIOMEDIC: Bioinformática, IA y datos ómicos | [Ficha del diplomado](https://cgbacademy.com/catalogo/cursos/bioinformatica-inteligencia-artificial-ciencia-de-datos-y-analisis-de-datos-omicos-bolc) | De la muestra a la investigación reproducible | Python, R, genómica, aprendizaje automático, AlphaFold2; análisis y pipelines para investigación biomédica. |

Los nombres de pantalla se abrevian para legibilidad; el nombre completo y la fuente quedan en la ficha y en cada `FUENTES.md`. Las competencias se presentan como formación, sin prometer resultados profesionales o clínicos.

## Datos que requieren confirmación comercial

- Las tres fichas publican fechas de inicio anteriores a esta consulta. El CTA es **consultar próximas ediciones**, sin anunciar matrícula abierta o vacantes.
- Los precios, horarios y cantidades de certificados están en el inventario como datos publicados; se omiten en pantalla por su variabilidad.
- La ficha de minería aparece tipificada como «Curso de Licenciación», mientras su nombre editorial es Minería Predictiva 4.0. El video evita atribuirle un grado académico o llamarlo diplomado.
- Algunos módulos de minería aparecen duplicados y varios módulos del diplomado biomédico no tienen lecciones visibles. No se deducen horas lectivas, avance, duración total ni disponibilidad de materiales a partir de esos campos.
- Hay docentes con nombres de prueba y cifras antiguas en secciones de portada. No se utilizan testimonios, docentes ni estadísticas de impacto como prueba de la campaña.
- No se anuncian avales de terceros, acreditaciones estatales, empleo garantizado, mejoras cuantificadas de productividad ni resultados terapéuticos.

## Dirección visual y sonora

Tres reels verticales 1080×1920, 30 fps, voz española Aura-2 Celeste, música del kit local y efectos en acciones concretas. Tipografía Montserrat y paleta oficial navy/cian. Los logos se utilizan desde los originales optimizados, sin regenerarlos.

Se generaron **seis imágenes nuevas**: profesional y centro de datos; operación minera y detalle de equipo; científica y modelo molecular. Son escenas ilustrativas de personas y espacios ficticios, no fotos de docentes, egresados, instalaciones de CGB ni evidencia de resultados científicos. El modelo molecular es un recurso editorial, no una estructura científica validada. Cada video mezcla esas imágenes con diagramas animados y contenidos verificados.

La voz define los cortes. Las anclas de `assets/transcript.json` sincronizan los cambios de escena. Se revisan capturas a tamaño completo y de teléfono, contraste, legibilidad, ritmo y archivo final. El audio se mide; la escucha humana final no se sustituye por esas mediciones.

## Actualización futura

Ejecutar `consultar.py` y `catalogar.py` desde VideosCGB vuelve a consultar páginas públicas. Para conservar una investigación histórica, copiar esta carpeta con una fecha nueva antes de actualizar. Reconfirmar cada oferta antes de publicar o convertir una pieza en anuncio de una promoción específica.
