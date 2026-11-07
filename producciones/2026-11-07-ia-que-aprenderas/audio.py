"""Voces conversacionales nuevas, ritmo moderado y música que baja durante el habla."""
import concurrent.futures,hashlib,json,subprocess,sys,wave
from pathlib import Path
root=Path(__file__).resolve().parent.parent.parent;sys.path.insert(0,str(root/'herramientas'));import voz
voz.cargar_env();sys.stdout.reconfigure(encoding='utf-8');base=Path(__file__).resolve().parent;configs=json.loads((base/'produccion.json').read_text(encoding='utf-8'))
def run(args):subprocess.run(args,check=True,capture_output=True)
for c in configs:
 p=root/'videos'/c['folder'];a=p/'assets';takes=a/'voces-nuevas';takes.mkdir(exist_ok=True);pron={**voz.cargar_pronunciacion(),**c['pronunciacion']}
 (p/'guion/voz.txt').write_text('\n\n'.join(s['text']for s in c['segments'])+'\n',encoding='utf-8')
 def take(item):
  i,s=item;stem=takes/f'{i+1:02}-{s["id"]}';raw=stem.with_name(stem.name+'-original.wav');wav=stem.with_suffix('.wav');spoken,script,mapping=voz.preparar(s['text'],{**pron,**s.get('pronunciacion',{})});key=hashlib.sha256(json.dumps([spoken,s['voice'],s['rate'],'sin-recorte-v2']).encode()).hexdigest();meta=stem.with_suffix('.json');cached=json.loads(meta.read_text(encoding='utf-8'))if meta.exists()else{}
  if not wav.exists()or cached.get('key')!=key:
   if not raw.exists()or cached.get('hablado')!=spoken or cached.get('voice')!=s['voice']:voz.deepgram_tts(spoken,s['voice'],raw)
   trim=f'atempo={s["rate"]},loudnorm=I=-18:TP=-3:LRA=8'
   run(['ffmpeg','-v','error','-y','-i',str(raw),'-af',trim,'-ar','48000','-ac','1','-c:a','pcm_s16le',str(wav)])
   stt=voz.deepgram_stt(wav);aligned=voz.alinear(script,mapping,spoken.split(),stt);meta.write_text(json.dumps({'key':key,'hablado':spoken,'guion':s['text'],'voice':s['voice'],'rate':s['rate'],'recognized':stt,'aligned':aligned},ensure_ascii=False,indent=2),encoding='utf-8')
  else:stt=cached['recognized'];aligned=cached['aligned']
  return i,wav,aligned,' '.join(w['text']for w in stt)
 with concurrent.futures.ThreadPoolExecutor(max_workers=3)as ex:results=sorted(ex.map(take,enumerate(c['segments'])))
 cursor=0;gap=.09;words=[];scenes=[]
 with wave.open(str(a/'voz.wav'),'wb')as out:
  out.setnchannels(1);out.setsampwidth(2);out.setframerate(48000)
  for i,path,aligned,recognized in results:
   with wave.open(str(path),'rb')as f:length=f.getnframes()/48000;data=f.readframes(f.getnframes())
   out.writeframes(data);words.extend({**w,'start':round(w['start']+cursor,4),'end':round(w['end']+cursor,4)}for w in aligned);scenes.append({**c['segments'][i],'start':round(cursor,4),'audio_duration':length,'duration':round(length+(gap if i<5 else 1.5),4),'recognized':recognized});cursor+=length
   if i<5:out.writeframes(b'\0\0'*int(gap*48000));cursor+=gap
 duration=round(cursor+1.5,4);run(['ffmpeg','-v','error','-y','-i',str(a/'voz.wav'),'-c:a','libmp3lame','-b:a','192k',str(a/'voz.mp3')])
 (a/'transcript.json').write_text(json.dumps(words,ensure_ascii=False,indent=2),encoding='utf-8');(p/'timeline.json').write_text(json.dumps({'duration':duration,'audio':round(cursor,4),'scenes':scenes},ensure_ascii=False,indent=2),encoding='utf-8')
 run([str(root/'.venv/Scripts/python.exe'),'kits/explicativos/musica/biblioteca.py','pista',c['music'],str(duration),str(a/'musica-base.wav')])
 # El archivo ya contiene el descenso de música; se reproduce a volumen 1 en el montaje.
 filt='[0:a]volume=0.5,highpass=f=60,lowpass=f=11000[bed];[1:a]apad=pad_dur=1.6[sc];[bed][sc]sidechaincompress=threshold=0.035:ratio=4:attack=15:release=250:makeup=1[m]'
 run(['ffmpeg','-v','error','-y','-i',str(a/'musica-base.wav'),'-i',str(a/'voz.wav'),'-filter_complex',filt,'-map','[m]','-ar','48000','-ac','2','-c:a','pcm_s16le',str(a/'musica-duck.wav')])
 print(c['key'],duration,'s',flush=True)
 for s in scenes:print(s['id'],s['voice'],s['recognized'],flush=True)
