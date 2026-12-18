# Marca para video — CGB Academy y ecosistema

Guía local basada en el diseño de BosetoCGBacademy. Los recursos necesarios están en `marca/` dentro de este repositorio.

## Paleta

| Rol | Hex | En video |
| --- | --- | --- |
| Navy CGB | `#092A60` | Fondo de escenas oscuras, texto de título sobre claro, trazo de subtítulos |
| Azul Acero | `#146287` | Acentos sobre fondo **claro** (el cian no da contraste ahí) |
| Cian CGB | `#4DC4D3` | Acento único sobre fondo **oscuro**: palabra destacada, check, línea, palabra activa del subtítulo |
| Lienzo | `#F9FAFB` | Fondo de escenas claras |
| Blanco | `#FFFFFF` | Texto sobre navy |

Reglas:
- Usa fondos navy en vez de negro puro. En el kit explicativo y la plantilla de ecosistema también se usa el fondo profundo `#061A3F`.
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

En las promos de HyperFrames, `nuevo-video.mjs` copia tres logos con nombre genérico:
`assets/marca/logo-vertical-color.png`, `logo-horizontal-blanco.png` y `logo-isotipo.png`.
Si necesitas otra variante, cópiala de `marca/logos/<marca>/` a `assets/marca/`.

## Formato vertical (Reels / TikTok / Shorts), 1080×1920

- Todo texto importante va entre y = 168 y y = 1330 px. Debajo solo hay decoración, porque ahí se dibuja la interfaz de la app.
- En captación abre con el gancho visible, sin una placa de logo aislada ni un fundido desde negro. En entradas y salidas formativas el logo se ve desde el inicio. Respeta las indicaciones específicas de la toma cuando hay presentador.
- En piezas narradas para redes usa subtítulos legibles en la parte inferior de la zona segura. Evita duplicar un titular idéntico. Sin caja ni pastilla: Montserrat 800, unos 60 px, trazo navy y palabra activa en cian, fijos en la franja inferior desde y≈1500 (decisión del usuario del 2026-12-17: abajo siempre, aunque quede cerca de la interfaz de la app).
- Un cambio cada 2–4 s.

## Mascotas

29 imágenes de las mascotas (topo GEOMINA, gotita CIIP, búho BIOMEDIC) en `mascotas/`; índice en `mascotas/README.md` y hoja `mascotas/hoja.jpg`. Úsalas solo cuando el usuario lo pida.
