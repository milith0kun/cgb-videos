"""Entrega un único MP4 con sus comprobaciones; usa medios locales guardados."""
from pathlib import Path
import sys,json,re,subprocess,hashlib,shutil
from html.parser import HTMLParser
import numpy as np
root=Path(__file__).resolve().parent.parent.parent
sys.path.insert(0,str(root/'herramientas'))
import master
p=root/'videos/2026-11-07-cyber-wow-premium-v2'
out=root/'entregas/2026-11-07-cyber-wow-premium-v2';out.mkdir(exist_ok=True)
def run(args):return subprocess.run(args,check=True,capture_output=True)
def levels(path):
 r=run(['ffmpeg','-hide_banner','-i',str(path),'-af','loudnorm=I=-14:TP=-1.7:LRA=11:print_format=json','-f','null','-'])
 data=json.loads(re.search(r'\{\s*"input_i"[\s\S]*?\}',r.stderr.decode()).group())
 return {'lufs':float(data['input_i']),'true_peak_dbtp':float(data['input_tp']),'lra':float(data['input_lra'])}
raw=p/'renders'/f'{p.name}.mp4';final=out/'cyber-wow-cgb.mp4'
t=json.loads((p/'timeline.json').read_text(encoding='utf-8'))
# Remix from the actual HTML audio events so audio-only refinements need no image re-encode.
class AudioEvents(HTMLParser):
 def __init__(self):super().__init__();self.events=[]
 def handle_starttag(self,tag,attrs):
  if tag=='audio':self.events.append(dict(attrs))
parser=AudioEvents();parser.feed((p/'index.html').read_text(encoding='utf-8'))
assert parser.events and all(e.get('id') for e in parser.events)
args=['ffmpeg','-v','error','-y','-i',str(raw)];filters=[];mix=[]
for i,event in enumerate(parser.events,1):
 args+=['-i',str(p/event['src'])]
 d=float(event['data-duration']);start=float(event['data-start']);gain=float(event.get('data-volume',1))
 af=[f'atrim=duration={d}', 'asetpts=PTS-STARTPTS', f'volume={gain}']
 if event.get('data-fade-in'):af.append(f"afade=t=in:st=0:d={float(event['data-fade-in'])}")
 if event.get('data-fade-out'):
  fade=float(event['data-fade-out']);af.append(f'afade=t=out:st={max(0,d-fade)}:d={fade}')
 af.append(f'adelay={round(start*1000)}:all=1')
 filters.append(f'[{i}:a]'+','.join(af)+f'[a{i}]');mix.append(f'[a{i}]')
filters.append(''.join(mix)+f'amix=inputs={len(mix)}:normalize=0,apad,atrim=duration={t["duration"]}[mix]')
temp=root/'_tmp/cyber-premium-mezcla.mp4';temp.parent.mkdir(exist_ok=True)
run(args+['-filter_complex',';'.join(filters),'-map','0:v:0','-map','[mix]','-c:v','copy','-c:a','aac','-b:a','320k','-ar','48000',str(temp)])
master.OBJ['TP']=-1.7
sys.argv=['master.py',str(temp),str(final)];master.main()
probe=json.loads(run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(final)]).stdout)
v=next(x for x in probe['streams'] if x['codec_type']=='video');a=next(x for x in probe['streams'] if x['codec_type']=='audio')
assert(v['width'],v['height'],v['r_frame_rate'],v['codec_name'],a['codec_name'])==(1080,1920,'30/1','h264','aac')
duration=float(probe['format']['duration'])
assert abs(duration-t['duration'])<.15
run(['ffmpeg','-v','error','-i',str(final),'-f','null','-'])
rgb=run(['ffmpeg','-v','error','-i',str(final),'-vf','scale=108:192','-pix_fmt','rgb24','-f','rawvideo','-']).stdout
frames=np.frombuffer(rgb,dtype=np.uint8).reshape(-1,192,108,3)
black=np.where(frames.max(axis=(1,2,3))<10)[0].tolist()
flat=np.where(frames.std(axis=(1,2)).max(axis=1)<.8)[0].tolist()
assert not black and not flat
lev=levels(final);assert -15<=lev['lufs']<=-13.5 and lev['true_peak_dbtp']<=-1
record={'duration':duration,'frames':len(frames),'format':'1080×1920 H264/AAC 30fps','black_frames':black,'flat_frames':flat,'audio':lev,'voice':levels(p/'assets/voz.wav'),'music':levels(p/'assets/musica-duck.wav'),'sha256':hashlib.sha256(final.read_bytes()).hexdigest(),'scope':'Un único video Cyber Wow'}
for at,name in [(0,'portada'),(9.6,'skool'),(duration-.2,'cierre')]:
 run(['ffmpeg','-v','error','-y','-ss',str(at),'-i',str(final),'-frames:v','1','-q:v','2',str(out/(name+'.jpg'))])
run(['ffmpeg','-v','error','-y','-i',str(final),'-vf','fps=1/1.5,scale=270:480,tile=4x4','-frames:v','1','-q:v','2',str(out/'revision.jpg')])
allframes=out/'fotogramas';allframes.mkdir(exist_ok=True)
run(['ffmpeg','-v','error','-y','-i',str(final),'-vf','scale=108:192,tile=10x10','-fps_mode','vfr','-q:v','2',str(allframes/'hoja-%02d.jpg')])
for i,s in enumerate(t['scenes'][1:]):
 run(['ffmpeg','-v','error','-y','-ss',str(max(0,s['start']-.13)),'-i',str(final),'-vf','fps=30,scale=216:384,tile=9x1','-frames:v','1','-q:v','2',str(out/f'transicion-{i+1}.jpg')])
(out/'verificacion.json').write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf-8')
shutil.copyfile(p/'guion/voz.txt',out/'guion.txt')
(out/'index.html').write_text('''<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Cyber Wow · CGB Academy</title><style>*{box-sizing:border-box}body{margin:0;padding:30px 18px;background:#061a3f;color:#f9fafb;font:18px/1.5 system-ui}main{max-width:900px;margin:auto}h1{line-height:1.1}span{color:#4dc4d3}video{display:block;width:min(100%,420px);max-height:78vh;margin:25px auto;background:#092a60;border-radius:12px}a{color:#4dc4d3}p{max-width:700px}</style><main><h1>Cyber Wow<br><span>CGB Academy</span></h1><p>Una sola pieza: oferta, formación y comunidad en Skool.</p><video controls playsinline preload="metadata" poster="portada.jpg" src="cyber-wow-cgb.mp4"></video><p><a href="cyber-wow-cgb.mp4" download>Descargar video</a> · <a href="DOCUMENTACION.md">Recursos y revisión</a></p></main></html>''',encoding='utf-8')
print(json.dumps(record,ensure_ascii=False),flush=True)
