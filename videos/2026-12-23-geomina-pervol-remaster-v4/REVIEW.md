# GEOMINA · Perforación y Voladura 4.0 · remaster v4 (2026-12-23)

Base: la v3. Pedido: íconos que aparezcan cuando deben y desaparezcan al cambiar de movimiento.

- `tramos.py` divide el movimiento de cada mano en gestos; cada ícono entra al inicio de su gesto y sale al final (tabla en `generar.py`).
- Se quitó el ícono del arranque (2,3 s), porque las manos estaban abajo sin señalar. La fila de softwares sale al cambiar de gesto (33,85 s).
- MP4: `renders/2026-12-23-geomina-pervol-remaster-v4-final.mp4`, 1080×1920, 30 fps, yuv420p, 50,3 s, −14,0 LUFS. `hyperframes check` sin errores. Revisados fotogramas antes, durante y después de varios gestos; no se vio en movimiento ni se escuchó.
