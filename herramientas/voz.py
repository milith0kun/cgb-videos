"""Genera voz en off y tiempos por palabra para HyperFrames, explicativos y collage.

Uso (desde la carpeta VideosCGB):

    npm run voz -- videos/mi-video videos/mi-video/guion/voz.txt
    npm run voz -- videos/mi-collage videos/mi-collage/guion/voz.txt --motor deepgram
    npm run voz -- videos/mi-video guion.txt --voz aura-2-luciano-es
    npm run voces                          # lista de voces
    npm run muestras-voz -- "Texto"        # una muestra por voz en muestras-voz/

HyperFrames escribe en <proyecto>/assets/:
    voz.mp3            narración
    transcript.json    [{id, text, start, end}] en segundos, con la ortografía del guion

y reescribe el arreglo PALABRAS de compositions/subtitulos.html.

Explicativos y collages escriben voz/voz.wav y voz/timeline.json y .js.
Para Remotion, copia el audio a public/voz/ y usa los tiempos en la composición.
Deepgram guarda el reconocimiento real en <nombre>.nova3.json, al lado del MP3.

Motores:
    deepgram    DESACTIVADO para voz: Deepgram solo transcribe (Nova-3)
    edge        gratis, sin clave; no oficial (solo prototipos)
    elevenlabs  ELEVENLABS_API_KEY + ELEVENLABS_VOICE_ID

Pronunciación: marca/pronunciacion.json mapea cómo se escribe → cómo se dice
("CIIP": "sip"). Los subtítulos siempre muestran lo escrito en el guion.
"""

from __future__ import annotations

import argparse
import asyncio
import base64
import difflib
import json
import os
import re
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
MOTORES = ("deepgram", "edge", "elevenlabs")

VOCES = {
    # Deepgram Aura-2 (español)
    "aura-2-selena-es": "Deepgram · latinoamericana · femenina joven · cercana, tranquila",
    "aura-2-aquila-es": "Deepgram · latinoamericana · masculina · expresiva, entusiasta",
    "aura-2-celeste-es": "Deepgram · colombiana · femenina joven · enérgica, positiva",
    "aura-2-gloria-es": "Deepgram · colombiana · femenina joven · natural, fluida",
    "aura-2-luciano-es": "Deepgram · mexicana · masculina · carismática, enérgica",
    "aura-2-javier-es": "Deepgram · mexicana · masculina · profesional, cercana",
    "aura-2-sirio-es": "Deepgram · mexicana · masculina · barítono, calmada",
    "aura-2-valerio-es": "Deepgram · mexicana · masculina · grave, experta",
    "aura-2-olivia-es": "Deepgram · mexicana · femenina · cálida, expresiva",
    "aura-2-estrella-es": "Deepgram · mexicana · femenina madura · natural",
    "aura-2-antonia-es": "Deepgram · argentina · femenina · entusiasta, profesional",
    # Edge (Microsoft, gratis)
    "es-PE-CamilaNeural": "Edge · Perú · femenina",
    "es-PE-AlexNeural": "Edge · Perú · masculina",
    "es-MX-DaliaNeural": "Edge · México · femenina",
    "es-CO-SalomeNeural": "Edge · Colombia · femenina",
}


def cargar_env() -> None:
    try:
        from dotenv import load_dotenv
    except ImportError:
        return
    load_dotenv(RAIZ / ".env")


def leer_texto(entrada: str) -> str:
    ruta = Path(entrada)
    if ruta.suffix.lower() in {".txt", ".md"}:
        if not ruta.is_file():
            raise FileNotFoundError(f"No existe el guion: {ruta}")
        return ruta.read_text(encoding="utf-8").strip()
    return entrada.strip()


def norm(palabra: str) -> str:
    s = unicodedata.normalize("NFD", palabra.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9ñ%]", "", s)


