# Revisión · Navidad CIIP LATAM con la gotita (PAE Ingeniería de Software y Automatización con IA)

Motor: HyperFrames, 1080×1920, 29,0 s. Pedido del usuario (guion de 6 escenas) + PDF «Primer Inicio».

## Qué se hizo
- Voz: ElevenLabs `eleven_v3`, Angélica, etiquetas de emoción, +15 % de ritmo (26,6 s). Nova-3 entendió el guion completo («CIIP LATAM» sale «ZIP LATAM», sonido correcto «sip latám»).
- Escenario navideño azul y laptop: Google Flow (Nano Banana 3, 2K, 0 créditos). Regalos, etiqueta, certificados, anillos y confeti en código.
- Gotita: la imagen adjunta recortada y ampliada x3 (sin modificarla), con bufanda azul y blanca dibujada encima. Logos de las 8 herramientas: recortados de la hoja que adjuntó el usuario.
- Música house-2 + capa propia de campanillas; 52 efectos en los golpes.

## Comprobaciones
- `hyperframes check` sin errores; avisos de legibilidad corregidos.
- MP4: 1080×1920, H.264, `yuv420p`, 30 fps, 29,0 s, AAC, −14,0 LUFS, pico −5,8 dBTP.
- Hoja de 12 fotogramas revisada.

## Correcciones durante la revisión
1. Titulares pisaban el logo: logo a 340 px y títulos desde y≈290.
2. «27 de diciembre» y el botón se partían en dos líneas: una línea, tamaños ajustados.
3. Certificados tapaban la cara: órbita bajada al nivel del cuerpo.
4. Primer recorte (distancia al blanco) borraba ojos y cuerpo: recorte por relleno desde el borde.
5. La voz leyó las etiquetas porque `.env` fijaba `eleven_multilingual_v2`: se regeneró con v3 (≈470 caracteres extra).

## Supuestos y límites
- «Precio preferencial», «Programa 360» y «un curso cada mes» vienen del pedido, no del PDF. No hay cifra de precio.
- Es animación 2D/2.5D en código con la gotita estática, no renders 3D generados: la gotita no cambia de pose. Flow no aceptó subir la referencia desde el navegador integrado.
- La bufanda es un dibujo vectorial sobre la imagen; conviene que el usuario valide su aspecto.
- Sin publicar nada.
