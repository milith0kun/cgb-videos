"""Identidad audiovisual v3: locución continua, música cálida y seis composiciones nuevas."""
from pathlib import Path
import argparse, hashlib, html, json, subprocess, sys, shutil, math
import numpy as np
from PIL import Image

ROOT=Path(__file__).resolve().parents[2]
BASE=Path(__file__).resolve().parent
OUT=ROOT/'entregas/2026-11-08-identidad-premium'
sys.path.insert(0,str(ROOT/'herramientas'))
import voz
sys.path.insert(0,str(ROOT/'kits/explicativos/musica'))
import biblioteca
from scipy.io import wavfile

CONFIG=[
 dict(id='ciip',name='CIIP LATAM',intro='Con sip latám, convierte lo que aprendes en acción.',
      cierre='Da el siguiente paso. Conoce nuestros programas.',
      intro_display=['Conocimiento','que se aplica.'],cierre_display=['Da el','siguiente paso.'],
      mark='ciip/ciip-isotipo-cian.png',white='ciip/ciip-horizontal-blanco.png',vertical='ciip/ciip-vertical-blanco.png'),
 dict(id='geomina',name='GEOMINA LATAM',intro='Con Jeomína latám, impulsa tu siguiente paso profesional.',
      cierre='Tu próximo desafío empieza aquí. Conoce nuestros programas.',
      intro_display=['Tu siguiente','paso profesional.'],cierre_display=['Tu próximo desafío','empieza aquí.'],
      mark='geomina/geomina-isotipo-color.png',white='geomina/geomina-horizontal-blanco.png',vertical='geomina/geomina-vertical-blanco.png'),
 dict(id='biomedic',name='BIOMEDIC LEARNING',intro='Biomédic Lérning. Conocimiento para seguir creciendo.',
      cierre='Aprende hoy y sigue creciendo. Conoce nuestros programas.',
      intro_display=['Conocimiento','para seguir creciendo.'],cierre_display=['Aprende hoy.','Sigue creciendo.'],
      mark='biomedic/biomedic-isotipo-cian.png',white='biomedic/biomedic-horizontal-blanco.png',vertical='biomedic/biomedic-vertical-blanco.png')]

def run(args,cwd=None):
 r=subprocess.run([str(x) for x in args],cwd=cwd,capture_output=True)
 if r.returncode:raise RuntimeError(r.stderr.decode(errors='replace')[-4500:]+r.stdout.decode(errors='replace')[-1500:])
 return r

