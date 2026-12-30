"""Monta la voz (toma b + «QGIS» de la toma a), ritmo x1.08 y pausa dramática; escribe tiempos y recorta los logos."""
import json, subprocess
from pathlib import Path
from PIL import Image, ImageDraw
P=Path(__file__).resolve().parent; A=P/"assets"
R,INI,CORTE,BEAT,CIERRE=1.08,.10,10.06,3.0,1.45
w=json.loads((A/"transcript-b.json").read_text(encoding="utf-8")); a=json.loads((A/"transcript-a.json").read_text(encoding="utf-8"))
q=next(x for x in w if x["text"]=="QGIS,"); qa=next(x for x in a if x["text"]=="QGIS,")
i0,i1=25.98,26.93; j0,j1=30.80,31.77            # silencios a ambos lados de la palabra
ka=1.05; d=(j1-j0)/ka-(i1-i0)                    # diferencia que introduce la palabra sustituida
q["start"]=i0+(qa["start"]-j0)/ka; q["end"]=i0+(qa["end"]-j0)/ka
for x in w:
    if x["start"]>i1: x["start"]+=d; x["end"]+=d
M=lambda t:INI+t/R+(BEAT if t>CORTE else 0)
for x in w: x["start"],x["end"]=round(M(x["start"]),3),round(M(x["end"]),3)
DUR=round(round((w[-1]["end"]+CIERRE)*24)/24,3)
f=(f"[0:a]aresample=48000,aformat=channel_layouts=mono,asplit=3[b1][b2][b3];[1:a]aresample=48000,aformat=channel_layouts=mono,atrim={j0}:{j1},asetpts=PTS-STARTPTS,atempo={ka},afade=t=in:d=0.02[qq];"
   f"[b1]atrim=0:{CORTE},asetpts=PTS-STARTPTS,atempo={R},adelay={int(INI*1000)},apad=pad_dur={BEAT}[s1];[b2]atrim={CORTE}:{i0},asetpts=PTS-STARTPTS[m1];[b3]atrim={i1},asetpts=PTS-STARTPTS[m3];"
   f"[m1][qq][m3]concat=n=3:v=0:a=1,atempo={R}[s2];[s1][s2]concat=n=2:v=0:a=1,apad,atrim=0:{DUR}[o]")
subprocess.run(["ffmpeg","-y","-loglevel","error","-i",str(A/"voz-b.mp3"),"-i",str(A/"voz-a.mp3"),"-filter_complex",f,"-map","[o]",str(A/"voz-montada.wav")],check=True)
(A/"tiempos.json").write_text(json.dumps(w,ensure_ascii=False,indent=1),encoding="utf-8")
(P/"3d/tiempos.js").write_text(f"export const DUR={DUR}\nexport const PAL={json.dumps(w,ensure_ascii=False)}\n",encoding="utf-8")
print(DUR," ".join(f"{x['text']}@{x['start']:.2f}" for x in w))
# logos entregados por el usuario: solo se quita el fondo cian exterior con una máscara redondeada
caj={"leapfrog":(5,(14,6,524,508)),"python":(6,(36,46,482,488)),"dips":(7,(14,42,514,534)),"datamine":(8,(16,34,526,536)),"qgis":(9,(18,34,546,560)),"vulcan":(10,(20,22,546,540))}
for n,(k,b) in caj.items():
    im=Image.open(P/f"fuentes/{k}.png").convert("RGB").crop(b).resize((640,640),3).convert("RGBA")
    m=Image.new("L",(2560,2560),0); ImageDraw.Draw(m).rounded_rectangle((24,24,2536,2536),560,fill=255); im.putalpha(m.resize((640,640),3)); im.save(A/f"software/{n}.png")
