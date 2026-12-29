# Revisión · GEOMINA Perforación y Voladura 4.0
## Capturas corregidas antes de exportar
- Recorte: cuña de pared bajo el ala del casco, franja sin pelo junto a la cara, pared en sombra entre brazo y torso. La cintura queda fuera de cuadro.
- Nombres de los programas encima de su icono → debajo. Icono de canto en el fotograma 0 → visible.
- «datos» y «y costos» se pisaban → una sola línea. Taladros animados más grandes.
- La presentadora desaparecía antes de que pasara la luz del cierre → transición adelantada. Firma CGB visible antes de tiempo → corregida.
## Producción
- Se exportó con `hyperframes render` + `assets/mezcla.sh`, no con `npm run producir`: el corte no pasó por video-use (su transcripción gasta créditos).
- Regenerar: `assets/voz.sh`, `assets/work/recorte.sh`, `fuente/gen.py`, render a `renders/base.mp4`, `assets/mezcla.sh`.
- MP4: la presentadora desaparecía antes de que la luz la cubriera al entrar la voz en off → transición adelantada a 14,24 s. Bordes de antebrazos dentados → medidos por color de piel.
