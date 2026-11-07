"""Comprueba inteligibilidad de la mezcla exportada, sin atribuir escucha humana."""
from pathlib import Path
import sys,json,subprocess
root=Path(__file__).resolve().parent.parent.parent
sys.path.insert(0,str(root/'herramientas'));import voz
voz.cargar_env()
out=root/'entregas/2026-11-07-cyber-wow-premium'
wav=root/'videos/2026-11-07-cyber-wow-premium/assets/voces-nuevas/mezcla-final.wav'
subprocess.run(['ffmpeg','-v','error','-y','-i',str(out/'cyber-wow-cgb.mp4'),'-vn','-ar','48000','-ac','1',str(wav)],check=True)
words=voz.deepgram_stt(wav);text=' '.join(w['text'] for w in words);norm=voz.norm(text)
checks={'marca':norm.count('cgbacademy')>=2,'descuento':'cincuenta' in norm,'membresias':'mil' in norm and 'membres' in norm,'condicion':'primeras' in norm and 'comunidad' in norm}
(out/'transcripcion.txt').write_text(text+'\n',encoding='utf-8')
(out/'revision-voz.json').write_text(json.dumps({'checks':checks,'motor':'Deepgram Nova-3','escucha_humana':False,'words':words},ensure_ascii=False,indent=2),encoding='utf-8')
print(text,flush=True);assert all(checks.values()),checks
