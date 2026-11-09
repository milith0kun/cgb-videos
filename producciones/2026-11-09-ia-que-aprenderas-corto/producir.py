"""Versión de ~60s: voz real recortada, bloque nuevo de ~15,7s y original conservado."""
from pathlib import Path
import argparse,hashlib,html,json,math,re,shutil,subprocess,sys
import numpy as np
from PIL import Image,ImageDraw

ROOT=Path(__file__).resolve().parents[2];BASE=Path(__file__).resolve().parent
OLD=ROOT/'videos/2026-11-07-ia-voz-real-blanco-v2'
P=ROOT/'videos/2026-11-09-ia-que-aprenderas-corto';OUT=ROOT/'entregas/2026-11-09-ia-que-aprenderas-corto'
OUT.mkdir(exist_ok=True);CUTS=[(7.36,21.15),(21.67,24.42)];SPEED=1.08
sys.path.insert(0,str(ROOT/'herramientas'));import voz

def run(args,cwd=None):
 r=subprocess.run([str(a) for a in args],cwd=cwd,capture_output=True)
 if r.returncode:raise RuntimeError(r.stderr.decode(errors='replace')[-4000:]+r.stdout.decode(errors='replace')[-1000:])
 return r

def probe(p):return json.loads(run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',p]).stdout)

def norm(src,dst,target):
 f=f'loudnorm=I={target}:TP=-2:LRA=9';result=run(['ffmpeg','-hide_banner','-i',src,'-af',f+':print_format=json','-f','null','-'])
 m=json.loads(re.findall(r'\{[^{}]*"input_i"[^{}]*\}',result.stderr.decode(errors='replace'))[-1])
 f+=f":measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
 run(['ffmpeg','-v','error','-y','-i',src,'-af',f,'-ar','48000','-ac','2',dst])

def prepare():
 assets=P/'assets';assets.mkdir(parents=True,exist_ok=True);(P/'compositions').mkdir(exist_ok=True)
 for folder,names in [('fotos',['automatizacion-realista.png','automatizacion-profesional.png','aplicacion-realista.png','nube-realista.png']),('fonts',['Montserrat-Variable.ttf']),('vendor',['gsap.min.js']),('marca',['cgb-navy.png'])]:
  (assets/folder).mkdir(exist_ok=True)
  for name in names:shutil.copyfile(OLD/'assets'/folder/name,assets/folder/name)
 license_text=(ROOT/'marca/fuentes/OFL.txt').read_text(encoding='utf-8')
 (assets/'fonts/OFL.txt').write_text('\n'.join(line.rstrip() for line in license_text.splitlines())+'\n',encoding='utf-8')
 vendor=(assets/'vendor/gsap.min.js').read_text(encoding='utf-8')
 (assets/'vendor/gsap.min.js').write_text('\n'.join(line.rstrip() for line in vendor.splitlines()).rstrip()+'\n',encoding='utf-8')
 (assets/'fuente').mkdir(exist_ok=True);shutil.copyfile(OLD/'assets/voz.mp3',assets/'fuente/voz-real-completa.mp3')
 words=json.loads((OLD/'assets/transcript.json').read_text(encoding='utf-8'));new=[];offset=0
 for start,end in CUTS:
  for w in words:
   if start<=w['start']<end:
    new.append(dict(text=w['text'],start=(offset+w['start']-start)/SPEED,end=(offset+min(w['end'],end)-start)/SPEED))
  offset+=end-start
 audio_duration=offset/SPEED;duration=math.ceil((audio_duration+.4)*30)/30
 # Cortes en valles del audio real, atempo conserva el tono. No se genera TTS.
 filt=[]
 for i,(start,end) in enumerate(CUTS):
  d=end-start
  filt.append(f'[0:a]atrim=start={start}:end={end},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={d-.018}:d=0.018[a{i}]')
 filt.append(f'[a0][a1]concat=n=2:v=0:a=1,atempo={SPEED},apad=whole_dur={duration},atrim=duration={duration},asetpts=N/SR/TB[out]')
 run(['ffmpeg','-v','error','-y','-i',assets/'fuente/voz-real-completa.mp3','-filter_complex',';'.join(filt),'-map','[out]','-ar','48000','-ac','2',assets/'voz-cortada.wav'])
 norm(assets/'voz-cortada.wav',assets/'voz.wav',-18)
 run(['ffmpeg','-v','error','-y','-i',assets/'voz.wav','-c:a','libmp3lame','-b:a','192k',assets/'voz.mp3'])
 run([sys.executable,ROOT/'kits/explicativos/musica/biblioteca.py','pista','piano-2',duration,assets/'piano.wav'])
 norm(assets/'piano.wav',assets/'musica.wav',-40)
 run(['ffmpeg','-v','error','-y','-i',assets/'voz.wav','-i',assets/'musica.wav','-filter_complex',
      f'[1:a]afade=t=in:d=0.12,afade=t=out:st={duration-.4}:d=0.4[m];[0:a][m]amix=inputs=2:normalize=0:duration=first[a]',
      '-map','[a]','-ar','48000','-ac','2',assets/'audio-mezclado.wav'])
 (assets/'transcript.json').write_text(json.dumps(new,ensure_ascii=False,indent=2),encoding='utf-8')
 def word(t):return next(w['start'] for w in new if voz.norm(w['text'])==t)
 scenes=[dict(id='automatizacion',start=0,end=(13.06-7.36)/SPEED),dict(id='soluciones',start=(13.06-7.36)/SPEED,end=word('desplegar')),dict(id='proyecto',start=word('desplegar'),end=duration)]
 (P/'timeline.json').write_text(json.dumps(dict(duration=duration,audio=audio_duration,speed=SPEED,cuts=CUTS,scenes=scenes),ensure_ascii=False,indent=2),encoding='utf-8')
 css="""*{margin:0;box-sizing:border-box}#root{position:absolute;inset:0;overflow:hidden;background:white;color:#092a60;font-family:Montserrat}.heading{position:absolute;left:88px;right:88px;top:350px;font-size:87px;line-height:1.06;letter-spacing:-3px;font-weight:850}.accent{color:#146287}.hero{position:absolute;left:80px;top:650px;width:920px;height:565px;object-fit:contain}.labels{position:absolute;left:88px;top:572px;display:flex;gap:25px;color:#146287;font-size:30px;font-weight:750}.caption{position:absolute;left:50%;top:1250px;transform:translateX(-50%);max-width:920px;width:max-content;padding:13px 20px;border-radius:9px;background:#092a60;color:white;font-size:49px;font-weight:800;white-space:nowrap}.head-stack{position:absolute;inset:0}.rule{position:absolute;left:88px;top:611px;width:90px;height:4px;background:#146287}"""
 flat=[];timelines=[]
 for s in scenes:
  start=s['start'];d=s['end']-start;ident=s['id']
  if ident=='automatizacion':
   body='<h2 id="h1" class="heading">Automatiza<br><span class="accent">tareas.</span></h2><h2 id="h2" class="heading">Agentes de IA<br><span class="accent">y datos.</span></h2><img id="im1" class="hero" src="assets/fotos/automatizacion-realista.png"><img id="im2" class="hero" src="assets/fotos/automatizacion-profesional.png">'
   at=word('desarrolla')-start
   motion=f"tl.set(['#h2','#im2'],{{opacity:0}},0);tl.to(['#h1','#im1'],{{opacity:0,duration:.16}},{at});tl.to(['#h2','#im2'],{{opacity:1,duration:.22}},{at});tl.fromTo('#im1',{{y:18}},{{y:0,duration:.35,ease:'power3.out'}},0);"
  elif ident=='soluciones':
   body='<h2 class="heading">Crea soluciones<br><span class="accent">digitales.</span></h2><div class="labels"><span>Web</span><span id="rpa">RPA</span><span id="power">Power Platform</span></div><img id="im1" class="hero" src="assets/fotos/aplicacion-realista.png">'
   motion=f"tl.fromTo('#im1',{{y:18,opacity:.7}},{{y:0,opacity:1,duration:.32,ease:'power3.out'}},0);tl.fromTo('#rpa',{{opacity:0}},{{opacity:1,duration:.18}},{word('rpa')-start});tl.fromTo('#power',{{opacity:0}},{{opacity:1,duration:.18}},{word('power')-start});"
  else:
   body='<h2 id="h1" class="heading">Despliega tus<br><span class="accent">soluciones.</span></h2><h2 id="h2" class="heading">Un proyecto<br><span class="accent">final.</span></h2><img id="im1" class="hero" src="assets/fotos/nube-realista.png"><img id="im2" class="hero" src="assets/fotos/aplicacion-realista.png">'
   at=word('aplica')-start
   motion=f"tl.set(['#h2','#im2'],{{opacity:0}},0);tl.to(['#h1','#im1'],{{opacity:0,duration:.16}},{at});tl.to(['#h2','#im2'],{{opacity:1,duration:.22}},{at});tl.fromTo('#im1',{{y:18}},{{y:0,duration:.32,ease:'power3.out'}},0);"
  ws=[w for w in new if start-.01<=w['start']<s['end']-.01];packs=[];pack=[]
  for w in ws:
   pack.append(w)
   if len(pack)==3 or re.search('[.,?!]$',w['text']):packs.append(pack);pack=[]
  if pack:packs.append(pack)
  for i,group in enumerate(packs):
   text=html.escape(' '.join(w['text'] for w in group));a=max(0,group[0]['start']-start);end=min(d,group[-1]['end']-start)
   body+=f'<p id="cap{i}" class="caption" style="opacity:0">{text}</p>'
   motion+=f"tl.set('#cap{i}',{{opacity:1}},{a});tl.set('#cap{i}',{{opacity:0}},{max(a+.1,end)});"
  body=body.replace('id="h2"','id="h2" style="opacity:0"').replace('id="im2"','id="im2" style="opacity:0"')
  motion=motion.replace("tl.set(['#h2','#im2'],{opacity:0},0);",'')
  body=body.replace('id="','id="'+ident+'-').replace('class="hero" src=','class="hero" alt="Ilustración conceptual de software y automatización" src=')
  motion=re.sub(r'#([A-Za-z][\w-]*)',lambda m:'#'+ident+'-'+m[1],motion)
  flat.append(f'<div id="{ident}" class="clip section" data-start="{start}" data-duration="{d}" data-track-index="1">{body}<div class="rule" data-layout-ignore></div></div>')
  local='tl_'+ident
  timelines.append(f'const {local}=gsap.timeline();'+motion.replace('tl.',local+'.')+f'main.add({local},{start});')
  old=P/'compositions'/(ident+'.html')
  if old.exists():old.unlink()
 hosts=''.join(flat);motion=''.join(timelines)
 page=f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><style>@font-face{{font-family:Montserrat;src:url('assets/fonts/Montserrat-Variable.ttf');font-weight:100 900}}{css}html,body{{width:1080px;height:1920px;overflow:hidden;background:white}}#root,.clip{{position:absolute;inset:0}}.section{{background:white}}.context{{position:absolute;left:88px;top:210px;font:750 30px Montserrat;letter-spacing:1px;color:#146287;z-index:20}}.brand{{position:absolute;right:88px;top:169px;width:300px;height:126px;object-fit:contain;z-index:20}}</style><script src="assets/vendor/gsap.min.js"></script></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="{duration}" data-width="1080" data-height="1920">{hosts}<p class="context">¿QUÉ APRENDERÁS?</p><img class="brand" src="assets/marca/cgb-navy.png" alt="CGB Academy"><audio id="voz-real" src="assets/audio-mezclado.wav" data-start="0" data-duration="{duration}" data-track-index="3"></audio></div><script>const main=gsap.timeline({{paused:true}});{motion}window.__timelines=window.__timelines||{{}};window.__timelines["main"]=main;</script></body></html>'''
 (P/'index.html').write_text(page,encoding='utf-8')
 (P/'brief.json').write_text(json.dumps(dict(estado='listo',objetivo='Condensar temario sin perder puntos; original intacto',voz='Grabación real del usuario, 1.08x sin cambiar tono',duration=duration),ensure_ascii=False,indent=2),encoding='utf-8')
 print('Bloque preparado:',duration,'s. Total previsto:',44.266667-1/30+duration,flush=True)

def render():
 cache=P/'renders';cache.mkdir(exist_ok=True)
 checked=run(['node',ROOT/'node_modules/hyperframes/dist/cli.js','check','--json'],P)
 (P/'revision-check.json').write_bytes(checked.stdout)
 run(['node',ROOT/'node_modules/hyperframes/dist/cli.js','render','-o',cache/'bloque.mp4','--quality','delivery'],P)
 first=run(['ffmpeg','-v','error','-i',cache/'bloque.mp4','-frames:v','1','-vf','scale=270:480','-pix_fmt','rgb24','-f','rawvideo','-']).stdout
 pixels=np.frombuffer(first,np.uint8).reshape(480,270,3)
 assert np.count_nonzero(pixels[:30,:135].max(axis=2)<235)<5,'Se detectó contenido fuera del encuadre previsto: revisar estilos exportados'

def join():
 t=json.loads((P/'timeline.json').read_text(encoding='utf-8'));d=t['duration']
 src=ROOT/'videos/2026-11-07-ia-que-aprenderas/assets/fuente/presentadora.mp4';raw=P/'renders/bloque.mp4';tmp=P/'renders/integrado-pre-master.mp4'
 filt=f'''[0:v]split=2[v0][v2];[v0]trim=start={1/30}:end=39.6,setpts=PTS-STARTPTS,setsar=1[vfirst];[v2]trim=start=39.6:end=44.266667,setpts=PTS-STARTPTS,setsar=1[vlast];[1:v]trim=duration={d},setpts=PTS-STARTPTS,setsar=1[vblock];[0:a]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-16:TP=-2:LRA=8,asplit=2[a0][a2];[a0]atrim=start={1/30}:end=39.6,asetpts=PTS-STARTPTS,afade=t=out:st={39.6-1/30-.05}:d=0.05[afirst];[a2]atrim=start=39.6:end=44.266667,asetpts=PTS-STARTPTS,afade=t=in:d=0.05[alast];[2:a]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-16:TP=-2:LRA=8,atrim=duration={d},asetpts=PTS-STARTPTS,afade=t=in:d=0.025,afade=t=out:st={d-.1}:d=0.1[ablock];[vfirst][afirst][vblock][ablock][vlast][alast]concat=n=3:v=1:a=1[v][a]'''
 run(['ffmpeg','-v','error','-y','-i',src,'-i',raw,'-i',P/'assets/audio-mezclado.wav','-filter_complex',filt,'-map','[v]','-map','[a]',
      '-c:v','libx264','-crf','19','-preset','fast','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-movflags','+faststart',tmp])
 run([sys.executable,ROOT/'herramientas/master.py',tmp,OUT/'VIDEO-COMPLETO-60S.mp4'])
 print('Duración final:',probe(OUT/'VIDEO-COMPLETO-60S.mp4')['format']['duration'],flush=True)

if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('step',choices=['preparar','render','unir']);a=parser.parse_args()
 {'preparar':prepare,'render':render,'unir':join}[a.step]()
