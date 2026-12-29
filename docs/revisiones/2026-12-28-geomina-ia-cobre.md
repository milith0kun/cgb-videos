# Revisión · Detrás de la IA hay minería (GEOMINA LATAM)
## Corte
Seis tramos de tres tomas (`corte.json`). Corte propio con ffmpeg, sin video-use: Scribe gasta créditos; se transcribió con Parakeet local. Por eso se exportó con `render` + `master.py` + `verificarFinal`, no con `producir`.
La voz venía solo en el canal derecho: limpiada y copiada a ambos. 24 fps, cadencia nativa de dos de las tres tomas.
## Diseño
- Voz en off (8,3–14,5 s y 19,9–25,4 s): centro de datos en 3D que baja hasta una mina de cobre (`assets/mundo.js`).
- 13 palabras clave y 15 subtítulos; `fuente/arma.py` falla si alguno se cruza en el tiempo.
- Remate del jefe: logo gigante con confeti, música cortada y primer plano.
## Corregido al revisar
Título que rozaba bordes y logo; logo sobre el cabello en dos planos; electricidad quemada; roca con aspecto de cristal; subtítulos muy troceados; cortina con azul liso; efectos sobre «Geomina».
## Regenerar
`fuente/prepara.py <carpeta con voces limpias y transcripciones>`, `fuente/arma.py`, `fuente/mezcla.py`, `hyperframes render --fps 24 --quality delivery`, `herramientas/master.py`.
