"""V4: nivelar fuentes antes de mezclar y exportar archivos de reproducción compatibles."""
from pathlib import Path
import hashlib,json,re,subprocess,sys,zipfile

ROOT=Path(__file__).resolve().parents[2];BASE=Path(__file__).resolve().parent
OUT=ROOT/'entregas/2026-11-08-identidad-audio-v4';OUT.mkdir(exist_ok=True)
sys.path.insert(0,str(ROOT/'herramientas'));import voz
voz.cargar_env()

def run(args):
 p=subprocess.run([str(x) for x in args],capture_output=True)
 if p.returncode:raise RuntimeError(p.stderr.decode(errors='replace')[-3000:])
 return p

def normalize(src,dst,target,extra=''):
 f=f'loudnorm=I={target}:TP=-3:LRA=11'
 result=run(['ffmpeg','-hide_banner','-i',src,'-vn','-af',extra+f+':print_format=json','-f','null','-'])
 m=json.loads(re.findall(r'\{[^{}]*"input_i"[^{}]*\}',result.stderr.decode(errors='replace'))[-1])
 measured=(f":measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
           f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
 run(['ffmpeg','-v','error','-y','-i',src,'-vn','-af',extra+f+measured,'-ar','48000','-ac','2',dst])
 return m

records=[]
for r in json.loads((BASE/'plan.json').read_text(encoding='utf-8')):
 ident=r['id'];kind=r['kind'];key=ident+'-'+kind
 p=ROOT/r['project'];cache=p/'renders/audio-v4';cache.mkdir(exist_ok=True)
 voice=cache/'voz-nivelada.wav';music=cache/'piano.wav';bed=cache/'fondo-nivelado.wav';fx=cache/'efecto-nivelado.wav'
 # La distancia entre la voz y el fondo es fija: 20 LU. Sin subidas al terminar de hablar.
 normalize(p/'assets/voz.wav',voice,-18)
 if not music.exists():run([sys.executable,ROOT/'kits/explicativos/musica/biblioteca.py','pista','piano-2',r['duration'],music])
 normalize(music,bed,-38,'highpass=f=100,lowpass=f=6500,')
 normalize(p/'assets/transicion.wav',fx,-38,'lowpass=f=6000,')
 d=r['duration'];mixed=cache/'mezcla.mp4'
 filt=(f"[0:a]atrim=start={r['trimStart']}:end={r['trimEnd']},asetpts=PTS-STARTPTS,"
       f"adelay={round(r['voiceStart']*1000)}:all=1,apad=whole_dur={d},atrim=duration={d},asetpts=N/SR/TB[v];"
       f"[1:a]atrim=duration={d},asetpts=N/SR/TB,afade=t=in:d=0.3,afade=t=out:st={d-1}:d=1[m];"
       f"[2:a]atrim=duration={d},asetpts=N/SR/TB[f];"
       "[v][m][f]amix=inputs=3:normalize=0:duration=longest,aresample=48000,asetpts=N/SR/TB[a]")
 audio=cache/'mezcla.wav'
 run(['ffmpeg','-v','error','-y','-i',voice,'-i',bed,'-i',fx,'-filter_complex',filt,
      '-map','[a]','-t',d,'-ar','48000','-ac','2',audio])
 run(['ffmpeg','-v','error','-y','-i',p/'renders/visual.mp4','-i',audio,
      '-map','0:v','-map','1:a','-t',d,'-c:v','libx264','-crf','19',
      '-preset','fast','-profile:v','baseline','-level:v','4.0','-pix_fmt','yuv420p',
      '-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-movflags','+faststart',mixed])
 final=OUT/(key+'.mp4')
 run([sys.executable,ROOT/'herramientas/master.py',mixed,final])
 wav=cache/'comprobacion.wav'
 run(['ffmpeg','-v','error','-y','-i',final,'-vn','-ac','1',wav])
 words=voz.deepgram_stt(wav)
 assert words and words[-1]['end']<d,(key,'Transcripción vacía o cortada')
 streams=json.loads(run(['ffprobe','-v','error','-show_streams','-of','json',final]).stdout)['streams']
 assert all(abs(float(s['duration'])-d)<.15 for s in streams),streams
 raw=run(['ffmpeg','-v','error','-i',final,'-f','null','-'])
 print(key,':',' '.join(w['text'] for w in words),flush=True)
 records.append(dict(id=ident,tipo=kind,voz_lufs=-18,musica_lufs=-38,efecto_lufs=-38,
                     transcripcion=words,sha256=hashlib.sha256(final.read_bytes()).hexdigest()))

for ident in ['ciip','geomina','biomedic']:
 full=OUT/(ident+'-completo-1080p.mp4')
 run(['ffmpeg','-v','error','-y','-i',OUT/(ident+'-intro.mp4'),'-i',OUT/(ident+'-cierre.mp4'),
      '-filter_complex','[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]',
      '-map','[v]','-map','[a]','-c:v','libx264','-crf','19','-preset','fast','-profile:v','baseline',
      '-level:v','4.0','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ac','2','-ar','48000',
      '-movflags','+faststart',full])
 preview=OUT/(ident+'-vista-previa.mp4')
 run(['ffmpeg','-v','error','-y','-i',full,'-vf','scale=1280:720','-c:v','libx264','-crf','22',
      '-preset','fast','-profile:v','baseline','-level:v','3.1','-pix_fmt','yuv420p',
      '-c:a','aac','-b:a','160k','-ac','2','-ar','48000','-movflags','+faststart',preview])
 run(['ffmpeg','-v','error','-i',preview,'-f','null','-'])
(OUT/'revision.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf-8')
doc='''# Corrección de audio y reproducción · versión 4

La mezcla anterior usaba voz sin nivelar y una música originalmente más fuerte. Bajar solo la amplitud del fondo y aplicar un master al conjunto no garantizaba una voz dominante. Ahora las fuentes se nivelan por separado antes de mezclar: voz −18 LUFS, música −38 LUFS y barrido −38 LUFS. El master final mantiene sus proporciones; objetivo global −14 LUFS y pico −1 dBTP. La música permanece baja también entre frases.

Se sustituye pianoambient-2 por piano-2 del kit autorizado: piano y cuerdas, sin el glock de la pista anterior. Filtro suave para retirar graves innecesarios y brillo excesivo del fondo. Los WAV de esta mezcla permanecen en renders/audio-v4 de cada proyecto. No se modifican las versiones anteriores ni los visuales aprobados.

Las seis piezas independientes son *-intro.mp4 y *-cierre.mp4. Las muestras de entrada+cierre están en *-completo-1080p.mp4; las *-vista-previa.mp4 son copias más ligeras en 720p. Todas usan H264 Baseline, píxel yuv420p, AAC-LC estéreo y cabecera al inicio para facilitar su reproducción. La causa específica del fallo de apertura del CIIP anterior no se pudo reproducir; esta exportación nueva evita reutilizar ese archivo y se comprueba reproduciéndola en el navegador.

Los seis audios finales se vuelven a transcribir con Nova-3 y todos los MP4 se decodifican completos. La comprobación por medidas y transcripción no equivale a escucha humana. Las fuentes visuales y guiones están en los seis proyectos videos/2026-11-08-premium-*. Para reconstruir esta corrección desde la raíz ejecutar .venv/Scripts/python producciones/2026-11-08-identidad-premium/corregir_audio.py. Se necesitan los renders visuales originales y la clave local de Deepgram para la comprobación; no se incluye ninguna clave en los archivos de entrega.
'''
(OUT/'DOCUMENTACION.md').write_text(doc,encoding='utf-8')
(BASE/'AUDIO-V4.md').write_text(doc,encoding='utf-8')
page='<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Intros y cierres · Audio corregido</title><style>body{background:#f9fafb;color:#092a60;font:18px system-ui;max-width:1000px;margin:30px auto;padding:20px}video{width:100%}section{margin:45px 0}a{color:#146287}</style><h1>Audio corregido · versión 4</h1><p>Voz al frente, piano discreto y copias más ligeras para reproducir.</p>'
for ident,name in [('ciip','CIIP LATAM'),('geomina','GEOMINA LATAM'),('biomedic','BIOMEDIC LEARNING')]:
 page+=f'<section><h2>{name}</h2><video controls preload="metadata" src="{ident}-vista-previa.mp4"></video><p><a href="{ident}-completo-1080p.mp4">Descargar muestra 1080p</a> · <a href="{ident}-intro.mp4">Entrada separada</a> · <a href="{ident}-cierre.mp4">Cierre separado</a></p></section>'
(OUT/'index.html').write_text(page+'</html>',encoding='utf-8')
package=OUT/'intros-y-cierres-audio-corregido.zip'
with zipfile.ZipFile(package,'w',zipfile.ZIP_DEFLATED,compresslevel=3) as z:
 for p in OUT.iterdir():
  if p.is_file() and p!=package:z.write(p,p.name)
with zipfile.ZipFile(package) as z:assert z.testzip() is None
print('Paquete verificado',round(package.stat().st_size/1024**2,1),'MB',flush=True)
