---
name: videos-explicativos-claude
description: "Crea un video explicativo animado con el kit Viegas de VideosCGB en Codex o Claude. Para enseñar cómo funciona algo, por qué ocurre, un proceso o un mecanismo con SVG narrado."
---

# Explicativos de VideosCGB

Aplica [AGENTS.md](../../../AGENTS.md), [CLAUDE.md](../../../CLAUDE.md) y [aprendizaje-videos](../aprendizaje-videos/SKILL.md) desde la raíz. El [kit original](../../../kits/explicativos/SKILL.md) es la referencia técnica. En VideosCGB se trabaja en `videos/` con Deepgram por defecto y sin las entrevistas ni las pausas del paquete cuando ya se pidió la producción.

1. Lee en orden [requisitos](../../../kits/explicativos/referencias/requisitos.md), [ganchos](../../../kits/explicativos/referencias/ganchos.md) y [calidad visual](../../../kits/explicativos/referencias/calidad-visual.md). Revisa [la escena del sifón](../../../kits/explicativos/ejemplos/malos-olores-lavabo/escena.html) y otra escena cercana al tema en `kits/explicativos/ejemplos/`. Respeta la autoría y conserva los originales.
2. Usa `npm run idea -- "<idea>" --marca <marca> --tipo explicativo --nombre <slug>`. Documenta en `fuentes.md` una URL por dato verificable. Descarta afirmaciones sin fundamento. Para sucesos sensibles sigue los requisitos del kit y utiliza figuras genéricas.
3. Escribe tres ganchos de hasta ocho palabras y elige uno. Para 35–50 s prepara 90–120 palabras en `voz.txt`. Escribe un plan de planos con la idea, la palabra ancla y lo visible cada 2–4 s. Cierra volviendo al gancho, sin venta.
4. Crea `escena.html` en el proyecto. Genera la voz con `npm run voz -- videos/<id> --motor deepgram`. Usa `voz/timeline.js` y `X.en('palabra')` para sincronizar cada acción. Ajusta planos y duración al audio. Dibuja el objeto en contexto con cortes, materiales, perspectiva y detalles. Usa Montserrat de `assets/fonts/`, acento `#4DC4D3` y fondos `#061A3F` y `#092A60`. Respeta la zona segura de [marca](../../../marca/MARCA.md).
5. Añade eventos `X.sonido` y música baja mediante `estilo.json`. Al revisar con `npm run producir -- videos/<id> --revisar` exige cero anclas perdidas. Abre `resultados/hoja.jpg` y `resultados/gancho.jpg`. Comprueba los 18 instantes y el inicio, corrige y repite. Documenta la revisión antes de exportar.
6. Para el video completo verifica el MP4 con FFprobe y capturas, incluido el último fotograma. Entrega el enlace local, gancho elegido, fuentes, leyenda y supuestos.
