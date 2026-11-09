"""Otra colección de seis piezas, editando las animaciones originales del ZIP."""
from pathlib import Path
import hashlib,json,subprocess,sys,zipfile,shutil
import numpy as np
from PIL import Image,ImageDraw
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ROOT=Path(__file__).resolve().parents[2];BASE=Path(__file__).resolve().parent
OUT=ROOT/'entregas/2026-11-09-originales-locutados';OUT.mkdir(exist_ok=True)
ASSETS=BASE/'assets';ASSETS.mkdir(exist_ok=True)
CONFIG=[dict(id='ciip',name='CIIP LATAM',src='CIIP/VIDEO INTRO CIIP.mp4',intro=[5.65,9.35,1.12],cierre=[7.3,9.35,1.25],cta_y=965),
 dict(id='geomina',name='GEOMINA LATAM',src='GEOMINA/VIDEO INTRO GEOMINA.mp4',intro=[.85,3.9,1],cierre=[1.35,3.9,1],cta_y=870),
 dict(id='biomedic',name='BIOMEDIC LEARNING',src='BIOMEDIC/intro bio.mp4',intro=[0,5.2,1],cierre=[2.6,5.2,1.08],cta_y=910)]

def run(args):
 p=subprocess.run([str(a) for a in args],cwd=BASE,capture_output=True)
 if p.returncode:raise RuntimeError(p.stderr.decode(errors='replace')[-3000:])
 return p

def audio_hash(p):
 return hashlib.sha256(run(['ffmpeg','-v','error','-i',p,'-map','0:a:0','-c:a','copy','-f','adts','-']).stdout).hexdigest()

font=ASSETS/'Montserrat-Bold.ttf'
license_text=(ROOT/'marca/fuentes/OFL.txt').read_text(encoding='utf-8')
(ASSETS/'OFL.txt').write_text('\n'.join(line.rstrip() for line in license_text.splitlines())+'\n',encoding='utf-8')
if not font.exists():
 f=TTFont(ROOT/'marca/fuentes/Montserrat-Variable.ttf');instantiateVariableFont(f,{'wght':700},inplace=True);f.save(font)
