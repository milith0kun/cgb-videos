"""Prepara 3d/set.html e index.html desde assets/transcript.json.
Orden: python componer.py  ->  node 3d/render.mjs  ->  npm run producir."""
import json
import wave
from pathlib import Path

P = Path(__file__).parent
W = json.loads((P / "assets/transcript.json").read_text(encoding="utf-8"))
T = 19.0
at = lambda i: round(W[i]["start"], 2)
TIM = {k: at(i) for k, i in dict(escribe=9, regla=11, prueba=12, pasados=15, deja=17, vigile=21, aprende=25,
                                 taller=30, martes=34, inscribete=38).items()}

(P / "3d/set.html").write_text(f"""<!doctype html><meta charset="UTF-8">
<style>@font-face{{font-family:"Montserrat";src:url("../assets/fonts/Montserrat-Variable.ttf");font-weight:100 900}}
body{{margin:0;overflow:hidden}}canvas{{display:block}}</style>
<script>window.TIM={json.dumps(TIM)};window.DUR={T}</script>
<script type="importmap">{{"imports":{{"three":"./node_modules/three/build/three.module.js","three/":"./node_modules/three/"}}}}</script>
<body><script type="module" src="./set.js"></script>""", encoding="utf-8")

audios = ['<audio id="voz" src="assets/voz.mp3" data-start="0" data-duration="15.6" data-track-index="3" data-volume="1"></audio>',
          f'<audio id="musica" src="assets/musica.wav" data-start="0" data-duration="{T}" data-track-index="4" data-volume="0.22"></audio>']


def son(nombre, t, vol):
    n = len(audios)
    with wave.open(str(P / "assets/sfx" / nombre)) as f:
        d = int(f.getnframes() / f.getframerate() * 100) / 100
    audios.append(f'<audio id="sfx{n}" src="assets/sfx/{nombre}" data-start="{round(t, 2)}" data-duration="{min(d, round(T - t, 2))}" '
                  f'data-track-index="{5 + n}" data-volume="{vol}"></audio>')


son("pop-2.wav", 1.5, .4)
son("pop-2.wav", 1.95, .4)
for k in ("escribe", "prueba", "deja", "aprende"):
    son("whoosh-largo-1.wav", TIM[k] - .3, .3)
son("click-suave.wav", TIM["regla"] + .45, .8)
son("teclado-rafaga-corta.wav", TIM["prueba"] + .2, .3)
son("pop-2.wav", TIM["vigile"], .6)
son("swoosh-texto-1.wav", TIM["martes"] - .1, .4)
son("click-suave.wav", 15.9, .9)


def paso(i, num, titulo, nota):
    n = f'<div class="num">PASO {num}</div>' if num else ""
    return f'<div class="paso" id="{i}">{n}<div class="tit">{titulo}</div><div class="nota">{nota}</div></div>'


