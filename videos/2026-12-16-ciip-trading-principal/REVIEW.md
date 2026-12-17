# Revisión visual — `2026-12-16-ciip-trading-principal`

## 1. Validación técnica (`hyperframes check` + `auditarRecursos`)
- Recursos locales: 0 faltantes, 0 externos (`auditarRecursos` OK).
- Primera pasada: 0 errores; 12 advertencias (`text_below_floor` en textos secundarios de 20–26 px, `timeline_track_too_dense` en wipes, `duplicate_audio_track` en SFX de entrada de herramientas y `line_unread` en nota de oferta).
- Segunda pasada (tras correcciones): **0 errores y 0 advertencias** en `lint`, `layout`, `craft` y `audio`.

## 2. Inspección de 19 capturas (`producir --revisar`)
- **Inicio (0,00 s):** Presentadora nítida con ojos abiertos, corrección de color retrato (pared neutra, polo navy/cian vibrante) y titular gancho `¿SIGUES DESLIZANDO?` con isotipo CIIP LATAM legible desde el fotograma 0.
- **Correcciones aplicadas tras la primera revisión visual:**
  1. Cabecera compacta de una sola línea (`48 px`, `top: 168 px`) para que `BOLSA DE VALORES Y TRADING` e `INSCRIPCIONES ABIERTAS` mantengan aire limpio sobre el cabello incluso en punch-ins (`1,10×`).
  2. Agrupación inseparable en subtítulos (`MetaTrader 5`, `CIIP LATAM`, `inteligencia artificial`) para evitar cortes artificiales entre pastillas.
  3. Isotipo oficial `ciip-isotipo-navy.png` en tarjeta clara `beneficio` para mejor equilibrio óptico.
  4. Entrada inmediata del `50%` en `oferta` sin fotogramas vacíos.
- **Zonas seguras y sincronía:** Todos los titulares, tarjetas y subtítulos permanecen dentro de `y = 168–1330 px`; rostro (`y = 385–700`) y logo del polo (`y = 850–1010`) despejados; tarjetas de 5 herramientas (`Python`, `TradingView`, `MetaTrader 5`, `Excel`, `IA Aplicada`) ancladas al transcript real.
- **Cierre institucional:** Doble firma `CIIP LATAM` + `UNA INSTITUCIÓN DE` + `CGB Academy` con proporción equilibrada y CTA limpio sin oferta inventada.
