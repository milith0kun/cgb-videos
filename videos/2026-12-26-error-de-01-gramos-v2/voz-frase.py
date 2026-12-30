"""Repite solo la frase de los programas para corregir «QGIS» (gasta créditos): python voz-frase.py <toma> "<como se dice QGIS>" """
import json, os, sys
from pathlib import Path
P=Path(__file__).resolve().parent; sys.path.insert(0,str(P.parents[1]/"herramientas")); sys.stdout.reconfigure(encoding="utf-8")
import voz
os.environ.update(ELEVENLABS_MODEL="eleven_v3",ELEVENLABS_STABILITY="0.5"); voz.cargar_env(); toma,q=sys.argv[1:3]
t="[cheerful] Con Leapfrog Geo, Datamine, Vulcan, QGIS, Dips y Python."; pr=voz.cargar_pronunciacion()|{"QGIS":q,"Vulcan":"Vúlcan","Datamine":"Dátamain"}
print(len(voz.preparar(t,pr)[0]),"caracteres")
w=voz.motor_elevenlabs(t,"Iq9IDbsAh0XiIAKtSuSg",P/f"assets/voz-{toma}.mp3",pr)
(P/f"assets/transcript-{toma}.json").write_text(json.dumps(w,ensure_ascii=False,indent=1),encoding="utf-8")
print(" ".join(f"{x['text']}@{x['start']:.2f}-{x['end']:.2f}" for x in w))
