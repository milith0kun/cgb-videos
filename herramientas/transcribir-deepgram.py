"""Transcribe videos con Deepgram Nova-3 (español) y guarda palabras con tiempos.

Uso: .venv\\Scripts\\python herramientas\\transcribir-deepgram.py <salida_dir> <video1> [video2 ...]
Lee DEEPGRAM_API_KEY del .env de la raíz. Nunca imprime la clave.
Escribe <salida_dir>/<nombre>.deepgram.json (respuesta completa) y <nombre>.txt (texto con minutos).
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import requests
from dotenv import dotenv_values

raiz = Path(__file__).resolve().parent.parent
clave = dotenv_values(raiz / ".env").get("DEEPGRAM_API_KEY", "").strip()
if not clave:
    sys.exit("Falta DEEPGRAM_API_KEY en .env")

salida = Path(sys.argv[1])
salida.mkdir(parents=True, exist_ok=True)

for video in map(Path, sys.argv[2:]):
    with tempfile.TemporaryDirectory() as tmp:
        wav = Path(tmp) / "audio.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(video), "-vn", "-ac", "1",
                        "-ar", "16000", str(wav)], check=True)
        r = requests.post(
            "https://api.deepgram.com/v1/listen",
            params={"model": "nova-3", "language": "es", "punctuate": "true",
                    "smart_format": "true", "utterances": "true", "filler_words": "true"},
            headers={"Authorization": f"Token {clave}", "Content-Type": "audio/wav"},
            data=wav.read_bytes(), timeout=300)
    if r.status_code != 200:
        # No mostrar la respuesta completa por si repite cabeceras; solo estado y mensaje.
        print(f"{video.name}: error {r.status_code} {r.text[:200]}")
        continue
    datos = r.json()
    nombre = video.stem
    (salida / f"{nombre}.deepgram.json").write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")
    alt = datos["results"]["channels"][0]["alternatives"][0]
    lineas = []
    for u in datos["results"].get("utterances", []):
        lineas.append(f"[{u['start']:6.2f}–{u['end']:6.2f}] {u['transcript']}")
    (salida / f"{nombre}.txt").write_text("\n".join(lineas) or alt["transcript"], encoding="utf-8")
    print(f"{nombre}: {len(alt.get('words', []))} palabras OK")
