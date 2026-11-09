"""Validar MP4 final, audio, cuadro a cuadro y paquete de seis piezas."""
from pathlib import Path
import hashlib,json,re,subprocess,sys,zipfile
import numpy as np
from PIL import Image,ImageDraw

ROOT=Path(__file__).resolve().parents[2];BASE=Path(__file__).resolve().parent
OUT=ROOT/'entregas/2026-11-09-identidad-educativa'
sys.path.insert(0,str(ROOT/'herramientas'));import voz
voz.cargar_env()

def run(args):
 r=subprocess.run([str(x) for x in args],capture_output=True)
 if r.returncode:raise RuntimeError(r.stderr.decode(errors='replace')[-3000:])
 return r

records=[];tiles=[]
previous=json.loads((OUT/'revision.json').read_text(encoding='utf-8')) if (OUT/'revision.json').exists() else []
previous={(r['id'],r['tipo']):r['sha256'] for r in previous}
for r in json.loads((BASE/'plan.json').read_text(encoding='utf-8')):
 key=r['id']+'-'+r['kind'];name=r['name'].replace(' ','-')+'-'+r['kind'].upper()+'-EDUCATIVA.mp4';p=OUT/name
 info=json.loads(run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',p]).stdout)
 v=next(s for s in info['streams'] if s['codec_type']=='video');a=next(s for s in info['streams'] if s['codec_type']=='audio')
 assert (v['width'],v['height'],v['pix_fmt'])==(1920,1080,'yuv420p')
 assert v['profile'] in ['Baseline','Constrained Baseline'] and a['channels']==2
 assert abs(float(v['duration'])-r['duration'])<.08
 raw=run(['ffmpeg','-v','error','-i',p,'-vf','scale=96:54','-pix_fmt','rgb24','-f','rawvideo','-']).stdout
 frames=np.frombuffer(raw,np.uint8).reshape(-1,54,96,3);assert not np.any(frames.max(axis=(1,2,3))<10)
 folder=OUT/'fotogramas'/key;folder.mkdir(parents=True,exist_ok=True)
 run(['ffmpeg','-v','error','-y','-i',p,'-vf','scale=640:360','-q:v','3','-fps_mode','passthrough',folder/'frame-%05d.jpg'])
 for old in folder.glob('frame-*.jpg'):
  match=re.fullmatch(r'frame-(\d{5})\.jpg',old.name)
  if match and int(match[1])>len(frames):old.unlink()
 assert len(list(folder.glob('frame-*.jpg')))==len(frames)
 transcript=OUT/(key+'.nova.json')
 digest=hashlib.sha256(p.read_bytes()).hexdigest()
 if not transcript.exists() or previous.get((r['id'],r['kind']))!=digest:
  temp=OUT/(key+'-qa.wav');run(['ffmpeg','-v','error','-y','-i',p,'-vn','-ac','1',temp]);words=voz.deepgram_stt(temp);temp.unlink()
  transcript.write_text(json.dumps(words,ensure_ascii=False,indent=2),encoding='utf-8')
 words=json.loads(transcript.read_text(encoding='utf-8'))
 assert len(words)>=7 and words[-1]['end']<r['duration']-.2
 measure=run(['ffmpeg','-hide_banner','-i',p,'-vn','-af','loudnorm=I=-14:TP=-1:LRA=11:print_format=json','-f','null','-']).stderr.decode(errors='replace')
 loud=json.loads(re.findall(r'\{[^{}]*"input_i"[^{}]*\}',measure)[-1])
 assert float(loud['input_tp'])<=-.7 and -17<float(loud['input_i'])<-12
 row=[]
 for t in [.1,.9,min(r['anchor']+.65,r['duration']-.1),r['duration']-.1]:
  im=Image.open(folder/f'frame-{min(len(frames),round(t*30)+1):05d}.jpg').resize((480,270))
  tile=Image.new('RGB',(480,295),'#092a60');tile.paste(im,(0,25));ImageDraw.Draw(tile).text((10,7),key+f' | {t:.2f}s',fill='white');row.append(tile)
 tiles.append(row)
 records.append(dict(id=r['id'],institucion=r['name'],tipo=r['kind'],archivo=name,frames=len(frames),fps=30,duracion=r['duration'],
                     anchor=r['anchor'],subAt=r['subAt'],transcripcion=words,medicion_audio=loud,sha256=digest))
 print(key,' '.join(w['text'] for w in words),'LUFS',loud['input_i'],flush=True)
poster=Image.new('RGB',(1920,295*6))
for y,row in enumerate(tiles):
 for x,im in enumerate(row):poster.paste(im,(480*x,295*y))
poster.save(OUT/'revision-visual.jpg',quality=93)
(OUT/'revision.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf-8')
page='''<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Identidad educativa · seis piezas</title><style>*{box-sizing:border-box}body{font:18px/1.5 system-ui;background:#f9fafb;color:#092a60;max-width:1280px;margin:30px auto;padding:20px}section{padding:22px;background:white;border:1px solid #d6e4eb;margin:35px 0;border-radius:10px}.grid{display:grid;grid-template-columns:1fr 1fr;gap:25px}video,img{width:100%}a{color:#146287}select,button{max-width:100%;padding:10px;font:inherit;color:#092a60;background:white;border:1px solid #bacfdc;border-radius:5px}select,input{width:100%}button{margin:5px}@media(max-width:650px){.grid{grid-template-columns:1fr}}</style><h1>Entradas y salidas para formación</h1><p>Seis piezas nuevas para talleres, cursos y diplomados. Bienvenida al aprendizaje y despedida del alumno, con identidad compartida y logos oficiales.</p>'''
for ident in ['ciip','geomina','biomedic']:
 rows=[r for r in records if r['id']==ident]
 page+='<section><h2>'+rows[0]['institucion']+'</h2><div class="grid">'
 for r in rows:
  title='Entrada' if r['tipo']=='entrada' else 'Salida'
  page+=f'<div><h3>{title} · {r["duracion"]:.1f} s</h3><video controls preload="metadata" src="{r["archivo"]}"></video><p><a download href="{r["archivo"]}">Descargar {title.lower()}</a></p></div>'
 page+='</div></section>'
page+='''<section><h2>Revisión fotograma a fotograma</h2><select id="clip"></select><p id="counter"></p><img id="frame" alt="Fotograma seleccionado"><input id="range" type="range" min="0" value="0"><button id="prev">← Anterior</button><button id="next">Siguiente →</button></section><p><a href="DOCUMENTACION.md">Guion y documentación</a></p><script>const records=DATA;const select=document.querySelector('#clip'),range=document.querySelector('#range');for(const [i,r]of records.entries()){let o=document.createElement('option');o.value=i;o.textContent=r.institucion+' · '+r.tipo;select.append(o)}function show(){const r=records[select.value||0],n=Number(range.value);document.querySelector('#frame').src='fotogramas/'+r.id+'-'+r.tipo+'/frame-'+String(n+1).padStart(5,'0')+'.jpg';document.querySelector('#counter').textContent='Fotograma '+(n+1)+' de '+r.frames+' · '+(n/30).toFixed(3)+' s'}select.onchange=()=>{range.max=records[select.value].frames-1;range.value=0;show()};range.oninput=show;document.querySelector('#prev').onclick=()=>{range.value=Math.max(0,Number(range.value)-1);show()};document.querySelector('#next').onclick=()=>{range.value=Math.min(Number(range.max),Number(range.value)+1);show()};select.onchange();</script></html>'''
page=page.replace('const records=DATA;','const records='+json.dumps(records,ensure_ascii=False)+';')
(OUT/'index.html').write_text(page,encoding='utf-8')
(OUT/'DOCUMENTACION.md').write_text((BASE/'README.md').read_text(encoding='utf-8'),encoding='utf-8')
package=OUT/'SEIS-PIEZAS-EDUCATIVAS.zip'
with zipfile.ZipFile(package,'w',zipfile.ZIP_DEFLATED,compresslevel=3) as z:
 for p in OUT.rglob('*'):
  if p.is_file() and p!=package:z.write(p,p.relative_to(OUT))
with zipfile.ZipFile(package) as z:
 assert z.testzip() is None
 assert sum(n.endswith('.mp4') for n in z.namelist())==6
print('Verificados',sum(r['frames'] for r in records),'fotogramas. Paquete con seis MP4.',flush=True)