def cargar_pronunciacion() -> dict[str, str]:
    ruta = RAIZ / "marca" / "pronunciacion.json"
    if not ruta.exists():
        return {}
    datos = json.loads(ruta.read_text(encoding="utf-8"))
    return {k: v for k, v in datos.items() if not k.startswith("_")}


def preparar(texto: str, pron: dict[str, str]):
    """Devuelve (texto_hablado, palabras_guion, mapa hablado→guion)."""
    guion = texto.split()
    hablado: list[str] = []
    mapa: list[int] = []
    for i, w in enumerate(guion):
        m = re.match(r"^([¿¡\"'(«]*)(.*?)([.,;:!?¡¿\"')»…]*)$", w)
        pre, nucleo, post = m.groups() if m else ("", w, "")
        dicho = pron.get(nucleo, nucleo)
        partes = f"{pre}{dicho}{post}".split()
        hablado.extend(partes)
        mapa.extend([i] * len(partes))
    return " ".join(hablado), guion, mapa


def alinear(guion: list[str], mapa: list[int], hablado: list[str], stt: list[dict]) -> list[dict]:
    """Asigna a cada palabra del guion los tiempos de las palabras reconocidas."""
    a = [norm(w) for w in hablado]
    b = [norm(w["text"]) for w in stt]
    tiempos: list[tuple[float, float] | None] = [None] * len(hablado)
    for bloque in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        tag, i1, i2, j1, j2 = bloque
        if tag == "equal":
            for k in range(i2 - i1):
                tiempos[i1 + k] = (stt[j1 + k]["start"], stt[j1 + k]["end"])
        elif tag == "replace" and j2 > j1:
            # reparte el tramo reconocido entre las palabras habladas del tramo
            ini, fin = stt[j1]["start"], stt[j2 - 1]["end"]
            n = i2 - i1
            for k in range(n):
                tiempos[i1 + k] = (ini + (fin - ini) * k / n, ini + (fin - ini) * (k + 1) / n)
    # rellena huecos interpolando entre vecinos conocidos
    for i, t in enumerate(tiempos):
        if t is None:
            prev = next((tiempos[j][1] for j in range(i - 1, -1, -1) if tiempos[j]), 0.0)
            nxt = next((tiempos[j][0] for j in range(i + 1, len(tiempos)) if tiempos[j]), prev + 0.3)
            tiempos[i] = (prev, max(prev + 0.05, nxt))
    salida: dict[int, list[float]] = {}
    for k, gi in enumerate(mapa):
        s, e = tiempos[k]
        if gi in salida:
            salida[gi][1] = max(salida[gi][1], e)
        else:
            salida[gi] = [s, e]
    return [{"text": guion[i], "start": salida[i][0], "end": salida[i][1]} for i in sorted(salida)]


# ---------------------------------------------------------------- Deepgram
def _dg_clave() -> str:
    clave = os.environ.get("DEEPGRAM_API_KEY")
    if not clave:
        sys.exit("Falta DEEPGRAM_API_KEY en VideosCGB/.env")
    return clave


def deepgram_tts(texto: str, voz: str, wav: Path) -> None:
    import requests

    if len(texto) > 2000:
        sys.exit(f"Deepgram acepta hasta 2000 caracteres por pedido; el guion tiene {len(texto)}. Divídelo.")
    r = requests.post(
        "https://api.deepgram.com/v1/speak",
        params={"model": voz, "encoding": "linear16", "sample_rate": 48000, "container": "wav"},
        headers={"Authorization": f"Token {_dg_clave()}", "Content-Type": "application/json"},
        json={"text": texto},
        timeout=300,
    )
    if r.status_code != 200:
        sys.exit(f"Deepgram TTS respondió HTTP {r.status_code}")
    wav.write_bytes(r.content)


