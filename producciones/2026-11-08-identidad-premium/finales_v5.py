"""Seis piezas finales con marca más legible; conserva el audio aprobado de v4."""
from pathlib import Path
import argparse,hashlib,json,shutil,subprocess,zipfile
from PIL import Image,ImageDraw

ROOT=Path(__file__).resolve().parents[2];BASE=Path(__file__).resolve().parent
OUT=ROOT/'entregas/2026-11-08-seis-piezas-finales';OUT.mkdir(exist_ok=True)
CSS='''
/* V5: tamaño óptico de marca y jerarquía; formato 1920×1080. */
.logo{left:192px;top:170px;width:1200px;height:420px}
.eyebrow{left:192px;top:130px;font-size:24px}
.headline{left:192px;top:655px;font-size:94px;max-width:1480px}
.accent{left:192px;top:615px}
.footer{left:192px;top:934px;gap:24px}
.footer img{width:190px;height:60px}
.footer p{font-size:26px}
.panel{left:1160px;width:760px}
.closing .logo{left:1224px;top:150px;width:600px;height:640px}
.closing .eyebrow{left:192px;top:155px}
.closing .headline{left:192px;top:280px;max-width:860px;font-size:78px;letter-spacing:-2.5px}
.closing .accent{left:192px;top:600px}
.closing .cta{left:192px;top:660px;font-size:38px;gap:24px}
.closing .sub{left:192px;top:744px;font-size:28px}
.closing .footer{left:192px}
.closing .motif{opacity:.13}
.closing .watermark{opacity:.025}
.panel-line{left:1475px;top:844px}
.panel-label{left:1260px;top:885px;width:560px;font-size:23px;letter-spacing:2px}
'''

def run(args,cwd=None):
 p=subprocess.run([str(x) for x in args],cwd=cwd,capture_output=True)
 if p.returncode:raise RuntimeError(p.stderr.decode(errors='replace')[-3000:]+p.stdout.decode(errors='replace')[-1000:])
 return p

def specs():
 return json.loads((BASE/'plan.json').read_text(encoding='utf-8'))

def label(r):
 institution={'ciip':'CIIP-LATAM','geomina':'GEOMINA-LATAM','biomedic':'BIOMEDIC-LEARNING'}[r['id']]
 return institution+'-'+('ENTRADA' if r['kind']=='intro' else 'CIERRE')

def project(r):
 return ROOT/'videos'/('2026-11-08-final-'+r['id']+'-'+r['kind'])

def prepare():
 for r in specs():
  src=ROOT/r['project'];p=project(r);p.mkdir(exist_ok=True)
  shutil.copytree(src/'assets',p/'assets',dirs_exist_ok=True)
  page=(src/'index.html').read_text(encoding='utf-8').replace('</style>',CSS+'</style>')
  (p/'index.html').write_text(page,encoding='utf-8')
  brief=dict(r,version=5,entrega=label(r),origen=r['project'],project=str(p.relative_to(ROOT)),
             audio_referencia='entregas/2026-11-08-identidad-audio-v4/'+r['id']+'-'+r['kind']+'.mp4',
             regenerar='producciones/2026-11-08-identidad-premium/finales_v5.py')
  (p/'brief.json').write_text(json.dumps(brief,ensure_ascii=False,indent=2),encoding='utf-8')
 (BASE/'FINAL-V5-CSS.txt').write_text(CSS,encoding='utf-8')

def render():
 for r in specs():
  p=project(r);cache=p/'renders';cache.mkdir(exist_ok=True)
  raw=cache/'visual.mp4'
  if not raw.exists():
   check=run(['node',ROOT/'node_modules/hyperframes/dist/cli.js','check','--json'],p)
   (p/'revision-check.json').write_bytes(check.stdout)
   run(['node',ROOT/'node_modules/hyperframes/dist/cli.js','render','-o',raw,'--quality','delivery'],p)
  audio=ROOT/'entregas/2026-11-08-identidad-audio-v4'/(r['id']+'-'+r['kind']+'.mp4')
  final=OUT/(label(r)+'.mp4')
  run(['ffmpeg','-v','error','-y','-i',raw,'-i',audio,'-map','0:v','-map','1:a',
       '-c:v','libx264','-crf','18','-preset','fast','-profile:v','baseline','-level:v','4.0',
       '-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',final])
  def soundhash(path):
   return hashlib.sha256(run(['ffmpeg','-v','error','-i',path,'-map','0:a:0','-c:a','copy','-f','adts','-']).stdout).hexdigest()
  assert soundhash(audio)==soundhash(final),'La pista de audio no coincide'
  run(['ffmpeg','-v','error','-i',final,'-f','null','-'])
  print('Exportado y audio idéntico:',label(r),flush=True)

