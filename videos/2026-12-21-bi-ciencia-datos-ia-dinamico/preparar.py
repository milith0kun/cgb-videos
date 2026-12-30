"""Transcripción corregida -> assets/transcript.json y subtítulos. Ejecutar desde la raíz."""
import json, re, pathlib
P = pathlib.Path(__file__).parent
raiz = P.parent.parent
d = json.load(open(P / "analisis/nova3.json", encoding="utf-8"))
w = d["results"]["channels"][0]["alternatives"][0]["words"] if "results" in d else d["words"]
pal = [{"text": x.get("punctuated_word") or x.get("text") or x["word"], "start": x["start"], "end": x["end"]} for x in w]
out, i = [], 0
while i < len(pal):
    p = pal[i]
    if p["text"] == "N" and pal[i + 1]["text"] == "8":
        out.append({"text": "n8n.", "start": p["start"], "end": pal[i + 2]["end"]}); i += 3; continue
    if p["text"] == "Array": p["text"] = "Azure"
    out.append(p); i += 1
for n, p in enumerate(out): p["id"] = f"w{n}"
(P / "assets/transcript.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
s = (P / "compositions/subtitulos.html").read_text(encoding="utf-8")
filas = ",\n".join(json.dumps({k: p[k] for k in ("text", "start", "end")}, ensure_ascii=False) for p in out)
s = re.sub(r"(/\* PALABRAS:INICIO \*/).*?(/\* PALABRAS:FIN \*/)", lambda m: f"{m[1]}\n{filas}\n{m[2]}", s, flags=re.S)
s = re.sub(r"var SIN_SUBS = \[[^;]*\];", "var SIN_SUBS = [[6.5, 14.3], [19.3, 23.6], [28.4, 37]];", s)
(P / "compositions/subtitulos.html").write_text(s, encoding="utf-8")
print(len(out), "palabras")
