"""Voz ElevenLabs eleven_v3 (Diego energico) y tiempos por palabra. Gasta creditos: python voz.py"""
import json, os, sys
from pathlib import Path
P=Path(__file__).resolve().parent; sys.path.insert(0,str(P.parents[1]/"herramientas")); sys.stdout.reconfigure(encoding="utf-8")
import voz
os.environ.update(ELEVENLABS_MODEL="eleven_v3",ELEVENLABS_STABILITY="0.5"); voz.cargar_env()
t=(P/"guion/voz.txt").read_text(encoding="utf-8").strip(); print(len(t),"caracteres")
w=voz.motor_elevenlabs(t,"Iq9IDbsAh0XiIAKtSuSg",P/"assets/voz.mp3",{**voz.cargar_pronunciacion(),"Neo":"Nío","Matrix":"Méitrix","Nmap":"ene map","Burp":"Berp","Suite":"Suit","Wazuh":"Guasú","hacker":"jáquer"})
(P/"assets/transcript.json").write_text(json.dumps(w,ensure_ascii=False,indent=1),encoding="utf-8")
print(" ".join(f"{x['text']}@{x['start']:.2f}-{x['end']:.2f}" for x in w))
