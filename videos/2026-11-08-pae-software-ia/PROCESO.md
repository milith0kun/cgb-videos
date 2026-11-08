# Proceso de Producción: PAE Ingeniería de Software y Automatización con IA

Documentación del flujo de producción integral, iteración visual y generación de assets con IA (`codex-cli` / `imagegen`) y HyperFrames en `cgb-videos`.

---

## 1. Ficha del Proyecto
- **Institución:** CIIP LATAM (Certificación oficial y respaldo universitario).
- **Organización anfitriona:** CGB Academy (`cgbacademy.com`).
- **Programa:** PAE en Ingeniería de Software y Automatización Inteligente con IA.
- **Formato:** Vertical 1080×1920 (Reels, TikTok, Shorts).
- **Duración:** 31.0 segundos.
- **Locución:** Deepgram Aura-2 Celeste (Español).
- **Audio Master:** -14.0 LUFS integrado, pico -0.8 dBTP.

---

## 2. Iteraciones de Diseño y Aprendizajes Clave

### Iteración 1: Prototipo Base
- Estructura tradicional basada en tarjetas apiladas verticales.
- *Problema detectado:* Carga cognitiva excesiva en pantalla de teléfono móvil; estética rígida tipo diapositiva de presentación.

### Iteración 2: Incorporación de Actores e Identidad Oficial
- Reemplazo de ilustraciones abstractas por fotografía editorial humana.
- Inserción de logos vectoriales oficiales con sus colores de marca:
  - Claude Code: Terracota (`#D97757`).
  - Cursor AI: Grafito y blanco en alto contraste.
  - OpenAI Codex: Símbolo oficial.
  - n8n: Magenta/coral (`#EA4B71`).
  - Python y Docker: Azul y amarillo oficiales.

### Iteración 3: Eliminación Radical de Tarjetas y Botones Simulados
- **Cero tarjetas (No cards):** Se retiraron todas las cajas blancas, pastillas y recuadros contenedores. Las herramientas y cifras ahora flotan directamente sobre la fotografía de fondo con sombreado de profundidad (*drop-shadow*).
- **Cero botones web falsos:** En video no se usan botones interactivos simulados con flecha de clic; el dominio `cgbacademy.com` se presenta como elemento tipográfico limpio de gran jerarquía visual.

### Iteración 4: Generación de Assets 3D y Fondos Cinematográficos con Codex
- **Herramienta:** `codex-cli` (`0.167.0`) con la skill `imagegen` interna de OpenAI.
- **Iconos 3D generados con fondo transparente (1024×1024 / 1254×1254 PNG RGBA):**
  - `claude-ai-3d.png`: Sol/antorcha estilizada terracota con relieve y bordes iluminados.
  - `cursor-ai-3d.png`: Cubo grafito tridimensional con cursor blanco frontal en relieve.
  - `codex-oficial-3d.png`: Nudo OpenAI en acabado monocromático grafito/plata (sin verde), elegante y tecnológico.
  - `n8n-3d.png`: Red de nodos de automatización conectados en fucsia translúcido 3D.
- **Fondos cinematográficos generados (1080×1920):**
  - `ingeniero-workspace.png`: Ingeniero trabajando en estación tech nocturna, monitores con código limpio, iluminación ámbar cálida, plantas y ciudad al fondo.
  - `datacenter-cloud.png`: Centro de datos moderno con racks de servidores cloud iluminados y pantallas de observabilidad.

### Iteración 5: Alivio de la Carga Azul
- Reducción drástica de viñetas y overlays azul marino opacos (`#092a60`).
- Adopción de un navy profundo (`#06152d`) con transparencia para permitir que la luz natural, la madera del escritorio y los monitores respiren en pantalla.
- Pastilla de subtítulos estilizada con `backdrop-filter: blur(12px)` translúcida.

---

## 3. Estructura de Escenas (HyperFrames)
1. **Gancho (0.0s - 5.5s):** `Construye Software con Agentes de IA` + Fila centrada de 4 iconos 3D flotantes (Claude, Cursor, Codex, n8n) con nombres grandes debajo sobre el workspace cinematográfico.
2. **Programa (5.5s - 11.5s):** Logo CIIP LATAM + Titular oficial + Métricas destacadas (350h / 5 Certificaciones) sin cajas.
3. **Agentes (11.5s - 15.5s):** Fila de 3 agentes (Claude Code, Cursor AI, Codex) con su rol técnico en cian sobre el workspace.
4. **Automatización (15.5s - 21.4s):** Nube, n8n, Python y Docker sobre el datacenter cloud iluminado.
5. **Certificación (21.4s - 25.8s):** Horas prácticas, certificaciones y valor curricular con diploma oficial CIIP LATAM.
6. **Cierre (25.8s - 31.0s):** CGB Academy + `cgbacademy.com` en gran tamaño tipográfico + cierre limpio sin subtítulos.

---

## 4. Comandos de Render y Verificación
```bash
# Verificación de sintaxis, contraste y craft de HyperFrames
npm run check

# Renderizado completo y masterización de audio (-14 LUFS)
npm run producir -- videos/2026-11-08-pae-software-ia
```
