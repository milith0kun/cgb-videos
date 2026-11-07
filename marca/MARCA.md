# Marca para video — CGB Academy y ecosistema

Fuente de verdad: `../BosetoCGBacademy/DESIGN.md`. Esto es su traducción a video.

## Paleta

| Rol | Hex | En video |
| --- | --- | --- |
| Navy CGB | `#092A60` | Fondo de escenas oscuras, texto de título sobre claro, pastilla de subtítulos |
| Azul Acero | `#146287` | Acentos sobre fondo **claro** (el cian no da contraste ahí) |
| Cian CGB | `#4DC4D3` | Acento único sobre fondo **oscuro**: palabra destacada, check, línea, palabra activa del subtítulo |
| Lienzo | `#F9FAFB` | Fondo de escenas claras |
| Blanco | `#FFFFFF` | Texto sobre navy |

Reglas:
- Nunca negro puro (`#000`). Lo más oscuro es el navy.
- El cian es un acento: nunca fondo de escena completa ni relleno de un botón grande.
- Cian sobre fondo claro falla el contraste (1.98:1). Ahí usa Azul Acero.
- Las 4 marcas comparten la misma paleta; lo que cambia es el logo.

## Tipografía

- **Montserrat** (archivo variable en `fuentes/`, pesos 100–900). Títulos con pesos 800/900 y textos de apoyo con 600/700.
- Prohibidas: Inter, Poppins, Outfit y serifas (salvo dentro de un certificado simulado).
- Cifras: `font-variant-numeric: tabular-nums`.

## Logos (`logos/<marca>/`)

Recortados y reducidos a 1600 px como máximo. Todos son PNG con transparencia.

| Sufijo | Fondo | Uso |
| --- | --- | --- |
| `vertical-color` | claro | Escena de marca |
| `vertical-navy` | claro | Versión monocromática |
| `*-blanco`, `*-cian-blanco`, `*-blanco-cian` | oscuro (navy) | Cierre o CTA |
| `horizontal-*` | — | Firma, cintillo, esquina |
| `isotipo-*` | — | Marca de agua, transición, avatar |

Marcas: `cgb` (CGB Academy), `ciip` (CIIP LATAM), `geomina` (GEOMINA LATAM) y
`biomedic` (BIOMEDIC LEARNING).

Dentro de cada video, `nuevo-video.mjs` copia 3 logos con nombre genérico:
`assets/marca/logo-vertical-color.png`, `logo-horizontal-blanco.png` y `logo-isotipo.png`.
Si necesitas otra variante, cópiala de `marca/logos/<marca>/` a `assets/marca/`.

## Formato vertical (Reels / TikTok / Shorts), 1080×1920

- Todo texto importante va entre y = 168 y y = 1330 px. Debajo solo hay decoración, porque ahí se dibuja la interfaz de la app.
- El frame 0 es la miniatura: el gancho ya debe estar en pantalla, nunca un logo ni un fondo negro.
- Los subtítulos siempre van, porque mucha gente ve sin sonido. Usan la pastilla navy con la palabra activa en cian.
- Un cambio cada 2–4 s.
