"""Edición de grabaciones reales (una persona hablando) para HyperFrames.

    npm run grabacion -- analizar videos/<id> toma1.mp4 [toma2.mp4 ...]
    npm run grabacion -- montar videos/<id>
    npm run grabacion -- video-use videos/<id> <carpeta edit>/edl.json   (corte hecho con repos/video-use)

analizar: normaliza cada toma a 1080×1920 y 30 fps, saca una hoja de fotogramas y la
transcribe con Deepgram Nova-3 (consume créditos según los minutos). Deja cortes.json.
montar: une los tramos de cortes.json en assets/presentador.mp4, traslada los tiempos a
assets/transcript.json, rellena los subtítulos y ajusta las duraciones de index.html.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import voz

CIERRE = 2.5


def ffmpeg(*args: str) -> None:
    subprocess.run(["ffmpeg", "-y", "-v", "error", *args], check=True)


def duracion(ruta: Path) -> float:
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(ruta)],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def analizar(proyecto: Path, videos: list[Path], transcribir=None) -> None:
    transcribir = transcribir or voz.deepgram_stt
    for v in videos:
        if not v.is_file():
            sys.exit(f"No existe la grabación: {v}")
    assets, analisis = proyecto / "assets", proyecto / "analisis"
    assets.mkdir(exist_ok=True)
    analisis.mkdir(exist_ok=True)
    cortes = []
    for n, original in enumerate(videos, 1):
        toma = assets / f"toma-{n}.mp4"
        ffmpeg("-i", str(original), "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30",
               "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-g", "30",
               "-c:a", "aac", "-ar", "48000", "-ac", "1", "-b:a", "192k", str(toma))
        dur = duracion(toma)
        ffmpeg("-i", str(toma), "-vf", f"fps=20/{dur:.3f},scale=270:480,tile=5x4", "-frames:v", "1",
               str(analisis / f"toma-{n}-hoja.jpg"))
        with tempfile.TemporaryDirectory() as tmp:
            wav = Path(tmp) / "audio.wav"
            ffmpeg("-i", str(toma), "-vn", "-ac", "1", "-ar", "16000", str(wav))
            palabras = transcribir(wav)
        (analisis / f"toma-{n}.json").write_text(json.dumps(palabras, ensure_ascii=False, indent=1), encoding="utf-8")
        lineas = [f"{p['start']:7.2f} {p['end']:7.2f}  {p['text']}" for p in palabras]
        (analisis / f"toma-{n}.txt").write_text("\n".join(lineas), encoding="utf-8")
        cortes.append({"toma": n, "desde": 0, "hasta": round(dur, 2)})
        print(f"toma {n}: {original.name} · {dur:.1f} s · {len(palabras)} palabras")
    destino = proyecto / "cortes.json"
    if not destino.exists():
        destino.write_text(json.dumps({"cortes": cortes, "correcciones": {}}, indent=2), encoding="utf-8")
    print("Mira analisis/*-hoja.jpg y *.txt, elige las tomas útiles en cortes.json y ejecuta «montar».")


def correcciones_de_marca() -> dict[str, str]:
    datos = json.loads((voz.RAIZ / "marca" / "correcciones-transcripcion.json").read_text(encoding="utf-8-sig"))
    return {k: v for k, v in datos.items() if not k.startswith("_")}


def trasladar(cortes: list[dict], transcripciones: dict[int, list[dict]], correcciones: dict[str, str]) -> list[dict]:
    """Pasa las palabras de cada tramo al tiempo del montaje."""
    salida, base = [], 0.0
    for c in cortes:
        largo = c["hasta"] - c["desde"]
        for p in transcripciones[c["toma"]]:
            if not c["desde"] <= (p["start"] + p["end"]) / 2 < c["hasta"]:
                continue
            texto = p["text"]
            for mal, bien in correcciones.items():
                texto = re.sub(rf"(?<!\w){re.escape(mal)}(?!\w)", bien, texto, flags=re.IGNORECASE)
            salida.append({"id": f"w{len(salida)}", "text": texto,
                           "start": round(base + max(p["start"] - c["desde"], 0), 3),
                           "end": round(base + min(p["end"] - c["desde"], largo), 3)})
        base += largo
    return salida


def ajustar_duraciones(html: str, cuerpo: float) -> str:
    """Fija la duración de video, voz, logo, subtítulos, cierre y total."""
    def poner(t: str, ident: str, atributo: str, valor: float) -> str:
        patron = rf'(<[^>]*\bid="{ident}"[^>]*?\b{atributo}=")[\d.]+(")'
        return re.sub(patron, lambda m: f"{m[1]}{valor:.3f}{m[2]}", t, count=1)

    for ident in ("presentador", "voz", "logo", "subtitulos"):
        html = poner(html, ident, "data-duration", cuerpo)
    html = poner(html, "cierre", "data-start", cuerpo)
    return poner(html, "root", "data-duration", cuerpo + CIERRE)


def montar(proyecto: Path) -> None:
    datos = json.loads((proyecto / "cortes.json").read_text(encoding="utf-8-sig"))
    cortes = datos["cortes"]
    if not cortes:
        sys.exit("cortes.json no tiene tramos.")
    tomas = sorted({c["toma"] for c in cortes})
    for c in cortes:
        toma = proyecto / "assets" / f"toma-{c['toma']}.mp4"
        if not toma.is_file() or not 0 <= c["desde"] < c["hasta"] <= duracion(toma) + 0.05:
            sys.exit(f"Tramo inválido en cortes.json: {c}")
    entradas, filtros, union = [], [], ""
    for i, c in enumerate(cortes):
        largo = c["hasta"] - c["desde"]
        entradas += ["-ss", str(c["desde"]), "-t", f"{largo:.3f}", "-i", str(proyecto / "assets" / f"toma-{c['toma']}.mp4")]
        filtros.append(f"[{i}:v]setpts=PTS-STARTPTS[v{i}];[{i}:a]asetpts=PTS-STARTPTS,"
                       f"afade=t=in:d=0.02,afade=t=out:st={max(largo - 0.02, 0):.3f}:d=0.02[a{i}]")
        union += f"[v{i}][a{i}]"
    salida = proyecto / "assets" / "presentador.mp4"
    ffmpeg(*entradas, "-filter_complex", ";".join(filtros) + f";{union}concat=n={len(cortes)}:v=1:a=1[v][a]",
           "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-g", "30",
           "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", str(salida))
    transcripciones = {n: json.loads((proyecto / "analisis" / f"toma-{n}.json").read_text(encoding="utf-8")) for n in tomas}
    palabras = trasladar(cortes, transcripciones, {**correcciones_de_marca(), **datos.get("correcciones", {})})
    finalizar(proyecto, salida, palabras)
    registrar_corte(proyecto, "basico")


def registrar_corte(proyecto: Path, herramienta: str) -> None:
    (proyecto / "corte.json").write_text(json.dumps({"herramienta": herramienta}), encoding="utf-8")


def finalizar(proyecto: Path, salida: Path, palabras: list[dict]) -> None:
    """Escribe transcript, guion y subtítulos y ajusta las duraciones al video montado."""
    if not palabras:
        sys.exit("Los tramos elegidos no contienen palabras. Revisa los cortes.")
    (proyecto / "assets" / "transcript.json").write_text(json.dumps(palabras, ensure_ascii=False, indent=1), encoding="utf-8")
    (proyecto / "guion").mkdir(exist_ok=True)
    (proyecto / "guion" / "voz.txt").write_text(" ".join(p["text"] for p in palabras), encoding="utf-8")
    voz.inyectar_en_subtitulos(proyecto, palabras)
    indice = proyecto / "index.html"
    cuerpo = duracion(salida)
    indice.write_text(ajustar_duraciones(indice.read_text(encoding="utf-8"), cuerpo), encoding="utf-8")
    print(f"Montaje: {cuerpo:.1f} s + cierre {CIERRE} s · {len(palabras)} palabras en subtítulos")


VIDEO_USE = voz.RAIZ / "repos" / "video-use"


def palabras_scribe(ruta: Path) -> list[dict]:
    datos = json.loads(ruta.read_text(encoding="utf-8-sig"))
    return [{"text": w["text"], "start": w["start"], "end": w["end"]} for w in datos["words"] if w.get("type") == "word"]


def importar_video_use(proyecto: Path, edl_ruta: Path) -> None:
    """Toma el corte que dejó video-use (EDL + render sin subtítulos) y le aplica marca, subtítulos y duraciones."""
    edl = json.loads(edl_ruta.read_text(encoding="utf-8-sig"))
    edit = edl_ruta.parent
    corte = edit / "cut.mp4"
    if not corte.is_file():
        sys.exit(f"Falta {corte}. Renderiza antes con video-use: render.py <edl> -o cut.mp4 --no-subtitles")
    salida = proyecto / "assets" / "presentador.mp4"
    (proyecto / "assets").mkdir(exist_ok=True)
    # Los teléfonos graban a ritmo variable; HyperFrames necesita 30 fps constantes.
    ffmpeg("-i", str(corte), "-vf", "fps=30", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30",
           "-c:a", "aac", "-b:a", "192k", "-ar", "48000", str(salida))
    cortes, transcripciones = [], {}
    for r in edl["ranges"]:
        cortes.append({"toma": r["source"], "desde": r["start"], "hasta": r["end"]})
        origen = Path(edl["sources"][r["source"]]).stem
        transcripciones[r["source"]] = palabras_scribe(edit / "transcripts" / f"{origen}.json")
    palabras = trasladar(cortes, transcripciones, correcciones_de_marca())
    finalizar(proyecto, salida, palabras)
    registrar_corte(proyecto, "video-use")


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    voz.cargar_env()
    args = sys.argv[1:]
    if len(args) < 2 or args[0] not in ("analizar", "montar", "video-use") or (args[0] == "analizar" and len(args) < 3) or (args[0] == "video-use" and len(args) < 3):
        sys.exit(__doc__)
    proyecto = Path(args[1]).resolve()
    if not (proyecto / "index.html").is_file():
        sys.exit("Crea primero el proyecto: npm run idea -- \"...\" --tipo grabacion")
    if args[0] == "analizar":
        analizar(proyecto, [Path(a) for a in args[2:]])
    elif args[0] == "video-use":
        importar_video_use(proyecto, Path(args[2]).resolve())
    else:
        montar(proyecto)


if __name__ == "__main__":
    main()
