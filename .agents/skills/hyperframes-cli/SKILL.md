---
name: hyperframes-cli
description: "Diagnostica, valida, previsualiza y exporta composiciones HyperFrames locales en VideosCGB. Úsala para check, snapshot, preview, render o fallos de la CLI."
---

# Comandos locales de HyperFrames

Lee la [referencia instalada](../../../node_modules/hyperframes/dist/skills/hyperframes-cli/SKILL.md) y la [guía de revisión](../../../plantillas/HYPERFRAMES.md). Ejecuta `npm run doctor` desde la raíz para diagnosticar. Distingue dependencias opcionales de las que necesita la operación actual.

En la carpeta de la composición, usa `npx hyperframes preview --background` y comprueba `npx hyperframes preview --status` para una vista persistente. Para una entrega desde la raíz usa `npm run producir -- videos/<id> --revisar`, inspecciona y documenta capturas antes de `npm run producir -- videos/<id>`. Conserva versiones anteriores. No publiques ni uses la nube sin solicitud explícita.
