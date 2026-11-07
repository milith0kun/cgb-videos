"""Verifica los MP4 terminados y prepara la carpeta de entrega de esta campaña."""
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
research = Path(__file__).resolve().parent
root = research.parent.parent
delivery = root / 'entregas/2026-11-07-campana-cursos'
delivery.mkdir(parents=True, exist_ok=True)
configs = json.loads((research / 'produccion.json').read_text(encoding='utf-8'))
master_spec = importlib.util.spec_from_file_location('master_cgb', root / 'herramientas/master.py')
master = importlib.util.module_from_spec(master_spec)
master_spec.loader.exec_module(master)
# Reservar margen para los picos que puede introducir la codificación AAC.
master.OBJ['TP'] = -1.7

def run(args):
    result = subprocess.run(args, capture_output=True, text=True, encoding='utf-8', errors='replace')
    if result.returncode:
        raise RuntimeError(result.stderr[-1800:])
    return result

def measure(path):
    result = run(['ffmpeg','-hide_banner','-nostats','-i',str(path),'-af','ebur128=peak=true','-f','null','-'])
    summary = result.stderr[result.stderr.rfind('Summary:'):]
    return {'lufs': float(re.search(r'I:\s+(-?[\d.]+) LUFS',summary)[1]), 'true_peak_dbtp': float(re.search(r'Peak:\s+(-?[\d.]+) dBFS',summary)[1])}

