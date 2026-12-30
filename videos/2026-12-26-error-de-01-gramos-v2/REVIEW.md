# Revisión — El error de 0.1 gramos, versión 2
Entrega: `renders/2026-12-26-error-de-01-gramos-v2-final.mp4` · 1080×1920 · 24 fps · 38,75 s · H.264 yuv420p + AAC · −14 LUFS.

## Cambios pedidos
- Voz: Diego enérgico (`eleven_v3`) en lugar de Miguel; ritmo natural, sin acelerar. 788 caracteres.
- Guion: caso → error → resultado, narrado en ese orden (antes el resultado solo se leía en pantalla).
- La cuenta se arma línea por línea con la voz y el modelo gana bloques dorados al decir «0.1».

## Comprobado
- Nova-3 sobre la voz montada: guion completo. «QGIS» sale como «CooGIS» y «Datamine» como «DataMind»; sin escucha humana.
- FFprobe, volumen, negros y congelados sin problemas; un fotograma por segundo y el último.

## Corregido
- «QGIS» sonaba «cu-jis»: frase de los programas regenerada (escribir «Cu-guís») y unida entre silencios, a ×0,93.
- La cámara dejaba la pila antes de que terminara de disolverse.

## Supuesto
- «100 % virtual» viene del guion del usuario; el PDF confirma sesiones en vivo y campus virtual.
