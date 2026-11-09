from pathlib import Path
import json,hashlib,re,subprocess,sys
import numpy as np

ROOT=Path(__file__).resolve().parents[2];BASE=Path(__file__).resolve().parent
P=ROOT/'videos/2026-11-09-ia-que-aprenderas-corto';OUT=ROOT/'entregas/2026-11-09-ia-que-aprenderas-corto';FILE=OUT/'VIDEO-COMPLETO-60S.mp4'
sys.path.insert(0,str(ROOT/'herramientas'));import voz

def run(args):
 p=subprocess.run([str(x) for x in args],capture_output=True)
 if p.returncode:raise RuntimeError(p.stderr.decode(errors='replace')[-2000:])
 return p

t=json.loads((P/'timeline.json').read_text(encoding='utf-8'));bd=t['duration'];start=39.6-1/30;cta=start+bd
info=json.loads(run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',FILE]).stdout)
v=next(s for s in info['streams'] if s['codec_type']=='video');dur=float(info['format']['duration'])
assert (v['width'],v['height'],v['r_frame_rate'])==(1080,1920,'30/1')
assert abs(dur-(44.266667-1/30+bd))<.15
raw=run(['ffmpeg','-v','error','-i',FILE,'-vf','scale=54:96','-pix_fmt','rgb24','-f','rawvideo','-']).stdout
frames=np.frombuffer(raw,np.uint8).reshape(-1,96,54,3);black=np.where(frames.max(axis=(1,2,3))<10)[0].tolist();assert not black
audio=OUT/'temario-qa.wav'
run(['ffmpeg','-v','error','-y','-ss',start,'-t',bd,'-i',FILE,'-vn','-ac','1',audio])
voz.cargar_env();words=voz.deepgram_stt(audio);audio.unlink()
text=' '.join(w['text'] for w in words)
assert len(words)>30 and any(voz.norm(w['text'])=='final' for w in words)
assert voz.norm(words[-1]['text'])=='final'
assert words[-1]['end']<bd
(OUT/'transcripcion-temario-final.json').write_text(json.dumps(words,ensure_ascii=False,indent=2),encoding='utf-8')
measurement=run(['ffmpeg','-hide_banner','-i',FILE,'-vn','-af','loudnorm=I=-14:TP=-1:LRA=11:print_format=json','-f','null','-']).stderr.decode(errors='replace')
loud=json.loads(re.findall(r'\{[^{}]*"input_i"[^{}]*\}',measurement)[-1]);assert float(loud['input_tp'])<=-.7
for at,name in [(39.45,'antes'),(start,'entrada-bloque'),(start+3,'agentes'),(start+7,'aplicaciones'),(start+11,'despliegue'),(start+14.3,'proyecto'),(cta-.05,'fin-bloque'),(cta+.3,'regreso-chica'),(dur-.12,'cierre')]:
 run(['ffmpeg','-v','error','-y','-ss',at,'-i',FILE,'-frames:v','1','-vf','scale=540:960',OUT/(name+'.jpg')])
run(['ffmpeg','-v','error','-y','-i',FILE,'-vf','fps=1/3,scale=216:384,tile=5x4','-frames:v','1',OUT/'revision-completa.jpg'])
run(['ffmpeg','-v','error','-y','-ss',start,'-t',bd,'-i',FILE,'-vf','fps=2,scale=216:384,tile=8x4','-frames:v','1',OUT/'revision-temario.jpg'])
record=dict(duracion_anterior=72.501,duracion_nueva=dur,segundos_menos=round(72.501-dur,3),bloque_anterior=28.235,
            bloque_nuevo=bd,velocidad_bloque=1.08,inicio_bloque=start,retorno_presentadora=cta,
            voz='Grabación real del usuario; sin TTS ni cambio de tono',cortes=t['cuts'],frames=len(frames),black_frames=black,
            transcripcion=text,medicion_audio=loud,sha256=hashlib.sha256(FILE.read_bytes()).hexdigest())
(OUT/'montaje.json').write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf-8')
(OUT/'DOCUMENTACION.md').write_text((BASE/'README.md').read_text(encoding='utf-8'),encoding='utf-8')
(OUT/'index.html').write_text('''<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Qué aprenderás · versión de 60 segundos</title><style>body{font:18px system-ui;color:#092a60;background:#f9fafb;margin:30px auto;padding:20px;max-width:950px}video{display:block;max-height:80vh;max-width:100%;width:auto;margin:auto;background:#092a60}a{color:#146287}</style><h1>Versión de 60 segundos</h1><p>72,5 → 60 segundos. El temario pasa de 28,2 a 15,7 segundos, con voz real al 108% y montaje más directo.</p><video controls preload="metadata" src="VIDEO-COMPLETO-60S.mp4"></video><p><a download href="VIDEO-COMPLETO-60S.mp4">Descargar video completo</a></p><p><a href="DOCUMENTACION.md">Ver cambios y documentación</a></p></html>''',encoding='utf-8')
print(json.dumps(record,ensure_ascii=False,indent=2))
