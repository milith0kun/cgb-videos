"""Monta la voz: toma a (Diego) + frase de programas de la toma c; abre silencios entre frases sin acelerar. Escribe los tiempos."""
import json, subprocess
from pathlib import Path
P=Path(__file__).resolve().parent; A=P/"assets"
INI,KC,CIERRE=.08,.93,1.50
# (toma, desde, hasta, silencio que se añade después)
TR=[("a",0,2.62,.08),("a",2.62,12.62,.80),("a",12.62,16.11,.15),("a",16.11,23.10,.15),("c",0,4.50,.50),("a",28.05,33.85,.15),("a",33.85,35.44,0)]
T={k:json.loads((A/f"transcript-{k}.json").read_text(encoding="utf-8")) for k in "ac"}
t=INI; pal=[]; f=[]; n=0
for i,(k,a,b,g) in enumerate(TR):
    r=KC if k=="c" else 1
    for x in T[k]:
        if a<=x["start"]<b: pal.append({"text":x["text"],"start":round(t+(x["start"]-a)/r,3),"end":round(t+(min(x["end"],b)-a)/r,3)})
    d=(b-a)/r; f.append(f"[{0 if k=='a' else 1}:a]aresample=48000,aformat=channel_layouts=mono,atrim={a}:{b},asetpts=PTS-STARTPTS"+(f",atempo={r},volume=0.8dB" if r!=1 else "")+f",afade=t=in:d=0.012,afade=t=out:st={d-.03:.3f}:d=0.03,adelay={round(t*1000)}[s{i}]"); t+=d+g
guion=[x for x in (P/"guion/voz.txt").read_text(encoding="utf-8").split() if not (x.startswith("[") or x.endswith("]"))]
assert [x["text"] for x in pal]==guion,(pal,guion)
DUR=round(round((pal[-1]["end"]+CIERRE)*24)/24,3)
fc=";".join(f)+";"+"".join(f"[s{i}]" for i in range(len(TR)))+f"amix=inputs={len(TR)}:normalize=0:duration=longest,apad=whole_dur={DUR},atrim=0:{DUR}[o]"
subprocess.run(["ffmpeg","-y","-loglevel","error","-i",str(A/"voz-a.mp3"),"-i",str(A/"voz-c.mp3"),"-filter_complex",fc,"-map","[o]","-ar","48000","-t",str(DUR),str(A/"voz-montada.wav")],check=True,timeout=40)
(A/"tiempos.json").write_text(json.dumps(pal,ensure_ascii=False,indent=1),encoding="utf-8")
(P/"3d/tiempos.js").write_text(f"export const DUR={DUR}\nexport const PAL={json.dumps(pal,ensure_ascii=False)}\n",encoding="utf-8")
print(DUR," ".join(f"{x['text']}@{x['start']:.2f}" for x in pal))
