"""Verifica cada fotograma decodificado y prepara la entrega local. No usa servicios de IA."""
import hashlib,importlib.util,json,re,shutil,subprocess,sys
from pathlib import Path
import numpy as np
sys.stdout.reconfigure(encoding='utf-8')
base=Path(__file__).resolve().parent;root=base.parent.parent;c=json.loads((base/'produccion.json').read_text(encoding='utf-8'));p=root/'videos'/c['folder'];t=json.loads((p/'timeline.json').read_text(encoding='utf-8'))
out=root/'entregas/2026-11-07-cyber-wow';out.mkdir(parents=True,exist_ok=True);rev=out/'revision-fotogramas';rev.mkdir(exist_ok=True)
def run(args):
 q=subprocess.run(args,capture_output=True)
 if q.returncode:raise RuntimeError(q.stderr.decode('utf-8',errors='replace')[-1800:])
 return q
raw=p/'renders'/f'{c["folder"]}.mp4';final=raw.with_name(raw.stem+'-final.mp4')
if not raw.exists():raise FileNotFoundError('Primero exporta el proyecto con npm run producir.')
sp=importlib.util.spec_from_file_location('master',root/'herramientas/master.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);m.OBJ['TP']=-1.7
sys.argv=['master.py',str(raw),str(final)];m.main()
probe=json.loads(run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(final)]).stdout)
v=next(x for x in probe['streams']if x['codec_type']=='video');a=next(x for x in probe['streams']if x['codec_type']=='audio');duration=float(probe['format']['duration'])
assert(v['width'],v['height'],v['r_frame_rate'],v['codec_name'],a['codec_name'])==(1080,1920,'30/1','h264','aac')
assert abs(duration-t['duration'])<.15
run(['ffmpeg','-v','error','-i',str(final),'-f','null','-'])
# Todos los fotogramas, sin saltar intervalos: descarte de pantallas completamente negras.
pixels=run(['ffmpeg','-v','error','-i',str(final),'-vf','scale=108:192','-pix_fmt','rgb24','-f','rawvideo','-']).stdout
frames=np.frombuffer(pixels,dtype=np.uint8).reshape(-1,192,108,3);dark=np.where(frames.max(axis=(1,2,3))<10)[0].tolist();assert not dark,dark
assert len(frames)==int(v['nb_frames'])
levels=run(['ffmpeg','-hide_banner','-nostats','-i',str(final),'-af','ebur128=peak=true','-f','null','-']).stderr.decode('utf-8',errors='replace');summary=levels[levels.rfind('Summary:'):]
lufs=float(re.search(r'I:\s+(-?[\d.]+) LUFS',summary)[1]);peak=float(re.search(r'Peak:\s+(-?[\d.]+) dBFS',summary)[1]);assert -15<=lufs<=-13.5 and peak<=-1
target=out/'cyber-wow-cgb.mp4';shutil.copyfile(final,target)
for time,name in [(0,'portada.jpg'),(duration-.2,'cierre.jpg')]:run(['ffmpeg','-v','error','-y','-ss',str(time),'-i',str(target),'-frames:v','1','-q:v','2',str(out/name)])
run(['ffmpeg','-v','error','-y','-i',str(target),'-vf','fps=1/2.5,scale=270:480,tile=4x4','-frames:v','1','-q:v','2',str(out/'revision-general.jpg')])
run(['ffmpeg','-v','error','-y','-i',str(target),'-vf','scale=108:192,tile=10x10','-fps_mode','vfr','-q:v','2',str(rev/'fotogramas-%02d.jpg')])
filt='fps=12,scale=360:640:flags=lanczos,split[a][b];[a]palettegen=max_colors=96[p];[b][p]paletteuse=dither=bayer'
run(['ffmpeg','-v','error','-y','-ss',str(t['scenes'][2]['start']+.4),'-t','5.5','-i',str(target),'-filter_complex',filt,'-loop','0',str(out/'membresias.gif')])
shutil.copyfile(p/'guion/voz.txt',out/'GUION.txt');shutil.copyfile(base/'README.md',out/'DOCUMENTACION.md')
if (p/'REVIEW.md').exists():shutil.copyfile(p/'REVIEW.md',out/'REVISION.md')
record={'archivo':target.name,'duracion':duration,'fotogramas_revisados_automaticamente':len(frames),'fotogramas_negros':dark,'resolucion':'1080x1920','fps':30,'lufs':lufs,'true_peak_dbtp':peak,'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'voces':[s['voice']for s in c['segments']],'escucha_humana':False,'estado_campana':'No creada ni publicada','oferta':'Hasta 50%; 1000 membresías gratuitas para primeras 1000 personas que se unan a comunidad Skool'}
(out/'verificacion.json').write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf-8')
(out/'index.html').write_text('''<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Cyber Wow · CGB Academy</title><style>*{box-sizing:border-box}body{margin:0;background:#061a3f;color:#fff;font-family:system-ui,sans-serif}main{max-width:1060px;margin:auto;padding:40px 24px;display:grid;grid-template-columns:minmax(250px,380px) 1fr;gap:44px}video{width:100%;aspect-ratio:9/16;background:#092a60}h1{font-size:46px;line-height:1}h1 span{color:#ff64bb}p{line-height:1.6}a{color:#4dc4d3}li{margin:12px 0}@media(max-width:700px){main{grid-template-columns:1fr}video{max-width:420px}h1{font-size:36px}}</style><main><video controls playsinline preload="metadata" poster="portada.jpg"><source src="cyber-wow-cgb.mp4" type="video/mp4"></video><section><p>CGB ACADEMY · PIEZA NUEVA</p><h1>CYBER <span>WOW</span></h1><p>Hasta 50% de descuento en formación. Mil membresías gratuitas para las primeras mil personas que se unan a la comunidad en Skool.</p><p>Voces femenina y masculina, recursos originales y animaciones. El video invita a escribir para consultar ofertas y acceso.</p><ul><li><a href="cyber-wow-cgb.mp4" download>Descargar video vertical</a></li><li><a href="membresias.gif">Ver GIF de membresías</a></li><li><a href="GUION.txt">Guion</a> · <a href="DOCUMENTACION.md">Documentación</a></li><li><a href="revision-general.jpg">Revisión visual</a> · <a href="verificacion.json">Mediciones</a></li></ul><p>Creatividad local, sin publicación en Meta. Vigencia, programas incluidos y duración de membresía se comunican al consultar condiciones. El rendimiento se medirá cuando la campaña esté activa.</p></section></main></html>''',encoding='utf-8')
print(json.dumps(record,ensure_ascii=False),flush=True)
