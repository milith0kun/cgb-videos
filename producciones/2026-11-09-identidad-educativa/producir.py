"""Seis piezas educativas nuevas: identidad, bienvenida y agradecimiento sin venta."""
from pathlib import Path
import argparse,hashlib,html,json,math,re,shutil,subprocess,sys
import numpy as np
from scipy.io import wavfile

ROOT=Path(__file__).resolve().parents[2];BASE=Path(__file__).resolve().parent
OUT=ROOT/'entregas/2026-11-09-identidad-educativa';OUT.mkdir(exist_ok=True)
sys.path.insert(0,str(ROOT/'herramientas'));import voz
sys.path.insert(0,str(ROOT/'kits/explicativos/musica'));import biblioteca
BRANDS=[dict(id='ciip',name='CIIP LATAM',spoken='sip latám',logo='ciip/ciip-horizontal-navy.png'),
 dict(id='geomina',name='GEOMINA LATAM',spoken='Geo mina latám',logo='geomina/geomina-horizontal-color.png'),
 dict(id='biomedic',name='BIOMEDIC LEARNING',spoken='Biomédic Lérning',logo='biomedic/biomedic-horizontal-color.png')]

def run(args,cwd=None):
 r=subprocess.run([str(x) for x in args],cwd=cwd,capture_output=True)
 if r.returncode:raise RuntimeError(r.stderr.decode(errors='replace')[-3500:]+r.stdout.decode(errors='replace')[-1000:])
 return r

def normalize(src,dst,target,extra=''):
 filt=f'loudnorm=I={target}:TP=-3:LRA=11'
 measured=run(['ffmpeg','-hide_banner','-i',src,'-vn','-af',extra+filt+':print_format=json','-f','null','-'])
 m=json.loads(re.findall(r'\{[^{}]*"input_i"[^{}]*\}',measured.stderr.decode(errors='replace'))[-1])
 filt+=f":measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
 run(['ffmpeg','-v','error','-y','-i',src,'-vn','-af',extra+filt,'-ar','48000','-ac','2',dst])
 return m

def prepare():
 voz.cargar_env();records=[]
 for b in BRANDS:
  for kind in ['entrada','salida']:
   key=b['id']+'-'+kind;p=ROOT/'videos'/('2026-11-09-educativo-'+key);assets=p/'assets';assets.mkdir(parents=True,exist_ok=True)
   text=('Te damos la bienvenida a '+b['name']+'. Aprendamos para aplicar.' if kind=='entrada' else 'Gracias por aprender con '+b['name']+'. Hasta pronto.')
   if b['id']=='ciip' and kind=='entrada':text=text.replace('Aprendamos para aplicar.','Aprendamos juntos.')
   spoken=text.replace(b['name'],b['spoken'])
   if b['id']=='biomedic' and kind=='salida':spoken=spoken.replace('Biomédic Lérning','Bio médic lérning')
   wav=assets/'voz.wav';wordsfile=assets/'nova.json'
   if not wav.exists():voz.deepgram_tts(spoken,'aura-2-gloria-es',wav)
   if not wordsfile.exists():wordsfile.write_text(json.dumps(voz.deepgram_stt(wav),ensure_ascii=False,indent=2),encoding='utf-8')
   words=json.loads(wordsfile.read_text(encoding='utf-8'));assert words
   trim=max(0,words[0]['start']-.08);end=words[-1]['end']+.18;start=.25
   anchor=start+next(w['start'] for w in words if voz.norm(w['text'])==('aprendamos' if kind=='entrada' else 'gracias'))-trim
   sub_at=(start+next(w['start'] for w in words if voz.norm(w['text'])=='hasta')-trim if kind=='salida' else anchor+.2)
   duration=math.ceil(max(5,start+end-trim+.85,anchor+2)*30)/30
   print(key,' '.join(w['text'] for w in words),'duración',duration,flush=True)
   shutil.copyfile(ROOT/'marca/logos'/b['logo'],assets/'logo.png');shutil.copyfile(ROOT/'marca/logos/cgb/cgb-horizontal-blanco.png',assets/'cgb.png')
   for name in ['font.ttf','gsap.js']:shutil.copyfile(ROOT/'videos/2026-11-08-final-ciip-intro/assets'/name,assets/name)
   license_text=(ROOT/'marca/fuentes/OFL.txt').read_text(encoding='utf-8')
   (assets/'OFL.txt').write_text('\n'.join(line.rstrip() for line in license_text.splitlines())+'\n',encoding='utf-8')
   (p/'voz.txt').write_text(text+'\n',encoding='utf-8')
   config=dict(id=b['id'],name=b['name'],kind=kind,duration=duration,anchor=anchor,subAt=sub_at,voiceStart=start,trimStart=trim,trimEnd=end,
               voz='aura-2-gloria-es',texto=text,hablado=spoken,project=str(p.relative_to(ROOT)))
   template=(BASE/'escena.html').read_text(encoding='utf-8')
   title='Aprendamos para aplicar.' if kind=='entrada' else 'Gracias por aprender.'
   if b['id']=='ciip' and kind=='entrada':title='Aprendamos juntos.'
   page=template.replace('DURATION',str(duration)).replace('BRAND',b['id']).replace('INSTITUTION',html.escape(b['name'])).replace('HEADLINE',title).replace('SUBLINE','' if kind=='entrada' else 'Hasta pronto.').replace('CONFIG',json.dumps(config,ensure_ascii=False))
   (p/'index.html').write_text(page,encoding='utf-8');(p/'brief.json').write_text(json.dumps(config,ensure_ascii=False,indent=2),encoding='utf-8')
   records.append(config)
 (BASE/'plan.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf-8')

