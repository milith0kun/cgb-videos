"""Transcribe con ElevenLabs Scribe la explicacion de la pared (16,3 a 42,9 s del original). Gasta creditos.

Aprobado por el usuario el 2026-12-28. Si ya existe audio/pared.json no se vuelve a pedir.
"""
import json
import os
import subprocess
import sys
from pathlib import Path

P = Path(__file__).resolve().parent
sys.path.insert(0, str(P.parents[1] / "herramientas"))
import requests
import voz

voz.cargar_env()
salida = P / "audio" / "pared.json"
if not salida.exists():
    wav = P / "audio" / "pared.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "16.3", "-t", "26.64", "-i", sys.argv[1],
                    "-vn", "-ac", "1", "-ar", "16000", str(wav)], check=True)
    with wav.open("rb") as f:
        r = requests.post("https://api.elevenlabs.io/v1/speech-to-text",
                          headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"]}, files={"file": f},
                          data={"model_id": "scribe_v1", "language_code": "es", "timestamps_granularity": "word",
                                "tag_audio_events": "false"}, timeout=300)
    if r.status_code != 200:
        sys.exit(f"Transcripcion: HTTP {r.status_code}: {r.text[:200]}")
    salida.write_text(json.dumps(r.json(), ensure_ascii=False, indent=1), encoding="utf-8")

d = json.loads(salida.read_text(encoding="utf-8"))
# Tiempos ya en la linea del video final (original + 1,8 s de pausa)
print(" ".join(f"{w['text']}[{w['start'] + 18.1:.2f}-{w['end'] + 18.1:.2f}]" for w in d["words"] if w["type"] == "word"))
