# Idea a video — Implementation Plan

**Goal:** Centralizar logos originales y permitir que Codex lleve una idea hasta un MP4 local.

**Architecture:** Codex escribe el guion y adapta escenas; las herramientas locales conservan el brief, preparan recursos y ejecutan validación, capturas, render y master. No se añade otra API de generación de texto ni se promete que copiar una plantilla interprete una idea.

**Tech Stack:** Node.js, Python, HyperFrames, kit explicativo, FFmpeg.

- [x] Copiar los cuatro paquetes originales de BosetoCGBacademy a marca/originales y registrar procedencia y hashes.
- [x] Añadir pruebas de regresión para rutas de guion inexistentes y selección de motor; ejecutarlas antes del arreglo.
- [x] Añadir entrada `idea` que guarda prompt/brief y prepara una carpeta independiente; probar marca, argumentos y rutas; usar fechas de Lima.
- [x] Añadir cierre `producir` para validar, capturar y renderizar proyectos ya adaptados, y masterizar ambos motores.
- [x] Añadir AGENTS.md con flujo completo y recursos locales, requisitos Python y estructura de brief generada por el CLI.
- [x] Ejecutar pruebas y comprobar el flujo con el video existente, sin sustituir su exportación final. Comprobar también un diagnóstico del kit explicativo.