(ASSETS/'cta.txt').write_text('Conoce nuestros programas',encoding='utf-8')
(ASSETS/'familia.txt').write_text('Una institución de CGB Academy',encoding='utf-8')
shutil.copyfile(ROOT/'marca/logos/biomedic/biomedic-horizontal-color.png',ASSETS/'biomedic.png')
plans=json.loads((ROOT/'producciones/2026-11-08-identidad-premium/plan.json').read_text(encoding='utf-8'))
records=[];tiles=[]
for c in CONFIG:
 for kind in ['intro','cierre']:
  ident=c['id'];r=next(p for p in plans if p['id']==ident and p['kind']==kind)
  label=c['name'].replace(' ','-')+'-'+('ENTRADA' if kind=='intro' else 'CIERRE')+'-ORIGINAL'
  src=ROOT/'producciones/2026-11-08-intros-cierres/originales'/c['src']
  audio=ROOT/'entregas/2026-11-08-identidad-audio-v4'/(ident+'-'+kind+'.mp4')
  start,end,zoom=c[kind];d=r['duration']
  w=round(1920*zoom/2)*2;h=round(1080*zoom/2)*2
  cropy=h-1080 if ident in ['ciip','biomedic'] else (h-1080)//2
  vf=(f'trim=start={start}:end={end},setpts=PTS-STARTPTS,scale=1920:1080,fps=30,setsar=1,'
      f'scale={w}:{h},crop=1920:1080:{(w-1920)//2}:{cropy},'
      f'tpad=stop_mode=clone:stop_duration={d},trim=duration={d}')
  color='white' if ident=='ciip' else '0x146287'
  family_at=2.8 if ident=='biomedic' and kind=='intro' else .7
  vf+=f",drawtext=fontfile=assets/Montserrat-Bold.ttf:textfile=assets/familia.txt:fontsize=28:fontcolor={color}:x=(w-tw)/2:y=86:alpha='min(1,max(0,(t-{family_at})/0.4))'"
  if kind=='cierre':
   at=max(r['ctaAt'],end-start+.05)
   vf+=f",drawtext=fontfile=assets/Montserrat-Bold.ttf:textfile=assets/cta.txt:fontsize=50:fontcolor={color}:x=(w-tw)/2:y={c['cta_y']}:alpha='min(1,max(0,(t-{at})/0.45))'"
  args=['ffmpeg','-v','error','-y','-i',src,'-i',audio]
  if ident=='biomedic' and kind=='intro':
   # Identificación temprana sin recortar las personas del montaje original.
   args+=['-i',ASSETS/'biomedic.png']
   vf+=",drawbox=x=1420:y=65:w=370:h=115:color=white@0.92:t=fill:enable='lt(t,2.5)'"
   args+=['-filter_complex',f'[0:v]{vf}[native];[2:v]scale=330:-1[brand];[native][brand]overlay=x=1440:y=78:enable=\'lt(t,2.5)\'[v]','-map','[v]']
  else:args+=['-vf',vf,'-map','0:v']
  final=OUT/(label+'.mp4')
  run(args+['-map','1:a','-c:v','libx264','-crf','18','-preset','fast','-profile:v','baseline','-level:v','4.0',
            '-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',final])
  assert audio_hash(final)==audio_hash(audio)
  raw=run(['ffmpeg','-v','error','-i',final,'-vf','scale=96:54','-pix_fmt','rgb24','-f','rawvideo','-']).stdout
  decoded=np.frombuffer(raw,np.uint8).reshape(-1,54,96,3)
  assert not np.any(decoded.max(axis=(1,2,3))<10),(ident,kind,'cuadro negro')
  row=[]
  for i,t in enumerate([.7,2.2,d-.1]):
   img=OUT/(label+f'-{i}.jpg')
   run(['ffmpeg','-v','error','-y','-ss',t,'-i',final,'-frames:v','1','-vf','scale=640:360',img])
   tile=Image.new('RGB',(640,388),'#092a60');tile.paste(Image.open(img),(0,28));ImageDraw.Draw(tile).text((10,8),label+f' | {t:.2f} s',fill='white');row.append(tile)
  tiles.append(row)
  records.append(dict(archivo=label+'.mp4',institucion=c['name'],tipo=kind,fuente=c['src'],inicio=start,fin=end,zoom=zoom,
                      duracion=d,frames=len(decoded),audio_identico_v4=True,sha256=hashlib.sha256(final.read_bytes()).hexdigest()))
  print('Exportado y verificado:',label,flush=True)
poster=Image.new('RGB',(1920,388*6))
for y,row in enumerate(tiles):
 for x,im in enumerate(row):poster.paste(im,(640*x,388*y))
poster.save(OUT/'revision-visual.jpg',quality=93)
(OUT/'revision.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf-8')
(BASE/'config.json').write_text(json.dumps(CONFIG,ensure_ascii=False,indent=2),encoding='utf-8')
page='<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Originales con locución</title><style>body{font:18px system-ui;color:#092a60;background:#f9fafb;max-width:1200px;margin:30px auto;padding:20px}.grid{display:grid;grid-template-columns:1fr 1fr;gap:24px}video{width:100%}section{margin:40px 0}a{color:#146287}@media(max-width:650px){.grid{grid-template-columns:1fr}}</style><h1>Otra colección: originales con locución</h1><p>Tres entradas y tres cierres. Conservan la animación y los acabados de los archivos originales.</p>'
for c in CONFIG:
 page+='<section><h2>'+c['name']+'</h2><div class="grid">'
 for rec in [r for r in records if r['institucion']==c['name']]:
  title='Entrada' if rec['tipo']=='intro' else 'Cierre'
  page+=f'<div><h3>{title}</h3><video controls preload="metadata" src="{rec["archivo"]}"></video><p><a href="{rec["archivo"]}" download>Descargar {title.lower()}</a></p></div>'
 page+='</div></section>'
(OUT/'index.html').write_text(page+'</html>',encoding='utf-8')
shutil.copyfile(BASE/'README.md',OUT/'DOCUMENTACION.md')
package=OUT/'SEIS-ORIGINALES-CON-LOCUCION.zip'
with zipfile.ZipFile(package,'w',zipfile.ZIP_DEFLATED,compresslevel=3) as z:
 for p in OUT.iterdir():
  if p.is_file() and p!=package:z.write(p,p.name)
with zipfile.ZipFile(package) as z:
 assert z.testzip() is None
 assert sum(n.endswith('.mp4') for n in z.namelist())==6
print('Paquete completo: seis MP4.',flush=True)
