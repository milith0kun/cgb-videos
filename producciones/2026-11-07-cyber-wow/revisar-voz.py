import json,subprocess,sys
from pathlib import Path
root=Path(__file__).resolve().parent.parent.parent;sys.path.insert(0,str(root/'herramientas'));import voz
voz.cargar_env();sys.stdout.reconfigure(encoding='utf-8')
p=root/'videos/2026-11-07-cyber-wow';wav=p/'assets/voz/mezcla-qa.wav';mp4=root/'entregas/2026-11-07-cyber-wow/cyber-wow-cgb.mp4'
subprocess.run(['ffmpeg','-v','error','-y','-i',str(mp4),'-vn','-ar','48000','-ac','1',str(wav)],check=True)
words=voz.deepgram_stt(wav);text=' '.join(w['text']for w in words)
(p/'assets/voz/transcripcion-mezcla.json').write_text(json.dumps({'texto':text,'palabras':words},ensure_ascii=False,indent=2),encoding='utf-8')
print(text)
fold=voz.norm(text)
if fold.count('cgbacademy')<2:raise ValueError('Revisar identificación de CGB Academy en apertura y cierre')
for term in ['cincuenta','mil','primeras','comunidad','cgb']:
 if term not in fold:raise ValueError('Revisar término: '+term)
out=mp4.parent;(out/'TRANSCRIPCION-MEZCLA.txt').write_text(text+'\n',encoding='utf-8')
record=json.loads((out/'verificacion.json').read_text(encoding='utf-8'));record['asr_mezcla']={'marca_reconocida':2,'cifras_y_condicion_reconocidas':True,'motor':'Deepgram Nova-3','escucha_humana':False};(out/'verificacion.json').write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf-8')
