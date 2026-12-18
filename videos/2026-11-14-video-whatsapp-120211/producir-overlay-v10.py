from pathlib import Path
import subprocess,shutil,json
R=Path.cwd(); P=R/'videos/2026-11-14-video-whatsapp-120211'; O=R/'entregas/2026-11-14-cyber-overlay-v10';O.mkdir(parents=True,exist_ok=True)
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
shutil.copyfile(P/'assets/estilo/regalo-cursos-paquetes.png',O/'editorial.png')
run([R/'.venv/Scripts/python',R/'kits/explicativos/musica/biblioteca.py','pista','acustico-2','11',O/'musica.wav'])
from PIL import Image,ImageDraw
for name,width in [('acento-inicio',520),('acento-cierre',360)]:
 im=Image.new('RGBA',(width,8),(0,0,0,0)); d=ImageDraw.Draw(im)
 d.rounded_rectangle((0,1,width-1,5),radius=2,fill=(54,191,208,235))
 im.save(O/f'{name}.png')
texts=[('¡ESPERA!',0,2.65,95,300),('CGB Academy',2.65,4.7,70,300),('Tiene algo para ti',2.65,4.7,46,410),('1.000',5.37,7.75,115,285),('MEMBRESÍAS GRATUITAS',5.37,7.75,44,410),('Comunidad en Skool',5.37,7.75,36,475),('CYBER WOW',7.75,10.3,65,300),('Regístrate ahora',9.05,10.3,60,420)]
f=['[0:v]trim=start=1.35:end=11.65,setpts=PTS-STARTPTS,fps=30,scale=1080:1944,crop=1080:1920,setsar=1[v]', '[1:v]scale=480:-1,format=rgba,fade=t=in:st=2.97:d=0.2:alpha=1,fade=t=out:st=4.5:d=0.2:alpha=1[art]', "[v][art]overlay=x=300:y='1290+80*max(0,1-(t-2.97)/0.25)':enable='between(t,2.97,4.73)':shortest=1[base]", '[4:v]scale=650:-1,format=rgba,fade=t=in:st=4.57:d=0.22:alpha=1,fade=t=out:st=8.3:d=0.3:alpha=1[card]', "[base][card]overlay=x=215:y='1240+60*max(0,1-(t-4.73)/0.25)':enable='between(t,4.73,8.6)':shortest=1[comunidad]", '[2:v]scale=390:-1[logo]','[comunidad][logo]overlay=x=610:y=120[branded]', "[branded][5:v]overlay=x='-440+520*min(1,max(0,t/0.28))':y=420:enable='between(t,0,0.3)':eval=frame[intro]", "[intro][6:v]overlay=x='-280+360*min(1,max(0,(t-9.5)/0.32))':y=510:enable='between(t,9.5,10.3)':eval=frame[b]"]
last='b'
for i,(txt,s,e,size,y) in enumerate(texts):
 (O/f'text-{i}.txt').write_text(txt,encoding='utf-8')
 out=f't{i}'
 y_expr=str(y)
 if txt=='CYBER WOW': y_expr="'330-30*min(1,max(0,(t-7.75)/0.24))'"
 if txt=='Regístrate ahora': y_expr="'455-35*min(1,max(0,(t-9.05)/0.24))'"
 # El gancho queda plenamente visible desde el primer cuadro; el acento turquesa dibujado debajo aporta el movimiento de apertura.
 alpha="1" if txt=='¡ESPERA!' else f"'min(1,(t-{s})/0.12)'"
 f.append(f"[{last}]drawtext=fontfile=fuente.ttf:textfile=text-{i}.txt:fontsize={size}:fontcolor=0x092a60:box=1:boxcolor=0xfffaf3@0.90:boxborderw=14:x=80:y={y_expr}:alpha={alpha}:enable='between(t,{s},{e})'[{out}]");last=out
words=json.loads((P/'analisis/transcripcion.json').read_text(encoding='utf-8'))
groups=[(0,1),(1,4),(4,7),(7,9),(9,13),(13,15),(15,17),(17,20),(20,21),(21,23),(23,27),(27,30)]
for j,(lo,hi) in enumerate(groups):
 # Suprimir las frases que ya están escritas en los titulares o en el CTA, para que no se repitan arriba y abajo.
 if (lo,hi) in {(0,1),(7,9),(9,13),(15,17),(27,30)}: continue
 ws=words[lo:hi]; start=max(0,ws[0]['start']-1.35);end=ws[-1]['end']-1.35
 txt=' '.join(w['text'] for w in ws).replace('CGV','CGB').replace('CyberWow','Cyber Wow')
 (O/f'cap-{j}.txt').write_text(txt,encoding='utf-8')
 out=f'c{j}';f.append(f"[{last}]drawtext=fontfile=fuente.ttf:textfile=cap-{j}.txt:fontsize=48:fontcolor=white:box=1:boxcolor=0x092a60@0.94:boxborderw=18:x=(w-tw)/2:y=1740:enable='between(t,{start},{end})'[{out}]");last=out

f+=['[0:a]atrim=start=1.35:end=11.65,asetpts=PTS-STARTPTS,highpass=f=75,loudnorm=I=-16:TP=-2:LRA=9[a]','[3:a]volume=0.038,afade=t=in:d=0.65,afade=t=out:st=9.45:d=0.85[m]','[a][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.89[aout]']
(O/'filtros.txt').write_text(';'.join(f),encoding='utf-8')
args=['ffmpeg','-v','error','-y','-i',P/'assets/fuente/video-original.mp4','-loop','1','-i',O/'editorial.png','-loop','1','-i',O/'logo.png','-i',O/'musica.wav','-loop','1','-i',P/'assets/estilo/membresia-skool-logo-oficial.png','-loop','1','-i',O/'acento-inicio.png','-loop','1','-i',O/'acento-cierre.png','-filter_complex_script','filtros.txt','-map',f'[{last}]','-map','[aout]','-t','10.3','-c:v','libx264','-preset','fast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','VIDEO-OVERLAY-V10.mp4']
r=subprocess.run([str(x) for x in args],cwd=O,capture_output=True)
if r.returncode:raise RuntimeError(r.stderr.decode(errors='replace')[-6000:])
for t in [0.03,0.15,0.28,3.4,5.5,6.0,7,8.0,9.65,9.9,10.2]:run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',O/'VIDEO-OVERLAY-V10.mp4','-frames:v','1',O/f'frame-{t}.jpg'])
(O/'index.html').write_text('''<!doctype html><meta charset="utf-8"><title>CGB · Overlay V10</title><style>body{background:#f9f6f0;color:#092a60;font:18px Arial;margin:40px}video{height:75vh;max-width:100%;border-radius:16px}section{display:flex;gap:16px;flex-wrap:wrap}img{width:180px}a{color:#146287}</style><h1>CGB Academy · Cyber Wow</h1><p>Subtítulos sin duplicar titulares · apertura y cierre animados · 10,3 segundos</p><video controls src="VIDEO-OVERLAY-V10.mp4"></video><h2>Galería de fotogramas</h2><section>'''+''.join(f'<a href="frame-{t}.jpg"><img src="frame-{t}.jpg"></a>' for t in [0.03,0.15,0.28,3.4,5.5,6.0,7,8.0,9.65,9.9,10.2])+'</section>',encoding='utf-8')
print(O)