def probe(path):
 return json.loads(run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',path]).stdout)

def motif(ident):
 if ident=='ciip':
  paths=''.join(f'<path d="M {1070+i*95} 110 L {1450+i*95} 490 L {1070+i*95} 870"/>' for i in range(6))
 elif ident=='geomina':
  paths=''.join(f'<path d="M 1000 {200+i*76} C 1280 {65+i*76},1460 {470+i*30},1960 {140+i*76}"/>' for i in range(9))
 else:
  paths=''.join(f'<path d="M 1110 {260+i*72} C 1350 {70+i*72},1420 {780-i*25},1920 {330+i*53}"/>' for i in range(8))
 return '<svg viewBox="0 0 1920 1080" fill="none" stroke="#4dc4d3" stroke-width="1.5">'+paths+'</svg>'

def prepare():
 voz.cargar_env();OUT.mkdir(exist_ok=True)
 records=[]
 for c in CONFIG:
  for kind in ['intro','cierre']:
   key=c['id']+'-'+kind
   project=ROOT/'videos'/('2026-11-08-premium-'+key)
   assets=project/'assets';assets.mkdir(parents=True,exist_ok=True)
   spoken=c[kind];wav=assets/'voz.wav';wordsfile=assets/'nova.json'
   if not wav.exists():voz.deepgram_tts(spoken,'aura-2-gloria-es',wav)
   if not wordsfile.exists():wordsfile.write_text(json.dumps(voz.deepgram_stt(wav),ensure_ascii=False,indent=2),encoding='utf-8')
   words=json.loads(wordsfile.read_text(encoding='utf-8'))
   if not words:raise RuntimeError('Locución sin palabras: '+key)
   start=.72 if kind=='intro' else .85
   trim=max(0,words[0]['start']-.07)
   end=words[-1]['end']+.2
   duration=math.ceil(max(5.7 if kind=='intro' else 6.4,start+end-trim+1.1)*30)/30
   title_at=start+max(1.05,next((w['start']-trim for w in words if voz.norm(w['text']) in ['convierte','impulsa','conocimiento']),1.1))
   cta_at=start+next((w['start']-trim for w in words if voz.norm(w['text'])=='conoce'),2.5)
   print(key,' '.join(w['text'] for w in words),'dur',duration,flush=True)
   shutil.copyfile(ROOT/'marca/logos'/c['mark'],assets/'isotipo.png')
   shutil.copyfile(ROOT/'marca/logos'/c['white' if kind=='intro' else 'vertical'],assets/'logo.png')
   shutil.copyfile(ROOT/'marca/logos/cgb'/('cgb-horizontal-blanco.png' if kind=='intro' else 'cgb-horizontal-navy.png'),assets/'cgb.png')
   source_assets=ROOT/'videos/2026-11-08-cierre-ciip/assets'
   shutil.copyfile(source_assets/'font.ttf',assets/'font.ttf')
   vendor=(source_assets/'gsap.js').read_text(encoding='utf-8')
   (assets/'gsap.js').write_text('\n'.join(line.rstrip() for line in vendor.splitlines()).rstrip()+'\n',encoding='utf-8')
   rng=np.random.default_rng(27)
   grain=rng.integers(60,200,(256,256),dtype=np.uint8)
   Image.fromarray(grain).save(assets/'grain.png')
   footer='<div id="footer" class="footer"><img src="assets/cgb.png" alt="CGB Academy"><div class="footrule"></div><p>Una institución de CGB Academy</p></div>'
   lines=c['intro_display' if kind=='intro' else 'cierre_display']
   head='<h1 id="title" class="headline">'+''.join('<span class="wordrow"><span class="'+('emphasis' if i else '')+'">'+html.escape(t)+'</span></span>' for i,t in enumerate(lines))+'</h1>'
   decor='<div class="backdrop" data-layout-ignore></div><div id="motif" class="motif" data-layout-ignore>'+motif(c['id'])+'</div><img id="watermark" class="watermark" src="assets/isotipo.png" alt="" data-layout-ignore><div class="grain" data-layout-ignore></div>'
   if kind=='intro':
    content=decor+'<p id="eyebrow" class="eyebrow">APRENDE · APLICA · AVANZA</p>'
   else:
    content='<div class="light" data-layout-ignore></div><div class="panel" data-layout-ignore></div>'+decor+'<p id="eyebrow" class="eyebrow">EL CONOCIMIENTO TE MUEVE</p>'
    content+='<p id="cta" class="cta"><span>Conoce nuestros programas</span><span class="cta-arrow">↗</span></p><p id="sub" class="sub">Escríbenos para más información.</p><div id="panel-line" class="panel-line" data-layout-ignore></div><p id="panel-label" class="panel-label">APRENDE · APLICA · AVANZA</p>'
   content+='<img id="logo" class="logo" src="assets/logo.png" alt="'+c['name']+'">'+head+'<div id="accent" class="accent" data-layout-ignore></div>'+footer+'<div id="sweep" class="sweep" data-layout-ignore></div><div id="sweep-light" class="sweep sweep-light" data-layout-ignore></div>'
   template=(BASE/'escena.html').read_text(encoding='utf-8')
   opts=dict(kind=kind,duration=duration,titleAt=title_at,ctaAt=cta_at)
   page=template.replace('DURATION',str(duration)).replace('CONTENT',content).replace('CONFIG',json.dumps(opts))
   if kind=='cierre':page=page.replace('id="root" data-composition-id','id="root" class="closing" data-composition-id')
   (project/'index.html').write_text(page,encoding='utf-8')
   (project/'voz.txt').write_text(spoken,encoding='utf-8')
   rec=dict(id=c['id'],name=c['name'],kind=kind,project=str(project.relative_to(ROOT)),duration=duration,
            voz='aura-2-gloria-es',spoken=spoken,voiceStart=start,trimStart=trim,trimEnd=end,titleAt=title_at,ctaAt=cta_at)
   (project/'brief.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2),encoding='utf-8')
   records.append(rec)
 (BASE/'plan.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf-8')

def render():
 records=json.loads((BASE/'plan.json').read_text(encoding='utf-8'))
 for r in records:
  project=ROOT/r['project'];assets=project/'assets';renders=project/'renders';renders.mkdir(exist_ok=True)
  key=r['id']+'-'+r['kind'];raw=renders/'visual.mp4'
  if not raw.exists():
   print('Revisando y exportando',key,flush=True)
   run(['node',ROOT/'node_modules/hyperframes/dist/cli.js','check','--json'],project)
   run(['node',ROOT/'node_modules/hyperframes/dist/cli.js','render','-o',raw,'--quality','delivery'],project)
  music=assets/'musica.wav'
  if not music.exists():
   run([sys.executable,ROOT/'kits/explicativos/musica/biblioteca.py','pista','pianoambient-2',r['duration'],music])
  fx=assets/'transicion.wav'
  if not fx.exists():
   swish=biblioteca.sfx_audio('whoosh-medio-2').astype(float)
   if swish.ndim>1:swish=swish.mean(axis=1)
   swish=swish/max(float(np.max(np.abs(swish))),1e-6)*.055
   sound=np.zeros(round(r['duration']*48000))
   offset=round(.16*48000);n=min(len(swish),len(sound)-offset)
   sound[offset:offset+n]=swish[:n]
   wavfile.write(fx,48000,sound.astype(np.float32))
  mixed=renders/'mezcla.mp4';final=OUT/(key+'.mp4');d=r['duration']
  # La voz permanece a su velocidad original. El fondo baja mientras habla.
  filters=(f"[1:a]atrim=start={r['trimStart']}:end={r['trimEnd']},asetpts=PTS-STARTPTS,"
           f"adelay={round(r['voiceStart']*1000)}:all=1,apad,asplit=2[v][side];"
           f"[2:a]afade=t=in:d=0.12,afade=t=out:st={d-.8}:d=0.8,volume=0.3[m];"
           "[m][side]sidechaincompress=threshold=.015:ratio=3:attack=80:release=350[bed];"
           "[v][bed][3:a]amix=inputs=3:normalize=0:duration=longest,alimiter=limit=.9[a]")
  run(['ffmpeg','-v','error','-y','-i',raw,'-i',assets/'voz.wav','-i',music,'-i',fx,'-filter_complex',filters,
       '-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','256k','-t',d,mixed])
  run([sys.executable,ROOT/'herramientas/master.py',mixed,final])
  print('Listo',key,flush=True)
 for c in CONFIG:
  ident=c['id']
  run(['ffmpeg','-v','error','-y','-i',OUT/(ident+'-intro.mp4'),'-i',OUT/(ident+'-cierre.mp4'),
       '-filter_complex','[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]',
       '-map','[v]','-map','[a]','-c:v','libx264','-crf','18','-preset','fast','-c:a','aac','-b:a','256k',
       '-movflags','+faststart',OUT/(ident+'-muestra.mp4')])

if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('step',choices=['preparar','render'])
 args=parser.parse_args()
 if args.step=='preparar':prepare()
 else:render()
