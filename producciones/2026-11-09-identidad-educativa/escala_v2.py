"""Corregir escala central y firma CGB en seis piezas, sin rehacer su audio."""
from pathlib import Path
import argparse,hashlib,json,shutil,subprocess,zipfile
from PIL import Image,ImageDraw

ROOT=Path(__file__).resolve().parents[2];BASE=Path(__file__).resolve().parent
PREVIOUS=ROOT/'entregas/2026-11-09-identidad-educativa'
OUT=ROOT/'entregas/2026-11-09-identidad-educativa-escala-v2';OUT.mkdir(exist_ok=True)

def run(args,cwd=None):
 r=subprocess.run([str(x) for x in args],cwd=cwd,capture_output=True)
 if r.returncode:raise RuntimeError(r.stderr.decode(errors='replace')[-3000:]+r.stdout.decode(errors='replace')[-1000:])
 return r

def plan():return json.loads((BASE/'plan.json').read_text(encoding='utf-8'))
def project(r):return ROOT/'videos'/('2026-11-09-educativo-escala-v2-'+r['id']+'-'+r['kind'])
def filename(r):return r['name'].replace(' ','-')+'-'+r['kind'].upper()+'-EDUCATIVA.mp4'
def soundhash(path):return hashlib.sha256(run(['ffmpeg','-v','error','-i',path,'-map','0:a:0','-c:a','copy','-f','adts','-']).stdout).hexdigest()

def prepare():
 css=(BASE/'escala-v2.css').read_text(encoding='utf-8')
 for r in plan():
  src=ROOT/r['project'];p=project(r);assets=p/'assets';assets.mkdir(parents=True,exist_ok=True)
  for name in ['logo.png','cgb.png','font.ttf','gsap.js','OFL.txt']:shutil.copyfile(src/'assets'/name,assets/name)
  page=(src/'index.html').read_text(encoding='utf-8').replace('</style>',css+'</style>')
  (p/'index.html').write_text(page,encoding='utf-8')
  (p/'brief.json').write_text(json.dumps(dict(r,project=str(p.relative_to(ROOT)),origen=r['project'],revision='escala-v2',audio=str((PREVIOUS/filename(r)).relative_to(ROOT))),ensure_ascii=False,indent=2),encoding='utf-8')

def render():
 for r in plan():
  p=project(r);cache=p/'renders';cache.mkdir(exist_ok=True);raw=cache/'visual.mp4'
  if not raw.exists():
   print('Revisando y exportando',r['id'],r['kind'],flush=True)
   check=run(['node',ROOT/'node_modules/hyperframes/dist/cli.js','check','--json'],p)
   (p/'revision-check.json').write_bytes(check.stdout)
   run(['node',ROOT/'node_modules/hyperframes/dist/cli.js','render','-o',raw,'--quality','delivery'],p)
  audio=PREVIOUS/filename(r);final=OUT/filename(r)
  run(['ffmpeg','-v','error','-y','-i',raw,'-i',audio,'-map','0:v','-map','1:a','-c:v','libx264','-crf','18','-preset','fast',
       '-profile:v','baseline','-level:v','4.0','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',final])
  assert soundhash(audio)==soundhash(final),'Cambió el audio'
  run(['ffmpeg','-v','error','-i',final,'-f','null','-'])
  print('Exportado, audio idéntico:',filename(r),flush=True)

def review():
 records=[];rows=[]
 for r in plan():
  p=OUT/filename(r);key=r['id']+'-'+r['kind'];frames=OUT/'revision'/key;frames.mkdir(parents=True,exist_ok=True)
  row=[]
  for i,t in enumerate([.1,min(r['anchor']+.7,r['duration']-.1),r['duration']-.1]):
   jpg=frames/(str(i)+'.jpg')
   run(['ffmpeg','-v','error','-y','-ss',t,'-i',p,'-frames:v','1',jpg])
   im=Image.open(jpg);tile=Image.new('RGB',(640,388),'#092a60');tile.paste(im.resize((640,360),Image.Resampling.LANCZOS),(0,28))
   ImageDraw.Draw(tile).text((10,8),key+f' | {t:.2f}s',fill='white');row.append(tile)
   if i==2:im.resize((390,219),Image.Resampling.LANCZOS).save(frames/'pantalla-390.jpg',quality=95)
  rows.append(row)
  info=json.loads(run(['ffprobe','-v','error','-show_streams','-of','json',p]).stdout)
  v=next(s for s in info['streams'] if s['codec_type']=='video');a=next(s for s in info['streams'] if s['codec_type']=='audio')
  assert (v['width'],v['height'],v['pix_fmt'])==(1920,1080,'yuv420p')
  assert v['profile'] in ['Baseline','Constrained Baseline'] and a['channels']==2
  assert abs(float(v['duration'])-r['duration'])<.08
  records.append(dict(id=r['id'],tipo=r['kind'],archivo=filename(r),duracion=v['duration'],audio_identico=True,
                      sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
 poster=Image.new('RGB',(1920,388*6))
 for y,row in enumerate(rows):
  for x,tile in enumerate(row):poster.paste(tile,(x*640,y*388))
 poster.save(OUT/'revision-visual.jpg',quality=94)
 (OUT/'revision.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf-8')
 # Galería adaptada a la ventana, sin deformar ni recortar el video.
 page='''<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Escala corregida · seis piezas educativas</title><style>*{box-sizing:border-box}body{font:18px/1.5 system-ui;color:#092a60;background:#f9fafb;max-width:1200px;margin:25px auto;padding:20px}section{margin:32px 0;padding:22px;background:white;border:1px solid #d8e5ec;border-radius:10px}.grid{display:grid;grid-template-columns:1fr 1fr;gap:25px}video{display:block;width:100%;height:auto;aspect-ratio:16/9;max-height:65vh;object-fit:contain;background:#092a60}a{color:#146287}@media(max-width:650px){.grid{grid-template-columns:1fr}body{padding:12px}section{padding:14px}}</style><h1>Escala corregida</h1><p>Seis piezas educativas: logo central más contenido y firma CGB más visible. Audio conservado.</p>'''
 for ident in ['ciip','geomina','biomedic']:
  items=[r for r in plan() if r['id']==ident];page+='<section><h2>'+items[0]['name']+'</h2><div class="grid">'
  for r in items:
   title='Entrada' if r['kind']=='entrada' else 'Salida';name=filename(r)
   page+=f'<div><h3>{title}</h3><video controls preload="metadata" src="{name}"></video><p><a href="{name}" download>Descargar {title.lower()}</a></p></div>'
  page+='</div></section>'
 (OUT/'index.html').write_text(page+'</html>',encoding='utf-8')
 shutil.copyfile(BASE/'ESCALA-V2.md',OUT/'DOCUMENTACION.md')
 package=OUT/'SEIS-EDUCATIVAS-ESCALA-CORREGIDA.zip'
 with zipfile.ZipFile(package,'w',zipfile.ZIP_DEFLATED,compresslevel=3) as z:
  for p in OUT.rglob('*'):
   if p.is_file() and p!=package:z.write(p,p.relative_to(OUT))
 with zipfile.ZipFile(package) as z:
  assert z.testzip() is None
  assert sum(n.endswith('.mp4') for n in z.namelist())==6
 print('Paquete con seis MP4 verificado.',flush=True)

if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('step',choices=['preparar','render','revisar']);a=parser.parse_args()
 {'preparar':prepare,'render':render,'revisar':review}[a.step]()
