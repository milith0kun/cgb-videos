# Pedido
Video promocional en stop motion de plastilina para el taller gratuito de GEOMINA LATAM «Diseño rápido de mallas en banco y cálculo de factor de potencia en JK SimBlast» (flyer: `assets/flyer.webp`). El usuario dio guion exacto, storyboard de seis escenas, paleta y restricciones.
A mitad de producción envió `assets/referencia-estilo.webp` («la animación quiero que sea algo así»): plastilina suave, cabeza grande y lisa, ojos ovalados pequeños, luz difusa.

# Rehacer
1. `python voz.py` (gasta créditos de ElevenLabs) · 2. `python preparar.py` · 3. `node 3d/render.mjs film 48 0 924 assets/imagen.mp4` · 4. `python audio.py` · 5. unir con FFmpeg.
Fotos sueltas: `node 3d/render.mjs foto 16 4.2 12.5` → `revision/`.

# Correcciones v2 (usuario)
Gancho en los 3 primeros segundos; foto del docente; más explosiones; una explosión antes de mencionar el taller, de la que salen los datos y el docente; quitar las transformaciones de objetos («que no se vea deformidades»); letras del cartel más finas, cuadro liso y normal, minero elevado y visible, todo armonioso y equilibrado.
`preparar.py` necesita `skia-pathops` para que la P y la R de la fuente fina salgan limpias.
