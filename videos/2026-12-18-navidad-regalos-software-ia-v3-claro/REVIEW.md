# REVIEW · navidad-regalos-software-ia-v3-claro

Pedido (2026-12-18): menos azul, fondos blancos/claros, estilos más variados y más navideños, con contenido de Google Flow (videos e imágenes). Misma voz, guion y tiempos que v2; sin subtítulos, solo palabras clave.

- Fondos: crema/blanco; azul solo en texto y logos. Rojo navideño, pino y dorado como acentos.
- Flow: 5 clips 9:16 de 8 s (regalo que se abre, nieve con bokeh, árbol, esferas, pila de regalos; 120 créditos) y 22 imágenes (0 créditos) en `assets/flow/`. Se usan 4 clips y 9 imágenes; esferas queda de reserva.
- Escenas: 1 clip regalo abriéndose · 2 clip nieve + etiqueta de precio · 3 certificados + contador 350 · 4 laptop con 8 logos y terminal · 5 clip pila de regalos «Programa 360» · 6 árbol + logo CIIP + CTA.
- Técnica: imágenes con `mix-blend-mode:multiply` sobre fondo claro (sin recortes). Las secciones no pueden tener z-index o el multiply no actúa; el contenedor con rotación tampoco.
- Revisado: `hyperframes check` sin errores de layout/motion/contraste (solo aviso de primer fotograma cubierto por el video, intencional); hoja de fotogramas del MP4 vista.
- Correcciones hechas: recuadros blancos de las imágenes (multiply), logo pisado por el título en el cierre, botón partido en dos líneas, oro con poco contraste.
- Opcional: sustituir la terminal de la laptop por captura real; usar el clip de esferas como transición.
