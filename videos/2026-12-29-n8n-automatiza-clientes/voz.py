"""Voz ElevenLabs eleven_v3 (Diego enérgico) y tiempos por palabra. Gasta créditos: python voz.py"""
import json, os, sys
from pathlib import Path
P=Path(__file__).resolve().parent; sys.path.insert(0,str(P.parents[1]/"herramientas")); sys.stdout.reconfigure(encoding="utf-8")
import voz
os.environ.update(ELEVENLABS_MODEL="eleven_v3",ELEVENLABS_STABILITY="0.5"); voz.cargar_env()
t=(P/"voz.txt").read_text(encoding="utf-8").strip()
pr={**voz.cargar_pronunciacion(),"Webhook":"Güébjuk","IF":"if","CRM":"ce erre eme"}
print(len(voz.preparar(t,pr)[0]),"caracteres")
w=voz.motor_elevenlabs(t,"Iq9IDbsAh0XiIAKtSuSg",P/"assets/voz.mp3",pr)
(P/"assets/transcript.json").write_text(json.dumps(w,ensure_ascii=False,indent=1),encoding="utf-8")
print(" ".join(f"{x['text']}@{x['start']:.2f}-{x['end']:.2f}" for x in w))
