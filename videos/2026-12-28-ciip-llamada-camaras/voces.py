"""Genera la narracion (Angelica) y convierte la voz del encapuchado (Renata). Gasta creditos de ElevenLabs.

Aprobado por el usuario el 2026-12-28 (~230 creditos). Lo ya generado no se vuelve a pedir.
"""
import os
import subprocess
import sys
from pathlib import Path

P = Path(__file__).resolve().parent
sys.path.insert(0, str(P.parents[1] / "herramientas"))
os.environ["DEEPGRAM_API_KEY"] = ""  # solo se aprobo ElevenLabs: sin transcripcion de comprobacion
os.environ["ELEVENLABS_MODEL"] = "eleven_v3"
import requests
import voz

voz.cargar_env()
NARRADORA, MAMA = "twZzvyYIl5ntDHC1Vatv", "vTh15aXpXCElYDOJnJK0"
FRASES = [
    "Imagínate que tu mamá te manda un audio diciendo:",
    "Reconoces su voz, así que inmediatamente sacas tu celular.",
    "Pero hay un pequeño problema.",
    "¡Esa no era tu mamá!",
]
D = P / "audio"
D.mkdir(exist_ok=True)

for i, frase in enumerate(FRASES, 1):
    mp3 = D / f"narradora-{i}.mp3"
    if not mp3.exists():
        voz.motor_elevenlabs(frase, NARRADORA, mp3, voz.cargar_pronunciacion())

original = D / "chico-original.wav"
if not original.exists():
    subprocess.run(["ffmpeg", "-v", "error", "-ss", "6.25", "-t", "3.28", "-i", sys.argv[1],
                    "-ac", "1", "-ar", "44100", str(original)], check=True)
mama = D / "mama.mp3"
if not mama.exists():
    with original.open("rb") as f:
        r = requests.post(f"https://api.elevenlabs.io/v1/speech-to-speech/{MAMA}",
                          params={"output_format": "mp3_44100_128"},
                          headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"]},
                          files={"audio": f},
                          data={"model_id": "eleven_multilingual_sts_v2", "remove_background_noise": "true"},
                          timeout=300)
    if r.status_code != 200:
        sys.exit(f"Conversion de voz: HTTP {r.status_code}: {r.text[:200]}")
    mama.write_bytes(r.content)

for a in sorted(D.glob("*.mp3")):
    dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(a)],
                         capture_output=True, text=True).stdout.strip()
    print(a.name, dur)
