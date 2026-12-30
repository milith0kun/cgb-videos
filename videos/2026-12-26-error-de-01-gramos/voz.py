"""Voz ElevenLabs (Miguel). Gasta créditos: python voz.py <toma> <modelo> <velocidad>"""
import json, os, sys
from pathlib import Path
P=Path(__file__).resolve().parent; sys.path.insert(0,str(P.parents[1]/"herramientas")); sys.stdout.reconfigure(encoding="utf-8")
import voz
voz.cargar_env(); toma,modelo,vel=sys.argv[1:4]
os.environ.update(ELEVENLABS_MODEL=modelo,ELEVENLABS_STABILITY="0.42" if "v3" not in modelo else "0.5",ELEVENLABS_SPEED=vel,ELEVENLABS_SIMILARITY="0.8",ELEVENLABS_STYLE="0.3")
t=(P/"guion/voz.txt").read_text(encoding="utf-8").strip()
pr=voz.cargar_pronunciacion()|{"0.1":"cero punto uno","10":"diez","3D":"tres de","350":"trescientas cincuenta","9":"nueve","100":"cien","%":"por ciento","QGIS":"Cu Gis","Vulcan":"Vúlcan","Datamine":"Datamáin"}
h=voz.preparar(t,pr)[0]; print(len(h),"caracteres:",h)
w=voz.motor_elevenlabs(t,"k8cFOyAg7B9qwBlDDNTC",P/f"assets/voz-{toma}.mp3",pr)
(P/f"assets/transcript-{toma}.json").write_text(json.dumps(w,ensure_ascii=False,indent=1),encoding="utf-8")
print(" ".join(f"{x['text']}@{x['start']:.2f}-{x['end']:.2f}" for x in w))
