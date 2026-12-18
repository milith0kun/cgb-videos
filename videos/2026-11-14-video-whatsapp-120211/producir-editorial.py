from pathlib import Path
import subprocess,shutil,json
R=Path.cwd(); P=R/'videos/2026-11-14-video-whatsapp-120211'; O=R/'entregas/2026-11-14-cyber-editorial-v1';O.mkdir(parents=True,exist_ok=True)
def run(a):
 r=subprocess.run([str(x) for x in a],capture_output=True)
 if r.returncode: raise RuntimeError(r.stderr.decode(errors='replace')[-5000:])
 return r
font=R/'marca/fuentes/Montserrat-Variable.ttf'
if not font.exists(): font=next(R.glob('**/Montserrat-Variable.ttf'))
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
ft=TTFont(font); instantiateVariableFont(ft,{'wght':750},inplace=True).save(O/'fuente.ttf')
shutil.copyfile(R/'marca/logos/cgb/cgb-horizontal-navy.png',O/'logo.png')
shutil.copyfile(P/'assets/estilo/opcion-01-editorial-clara.png',O/'editorial.png')
run([R/'.venv/Scripts/python',R/'kits/explicativos/musica/biblioteca.py','pista','corporate-2','11',O/'musica.wav'])
texts=[('¡ESPERA!',0,2.65,95,300),('CGB Academy',2.65,4.7,70,300),('Tiene algo para ti',2.65,4.7,46,410),('1.000',4.7,7.75,160,310),('MEMBRESÍAS GRATUITAS',4.7,7.75,48,500),('Comunidad en Skool',4.7,7.75,40,585),('CYBER WOW',7.75,10.3,65,300),('Regístrate ahora',7.75,10.3,60,420)]
f=['[0:v]trim=start=1.35:end=11.65,setpts=PTS-STARTPTS,fps=30,scale=1080:1944,crop=1080:1920,setsar=1[v]','[1:v]scale=1080:1920,zoompan=z=1+on*0.0001:x=iw/2-iw/zoom/2:y=ih/2-ih/zoom/2:d=1:s=1080x1920:fps=30,setsar=1[art]','[v][art]overlay=enable=between(t\\,4.7\\,7.75):shortest=1[base]','[base]drawbox=x=0:y=0:w=1080:h=620:color=0xf9f6f0@0.93:t=fill[panel]','[2:v]scale=270:-1[logo]','[panel][logo]overlay=x=730:y=175[b]']
last='b'
for i,(txt,s,e,size,y) in enumerate(texts):
 (O/f'text-{i}.txt').write_text(txt,encoding='utf-8')
 out=f't{i}';f.append(f"[{last}]drawtext=fontfile=fuente.ttf:textfile=text-{i}.txt:fontsize={size}:fontcolor=0x092a60:x=80:y={y}:enable='between(t,{s},{e})'[{out}]");last=out
words=json.loads((P/'analisis/transcripcion.json').read_text(encoding='utf-8'))
for j in range(0,len(words),3):
 ws=words[j:j+3]; s=max(0,ws[0]['start']-1.35);e=ws[-1]['end']-1.35
 txt=' '.join(w['text'] for w in ws).replace('CGV','CGB')
 (O/f'cap-{j}.txt').write_text(txt,encoding='utf-8')
 out=f'c{j}';f.append(f"[{last}]drawtext=fontfile=fuente.ttf:textfile=cap-{j}.txt:fontsize=48:fontcolor=white:box=1:boxcolor=0x092a60@0.94:boxborderw=18:x=(w-tw)/2:y=1250:enable='between(t,{s},{e})'[{out}]");last=out
f+=['[0:a]atrim=start=1.35:end=11.65,asetpts=PTS-STARTPTS,highpass=f=75,loudnorm=I=-16:TP=-2:LRA=9[a]','[3:a]volume=0.045,afade=t=out:st=9.8:d=0.5[m]','[a][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.89[aout]']
(O/'filtros.txt').write_text(';'.join(f),encoding='utf-8')
args=['ffmpeg','-v','error','-y','-i',P/'assets/fuente/video-original.mp4','-loop','1','-i',O/'editorial.png','-loop','1','-i',O/'logo.png','-i',O/'musica.wav','-filter_complex_script','filtros.txt','-map',f'[{last}]','-map','[aout]','-t','10.3','-c:v','libx264','-preset','fast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','VIDEO-EDITORIAL-V1.mp4']
r=subprocess.run([str(x) for x in args],cwd=O,capture_output=True)
if r.returncode:raise RuntimeError(r.stderr.decode(errors='replace')[-6000:])
for t in [0.2,3.4,5.5,7,9]:run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',O/'VIDEO-EDITORIAL-V1.mp4','-frames:v','1',O/f'frame-{t}.jpg'])
(O/'index.html').write_text('''<!doctype html><meta charset="utf-8"><title>CGB · Editorial V1</title><style>body{background:#f9f6f0;color:#092a60;font:18px Arial;margin:40px}video{height:75vh;max-width:100%;border-radius:16px}section{display:flex;gap:16px;flex-wrap:wrap}img{width:180px}a{color:#146287}</style><h1>CGB Academy · Cyber Wow</h1><p>Primera versión editorial clara · voz original · 10,3 segundos</p><video controls src="VIDEO-EDITORIAL-V1.mp4"></video><h2>Galería de fotogramas</h2><section>'''+''.join(f'<a href="frame-{t}.jpg"><img src="frame-{t}.jpg"></a>' for t in [.2,3.4,5.5,7,9])+'</section>',encoding='utf-8')
print(O)
