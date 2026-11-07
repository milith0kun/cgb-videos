"""Une la presentadora con el bloque editable antes del CTA original."""
from pathlib import Path
import subprocess,json,sys,hashlib
import numpy as np
root=Path(__file__).resolve().parent.parent.parent
p=root/'videos/2026-11-07-ia-que-aprenderas-v2';out=root/'entregas/2026-11-07-ia-que-aprenderas-v2'
out.mkdir(exist_ok=True);tmp=root/'_tmp/ia-unido-previo-master.mp4'
source=root/'videos/2026-11-07-ia-que-aprenderas/assets/fuente/presentadora.mp4';block=p/'renders/2026-11-07-ia-que-aprenderas-v2-final.mp4'
def run(a):
 r=subprocess.run(a,capture_output=True)
 if r.returncode:raise RuntimeError(r.stderr.decode(errors='replace'))
 return r
def probe(p):return json.loads(run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(p)]).stdout)
candidate=p/'renders/2026-11-07-ia-que-aprenderas-v2-coherente-v2.mp4'
if candidate.exists():block=candidate
b=probe(block);bd=float(next(s for s in b['streams'] if s['codec_type']=='video')['duration'])
cut=39.6;end=44.266667;head=1/30
filters=f'''[0:v]split=2[v0][v2];[v0]trim=start={head}:end={cut},setpts=PTS-STARTPTS,setsar=1[vfirst];[v2]trim=start={cut}:end={end},setpts=PTS-STARTPTS,setsar=1[vlast];[1:v]trim=duration={bd},setpts=PTS-STARTPTS,setsar=1[vblock];[0:a]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-16:TP=-2:LRA=8,asplit=2[a0][a2];[a0]atrim=start={head}:end={cut},asetpts=PTS-STARTPTS,afade=t=out:st={cut-head-.06}:d=0.06[afirst];[a2]atrim=start={cut}:end={end},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.06[alast];[1:a]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-16:TP=-2:LRA=8,apad,atrim=duration={bd},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.06,afade=t=out:st={bd-.1}:d=0.1[ablock];[vfirst][afirst][vblock][ablock][vlast][alast]concat=n=3:v=1:a=1[v][a]'''
run(['ffmpeg','-v','error','-y','-i',str(source),'-i',str(block),'-filter_complex',filters,'-map','[v]','-map','[a]','-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart',str(tmp)])
sys.path.insert(0,str(root/'herramientas'));import master
final=out/'video-integrado-voz-ia-provisional.mp4';master.OBJ['TP']=-1.7;sys.argv=['master.py',str(tmp),str(final)];master.main()
info=probe(final);v=next(s for s in info['streams']if s['codec_type']=='video');dur=float(info['format']['duration'])
assert(v['width'],v['height'],v['r_frame_rate'])==(1080,1920,'30/1');assert abs(dur-(end+bd-head))<.2
run(['ffmpeg','-v','error','-i',str(final),'-f','null','-'])
data=run(['ffmpeg','-v','error','-i',str(final),'-vf','scale=54:96','-pix_fmt','rgb24','-f','rawvideo','-']).stdout;frames=np.frombuffer(data,dtype=np.uint8).reshape(-1,96,54,3);black=np.where(frames.max(axis=(1,2,3))<10)[0].tolist();assert not black
for at,name in [(39.3,'antes'),(cut+3,'temario'),(cut+bd+.8,'cta')]:run(['ffmpeg','-v','error','-y','-ss',str(at),'-i',str(final),'-frames:v','1',str(out/(name+'.jpg'))])
run(['ffmpeg','-v','error','-y','-i',str(final),'-vf','fps=1/4,scale=270:480,tile=5x4','-frames:v','1',str(out/'revision-integrado.jpg')])
(out/'montaje.json').write_text(json.dumps({'voz_nueva':'IA provisional Aura-2 Celeste; no es clon de la presentadora','duracion':dur,'bloque_inicio':cut-head,'bloque_fin':cut-head+bd,'cta_original_retorna':cut-head+bd,'frames':len(frames),'black_frames':black,'sha256':hashlib.sha256(final.read_bytes()).hexdigest(),'pendiente':'Sustituir narración del bloque por el audio que envíe el usuario y realinear animaciones'},ensure_ascii=False,indent=2),encoding='utf-8')
print('Video integrado',dur,'s; bloque',cut,'a',cut+bd,flush=True)
