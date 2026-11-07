import concurrent.futures,json,subprocess,sys
from pathlib import Path
root=Path(__file__).resolve().parent.parent.parent;sys.path.insert(0,str(root/'herramientas'));import voz
voz.cargar_env();sys.stdout.reconfigure(encoding='utf-8');base=Path(__file__).resolve().parent;out=root/'entregas/2026-11-07-skool-y-audio';cs=json.loads((base/'produccion.json').read_text(encoding='utf-8'))
def task(item):
 i,c=item;p=root/'videos'/c['folder'];wav=p/'assets/voces-nuevas/mezcla-final.wav';subprocess.run(['ffmpeg','-v','error','-y','-i',str(out/f'{i+1:02}-{c["key"]}.mp4'),'-vn','-ar','48000','-ac','1',str(wav)],check=True);w=voz.deepgram_stt(wav);text=' '.join(x['text']for x in w);(out/f'{i+1:02}-{c["key"]}-transcripcion.txt').write_text(text,encoding='utf-8');print(c['key'],text,flush=True);norm=voz.norm(text)
 if norm.count('cgbacademy')<2:raise ValueError('Revisar marca en '+c['key'])
 if 'mil'not in norm or 'primeras'not in norm:raise ValueError('Revisar cifras en '+c['key'])
 return {'key':c['key'],'marca':2,'cifras':True,'motor':'Deepgram Nova-3','escucha_humana':False}
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as ex:checks=list(ex.map(task,enumerate(cs)))
(out/'revision-voz.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2),encoding='utf-8')
