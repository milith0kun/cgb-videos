"""Reubica la voz con silencios (sin acelerar), escribe tiempos.js, la fuente 3D y el recorte del docente."""
import json, subprocess, sys
from pathlib import Path
P=Path(__file__).resolve().parent
A=P/"assets"
DUR=None  # None = fin de la voz + CIERRE
CIERRE=3.2
# (segundo de la toma original en un silencio, segundos añadidos)
PAUSAS=[(0,.35)]
w=json.loads((A/"transcript.json").read_text(encoding="utf-8"))
def M(t): return t+sum(d for c,d in PAUSAS if t>=c)
for x in w:
    d=x["end"]-x["start"]; x["start"]=round(M(x["start"]),3); x["end"]=round(x["start"]+d,3)
DUR=DUR or round(w[-1]["end"]+CIERRE,1)
(P/"3d/tiempos.js").write_text(f"export const DUR={DUR}\nexport const PAL={json.dumps(w,ensure_ascii=False)}\n",encoding="utf-8")
(A/"tiempos.json").write_text(json.dumps(w,ensure_ascii=False,indent=1),encoding="utf-8")
cortes=[c for c,_ in PAUSAS]+[99]; f=[];n=len(PAUSAS)
f.append(f"[0:a]aresample=48000,aformat=channel_layouts=mono,asplit={n}"+"".join(f"[s{i}]" for i in range(n)))
for i in range(n):
    f.append(f"[s{i}]atrim={cortes[i]}:{cortes[i+1]},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,adelay={int(PAUSAS[i][1]*1000)}[t{i}]")
f.append("".join(f"[t{i}]" for i in range(n))+f"concat=n={n}:v=0:a=1,apad,atrim=0:{DUR}[o]")
subprocess.run(["ffmpeg","-y","-loglevel","error","-i",str(A/"voz.mp3"),"-filter_complex",";".join(f),"-map","[o]",str(A/"voz-montada.wav")],check=True)
print("listo",DUR,"s")
if "--fuentes" not in sys.argv: sys.exit()  # las fuentes ya vienen hechas
# fuente 3D (typeface.json) desde Montserrat 800
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.basePen import BasePen
class Pen(BasePen):
    def __init__(s,g): super().__init__(g); s.o=[]
    def _moveTo(s,p): s.o+=["m",*p]
    def _lineTo(s,p): s.o+=["l",*p]
    def _qCurveToOne(s,c,p): s.o+=["q",*p,*c]
    def _curveToOne(s,a,b,p): s.o+=["b",*p,*a,*b]
for peso,sal in((800,"fuente"),(600,"fuente-600")):
    fo=instantiateVariableFont(TTFont(A/"fonts/Montserrat-Variable.ttf"),{"wght":peso})
    try:
        from fontTools.ttLib.removeOverlaps import removeOverlaps; removeOverlaps(fo,[fo.getBestCmap()[ord(c)] for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"])
    except ImportError: print("aviso: sin skia-pathops, la P y la R pueden salir con muescas")
    gs,cm=fo.getGlyphSet(),fo.getBestCmap(); G={}
    for ch in "ABCDEFGHIJKLMNÑOPQRSTUVWXYZÁÉÍÓÚabcdefghijklmnñopqrstuvwxyzáéíóú0123456789¿?¡!.,:+-$· ":
        pen=Pen(gs); g=gs[cm[ord(ch)]]; g.draw(pen); G[ch]={"ha":g.width,"o":" ".join(str(round(v)) if not isinstance(v,str) else v for v in pen.o)}
    (P/f"3d/{sal}.json").write_text(json.dumps({"glyphs":G,"familyName":"Montserrat","ascender":968,"descender":-251,"underlinePosition":-100,"underlineThickness":50,"boundingBox":{"yMin":-251,"xMin":0,"yMax":968,"xMax":1000},"resolution":fo["head"].unitsPerEm},ensure_ascii=False),encoding="utf-8")
print("listo",DUR,"s")
