"""Entrega de dos versiones, con medición de voz/música y revisión de todos los frames."""
import hashlib,importlib.util,json,re,shutil,subprocess,sys
from pathlib import Path
import numpy as np
sys.stdout.reconfigure(encoding='utf-8');base=Path(__file__).resolve().parent;root=base.parent.parent;cs=json.loads((base/'produccion.json').read_text(encoding='utf-8'));out=root/'entregas/2026-11-07-skool-y-audio';out.mkdir(parents=True,exist_ok=True)
def run(args):
 p=subprocess.run(args,capture_output=True)
 if p.returncode:raise RuntimeError(p.stderr.decode('utf-8',errors='replace')[-1800:])
 return p
def levels(path,extra=None):
 filters=((extra+',')if extra else'')+'ebur128=peak=true';s=run(['ffmpeg','-hide_banner','-nostats','-i',str(path),'-af',filters,'-f','null','-']).stderr.decode('utf-8',errors='replace');s=s[s.rfind('Summary:'):]
 return {'lufs':float(re.search(r'I:\s+(-?[\d.]+) LUFS',s)[1]),'true_peak_dbtp':float(re.search(r'Peak:\s+(-?[\d.]+) dBFS',s)[1])}
spec=importlib.util.spec_from_file_location('master',root/'herramientas/master.py');master=importlib.util.module_from_spec(spec);spec.loader.exec_module(master);master.OBJ['TP']=-1.7
records=[]
for i,c in enumerate(cs,1):
 p=root/'videos'/c['folder'];raw=p/'renders'/f'{c["folder"]}.mp4';final=raw.with_name(raw.stem+'-final.mp4');sys.argv=['master.py',str(raw),str(final)];master.main();lev=levels(final)
 probe=json.loads(run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(final)]).stdout);v=next(x for x in probe['streams']if x['codec_type']=='video');a=next(x for x in probe['streams']if x['codec_type']=='audio');t=json.loads((p/'timeline.json').read_text(encoding='utf-8'));duration=float(probe['format']['duration'])
 assert(v['width'],v['height'],v['r_frame_rate'],v['codec_name'],a['codec_name'])==(1080,1920,'30/1','h264','aac');assert abs(duration-t['duration'])<.15;assert -15<=lev['lufs']<=-13.5 and lev['true_peak_dbtp']<=-1
 run(['ffmpeg','-v','error','-i',str(final),'-f','null','-']);b=run(['ffmpeg','-v','error','-i',str(final),'-vf','scale=108:192','-pix_fmt','rgb24','-f','rawvideo','-']).stdout;frames=np.frombuffer(b,dtype=np.uint8).reshape(-1,192,108,3);black=np.where(frames.max(axis=(1,2,3))<10)[0].tolist();assert not black;assert len(frames)==int(v['nb_frames'])
 name=f'{i:02}-{c["key"]}';target=out/(name+'.mp4');shutil.copyfile(final,target);rev=out/(name+'-fotogramas');rev.mkdir(exist_ok=True)
 for at,suffix in [(0,'portada'),(duration-.2,'cierre')]:run(['ffmpeg','-v','error','-y','-ss',str(at),'-i',str(target),'-frames:v','1','-q:v','2',str(out/(name+'-'+suffix+'.jpg'))])
 run(['ffmpeg','-v','error','-y','-i',str(target),'-vf','fps=1/2,scale=270:480,tile=4x4','-frames:v','1','-q:v','2',str(out/(name+'-revision.jpg'))])
 run(['ffmpeg','-v','error','-y','-i',str(target),'-vf','scale=108:192,tile=10x10','-fps_mode','vfr','-q:v','2',str(rev/'frame-%02d.jpg')])
 filt='fps=12,scale=360:640:flags=lanczos,split[a][b];[a]palettegen=max_colors=96[p];[b][p]paletteuse=dither=bayer'
 run(['ffmpeg','-v','error','-y','-ss',str(t['scenes'][1]['start']+.3),'-t',str(min(4,t['scenes'][1]['duration']-.3)),'-i',str(target),'-filter_complex',filt,'-loop','0',str(out/(name+'.gif'))])
 voice=levels(p/'assets/voz.wav');music=levels(p/'assets/musica-duck.wav');old=levels(root/'videos/2026-11-07-cyber-wow/assets/musica.wav','volume=0.065');music_duration=float(run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(p/'assets/musica-duck.wav')]).stdout)
 assert abs(music_duration-t['duration'])<.1
 record={'archivo':target.name,'titulo':c['name'],'duration':duration,'frames':len(frames),'black_frames':black,'formato':'1080x1920 H.264/AAC 30fps',**lev,'voz_fuente_lufs':voice['lufs'],'musica_fuente_lufs':music['lufs'],'musica_anterior_efectiva_lufs':old['lufs'],'aumento_musica_db':round(music['lufs']-old['lufs'],1),'voces':['aura-2-gloria-es','aura-2-javier-es'],'ritmo':'atempo 1.10, sin recortar palabras','sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'proyecto':str(p),'escucha_humana':False}
 records.append(record);(out/(name+'-guion.txt')).write_text('\n\n'.join(s['speaker']+': '+s['text']for s in c['segments']),encoding='utf-8');print(json.dumps(record,ensure_ascii=False),flush=True)
(out/'verificacion.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf-8')
if(base/'README.md').exists():shutil.copyfile(base/'README.md',out/'DOCUMENTACION.md')
(out/'index.html').write_text('''<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>CGB · Skool y nuevas mezclas</title><style>*{box-sizing:border-box}body{margin:0;background:#061a3f;color:#fff;font-family:system-ui,sans-serif}header,main,footer{max-width:1200px;margin:auto;padding:30px 24px}header p{color:#4dc4d3}h1{font-size:40px}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(270px,1fr));gap:32px}img,video{width:100%;background:#092a60}video{aspect-ratio:9/16}p{line-height:1.6}a{color:#4dc4d3}h2{font-size:24px}footer{line-height:1.8}</style><header><p>CGB ACADEMY · IDENTIDAD Y SONIDO</p><h1>Skool con nuestra identidad.</h1><p>Imagen conceptual, voces Gloria y Javier, ritmo más ágil y música que baja durante el habla.</p></header><main><article><img src="identidad-skool-cgb.png" alt="Identidad CGB Academy y Skool"><h2>Imagen de identidad</h2><a href="identidad-skool-cgb.png" download>Descargar PNG</a></article><article><video controls playsinline preload="metadata" poster="01-skool-portada.jpg"><source src="01-skool.mp4" type="video/mp4"></video><h2>Comunidad en Skool</h2><a href="01-skool.mp4" download>Descargar MP4</a> · <a href="01-skool-guion.txt">Guion</a></article><article><video controls playsinline preload="metadata" poster="02-cyber-portada.jpg"><source src="02-cyber.mp4" type="video/mp4"></video><h2>Cyber Wow V2</h2><a href="02-cyber.mp4" download>Descargar MP4</a> · <a href="02-cyber-guion.txt">Guion</a></article></main><footer><a href="DOCUMENTACION.md">Documentación</a> · <a href="verificacion.json">Mediciones</a><br>Identidad conceptual sin enlace, según la indicación del usuario. No se creó ni publicó campaña de Meta. Las imágenes son ilustrativas.</footer></html>''',encoding='utf-8')
