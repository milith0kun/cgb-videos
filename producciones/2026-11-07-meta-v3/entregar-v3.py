"""Verifica las seis exportaciones V3 y prepara la entrega local (sin publicar nada)."""
import hashlib, importlib.util, json, re, shutil, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

sys.stdout.reconfigure(encoding="utf-8")
BASE = Path(__file__).resolve().parent
ROOT = BASE.parent.parent
OUT = ROOT / "entregas/2026-11-07-meta-v3"
OUT.mkdir(parents=True, exist_ok=True)
cs = json.loads((ROOT / "producciones/2026-11-07-meta-v2/produccion.json").read_text(encoding="utf-8"))
sp = importlib.util.spec_from_file_location("voz", ROOT / "herramientas/voz.py"); voz = importlib.util.module_from_spec(sp); sp.loader.exec_module(voz)
voz.cargar_env()
INST = {"ciip": "CIIP LATAM", "biomedic": "BIOMEDIC LEARNING", "geomina": "GEOMINA LATAM"}
FONT = ImageFont.truetype(str(ROOT / "marca/fuentes/Montserrat-Variable.ttf"), 22)


def run(args):
    r = subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        raise RuntimeError(r.stderr[-2000:])
    return r


def measure(p):
    s = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(p), "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
    s = s[s.rfind("Summary:"):]
    return dict(lufs=float(re.search(r"I:\s+(-?[\d.]+) LUFS", s)[1]), true_peak_dbtp=float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", s)[1]))


def frame(video, t, w=270, h=480):
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "f.png"
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1", str(f)])
        return Image.open(f).convert("RGB").resize((w, h), Image.LANCZOS)


def sheet(cells, cols, path, w=270, h=480):
    rows = (len(cells) + cols - 1) // cols
    im = Image.new("RGB", (cols * w, rows * (h + 30)), (249, 250, 251)); d = ImageDraw.Draw(im)
    for i, (label, img) in enumerate(cells):
        x, y = (i % cols) * w, (i // cols) * (h + 30)
        d.text((x + 6, y + 4), label, fill=(9, 42, 96), font=FONT); im.paste(img, (x, y + 30))
    im.save(path, quality=88)


def gif(video, start, length, path):
    filt = "fps=12,scale=360:640:flags=lanczos,split[s0][s1];[s0]palettegen=max_colors=128:stats_mode=diff[p];[s1][p]paletteuse=dither=sierra2_4a:diff_mode=rectangle"
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{start:.3f}", "-t", f"{length:.3f}", "-i", str(video), "-filter_complex", filt, "-loop", "0", str(path)])


records, guiones, rev, comp = [], "# Guiones, instituciones y campañas (V3)\n\n", [], []
for i, c in enumerate(cs, 1):
    k = c["key"]; folder = f"2026-11-07-meta-{k}-v3"; p = ROOT / "videos" / folder
    final = p / "renders" / f"{folder}-final.mp4"
    if not final.exists():
        raise FileNotFoundError(final)
    lev = measure(final)
    assert -15 <= lev["lufs"] <= -13 and lev["true_peak_dbtp"] <= -0.9, lev
    probe = json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(final)]).stdout)
    v = next(s for s in probe["streams"] if s["codec_type"] == "video"); a = next(s for s in probe["streams"] if s["codec_type"] == "audio")
    assert (v["width"], v["height"], v["r_frame_rate"], v["codec_name"], a["codec_name"]) == (1080, 1920, "30/1", "h264", "aac"), (v, a)
    run(["ffmpeg", "-v", "error", "-i", str(final), "-f", "null", "-"])  # decodificación completa sin errores
    t = json.loads((p / "timeline.json").read_text(encoding="utf-8"))
    dur = float(probe["format"]["duration"]); assert abs(dur - t["duration"]) < .15, (dur, t["duration"])
    # Audio final transcrito: debe decir la institución y «CGB Academy»
    with tempfile.TemporaryDirectory() as d:
        wav = Path(d) / "a.wav"
        run(["ffmpeg", "-v", "error", "-y", "-i", str(final), "-ac", "1", "-ar", "48000", str(wav)])
        oido = " ".join(w["text"] for w in voz.deepgram_stt(wav))
    cierre_oido = re.split(r"(?<=[.?!])\s+", oido.strip())[-1]
    assert "CGB Academy" in cierre_oido, cierre_oido
    name = f"{i:02}-{k}"; target = OUT / f"{name}.mp4"; shutil.copyfile(final, target)
    S = {s["id"]: s for s in t["scenes"]}
    run(["ffmpeg", "-v", "error", "-y", "-i", str(target), "-frames:v", "1", "-q:v", "2", str(OUT / f"{name}-portada.jpg")])
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(dur - .2), "-i", str(target), "-frames:v", "1", "-q:v", "2", str(OUT / f"{name}-cierre.jpg")])
    # hoja de revisión del MP4: inicio + 3 momentos de cada escena
    cells = [("0.0 s", frame(target, 0))]
    for s in t["scenes"][1:]:
        for f in (.15, .55, .95):
            tt = s["start"] + s["duration"] * f
            cells.append((f"{tt:.1f} s · {s['id']}", frame(target, min(tt, dur - .05))))
    sheet(cells, 8, OUT / f"{name}-revision.jpg")
    # GIF de las secciones corregidas: herramientas + flujo, y cierre
    sec0 = min(S["herramientas"]["start"], S["flujo"]["start"]); sec1 = S["aplicacion"]["start"]
    gif(target, sec0, sec1 - sec0, OUT / f"{name}-secciones.gif")
    gif(target, S["cierre"]["start"] + 1.2, dur - S["cierre"]["start"] - 1.2, OUT / f"{name}-cierre.gif")
    rev += [(f"{name} herramientas", frame(target, S["herramientas"]["start"] + S["herramientas"]["duration"] - .25)),
            (f"{name} flujo", frame(target, S["flujo"]["start"] + S["flujo"]["duration"] - .25)),
            (f"{name} cierre", frame(target, dur - .3))]
    # comparativa V2 / V3: escena «programa» (foto) y cierre
    v2 = ROOT / "entregas/2026-11-07-meta-v2" / f"{name}.mp4"
    t2 = json.loads((ROOT / "videos" / folder.replace("-v3", "-v2") / "timeline.json").read_text(encoding="utf-8"))
    pr2 = t2["scenes"][1]["start"] + 1.2; pr3 = S["programa"]["start"] + 1.2
    comp += [(f"{name} V2 programa", frame(v2, pr2)), (f"{name} V3 programa", frame(target, pr3)),
             (f"{name} V2 cierre", frame(v2, t2["duration"] - .3)), (f"{name} V3 cierre", frame(target, dur - .3))]
    vozlog = json.loads((BASE / "logs" / f"{k}-voz.json").read_text(encoding="utf-8"))
    records.append(dict(archivo=target.name, titulo=c["name"], institucion=INST[c["brand"]], campaign=c["campaign"], duracion=round(dur, 2),
                        formato="1080x1920 H.264/AAC 30 fps", **lev, cierre_transcrito=cierre_oido, transcripcion_nova3=oido,
                        frases_regeneradas=[f["texto"] for f in vozlog["frases"]], sha256=hashlib.sha256(target.read_bytes()).hexdigest(), proyecto=str(p)))
    guiones += f"## {i}. {c['name']}\n\nInstitución: {INST[c['brand']]}. Campaña {c['campaign']}.\n\n{c['voice']}\n\nFrases con voz regenerada en V3: " + "; ".join(f"«{f['texto']}»" for f in vozlog["frases"]) + "\n\n"
    print(k, round(dur, 2), lev, "|", cierre_oido, flush=True)

