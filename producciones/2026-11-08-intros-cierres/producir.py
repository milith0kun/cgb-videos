from pathlib import Path
import subprocess,json,sys,wave,hashlib
import numpy as np
root=Path(__file__).resolve().parent.parent.parent;b=Path(__file__).resolve().parent;out=root/'entregas/2026-11-08-intros-cierres';out.mkdir(exist_ok=True)
cfg=json.loads((b/'config.json').read_text(encoding='utf-8'));sr=48000
def run(a,cwd=None):
 r=subprocess.run(a,cwd=cwd,capture_output=True)
 if r.returncode:raise RuntimeError(r.stderr.decode(errors='replace')[-2500:])
 return r
def probe(p):return json.loads(run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(p)]).stdout)
def sonic(path,d,kind,hit):
 t=np.arange(round(d*sr))/sr;x=np.zeros_like(t);notes=[[293.66,440,587.33],[196,293.66,392],[329.63,493.88,659.25]][kind]
 for start in [0,hit]:
  for i,f in enumerate(notes):
   q=t-start-i*.13;v=np.maximum(q,0);env=(1-np.exp(-v/.012))*np.exp(-v/1.05)*(q>=0)
   x+=.16*env*(np.sin(2*np.pi*f*v)+.2*np.sin(2*np.pi*2*f*v))
 rng=np.random.default_rng(120+kind);noise=rng.normal(0,1,len(t));x+=.026*noise*np.exp(-((t-.24)/.16)**2)
 x+=.022*np.sin(2*np.pi*notes[0]/2*t)*np.sin(np.pi*np.minimum(t/.35,1)/2)*np.minimum((d-t)/.7,1)
 x*=np.minimum((d-t)/.35,1);x=np.clip(x,-.9,.9)
 with wave.open(str(path),'wb')as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((x*32767).astype('<i2').tobytes())
sys.path.insert(0,str(root/'herramientas'));import master;master.OBJ['TP']=-1.7
records=[]
for k,c in enumerate(cfg):
 id=c['id'];src=b/'originales'/c['src'];p=root/'videos'/('2026-11-08-cierre-'+id);renders=p/'renders';renders.mkdir(exist_ok=True)
 raw=renders/'cierre-sin-audio.mp4'
 if not raw.exists():
  run(['node',str(root/'node_modules/hyperframes/dist/cli.js'),'check'],p)
  run(['node',str(root/'node_modules/hyperframes/dist/cli.js'),'render','-o',str(raw),'--quality','delivery'],p)
 d=round(c['end']-c['start'],4);intro_sound=b/(id+'-entrada.wav');end_sound=b/(id+'-cierre.wav');sonic(intro_sound,d,k,c['hit']);sonic(end_sound,6,k,.8)
 intro_tmp=root/'_tmp'/('intro-'+id+'.mp4');intro=out/(id+'-intro.mp4')
 video=f"trim=start={c['start']}:end={c['end']},setpts=PTS-STARTPTS,scale=1920:1080,fps=30,setsar=1"
 if id=='biomedic':
  fl=f"[0:v]{video}[v];[0:a]atrim=start={c['start']}:end={c['end']},asetpts=PTS-STARTPTS,volume=0.22[old];[old][1:a]amix=inputs=2:normalize=0[a]";args=['-filter_complex',fl,'-map','[v]','-map','[a]']
 else:args=['-vf',video,'-map','0:v','-map','1:a']
 run(['ffmpeg','-v','error','-y','-i',str(src),'-i',str(intro_sound),*args,'-t',str(d),'-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-ac','2',str(intro_tmp)])
 sys.argv=['master.py',str(intro_tmp),str(intro)];master.main()
 end_tmp=root/'_tmp'/('cierre-'+id+'.mp4');end=out/(id+'-cierre.mp4')
 run(['ffmpeg','-v','error','-y','-i',str(raw),'-i',str(end_sound),'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-ar','48000','-ac','2','-t','6',str(end_tmp)])
 sys.argv=['master.py',str(end_tmp),str(end)];master.main()
 sample=out/(id+'-entrada-y-cierre.mp4')
 run(['ffmpeg','-v','error','-y','-i',str(intro),'-i',str(end),'-filter_complex','[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]','-map','[v]','-map','[a]','-c:v','libx264','-crf','18','-preset','medium','-c:a','aac','-b:a','256k','-movflags','+faststart',str(sample)])
 for role,file in [('original',src),('intro',intro),('cierre',end)]:
  folder=out/'fotogramas'/(id+'-'+role);folder.mkdir(parents=True,exist_ok=True)
  run(['ffmpeg','-v','error','-y','-i',str(file),'-vf','scale=640:360','-fps_mode','passthrough','-q:v','3',str(folder/'frame-%05d.jpg')])
  sheets=out/'hojas'/(id+'-'+role);sheets.mkdir(parents=True,exist_ok=True)
  run(['ffmpeg','-v','error','-y','-i',str(file),'-vf','scale=192:108,tile=10x10','-fps_mode','vfr','-q:v','3',str(sheets/'hoja-%02d.jpg')])
  j=probe(file);v=next(x for x in j['streams']if x['codec_type']=='video');n=len(list(folder.glob('frame-*.jpg')))
  data=run(['ffmpeg','-v','error','-i',str(file),'-vf','scale=96:54','-pix_fmt','rgb24','-f','rawvideo','-']).stdout;f=np.frombuffer(data,dtype=np.uint8).reshape(-1,54,96,3);black=np.where(f.max(axis=(1,2,3))<10)[0].tolist()
  records.append({'institucion':c['nombre'],'id':id,'tipo':role,'frames':n,'fps':v['r_frame_rate'],'duracion':j['format']['duration'],'black_frames':black,'archivo':str(file.relative_to(root)).replace('\\','/'),'sha256':hashlib.sha256(file.read_bytes()).hexdigest()})
  if role!='original':assert not black,(id,role,black)
 print(id,'entrada y cierre completos',flush=True)
(out/'revision.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf-8')
print('Registros',len(records),flush=True)
