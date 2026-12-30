"""Voz ElevenLabs eleven_v3 (Diego, enérgico). Gasta créditos: python voz.py <toma>"""
import json, os, sys
from pathlib import Path
P=Path(__file__).resolve().parent; sys.path.insert(0,str(P.parents[1]/"herramientas")); sys.stdout.reconfigure(encoding="utf-8")
import voz
os.environ.update(ELEVENLABS_MODEL="eleven_v3",ELEVENLABS_STABILITY="0.5"); voz.cargar_env(); toma=sys.argv[1]
t=(P/"guion/voz.txt").read_text(encoding="utf-8").strip()
pr=voz.cargar_pronunciacion()|{"0.1":"cero punto uno","10":"diez","1000":"mil","3D":"tres de","350":"trescientas cincuenta","9":"nueve","100":"cien","%":"por ciento","QGIS":"Cu Gis","Vulcan":"Vúlcan","Datamine":"Dátamain"}
h=voz.preparar(t,pr)[0]; print(len(h),"caracteres:",h)
if len(sys.argv)>2: sys.exit()
w=voz.motor_elevenlabs(t,"Iq9IDbsAh0XiIAKtSuSg",P/f"assets/voz-{toma}.mp3",pr)
(P/f"assets/transcript-{toma}.json").write_text(json.dumps(w,ensure_ascii=False,indent=1),encoding="utf-8")
print(" ".join(f"{x['text']}@{x['start']:.2f}-{x['end']:.2f}" for x in w))