def deepgram_stt(audio: Path) -> list[dict]:
    import requests

    r = requests.post(
        "https://api.deepgram.com/v1/listen",
        params={"model": "nova-3", "language": "es", "punctuate": "true"},
        headers={"Authorization": f"Token {_dg_clave()}", "Content-Type": "audio/wav"},
        data=audio.read_bytes(),
        timeout=300,
    )
    if r.status_code != 200:
        sys.exit(f"Deepgram STT respondió HTTP {r.status_code}")
    alt = r.json()["results"]["channels"][0]["alternatives"][0]
    return [
        {"text": w.get("punctuated_word") or w["word"], "start": w["start"], "end": w["end"]}
        for w in alt.get("words") or []
    ]


def a_mp3(wav: Path, mp3: Path) -> None:
    subprocess.run(
        ["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav), "-c:a", "libmp3lame", "-b:a", "192k", str(mp3)],
        check=True,
    )


def motor_deepgram(texto: str, voz: str, salida: Path, pron: dict[str, str]) -> list[dict]:
    hablado, guion, mapa = preparar(texto, pron)
    with tempfile.TemporaryDirectory() as tmp:
        wav = Path(tmp) / "voz.wav"
        deepgram_tts(hablado, voz, wav)
        stt = deepgram_stt(wav)
        if not stt:
            sys.exit("Nova-3 no reconoció palabras. Revisa el guion y el audio antes de sincronizar.")
        a_mp3(wav, salida)
    # La alineación repone el guion original. Guarda aparte lo que Nova-3 entendió.
    reconocimiento = salida.with_suffix(".nova3.json")
    reconocimiento.write_text(json.dumps(stt, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Reconocimiento de Nova-3: {reconocimiento}")
    return alinear(guion, mapa, hablado.split(), stt)


# ---------------------------------------------------------------- edge-tts
async def _edge(texto: str, voz: str, velocidad: str, salida: Path) -> list[dict]:
    import edge_tts

    comunicar = edge_tts.Communicate(texto, voz, rate=velocidad, boundary="WordBoundary")
    palabras: list[dict] = []
    with salida.open("wb") as f:
        async for chunk in comunicar.stream():
            if chunk["type"] == "audio":
                f.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                inicio = chunk["offset"] / 10_000_000  # ticks de 100 ns → s
                fin = inicio + chunk["duration"] / 10_000_000
                palabras.append({"text": chunk["text"], "start": inicio, "end": fin})
    return palabras


def motor_edge(texto: str, voz: str, velocidad: str, salida: Path, pron: dict[str, str]) -> list[dict]:
    hablado, guion, mapa = preparar(texto, pron)
    stt = asyncio.run(_edge(hablado, voz, velocidad, salida))
    return alinear(guion, mapa, hablado.split(), stt)


# ---------------------------------------------------------------- ElevenLabs
def verificar_con_nova3(audio: Path) -> None:
    """Guarda lo que Nova-3 entiende, para comprobar las marcas antes de aceptar la voz."""
    if not os.environ.get("DEEPGRAM_API_KEY"):
        print("Aviso: sin DEEPGRAM_API_KEY no se comprobó la pronunciación con Nova-3.")
        return
    with tempfile.TemporaryDirectory() as tmp:
        wav = Path(tmp) / "voz.wav"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(audio), "-ac", "1", str(wav)], check=True)
        stt = deepgram_stt(wav)
    reconocimiento = audio.with_suffix(".nova3.json")
    reconocimiento.write_text(json.dumps(stt, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Reconocimiento de Nova-3: {reconocimiento}")
    print("Nova-3 entendió: " + " ".join(w["text"] for w in stt))


ETIQUETA_V3 = re.compile(r"^\[[^\]]+\]$")


def cuerpo_elevenlabs(hablado: str) -> dict:
    """Modelo y ajustes de expresión opcionales desde el entorno (ELEVENLABS_STABILITY, _STYLE, _SPEED, _SIMILARITY)."""
    cuerpo = {"text": hablado, "model_id": os.environ.get("ELEVENLABS_MODEL", "eleven_multilingual_v2")}
    ajustes = {}
    for var, clave in (("ELEVENLABS_STABILITY", "stability"), ("ELEVENLABS_STYLE", "style"),
                       ("ELEVENLABS_SPEED", "speed"), ("ELEVENLABS_SIMILARITY", "similarity_boost")):
        if os.environ.get(var):
            ajustes[clave] = float(os.environ[var])
    if ajustes:
        cuerpo["voice_settings"] = ajustes
    return cuerpo


def sin_etiquetas(palabras: list[dict]) -> list[dict]:
    """Las etiquetas de emoción de eleven_v3 ([excited], [pause]…) se dicen al modelo, no se muestran en subtítulos."""
    return [w for w in palabras if not ETIQUETA_V3.match(w["text"].strip())]


def motor_elevenlabs(texto: str, voz: str | None, salida: Path, pron: dict[str, str]) -> list[dict]:
    import requests

    clave = os.environ.get("ELEVENLABS_API_KEY")
    voz_id = voz if voz and not voz.startswith(("es-", "aura")) else os.environ.get("ELEVENLABS_VOICE_ID")
    if not clave or not voz_id:
        sys.exit("Falta ELEVENLABS_API_KEY o ELEVENLABS_VOICE_ID en VideosCGB/.env")
    hablado, guion, mapa = preparar(texto, pron)
    r = requests.post(
        f"https://api.elevenlabs.io/v1/text-to-speech/{voz_id}/with-timestamps",
        params={"output_format": "mp3_44100_128"},
        headers={"xi-api-key": clave, "Content-Type": "application/json"},
        json=cuerpo_elevenlabs(hablado),
        timeout=300,
    )
    if r.status_code != 200:
        sys.exit(f"ElevenLabs respondió HTTP {r.status_code}: {r.text[:200]}")
    datos = r.json()
    salida.write_bytes(base64.b64decode(datos["audio_base64"]))
    verificar_con_nova3(salida)
    al = datos["alignment"]
    stt: list[dict] = []
    actual, ini, fin = "", None, None
    for c, s, e in zip(
        al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
    ):
        if c.isspace():
            if actual:
                stt.append({"text": actual, "start": ini, "end": fin})
            actual, ini = "", None
            continue
        if ini is None:
            ini = s
        actual += c
        fin = e
    if actual:
        stt.append({"text": actual, "start": ini, "end": fin})
    return sin_etiquetas(alinear(guion, mapa, hablado.split(), stt))


# ---------------------------------------------------------------- subtítulos
MARCA_INI = "/* PALABRAS:INICIO */"
MARCA_FIN = "/* PALABRAS:FIN */"


def inyectar_en_subtitulos(proyecto: Path, palabras: list[dict]) -> Path | None:
    """Reemplaza el arreglo de palabras entre los marcadores de compositions/subtitulos.html."""
    escena = proyecto / "compositions" / "subtitulos.html"
    if not escena.exists():
        return None
    html = escena.read_text(encoding="utf-8")
    i, f = html.find(MARCA_INI), html.find(MARCA_FIN)
    if i < 0 or f < 0:
        return None
    filas = ",\n".join(
        f'      {{ text: {json.dumps(w["text"], ensure_ascii=False)}, start: {w["start"]}, end: {w["end"]} }}'
        for w in palabras
    )
    nuevo = html[: i + len(MARCA_INI)] + "\n" + filas + "\n      " + html[f:]
    escena.write_text(nuevo, encoding="utf-8")
    return escena


# ---------------------------------------------------------------- main
def generar(motor: str, texto: str, voz: str | None, velocidad: str, salida: Path) -> list[dict]:
    pron = cargar_pronunciacion()
    if motor == "elevenlabs":
        return motor_elevenlabs(texto, voz, salida, pron)
    if not voz:
        raise ValueError("Falta el nombre de la voz")
    if motor == "deepgram":
        # Regla del usuario (2026-12-18): Deepgram solo transcribe (Nova-3); no genera voz.
        raise ValueError("Deepgram solo se usa para transcribir, no para generar voz. Usa --motor elevenlabs o --motor edge si el usuario pidió voz.")
    if motor == "edge":
        return motor_edge(texto, voz, velocidad, salida, pron)
    raise ValueError("Motor de voz desconocido")


def motor_de(voz: str | None, preferido: str) -> str:
    if not voz:
        return preferido
    if voz.startswith("aura"):
        return "deepgram"
    if voz.startswith("es-"):
        return "edge"
    return preferido


def elegir_voz(motor: str, explicita: str | None) -> str | None:
    if explicita:
        return explicita
    if motor == "deepgram":
        return os.environ.get("DEEPGRAM_VOZ") or "aura-2-celeste-es"
    if motor == "edge":
        return os.environ.get("VOZ_POR_DEFECTO") or "es-PE-CamilaNeural"
    return os.environ.get("ELEVENLABS_VOICE_ID")


def resolver_voz(motor: str | None, explicita: str | None) -> tuple[str, str | None]:
    """Una voz explícita permite inferir el motor solo si falta --motor."""
    if motor is None:
        motor = motor_de(explicita, os.environ.get("VOZ_MOTOR") or "deepgram")
    if motor not in MOTORES:
        raise ValueError("VOZ_MOTOR debe ser deepgram, edge o elevenlabs")
    voz = elegir_voz(motor, explicita)
    if motor_de(voz, motor) != motor:
        raise ValueError(f"La voz es incompatible con el motor {motor}. Revisa --motor, --voz y la configuración.")
    return motor, voz


def es_collage_remotion(proyecto: Path) -> bool:
    """Reconoce la estructura del estudio de collage sin exigir una escena HTML."""
    if not all((proyecto / ruta).is_file() for ruta in ("src/Collage.tsx", "src/Root.tsx", "package.json")):
        return False
    try:
        paquete = json.loads((proyecto / "package.json").read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        return False
    if not isinstance(paquete, dict):
        return False
    for campo in ("dependencies", "devDependencies"):
        dependencias = paquete.get(campo)
        if isinstance(dependencias, dict):
            version = dependencias.get("remotion")
            if isinstance(version, str) and version.strip():
                return True
    return False


def main() -> None:
    for flujo in (sys.stdout, sys.stderr):
        try:
            flujo.reconfigure(encoding="utf-8")
        except AttributeError:
            pass
    cargar_env()
    p = argparse.ArgumentParser(description="Voz y tiempos para HyperFrames, explicativos y collages Remotion")
    p.add_argument("proyecto", nargs="?", help="Carpeta del video, p. ej. videos/2026-11-promo")
    p.add_argument("texto", nargs="?", help="Texto directo o ruta a un .txt con el guion")
    p.add_argument("--motor", choices=MOTORES, help="Deepgram no genera voz (solo transcribe); indica elevenlabs o edge")
    p.add_argument("--voz", default=None, help="Id de voz (ver --listar-voces)")
    p.add_argument("--velocidad", default="+0%", help="Solo edge: -10%%, +5%%, etc.")
    p.add_argument("--nombre", default="voz", help="Nombre base del audio (por defecto voz.mp3)")
    p.add_argument("--listar-voces", action="store_true")
    p.add_argument("--muestras", action="store_true", help="Genera una muestra por voz Deepgram en muestras-voz/")
    a = p.parse_args()

    if a.listar_voces:
        for v, d in VOCES.items():
            print(f"{v:22} {d}")
        return

    if a.muestras:
        if a.motor not in (None, "deepgram") or a.voz:
            p.error("--muestras genera todas las voces de Deepgram. Omite --voz y usa --motor deepgram.")
        texto = leer_texto(a.proyecto or "Hola, te damos la bienvenida a CGB Academy.")
        carpeta = RAIZ / "muestras-voz"
        carpeta.mkdir(exist_ok=True)
        for v in [v for v in VOCES if v.startswith("aura")]:
            generar("deepgram", texto, v, "+0%", carpeta / f"{v}.mp3")
            print(f"✓ muestras-voz/{v}.mp3  {VOCES[v]}")
        return

    if not a.proyecto:
        p.error("falta <proyecto>")

    try:
        motor, voz = resolver_voz(a.motor, a.voz)
    except ValueError as error:
        p.error(str(error))

    proyecto = Path(a.proyecto)
    if not proyecto.is_absolute():
        proyecto = (Path.cwd() / proyecto).resolve()

    # El estudio Remotion comparte el formato de tiempos del kit explicativo.
    collage = es_collage_remotion(proyecto)
    if not (proyecto / "index.html").exists() and (collage or (proyecto / "escena.html").is_file()):
        guion = proyecto / ("guion/voz.txt" if collage else "voz.txt")
        texto = leer_texto(a.texto or str(guion))
        vz = proyecto / "voz"
        vz.mkdir(exist_ok=True)
        mp3 = vz / "voz.mp3"
        palabras = generar(motor, texto, voz, a.velocidad, mp3)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp3), "-ac", "1", "-ar", "48000", str(vz / "voz.wav")], check=True)
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                    str(vz / "voz.wav")], capture_output=True, text=True).stdout.strip())
        tl = {"palabras": [{"w": w["text"], "s": round(w["start"], 3), "e": round(w["end"], 3)} for w in palabras],
              "dur": round(dur, 3), "fuente": f"{motor}:{voz}"}
        (vz / "timeline.json").write_text(json.dumps(tl, ensure_ascii=False, indent=1), encoding="utf-8")
        (vz / "timeline.js").write_text("window.TIMELINE = " + json.dumps(tl, ensure_ascii=False) + ";\n", encoding="utf-8")
        print(f"✓ voz/voz.wav · {dur:.1f} s · {len(palabras)} palabras · {motor}:{voz}")
        print(f"  ritmo: {len(palabras) / max(dur, 0.1):.2f} palabras/s (ideal 2,4–3,0)")
        if collage:
            print("Remotion: copia voz/voz.wav a public/voz/ y sincroniza la composición con voz/timeline.json.")
        return

    if not a.texto:
        p.error("falta <texto> (texto directo o ruta al guion .txt)")
    if not (proyecto / "index.html").exists():
        sys.exit(f"No se reconoce un proyecto HyperFrames, explicativo o de collage Remotion: {proyecto}")
    assets = proyecto / "assets"
    assets.mkdir(exist_ok=True)

    texto = leer_texto(a.texto)
    salida = assets / f"{a.nombre}.mp3"
    palabras = generar(motor, texto, voz, a.velocidad, salida)

    palabras = [
        {"id": f"w{i}", "text": w["text"], "start": round(w["start"], 3), "end": round(w["end"], 3)}
        for i, w in enumerate(palabras)
    ]
    transcript = assets / ("transcript.json" if a.nombre == "voz" else f"{a.nombre}.transcript.json")
    transcript.write_text(json.dumps(palabras, ensure_ascii=False, indent=1), encoding="utf-8")
    escena = inyectar_en_subtitulos(proyecto, palabras) if a.nombre == "voz" else None

    dur = palabras[-1]["end"] if palabras else 0
    rel = lambda x: x.relative_to(RAIZ) if x.is_relative_to(RAIZ) else x  # noqa: E731
    print(f"Audio:      {rel(salida)}")
    print(f"Transcript: {rel(transcript)}")
    if escena:
        print(f"Subtítulos: palabras inyectadas en {escena.name}")
    print(f"Palabras: {len(palabras)} · habla ≈ {dur:.2f} s · motor {motor} · voz {voz}")


if __name__ == "__main__":
    main()
