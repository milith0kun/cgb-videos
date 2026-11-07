"""Dúo de voces, transcripción real de cada toma y montaje reproducible sin claves tras generar."""
import concurrent.futures,hashlib,json,subprocess,sys,wave
from pathlib import Path
root=Path(__file__).resolve().parent.parent.parent
sys.path.insert(0,str(root/'herramientas'))
import voz
voz.cargar_env()
sys.stdout.reconfigure(encoding='utf-8')
base=Path(__file__).resolve().parent;c=json.loads((base/'produccion.json').read_text(encoding='utf-8'));p=root/'videos'/c['folder'];a=p/'assets';takes=a/'voz';takes.mkdir(exist_ok=True)
pron={**voz.cargar_pronunciacion(),**c['pronunciacion']}
(p/'guion/voz.txt').write_text('\n\n'.join(s['text'] for s in c['segments'])+'\n',encoding='utf-8')
def take(item):
 i,s=item;stem=takes/f'{i+1:02}-{s["id"]}';wav=stem.with_suffix('.wav');spoken,script,mapping=voz.preparar(s['text'],{**pron,**s.get('pronunciacion',{})})
 metadata=stem.with_suffix('.json');cached=json.loads(metadata.read_text(encoding='utf-8'))if metadata.exists()else{}
 if wav.exists()and cached.get('hablado')==spoken and cached.get('voice')==s['voice']:stt=cached['reconocido']
 else:voz.deepgram_tts(spoken,s['voice'],wav);stt=voz.deepgram_stt(wav)
 aligned=voz.alinear(script,mapping,spoken.split(),stt)
 stem.with_suffix('.json').write_text(json.dumps({'guion':s['text'],'hablado':spoken,'reconocido':stt,'alineado':aligned,'voice':s['voice']},ensure_ascii=False,indent=2),encoding='utf-8')
 norm=stem.with_name(stem.name+'-nivel.wav')
 subprocess.run(['ffmpeg','-v','error','-y','-i',str(wav),'-af','loudnorm=I=-18:TP=-3:LRA=8','-ar','48000','-ac','1','-c:a','pcm_s16le',str(norm)],check=True)
 return i,norm,aligned,' '.join(w['text'] for w in stt)
with concurrent.futures.ThreadPoolExecutor(max_workers=3)as ex:results=sorted(ex.map(take,enumerate(c['segments'])))
words=[];timeline=[];cursor=0;gap=.14
with wave.open(str(a/'voz.wav'),'wb')as out:
 out.setnchannels(1);out.setsampwidth(2);out.setframerate(48000)
 for i,path,aligned,recognized in results:
  with wave.open(str(path),'rb')as f:data=f.readframes(f.getnframes());length=f.getnframes()/48000
  start=cursor;out.writeframes(data)
  words.extend({**w,'start':round(w['start']+start,4),'end':round(w['end']+start,4)}for w in aligned)
  timeline.append({**c['segments'][i],'start':round(start,4),'audio_duration':length,'duration':round(length+(gap if i<5 else 1.5),4),'recognized':recognized})
  cursor+=length
  if i<5:out.writeframes(b'\0\0'*int(gap*48000));cursor+=gap
subprocess.run(['ffmpeg','-v','error','-y','-i',str(a/'voz.wav'),'-c:a','libmp3lame','-b:a','192k',str(a/'voz.mp3')],check=True)
(a/'transcript.json').write_text(json.dumps(words,ensure_ascii=False,indent=2),encoding='utf-8')
(p/'timeline.json').write_text(json.dumps({'audio':round(cursor,4),'duration':round(cursor+1.5,4),'scenes':timeline},ensure_ascii=False,indent=2),encoding='utf-8')
(a/'pronunciacion.json').write_text(json.dumps(pron,ensure_ascii=False,indent=2),encoding='utf-8')
for s in timeline:print(s['id'],s['speaker'],s['start'],s['duration'],s['recognized'])
