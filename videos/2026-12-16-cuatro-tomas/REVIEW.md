# Edición de las grabaciones de CIIP LATAM

## Selección

Se escucharon las cuatro grabaciones y se cotejaron con fotogramas de los originales y una transcripción local. Se corrigieron a oído las marcas y los nombres que el reconocimiento de voz confundió. Las únicas tomas en el montaje son 122631 y 122819. Las conversaciones en 122559 y 122749 quedan descartadas. La primera versión conserva la oferta de la locutora. La segunda se puede usar sin depender de esa promoción.

Los tiempos de corte se calculan en fotogramas de 30 fps tras normalizar el ritmo variable del teléfono. El primer fotograma del intervalo se incluye y el último se excluye.

| Montaje | Original | Fotogramas de origen | Uso |
| --- | --- | --- | --- |
| Principal | 122819 | 63–285 | Gancho y pregunta |
| Principal | 122819 | 340–718 | Herramientas, oferta y matrícula |
| Corto | 122631 | 340–543 | Curso y herramientas |
| Corto | 122631 | 225–275 | Pregunta a cámara |
| Corto | 122819 | 664–726 | Gesto, matrícula y sonrisa |

## Imagen y sonido

- Se corrigió la orientación y se ajustó el color de la pared y la exposición. Se usó el margen de los originales 4K para alternar planos de la presentadora. El gráfico ilustra la temática del anuncio sin asociar resultados a las inversiones.
- Se revisaron 18 capturas por montaje y se repitió la revisión después de corregir la superposición de logos en la escena oscura de herramientas. Se amplió la firma institucional y se prolongó el cierre. Se comprobó que la mención del 50 % permanece junto a la condición de ser alumno de CIIP LATAM.
- Ambas tomas tenían señal útil en el canal izquierdo. Se centró la voz y se preparó la música con los instrumentos y efectos de uso libre del kit local. Las mezclas se escucharon antes del render.
- El texto en pantalla acompaña la voz con énfasis en las palabras clave. Cinco grupos del principal son más rápidos que la referencia automática de lectura de HyperFrames. Siguen la dicción original. Cada pieza cuenta además con un SRT de transcripción.
- La prueba de superposición de HyperFrames muestra un aviso de organización de las capas en la línea de tiempo. La composición agrupa el grafismo en un único bloque editable. Los controles de contraste y disposición se verificaron visualmente en las dos variantes.

## Datos comerciales

La referencia al descuento proviene de la locución 122819, dirigida a alumnos de CIIP LATAM. No se pudo verificar en el sitio público la vigencia de esa oferta específica. Antes de difundir el anuncio principal conviene confirmar las condiciones con la institución. El anuncio corto omite el descuento y los beneficios. Los archivos se entregan localmente.

## Reproducción

El proyecto conserva los vídeos base en cada carpeta assets, las mezclas, las palabras sincronizadas y los HTML de HyperFrames. El archivo graficos.py genera los proyectos a partir de diseno.html. El script montaje.py utiliza los originales en Descargas. Los cortes exactos y reencuadres están en plan.json dentro de cada proyecto. El script sonido/mezclar.py genera las dos pistas a 48 kHz. Los scripts parten de la raíz del repositorio y usan el Python de .venv.

Para nuevas versiones, trabaja en una copia con otro nombre y guarda los renderizados anteriores. El control de entregas usa control.py para conservar el vídeo H.264 y codificar la mezcla maestra directamente a AAC. Los informes resultantes quedan en revision.