def render(only=None):
 for r in json.loads((BASE/'plan.json').read_text(encoding='utf-8')):
  if only and r['id']!=only:continue
  p=ROOT/r['project'];assets=p/'assets';cache=p/'renders';cache.mkdir(exist_ok=True);raw=cache/'visual.mp4';d=r['duration']
  if not raw.exists():
   print('Revisión y render:',r['id'],r['kind'],flush=True)
   checked=run(['node',ROOT/'node_modules/hyperframes/dist/cli.js','check','--json'],p)
   (p/'revision-check.json').write_bytes(checked.stdout)
   run(['node',ROOT/'node_modules/hyperframes/dist/cli.js','render','-o',raw,'--quality','delivery'],p)
  normalize(assets/'voz.wav',cache/'voz-nivelada.wav',-18)
  music=assets/'piano.wav'
  if not music.exists():run([sys.executable,ROOT/'kits/explicativos/musica/biblioteca.py','pista','piano-2',d,music])
  normalize(music,cache/'fondo.wav',-40,'highpass=f=100,lowpass=f=6500,')
  fx=assets/'gesto.wav'
  if not fx.exists():
   swish=biblioteca.sfx_audio('swoosh-texto-1').astype(float)
   if swish.ndim>1:swish=swish.mean(axis=1)
   swish=swish/max(np.max(np.abs(swish)),1e-6)*.02
   peak=np.argmax(np.abs(swish))/48000
   sound=np.zeros(round(d*48000));off=round(max(0,r['anchor']+1/30-peak)*48000);n=min(len(swish),len(sound)-off)
   sound[off:off+n]=swish[:n];wavfile.write(fx,48000,sound.astype(np.float32))
  # El efecto es deliberadamente tenue; sin normalizar un golpe breve hasta hacerlo protagonista.
  filt=(f"[0:a]atrim=start={r['trimStart']}:end={r['trimEnd']},asetpts=PTS-STARTPTS,adelay=250:all=1,apad=whole_dur={d},atrim=duration={d},asetpts=N/SR/TB[v];"
        f"[1:a]atrim=duration={d},asetpts=N/SR/TB,afade=t=in:d=0.3,afade=t=out:st={d-.8}:d=0.8[m];"
        f"[2:a]atrim=duration={d},asetpts=N/SR/TB,lowpass=f=4500,volume=0.6[f];"
        '[v][m][f]amix=inputs=3:normalize=0:duration=longest,aresample=48000,asetpts=N/SR/TB[a]')
  run(['ffmpeg','-v','error','-y','-i',cache/'voz-nivelada.wav','-i',cache/'fondo.wav','-i',fx,'-filter_complex',filt,'-map','[a]','-t',d,'-ar','48000','-ac','2',cache/'mezcla.wav'])
  mixed=cache/'mezcla.mp4'
  run(['ffmpeg','-v','error','-y','-i',raw,'-i',cache/'mezcla.wav','-map','0:v','-map','1:a','-c:v','libx264','-crf','18','-preset','fast','-profile:v','baseline','-level:v','4.0','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-movflags','+faststart',mixed])
  name=r['name'].replace(' ','-')+'-'+r['kind'].upper()+'-EDUCATIVA.mp4'
  done=run([sys.executable,ROOT/'herramientas/master.py',mixed,OUT/name])
  (p/'REVIEW-AUDIO.txt').write_bytes(done.stdout)
  print('Exportado:',name,flush=True)

if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('step',choices=['preparar','render']);parser.add_argument('--marca',choices=['ciip','geomina','biomedic']);a=parser.parse_args()
 if a.step=='preparar':prepare()
 else:render(a.marca)
