from pathlib import Path
import subprocess,json,shutil,sys,numpy as np
root=Path.cwd();p=root/'videos/2026-11-07-cyber-wow-v3';out=root/'entregas/2026-11-07-cyber-wow-corregido';raw=p/'renders'/f'{p.name}.mp4'
sys.path.insert(0,str(root/'herramientas'));import master
master.OBJ['TP']=-1.7;final=out/'cyber-wow-cgb-corregido.mp4';sys.argv=['master.py',str(raw),str(final)];master.main()
def run(a):return subprocess.run(a,check=True,capture_output=True)
probe=json.loads(run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(final)]).stdout);v=next(x for x in probe['streams'] if x['codec_type']=='video');assert (v['width'],v['height'],v['r_frame_rate'])==(1080,1920,'30/1')
run(['ffmpeg','-v','error','-i',str(final),'-f','null','-']);data=run(['ffmpeg','-v','error','-i',str(final),'-vf','scale=108:192','-pix_fmt','rgb24','-f','rawvideo','-']).stdout;frames=np.frombuffer(data,dtype=np.uint8).reshape(-1,192,108,3);black=np.where(frames.max(axis=(1,2,3))<10)[0].tolist();assert not black
for at,name in [(12.73,'escena-skool'),(27.8,'cierre')]:run(['ffmpeg','-v','error','-y','-ss',str(at),'-i',str(final),'-frames:v','1',str(out/(name+'.jpg'))])
run(['ffmpeg','-v','error','-y','-i',str(final),'-vf','fps=1/2,scale=270:480,tile=4x4','-frames:v','1',str(out/'revision.jpg')])
record={'duration':float(probe['format']['duration']),'size':[1080,1920],'fps':30,'frames':len(frames),'black':black,'audio':'Gloria/Javier y música house-2: misma mezcla validada de V2, sin cambio de guion','resource':'skool-cgb-generada.png','scope':'Un único video Cyber Wow corregido'};(out/'verificacion.json').write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(record,ensure_ascii=False))
