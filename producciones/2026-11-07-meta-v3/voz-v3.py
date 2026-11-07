"""V3: corrige frases concretas de la voz sin regenerar el resto.

Se vuelven a sintetizar con Deepgram Aura-2 Celeste solo:
- la frase final de todos los videos ("<institución>, una institución de CGB Academy."),
  ahora pronunciada «Cegebé Académi» de corrido;
- en software, la frase con n8n («n ocho n»);
- en geo, la frase con Leapfrog Geo.

La frase nueva se coloca en el mismo inicio que la original. Así no cambia el tiempo de
ninguna escena anterior. Cada toma se valida con Nova-3 antes de aceptarla.
"""
import importlib.util, json, re, subprocess, sys
from pathlib import Path
import numpy as np
from scipy.io import wavfile

sys.stdout.reconfigure(encoding="utf-8")
BASE = Path(__file__).resolve().parent
ROOT = BASE.parent.parent
sp = importlib.util.spec_from_file_location("voz", ROOT / "herramientas/voz.py")
voz = importlib.util.module_from_spec(sp); sp.loader.exec_module(voz)
voz.cargar_env()
PRON = voz.cargar_pronunciacion()
SR = 48000
VOZ = "aura-2-celeste-es"
MUSICA = {"azure": "tech-2", "bio": "ambient-2", "datos": "tech-2", "trading": "corporate-3", "geo": "corporate-3", "software": "tech-2"}
COLA = 1.30  # segundos de cierre tras la última palabra (igual que v2)

# Comprobaciones de la transcripción de cada frase nueva
INSTITUCION = {"azure": ("latam",), "datos": ("latam",), "trading": ("latam",), "software": ("latam",),
               "bio": ("biomedic", "learning"), "geo": ("geomina", "latam")}
def valida_cierre_de(key):
    return lambda t: "cgb" in t and "academy" in t and "cybic" not in t and "una institución de" in t \
        and " es una" not in t and all(x in t for x in INSTITUCION[key])
def valida_n8n(t):     return all(x in t for x in ("conecta herramientas como", "n8n", "python"))
def valida_leap(t):    return "conoce" in t and ("lipfro" in t or "frog" in t) and any(x in t for x in ("gio", "yío", "geo", "yio")) and "desw" in t
OBJETIVOS = {"software": [("n8n", valida_n8n)], "geo": [("Leapfrog", valida_leap)]}


def decode(p: Path) -> np.ndarray:
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(p), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def write_wav(x: np.ndarray, p: Path):
    wavfile.write(p, SR, (np.clip(x, -1, 1) * 32767).astype(np.int16))


def db_frames(x, t0, t1, hop=0.01):
    i0, i1 = max(0, int(t0 * SR)), min(len(x), int(t1 * SR))
    n = int(hop * SR); out = []
    for i in range(i0, max(i0, i1 - n), n):
        seg = x[i:i + n]; out.append((i / SR, 20 * np.log10(np.sqrt(np.mean(seg ** 2)) + 1e-9)))
    return out


def quietest(x, t0, t1):
    f = db_frames(x, t0, t1); return min(f, key=lambda a: a[1])[0] + 0.005 if f else t0


def onset(x, t0, t1, thr=-42):
    return next((t for t, d in db_frames(x, t0, t1) if d > thr), None)


def offset(x, t0, t1, thr=-42):
    f = [t for t, d in db_frames(x, t0, t1) if d > thr]; return f[-1] + 0.01 if f else None


def speech_rms(x):
    f = [d for _, d in db_frames(x, 0, len(x) / SR) if d > -40]
    return np.mean(f) if f else -30


def tts_take(texto: str, tmp: Path):
    hablado, _, _ = voz.preparar(texto, PRON)
    voz.deepgram_tts(hablado, VOZ, tmp)
    stt = voz.deepgram_stt(tmp)
    return hablado, " ".join(w["text"] for w in stt), decode(tmp)


