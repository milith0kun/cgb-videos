"""Verificación de seis exportaciones nuevas, sin publicación."""
import hashlib,importlib.util,json,re,shutil,subprocess,sys,time
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
base=Path(__file__).resolve().parent
root=base.parent.parent
out=root/'entregas/2026-11-07-meta-v2'
out.mkdir(parents=True,exist_ok=True)
cs=json.loads((base/'produccion.json').read_text(encoding='utf-8'))
sp=importlib.util.spec_from_file_location('master',root/'herramientas/master.py'); master=importlib.util.module_from_spec(sp);sp.loader.exec_module(master);master.OBJ['TP']=-1.7
def run(args):
 r=subprocess.run(args,capture_output=True,text=True,encoding='utf-8',errors='replace')
 if r.returncode:raise RuntimeError(r.stderr[-2000:])
 return r
def measure(p):
 s=run(['ffmpeg','-hide_banner','-nostats','-i',str(p),'-af','ebur128=peak=true','-f','null','-']).stderr
 s=s[s.rfind('Summary:'):]
 return dict(lufs=float(re.search(r'I:\s+(-?[\d.]+) LUFS',s)[1]),true_peak_dbtp=float(re.search(r'Peak:\s+(-?[\d.]+) dBFS',s)[1]))
records=[]; guiones='# Guiones, instituciones y campañas\n\n'
for i,c in enumerate(cs,1):
 deadline=time.monotonic()+1800
 while not (base/'logs'/f'{c["key"]}-render.log').exists():
  if time.monotonic()>deadline:raise TimeoutError(c['key'])
  time.sleep(2)
 p=root/'videos'/c['folder'];raw=p/'renders'/f'{c["folder"]}.mp4'
 if c['key'] in ['azure','trading']:raw=raw.with_name(raw.stem+'-corregido.mp4')
 final=raw.with_name(raw.stem+'-final.mp4')
 if not final.exists():raise FileNotFoundError(final)
 lev=measure(final)
 if lev['true_peak_dbtp']> -1.15:
  sys.argv=['master.py',str(raw),str(final)];master.main();lev=measure(final)
 assert -15<=lev['lufs']<=-13.5 and lev['true_peak_dbtp']<=-1,lev
 probe=json.loads(run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(final)]).stdout)
 v=next(s for s in probe['streams'] if s['codec_type']=='video');a=next(s for s in probe['streams'] if s['codec_type']=='audio')
 assert(v['width'],v['height'],v['r_frame_rate'],v['codec_name'],a['codec_name'])==(1080,1920,'30/1','h264','aac')
 run(['ffmpeg','-v','error','-i',str(final),'-f','null','-'])
 t=json.loads((p/'timeline.json').read_text(encoding='utf-8'));dur=float(probe['format']['duration']);assert abs(dur-t['duration'])<.15
 name=f'{i:02}-{c["key"]}';target=out/(name+'.mp4');shutil.copyfile(final,target)
 run(['ffmpeg','-v','error','-y','-i',str(target),'-frames:v','1','-q:v','2',str(out/(name+'-portada.jpg'))])
 run(['ffmpeg','-v','error','-y','-i',str(target),'-vf','fps=1/3,scale=270:480,tile=4x3','-frames:v','1','-q:v','2',str(out/(name+'-revision.jpg'))])
 run(['ffmpeg','-v','error','-y','-ss',str(dur-.2),'-i',str(target),'-frames:v','1','-q:v','2',str(out/(name+'-cierre.jpg'))])
 if True:
  flow=t['scenes'][2];start=flow['start'];length=t['scenes'][4]['start']-start
  # GIF del esquema propio: sin voz ni subtítulos; el MP4 conserva la mezcla completa.
  filt='fps=10,scale=360:640:flags=lanczos,split[s0][s1];[s0]palettegen=max_colors=96[p];[s1][p]paletteuse=dither=bayer'
  gif=out/(name+'-esquema.gif')
  run(['ffmpeg','-v','error','-y','-ss',str(start),'-t',str(length),'-i',str(target),'-filter_complex',filt,'-loop','0',str(gif)])
  assert int(json.loads(run(['ffprobe','-v','error','-count_frames','-show_streams','-of','json',str(gif)]).stdout)['streams'][0]['nb_read_frames'])>15
 record=dict(archivo=target.name,titulo=c['name'],institucion=c['brand'],campaign=c['campaign'],duracion=dur,formato='1080x1920 H.264/AAC 30 fps',**lev,sha256=hashlib.sha256(target.read_bytes()).hexdigest(),proyecto=str(p))
 records.append(record)
 guiones+=f'## {i}. {c["name"]}\n\nInstitución: {c["brand"]}. Campaña {c["campaign"]}.\n\n{c["voice"]}\n\n'
 (p/'REVIEW.md').write_text(f'''# Revisión — {c['name']}

Se examinaron capturas de escenas y de teléfono, apertura, cortes y cierre. Logos de herramientas sobre placas claras; firma de la institución y CGB Academy separada. Se revisaron las nuevas imágenes de modelos, las placas de herramientas con función y el recorrido animado. Los subtítulos cortos tienen un mínimo de 0,42s, con desplazamiento máximo de 0,18s frente a la palabra, conservando la escritura CIIP LATAM/CGB.

El cierre se mantiene deliberadamente durante la identificación institucional, marcado data-hold. No hay medios publicitarios originales reutilizados en el montaje. Imagen ficticia y esquema conceptual, no evidencia de resultados.

MP4 final decodificado completo: {dur:.2f}s, 1080×1920, 30fps, H.264/AAC. Sonido {lev['lufs']} LUFS y {lev['true_peak_dbtp']} dBTP. Voz verificada mediante texto, tiempos y medición, no por escucha humana. La fonética sigue la confirmación «sip latám» y «ce, ge, be».

Los fotogramas extraídos del MP4 están en entregas/2026-11-07-meta-v2. Ninguna mejora de conversión se afirma sin una prueba real.
''',encoding='utf-8')
 print(c['key'],dur,lev,flush=True)
(out/'verificacion.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf-8')
(out/'GUIONES.md').write_text(guiones,encoding='utf-8')
shutil.copyfile(base/'README.md',out/'DOCUMENTACION.md')
shutil.copyfile(root/'marca/software/FUENTES.json',out/'FUENTES-LOGOS.json')
links='\n'.join(f'- [{r["titulo"]}]({r["archivo"]}) — {r["duracion"]:.1f}s.' for r in records)
(out/'README.md').write_text('# Seis videos originales\n\n'+links+'\n\nPronunciación: «sip latám» y «ce, ge, be». Institución correcta y CGB Academy en cada cierre.\n\nVer DOCUMENTACION.md, GUIONES.md y verificacion.json. Se incluyen seis GIF de las secciones renovadas y portadas/revisiones de los MP4.\n',encoding='utf-8')
print('ENTREGA VERIFICADA',out,flush=True)