HTML = f"""<!doctype html>
<html lang="es" data-resolution="portrait">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face{{font-family:"Montserrat";src:url("assets/fonts/Montserrat-Variable.ttf") format("truetype");font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#061a44}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:"Montserrat",sans-serif;color:#fff}}
#v3d{{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover}}
.paso{{position:absolute;left:50px;width:980px;top:230px;text-align:center;text-shadow:0 6px 28px rgba(1,8,28,.9)}}
.num{{font-size:40px;font-weight:800;letter-spacing:8px;color:#00E5FF;margin-bottom:12px}}
.tit{{font-size:82px;font-weight:900;line-height:1.08}}
.nota{{font-size:42px;font-weight:700;margin-top:20px;color:#dcefff}}
em{{font-style:normal;color:#00E5FF}}
#logo{{position:absolute;right:52px;top:156px;width:172px}}
#logofin{{position:absolute;left:395px;top:160px;width:290px}}
#fin{{position:absolute;left:50px;width:980px;top:530px;text-align:center;font-size:66px;font-weight:900;line-height:1.14;text-shadow:0 6px 28px rgba(1,8,28,.9)}}
#boton{{position:absolute;left:140px;top:1315px;width:800px;height:140px;border-radius:70px;background:#00E5FF;color:#04102e;font-size:58px;font-weight:900;text-align:center;line-height:140px;box-shadow:0 0 60px rgba(0,229,255,.7)}}
#horas{{position:absolute;left:40px;width:1000px;top:1478px;text-align:center;font-size:35px;font-weight:700;line-height:1.55;text-shadow:0 4px 18px rgba(1,8,28,.95)}}
#aviso{{position:absolute;left:40px;width:1000px;top:1540px;text-align:center;font-size:28px;font-weight:600;color:#cfe4ff;text-shadow:0 3px 12px rgba(1,8,28,.95)}}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{T}" data-width="1080" data-height="1920">
<video id="v3d" class="clip" src="assets/escena3d.mp4" muted playsinline data-start="0" data-duration="{T}" data-track-index="0"></video>
{paso("p1", 0, "¿TRABAJAS<br><em>O ESTUDIAS?</em>", "Las gráficas no esperan")}
{paso("p2", 1, "ESCRIBE<br><em>TU REGLA</em>", "Tú decides qué vigilar")}
{paso("p3", 2, "<em>PRUÉBALA</em>", "con datos pasados")}
{paso("p4", 3, "TU BOT<br><em>TE AVISA</em>", "mientras tú sigues con lo tuyo")}
<div class="paso" id="p5"><div class="num">TALLER GRATUITO</div><div class="tit">BOTS DE<br><em>TRADING</em></div><div class="nota">Aprende a crear el tuyo</div></div>
<img id="logo" src="assets/marca/ciip-vertical-blanco.png" alt="CIIP LATAM">
<img id="logofin" src="assets/marca/ciip-vertical-blanco.png" alt="CIIP LATAM">
<div id="fin">Taller gratuito:<br><em>Bots de Trading</em></div>
<div id="boton">INSCRÍBETE GRATIS</div>
<div id="horas"><b>Martes 29 de diciembre</b><br>México 5 p.m. · Perú, Colombia,<br>Ecuador, Panamá 6 p.m. · Bolivia 7 p.m.</div>
<div id="aviso">Ejemplo ilustrativo. No garantiza ganancias.</div>
{chr(10).join(audios)}
</div>
<script>
const A={json.dumps(TIM)};
const tl=gsap.timeline({{paused:true}});
const ver=(s,a,b,from={{y:60,scale:.85}})=>{{
  if(a>0){{ tl.set(s,{{opacity:0}},0); tl.fromTo(s,Object.assign({{opacity:0}},from),{{opacity:1,x:0,y:0,scale:1,duration:.45,ease:"back.out(1.5)",immediateRender:false}},a); }}
  if(b<{T}) tl.to(s,{{opacity:0,y:-50,duration:.25,ease:"power2.in"}},b-.25);
}};
tl.fromTo("#p1",{{y:36}},{{y:0,duration:.5,ease:"back.out(1.7)"}},0);
ver("#p1",0,A.escribe);
ver("#p2",A.escribe,A.prueba); ver("#p3",A.prueba,A.deja); ver("#p4",A.deja+.05,A.aprende); ver("#p5",A.aprende+.1,A.martes);
ver("#logo",0,A.martes);
ver("#logofin",A.martes,{T},{{scale:.6}}); ver("#fin",A.martes+.12,{T}); ver("#horas",A.martes+.45,{T});
ver("#boton",A.inscribete-.05,{T},{{scale:.4}});
tl.to("#boton",{{scale:.93,duration:.12}},15.9).to("#boton",{{scale:1,duration:.5,ease:"elastic.out(1,.5)"}},16.02);
ver("#aviso",A.prueba+.3,A.aprende,{{y:20}});
tl.set({{}},{{}},{T});
window.__timelines=window.__timelines||{{}};window.__timelines["main"]=tl;
</script>
</body>
</html>"""
(P / "index.html").write_text(HTML, encoding="utf-8")
print(TIM)