sheet(rev, 6, OUT / "REVISION-SECCIONES.jpg")
sheet(comp, 8, OUT / "COMPARATIVA-V2-V3.jpg")
(OUT / "verificacion.json").write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")
(OUT / "GUIONES.md").write_text(guiones, encoding="utf-8")
shutil.copyfile(ROOT / "marca/software/FUENTES.json", OUT / "FUENTES-LOGOS.json")
links = "\n".join(f"- [{r['titulo']}]({r['archivo']}) — {INST_} · {r['duracion']:.1f} s." for r, INST_ in ((r, r["institucion"]) for r in records))
(OUT / "README.md").write_text("# Seis videos — versión 3\n\n" + links + "\n\nAbre `index.html` para verlos con sus GIF. Detalle de cambios: `DOCUMENTACION.md`. Mediciones y transcripción del audio final: `verificacion.json`. Antes y después: `COMPARATIVA-V2-V3.jpg`.\n", encoding="utf-8")
arts = "".join(f'<article><video controls preload="none" playsinline poster="{r["archivo"][:-4]}-portada.jpg" aria-label="{r["titulo"]}"><source src="{r["archivo"]}" type="video/mp4"></video><p>{r["institucion"]}</p><h2>{r["titulo"]}</h2><a href="{r["archivo"]}" download>Descargar MP4</a> · <a href="{r["archivo"][:-4]}-secciones.gif">GIF herramientas y flujo</a> · <a href="{r["archivo"][:-4]}-cierre.gif">GIF cierre</a></article>' for r in records)
(OUT / "index.html").write_text(f'<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Seis campañas V3 · CGB Academy</title><style>*{{box-sizing:border-box}}body{{margin:0;background:#f9fafb;color:#092a60;font-family:Montserrat,system-ui,sans-serif}}header{{background:#092a60;color:white;padding:52px max(24px,calc((100vw - 1280px)/2))}}header p{{color:#4dc4d3;font-weight:700;letter-spacing:1px}}h1{{font-size:clamp(30px,5vw,54px);margin:12px 0}}header div{{max-width:820px;line-height:1.65}}main{{max-width:1280px;margin:auto;padding:36px 24px;display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:32px}}article{{min-width:0}}video{{width:100%;aspect-ratio:9/16;background:#092a60;border-radius:4px}}article p{{font-size:13px;letter-spacing:1px;color:#146287;font-weight:700}}h2{{font-size:21px;line-height:1.3;min-height:56px}}a{{color:#146287;line-height:1.7}}a:focus-visible,video:focus-visible{{outline:3px solid #146287;outline-offset:4px}}footer{{max-width:1280px;margin:0 auto;padding:0 24px 40px;line-height:1.8}}</style><header><p>CGB ACADEMY · NOVIEMBRE 2026</p><h1>Seis campañas. Versión 3.</h1><div>La foto ya no se corta sobre la cara. Las herramientas tienen tarjetas nuevas que entran cuando la voz las nombra. Las etapas tienen una línea de progreso sincronizada. El cierre muestra la institución y CGB Academy en grande, y la voz pronuncia «Cegebé Académi» de corrido.</div></header><main>{arts}</main><footer><a href="COMPARATIVA-V2-V3.jpg">Comparativa V2 / V3</a> · <a href="REVISION-SECCIONES.jpg">Revisión de secciones</a> · <a href="DOCUMENTACION.md">Documentación</a> · <a href="verificacion.json">Verificación</a></footer></html>', encoding="utf-8")
print("ENTREGA VERIFICADA", OUT, flush=True)