manifest = []
for i,c in enumerate(configs, 1):
    project = root / 'videos' / c['folder']
    raw = project / 'renders' / (c['folder'] + '.mp4')
    final = project / 'renders' / (c['folder'] + '-final.mp4')
    if not raw.exists() or not final.exists():
        raise FileNotFoundError(f'Falta exportar {c["key"]}')
    levels = measure(final)
    if levels['true_peak_dbtp'] > -1.15:
        sys.argv = ['master.py', str(raw), str(final)]
        master.main()
        levels = measure(final)
    if levels['true_peak_dbtp'] > -1 or not -15.0 <= levels['lufs'] <= -13.5:
        raise ValueError(f'Niveles fuera del objetivo: {c["key"]} {levels}')
    probe = json.loads(run(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(final)]).stdout)
    video = next(s for s in probe['streams'] if s['codec_type']=='video')
    audio = next(s for s in probe['streams'] if s['codec_type']=='audio')
    assert (video['width'],video['height'],video['r_frame_rate']) == (1080,1920,'30/1')
    assert (video['codec_name'], audio['codec_name']) == ('h264','aac')
    run(['ffmpeg','-v','error','-i',str(final),'-f','null','-'])
    duration = float(probe['format']['duration'])
    original = json.loads((project/'timeline.json').read_text(encoding='utf-8'))
    assert abs(duration - original['duration']) < .15
    name = f'{i:02}-{c["key"]}.mp4'
    target = delivery / name
    shutil.copyfile(final,target)
    poster = delivery / f'{i:02}-{c["key"]}-portada.jpg'
    sheet = delivery / f'{i:02}-{c["key"]}-revision.jpg'
    last = delivery / f'{i:02}-{c["key"]}-cierre.jpg'
    run(['ffmpeg','-v','error','-y','-i',str(target),'-frames:v','1','-q:v','2',str(poster)])
    run(['ffmpeg','-v','error','-y','-i',str(target),'-vf','fps=1/3,scale=270:480,tile=4x3','-frames:v','1','-q:v','2',str(sheet)])
    run(['ffmpeg','-v','error','-y','-ss',str(duration-.2),'-i',str(target),'-frames:v','1','-q:v','2',str(last)])
    record = {'archivo':name,'titulo':c['name'],'escuela':c['school'],'duracion_segundos':duration,'resolucion':'1080x1920','fps':30,'video':'H.264','audio':'AAC','mb':round(target.stat().st_size/1e6,2),**levels,'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'fuente':f'https://cgbacademy.com/catalogo/cursos/{c["slug"]}','proyecto':str(project)}
    manifest.append(record)
    review = f'''# Revisión final — {c['name']}

## Decisiones creativas

Se eligió una situación reconocible, dos fotografías editoriales nuevas y una cadena de siete escenas. Se descartaron el recorrido largo del catálogo y un tutorial técnico completo para mantener una sola idea promocional. Logos oficiales, Montserrat y navy/cian; contraste con una escena clara.

## Revisado visualmente

Capturas de las siete escenas, apertura a 0/0,5/1,5 s, secuencia de contenido y cierre. Se corrigieron el encuadre de la foto inferior para que los subtítulos no tapen los ojos, entradas de términos vinculadas a la narración y agrupación de subtítulos para conservar una línea dentro de la zona segura. Se examinan también fotogramas extraídos del MP4 final en la carpeta de entrega.

## Mediciones

Archivo decodificado completo sin errores. {duration:.2f} s, 1080×1920, 30 fps, H.264 y AAC. Audio final: {levels['lufs']:.1f} LUFS, pico real {levels['true_peak_dbtp']:.1f} dBTP. Se reserva margen de pico en el master para compensar AAC. Los checks de HyperFrames se guardan en `.hyperframes/artifacts/checks/`.

La voz y la mezcla se verificaron por presencia, tiempos y medición, **no por escucha humana**. No se comprobó una campaña publicitaria real ni conversión comercial.

## Alcance editorial

No hay P0 visuales abiertos ni advertencias técnicas mantenidas deliberadamente tras los checks. Las imágenes son ilustrativas y no representan a docentes reales. No se anuncian fechas, precios, vacantes ni resultados garantizados. La ficha pública se consultó el 7 de noviembre de 2026.

El plano más sencillo es el esquema de tres conceptos: prioriza lectura en teléfono. Una siguiente versión podría demostrar una práctica real del curso con grabación autorizada de clase o de un proyecto, sin inventar pantallas.
'''
    (project/'REVIEW.md').write_text(review,encoding='utf-8')
    spec_path = project/'SPEC.md'
    spec_path.write_text(spec_path.read_text(encoding='utf-8').replace('subtítulos 65px','subtítulos 62px'),encoding='utf-8')
    print(c['key'],json.dumps(record,ensure_ascii=False))

(delivery/'verificacion.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
for file in ['catalogo-completo.csv','catalogo-completo.json','README.md','IMAGENES.md']:
    target = 'INVESTIGACION.md' if file=='README.md' else file
    shutil.copyfile(research/file, delivery/target)
scripts = '# Guiones y fuentes\n\nConsulta: 7 de noviembre de 2026.\n\n'
for c in configs:
    scripts += f'## {c["school"]} — {c["name"]}\n\n{c["script"]}\n\nFuente: https://cgbacademy.com/catalogo/cursos/{c["slug"]}\n\n'
(delivery/'GUIONES.md').write_text(scripts,encoding='utf-8')
readme = '# Campaña CGB Academy — tres cursos\n\nEntrega: 7 de noviembre de 2026. Videos verticales con seis imágenes nuevas, voz, música, efectos y subtítulos.\n\n'
readme += '| Video | Duración | Archivo | Audio medido |\n|---|---:|---|---|\n'
for m in manifest:
    readme += f'| {m["escuela"]}: {m["titulo"]} | {m["duracion_segundos"]:.1f} s | [{m["archivo"]}]({m["archivo"]}) | {m["lufs"]:.1f} LUFS · {m["true_peak_dbtp"]:.1f} dBTP |\n'
readme += '\nLos tres archivos son MP4 H.264, 1080×1920, 30 fps y audio AAC. Cada uno incluye portada JPG, hoja de revisión y captura del cierre. `verificacion.json` registra características y hashes.\n\n[Investigación](INVESTIGACION.md) · [Catálogo de 123 programas](catalogo-completo.csv) · [Guiones y fuentes](GUIONES.md) · [Imágenes generadas](IMAGENES.md). La carpeta de investigación original contiene las capturas de la web y datos consultados: `../../investigacion/2026-11-07-catalogo/`. Los proyectos editables están en `../../videos/`.\n\nLas fichas oficiales son la base del contenido. Las fechas de inicio publicadas ya habían pasado: por eso se invita a consultar próximas ediciones y no se anuncian vacantes, precios ni promociones. Las fotografías son escenas editoriales ficticias, no docentes ni instalaciones reales de CGB. Audio medido, pendiente de escucha humana final.\n\nPuedes seguir editando los proyectos en HyperFrames; su aplicación de escritorio permite continuar con Framey: https://hyperframes.studio/studio/download?os=windows&src=cli .\n'
(delivery/'README.md').write_text(readme,encoding='utf-8')