def review():
 records=[];tiles=[]
 for r in specs():
  name=label(r);file=OUT/(name+'.mp4')
  frames=OUT/'revision'/name;frames.mkdir(parents=True,exist_ok=True)
  row=[]
  for i,at in enumerate([1.4,3.2,r['duration']-.1]):
   img=frames/(str(i)+'.jpg')
   run(['ffmpeg','-v','error','-y','-ss',at,'-i',file,'-frames:v','1','-vf','scale=640:360',img])
   tile=Image.new('RGB',(640,390),'#092a60');tile.paste(Image.open(img),(0,30))
   ImageDraw.Draw(tile).text((12,8),name+' · '+str(at)+' s',fill='white');row.append(tile)
  tiles.append(row)
  info=json.loads(run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',file]).stdout)
  v=next(s for s in info['streams'] if s['codec_type']=='video')
  a=next(s for s in info['streams'] if s['codec_type']=='audio')
  assert v['width']==1920 and v['height']==1080 and v['pix_fmt']=='yuv420p'
  assert v['profile'] in ['Baseline','Constrained Baseline']
  assert a['codec_name']=='aac' and a['channels']==2
  records.append(dict(archivo=name+'.mp4',institucion=r['name'],tipo=r['kind'],duracion=info['format']['duration'],
                      ancho=v['width'],alto=v['height'],perfil=v['profile'],audio='AAC estéreo; copia exacta de v4',
                      sha256=hashlib.sha256(file.read_bytes()).hexdigest()))
 poster=Image.new('RGB',(1920,390*6))
 for y,row in enumerate(tiles):
  for x,tile in enumerate(row):poster.paste(tile,(x*640,y*390))
 poster.save(OUT/'revision-visual.jpg',quality=92)
 (OUT/'revision.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf-8')
 page='<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Seis piezas finales</title><style>body{background:#f9fafb;color:#092a60;font:18px system-ui;max-width:1200px;margin:30px auto;padding:20px}video{width:100%}section{margin:40px 0}.grid{display:grid;grid-template-columns:1fr 1fr;gap:24px}a{color:#146287}@media(max-width:650px){.grid{grid-template-columns:1fr}}</style><h1>Tres entradas y tres cierres</h1><p>Logos más visibles, tamaños equilibrados y audio corregido. Seis archivos independientes.</p>'
 for ident in ['ciip','geomina','biomedic']:
  rows=[r for r in specs() if r['id']==ident]
  page+='<section><h2>'+rows[0]['name']+'</h2><div class="grid">'
  for r in rows:
   title='Entrada' if r['kind']=='intro' else 'Cierre';name=label(r)
   page+=f'<div><h3>{title}</h3><video controls preload="metadata" src="{name}.mp4"></video><p><a href="{name}.mp4" download>Descargar {title.lower()}</a></p></div>'
  page+='</div></section>'
 (OUT/'index.html').write_text(page+'</html>',encoding='utf-8')
 shutil.copyfile(BASE/'FINAL-V5.md',OUT/'DOCUMENTACION.md')
 package=OUT/'SEIS-VIDEOS-ENTRADAS-Y-CIERRES.zip'
 with zipfile.ZipFile(package,'w',zipfile.ZIP_DEFLATED,compresslevel=3) as z:
  for p in OUT.iterdir():
   if p.is_file() and p!=package:z.write(p,p.name)
 with zipfile.ZipFile(package) as z:
  assert z.testzip() is None
  assert sum(n.lower().endswith('.mp4') for n in z.namelist())==6
 print('Paquete verificado: exactamente seis MP4.',flush=True)

if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('step',choices=['preparar','render','revisar']);args=parser.parse_args()
 {'preparar':prepare,'render':render,'revisar':review}[args.step]()
