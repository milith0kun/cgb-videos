from pathlib import Path
import subprocess as sp, json, re, hashlib
root=Path(__file__).resolve().parents[1]
out=root/'revision'
video=root/'renders'/(root.name+'-final.mp4')
def run(*args):return sp.run(args,capture_output=True,check=True,encoding='utf8',errors='replace')
probe=json.loads(run('ffprobe','-loglevel','error','-show_entries','format=duration,size:stream=codec_name,codec_type,nb_frames,duration,avg_frame_rate,width,height,pix_fmt,sample_rate,channels','-of','json',video).stdout)
print(probe,flush=True)
v,a=probe['streams']
assert v['width']==1080 and v['height']==1920 and v['pix_fmt']=='yuv420p' and int(v['nb_frames'])==900 and a['channels']>=1
assert abs(float(probe['format']['duration'])-30)<.04
for nm,seconds in [('inicio',0),('precio',5.89),('certificaciones',9.67),('software',16.25),('mes',21.86),('boton',27.5),('ultimo',899/30)]:
    run('ffmpeg','-v','error','-y','-ss',str(seconds),'-i',video,'-frames:v','1','-q:v','2',out/(nm+'.jpg'))
    if nm in ['inicio','ultimo','software','boton']:
        for w in [390,640]:
            run('ffmpeg','-v','error','-y','-i',out/(nm+'.jpg'),'-vf',f'scale={w}:-2:flags=lanczos','-q:v','2',out/(nm+str(w)+'.jpg'))
m=run('ffmpeg','-hide_banner','-i',video,'-vn','-af','loudnorm=I=-14:TP=-1:LRA=11:print_format=json','-f','null','-').stderr
probe['loudness']=json.loads(re.findall(r'\{[^{}]*"input_i"[^{}]*\}',m)[-1])
probe['sha256']=hashlib.sha256(video.read_bytes()).hexdigest()
print(probe['loudness'],flush=True)
checks=run('ffmpeg','-hide_banner','-i',video,'-vf','freezedetect=n=-54dB:d=0.36,blackdetect=d=0.09:pic_th=0.98','-af','silencedetect=n=-50dB:d=0.3','-f','null','-')
probe['incidencias']=[x for x in checks.stderr.splitlines() if any(k in x for k in ('black_start','freeze_start','silence_start'))]
print(probe['incidencias'])
(out/'control.json').write_text(json.dumps(probe,ensure_ascii=False,indent=2),encoding='utf8')
