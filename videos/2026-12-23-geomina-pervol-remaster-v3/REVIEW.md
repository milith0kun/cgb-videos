# GEOMINA · Perforación y Voladura 4.0 · remaster v3 (2026-12-23)

Base: la v2. Pedido: íconos en su mano cuando ella indica, un ícono por software, logo GEOMINA en todo el video, voz clara y efectos sin música.

- Manos: MediaPipe, mano elegida por lado en cada gesto (tabla en `generar.py`); el túnel usa un punto medido porque no se detecta la mano alzada.
- Cada logo de software queda en la mano mientras lo nombra y luego pasa a la fila de arriba. Los íconos se corren a un lado si taparían el rostro.
- Audio: toma original limpia (reducción de ruido, ecualización, de-esser) y efectos sintetizados; sin música.
- MP4: `renders/2026-12-23-geomina-pervol-remaster-v3-final.mp4`, 1080×1920, 30 fps, yuv420p, 50,3 s, −14,0 LUFS, pico −1,6 dBFS. `hyperframes check` sin errores. Revisados fotogramas; no se vio en movimiento ni se escuchó.
