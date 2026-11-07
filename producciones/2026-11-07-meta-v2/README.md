# Seis videos — revisión visual v2

Para reconstruir la entrega desde una copia del repositorio, instala las dependencias y ejecuta `npm run regenerar:seis`. No necesita claves para usar los recursos ya guardados. Comprueba únicamente recursos con `npm run regenerar:seis -- --comprobar`. Guía: `docs/USAR-REPOSITORIO.md`.

Solicitud: mejorar la presentación de herramientas y los esquemas básicos de las seis campañas, con más imágenes y movimiento. Fecha: 7 de noviembre de 2026, Lima. Se confirmó que continúan activas las mismas seis campañas.

Se conservan los videos anteriores. Los nuevos proyectos terminan en `-v2` y esta entrega tiene su propia carpeta.

## Qué cambió

- Las listas de logos pasan a una escena con un modelo editorial detallado, iluminación, materiales y profundidad. Cada logo conserva su geometría y se acompaña de una función dentro de la formación.
- Los diagramas sencillos pasan a un acercamiento al modelo, tres etapas legibles y trazados animados específicos: secuenciación, contornos geológicos, escenarios de simulación o circulación de datos/tareas.
- Seis imágenes nuevas generadas con ImageGen, una por especialidad, con transparencia. Sumadas a las fotografías editoriales de la primera versión, cada video usa dos imágenes originales. El movimiento se construye con encuadres, cambios de escala, conexiones y gráficos animados; no se presenta como video generado por un modelo.
- Cada video incluye un GIF de las dos secciones revisadas, además del MP4 completo.

| Video | Modelo nuevo | Herramientas destacadas |
|---|---|---|
| Azure a Databricks | Centro de datos conceptual con canales y procesamiento | Azure, Databricks |
| Bioinformática | Hélice, tiras de secuenciación y estructura molecular ilustrativa | Python, R |
| Ingeniería de datos | Fuentes, clasificación e integración de datos | Python, Databricks, Spark |
| Trading cuantitativo | Reglas, recorridos de simulación y evaluación | Python, TradingView, Power BI |
| Planeamiento minero | Capas geológicas, tajo, contornos y testigos | Deswik, Python; Leapfrog Geo mencionado |
| Automatización | Entradas, mecanismo de proceso, bifurcación y salidas | n8n, Python |

## Información conservada

CGB Academy alberga CIIP LATAM, GEOMINA LATAM y BIOMEDIC LEARNING. Cada programa conserva su institución y la firma CGB Academy. La síntesis mantiene la pronunciación autorizada «sip latám» y «ce, ge, be». Se conserva la voz, el guion y la duración: esta revisión modifica la presentación visual.

El taller de Azure mantiene acceso gratuito y 10 de noviembre, sin hora por la discrepancia documentada entre anuncio y landing. No se agregan precios, certificados, avales, métricas ni promesas. Los modelos son ilustraciones, no pantallas de software, estructuras científicas validadas, diseños de mina aprobados ni resultados financieros.

Las campañas de Meta y sus medios ya estudiados son fuentes de información; no se reutilizan sus píxeles. La revisión es local: no se publican ni modifican anuncios o presupuestos. Investigación y decisiones comerciales anteriores: `producciones/2026-11-07-meta-originales/README.md`. Los datos privados permanecen en `.meta/`.

## Fuentes y edición

Logos: `marca/software/FUENTES.json` y logos institucionales locales. Nuevas imágenes: `assets/fotos/modelo-v2.png` en cada proyecto; origen y SHA256 en `assets/media-ledger.json`. Música y efectos del kit autorizado. La voz se comprueba mediante texto, alineación y niveles, sin escucha humana.

`produccion.json` registra los guiones, campañas, imágenes y funciones de herramientas. `montar.mjs` construye las secciones; `SPEC-V2.md` registra tiempos y criterios. Los controles y capturas se guardan en cada proyecto. `verificacion.json` de la entrega registra resolución, duración, audio y huella de cada MP4.