def atempo(x: np.ndarray, factor: float, tmp: Path) -> np.ndarray:
    write_wav(x, tmp)
    out = tmp.with_name(tmp.stem + "-t.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(tmp), "-af", f"atempo={factor:.4f}", str(out)], check=True)
    return decode(out)


def sentences(words):
    out, cur = [], []
    for i, w in enumerate(words):
        cur.append(i)
        if re.search(r"[.!?]$", w["text"]):
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out


def procesar(key: str):
    d = ROOT / f"videos/2026-11-07-meta-{key}-v3"
    tmpd = d / "assets/_voz-v3"; tmpd.mkdir(exist_ok=True)
    tr = json.loads((d / "assets/transcript.json").read_text(encoding="utf-8"))
    x = decode(d / "assets/voz.mp3")
    sents = sentences(tr)
    objetivos = [(len(sents) - 1, valida_cierre_de(key))]
    for palabra, val in OBJETIVOS.get(key, []):
        idx = next(i for i, s in enumerate(sents) if any(tr[j]["text"].startswith(palabra) for j in s))
        objetivos.append((idx, val))
    informe = {"proyecto": d.name, "frases": []}
    y = x.copy()
    final = None
    t = json.loads((d / "timeline.json").read_text(encoding="utf-8"))
    desplazar = []  # (tiempo original de corte, segundos insertados)
    # de atrás hacia delante: un desplazamiento no altera las posiciones ya medidas antes
    for si, val in sorted(objetivos, reverse=True):
        idx = sents[si]; i0, i1 = idx[0], idx[-1] + 1
        texto = " ".join(tr[j]["text"] for j in idx)
        prev_end = tr[i0 - 1]["end"] if i0 else 0
        cut_a = quietest(x, max(0, prev_end - 0.1), tr[i0]["start"] + 0.05)
        on_o = onset(x, cut_a, cut_a + 1.5)
        ultima = i1 == len(tr)
        if not ultima:
            cut_b = quietest(x, tr[i1 - 1]["end"] - 0.05, tr[i1]["start"] + 0.05)
            next_on = onset(x, cut_b, cut_b + 1.5)
            off_o = offset(x, cut_a, cut_b)
        else:
            cut_b, next_on, off_o = len(x) / SR, None, offset(x, cut_a, len(x) / SR)
        # Tomas hasta que Nova-3 confirme la pronunciación (máximo 10). En frases intermedias se
        # reúnen hasta 3 tomas válidas y se elige la más corta, para no desplazar lo que sigue.
        validas = []
        for intento in range(10):
            hablado, oido, seg = tts_take(texto, tmpd / f"s{si}-{intento}.wav")
            ok = val(oido.lower())
            a, b = onset(seg, 0, len(seg) / SR), offset(seg, 0, len(seg) / SR)
            seg = seg[max(0, int((a - 0.03) * SR)): int((b + 0.08) * SR)]
            print(f"  {key} frase {si} toma {intento}: {'OK' if ok else '--'} {len(seg)/SR:.2f}s «{oido}»")
            if ok:
                validas.append((len(seg), hablado, oido, seg, intento))
                if ultima or len(validas) == 3 or len(seg) / SR <= (next_on - 0.14 - on_o):
                    break
        if not validas:
            raise SystemExit(f"{key}: ninguna toma superó la validación de «{texto}»")
        _, hablado, oido, seg, intento = min(validas, key=lambda v: v[0])
        # mismo nivel de habla que la frase original
        orig = x[int(on_o * SR): int(off_o * SR)]
        seg = seg * (10 ** ((speech_rms(orig) - speech_rms(seg)) / 20))
        tempo, delta = 1.0, 0.0
        if not ultima:
            disponible = next_on - 0.14 - on_o
            largo = len(seg) / SR
            if largo > disponible:
                tempo = min(1.05, largo / disponible)  # compresión imperceptible
                if tempo > 1.0:
                    seg = atempo(seg, tempo, tmpd / f"s{si}-fit.wav")
                delta = round(max(0.0, len(seg) / SR - disponible), 3)
        # sustituir: silencio entre los cortes y la frase nueva en el inicio original
        ia, ib, io = int(cut_a * SR), int(cut_b * SR), int(on_o * SR)
        if ultima:
            y = np.concatenate([y[:ia], np.zeros(io - ia, np.float32), seg, np.zeros(int(0.35 * SR), np.float32)])
            final = (io + len(seg)) / SR
        else:
            if delta:
                y = np.concatenate([y[:ib], np.zeros(int(delta * SR), np.float32), y[ib:]])
                desplazar.append((cut_b, delta))
                if final is not None:
                    final += delta
            ib2 = ib + int(delta * SR)
            y[ia:ib2] = 0
            y[io: io + len(seg)] += seg
        informe["frases"].append({"texto": texto, "hablado": hablado, "nova3": oido, "toma": intento,
                                  "inicio": round(on_o, 3), "fin_original": round(off_o, 3),
                                  "fin_nuevo": round(on_o + len(seg) / SR, 3), "tempo": round(tempo, 3), "silencio_insertado": delta if not ultima else 0,
                                  "indices": [i0, i1]})
    # escribir audio
    wav = d / "assets/voz-v3.wav"; write_wav(y, wav)
    voz.a_mp3(wav, d / "assets/voz.mp3")
    # nueva alineación: solo cambian las palabras de las frases sustituidas
    guion_txt = " ".join(w["text"] for w in tr)
    hablado, guion, mapa = voz.preparar(guion_txt, PRON)
    stt = voz.deepgram_stt(wav)
    nuevo = voz.alinear(guion, mapa, hablado.split(), stt)
    deriva = []
    reemplazadas = {j for f in informe["frases"] for j in range(*f["indices"])}
    for corte, dt in desplazar:
        for w in tr:
            if w["start"] >= corte:
                w["start"], w["end"] = round(w["start"] + dt, 3), round(w["end"] + dt, 3)
        for sc in t["scenes"]:
            if sc["start"] >= corte:
                sc["start"] = round(sc["start"] + dt, 3)
            elif sc["start"] + sc["duration"] > corte:
                sc["duration"] = round(sc["duration"] + dt, 3)
    for j, w in enumerate(tr):
        if j in reemplazadas:
            w["start"], w["end"] = round(nuevo[j]["start"], 3), round(nuevo[j]["end"], 3)
        else:
            deriva.append(abs(nuevo[j]["start"] - w["start"]))
    (d / "assets/transcript.json").write_text(json.dumps(tr, ensure_ascii=False, indent=2), encoding="utf-8")
    informe["nova3_completa"] = " ".join(w["text"] for w in stt)
    informe["deriva_media_palabras_intactas"] = round(float(np.median(deriva)), 3)
    audio = round(len(y) / SR, 3)
    duracion = round(final + COLA, 2)
    t["audio"], t["duration"] = audio, duracion
    t["scenes"][-1]["duration"] = round(duracion - t["scenes"][-1]["start"], 3)
    (d / "timeline.json").write_text(json.dumps(t, ensure_ascii=False, indent=2), encoding="utf-8")
    # música a la nueva duración
    subprocess.run([str(ROOT / ".venv/Scripts/python.exe"), str(ROOT / "kits/explicativos/musica/biblioteca.py"), "pista",
                    MUSICA[key], str(duracion), str(d / "assets/musica.wav")], check=True, capture_output=True)
    informe.update(audio=audio, duracion=duracion, ultima_palabra=round(final, 3), desplazamientos=desplazar)
    wav.unlink()
    (BASE / "logs" / f"{key}-voz.json").write_text(json.dumps(informe, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"{key}: audio {audio}s, duración {duracion}s, deriva {informe['deriva_media_palabras_intactas']}s")


if __name__ == "__main__":
    for k in (sys.argv[1:] or ["azure", "bio", "datos", "trading", "geo", "software"]):
        procesar(k)
