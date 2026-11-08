"""Revisión del MP4 final, visor fotograma a fotograma y paquete portable."""
from pathlib import Path
import hashlib,json,re,subprocess,sys,zipfile
import numpy as np
from PIL import Image,ImageDraw

ROOT=Path(__file__).resolve().parents[2]
BASE=Path(__file__).resolve().parent
OUT=ROOT/'entregas/2026-11-08-identidad-premium'
sys.path.insert(0,str(ROOT/'herramientas'))
import voz
voz.cargar_env()

def run(args):
 return subprocess.run([str(x) for x in args],check=True,capture_output=True)

records=[];review=[]
previous=json.loads((OUT/'revision.json').read_text(encoding='utf-8')) if (OUT/'revision.json').exists() else []
previous={(r['id'],r['tipo']):r['sha256'] for r in previous}
for r in json.loads((BASE/'plan.json').read_text(encoding='utf-8')):
 key=r['id']+'-'+r['kind'];p=OUT/(key+'.mp4')
 raw=run(['ffmpeg','-v','error','-i',p,'-vf','scale=96:54','-pix_fmt','rgb24','-f','rawvideo','-']).stdout
 frames=np.frombuffer(raw,np.uint8).reshape(-1,54,96,3)
 black=np.where(frames.max(axis=(1,2,3))<10)[0].tolist()
 assert not black,(key,black)
 assert abs(len(frames)/30-r['duration'])<.08,key
 directory=OUT/'fotogramas'/key;directory.mkdir(parents=True,exist_ok=True)
 run(['ffmpeg','-v','error','-y','-i',p,'-vf','scale=640:360','-fps_mode','passthrough','-q:v','3',directory/'frame-%05d.jpg'])
 assert len(list(directory.glob('frame-*.jpg')))==len(frames)
 sheet=OUT/'hojas'/key;sheet.mkdir(parents=True,exist_ok=True)
 run(['ffmpeg','-v','error','-y','-i',p,'-vf','scale=192:108,tile=10x10','-fps_mode','vfr','-q:v','3',sheet/'hoja-%02d.jpg'])
 # Transcribir el audio final, no solamente el WAV antes de la mezcla.
 transcript=OUT/(key+'.nova.json')
 digest=hashlib.sha256(p.read_bytes()).hexdigest()
 if not transcript.exists() or previous.get((r['id'],r['kind']))!=digest:
  temp=OUT/(key+'-qa.wav')
  run(['ffmpeg','-v','error','-y','-i',p,'-vn',temp])
  words=voz.deepgram_stt(temp);temp.unlink()
  transcript.write_text(json.dumps(words,ensure_ascii=False,indent=2),encoding='utf-8')
 words=json.loads(transcript.read_text(encoding='utf-8'))
 assert words and words[-1]['end']<r['duration']-.2
 measurement=run(['ffmpeg','-hide_banner','-i',p,'-vn','-af',
  'loudnorm=I=-14:TP=-1:LRA=11:print_format=json','-f','null','-']).stderr.decode(errors='replace')
 loudness=json.loads(re.findall(r'\{[^{}]*"input_i"[^{}]*\}',measurement)[-1])
 assert float(loudness['input_tp'])<=-.7,(key,loudness['input_tp'])
 print(key,':',' '.join(w['text'] for w in words),flush=True)
 records.append(dict(institucion=r['name'],id=r['id'],tipo=r['kind'],fps='30/1',frames=len(frames),
                     duracion=r['duration'],black_frames=black,sha256=digest,
                     voz=r['voz'],velocidad=1,transcripcion=words,medicion_audio=loudness))
 row=[]
 for at in [.45,1.4,3,r['duration']-.1]:
  number=min(len(frames),round(at*30)+1)
  im=Image.open(directory/f'frame-{number:05d}.jpg').resize((480,270))
  tile=Image.new('RGB',(480,298),'#092a60');tile.paste(im,(0,28))
  ImageDraw.Draw(tile).text((10,8),f'{key} | {at:.2f} s',fill='white')
  row.append(tile)
 review.append(row)
poster=Image.new('RGB',(1920,298*len(review)))
for y,row in enumerate(review):
 for x,tile in enumerate(row):poster.paste(tile,(x*480,y*298))
poster.save(OUT/'revision-visual.jpg',quality=91)
(OUT/'revision.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf-8')
page=(ROOT/'producciones/2026-11-08-intros-cierres/galeria-template.html').read_text(encoding='utf-8')
page=page.replace('const records=DATA;','const records='+json.dumps(records,ensure_ascii=False)+';')
page=page.replace('-entrada-y-cierre.mp4','-muestra.mp4')
page=re.sub(r' · <a href="originales/[^\"]+">Original</a>','',page)
page=page.replace('Elige un original o una pieza nueva.','Elige una entrada o un cierre de esta versión.')
page=page.replace('Intros y cierres</h1>','Identidad audiovisual · versión 3</h1>')
page=page.replace('Tres conjuntos de marca: entradas mejoradas y cierres independientes, con sonido propio.',
 'Tres conjuntos nuevos: locución continua, música de piano, transiciones suaves y firma de CGB Academy.')
(OUT/'index.html').write_text(page,encoding='utf-8')
doc=(BASE/'README.md').read_text(encoding='utf-8')
(OUT/'DOCUMENTACION.md').write_text(doc,encoding='utf-8')
package=OUT/'identidad-premium.zip'
with zipfile.ZipFile(package,'w',zipfile.ZIP_DEFLATED,compresslevel=3) as z:
 for p in OUT.rglob('*'):
  if p.is_file() and p!=package:z.write(p,p.relative_to(OUT))
with zipfile.ZipFile(package) as z:assert z.testzip() is None
print('Verificados',sum(r['frames'] for r in records),'fotogramas;',round(package.stat().st_size/1024**2,1),'MB de paquete.')
