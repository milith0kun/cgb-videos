# Genera index.html de la pieza (sin voz: texto, fotos, música y efectos)
ESC = [("a",0,4.95),("b",4.95,10.35),("c",10.35,15.6),("d",15.6,19.75),("e",19.75,24.45),("f",24.45,33.5)]
def foto(n, top, extra=""):
    return f'<div class="foto" style="top:{top}px"><img id="img{n}" src="assets/imagenes/cgb-cirugia-{n}.jpg" alt="">{extra}<div class="velo"></div></div>'
def tit(txt, cls, y, idd):
    return f'<div class="t {cls}" id="{idd}" style="top:{y}px">{txt}</div>'
def w(s):  # palabras animables
    return " ".join(f"<span>{p}</span>" for p in s.split(" "))
rings = "".join(f'<i class="aro" style="left:{x}px;top:{y}px"></i>' for x,y in [(432,1170),(492,1176),(576,1176),(630,1166)])
cuerpo = {
 "a": foto(2,330) + tit(w("Este cirujano no está tocando al paciente"),"h1",320,"a1") + tit("Opera desde una consola","sub",632,"a2"),
 "b": foto(3,420,rings) + tit("CIRUGÍA ROBÓTICA","kick",322,"b0") + tit(w("El robot no opera solo"),"h1",372,"b1") + tit("El especialista controla<br>cada movimiento","sub",560,"b2") + tit("Fuente: Diario Información · 19 dic 2026","fuente",704,"b3"),
 "c": foto(4,330) + tit("EN LA COLUMNA","kick",322,"c0") + tit(w("Se planifica en 3D"),"h1",372,"c1") + tit("y se guía en tiempo real","sub",562,"c2"),
 "d": foto(1,480) + tit(w("Esto ya está pasando"),"h1",320,"d1") + tit("¿Lo entiendes<br>o solo lo miras?","preg",540,"d2"),
 "e": foto(0,700) + tit(w("Deja de ser un extraño en el tema"),"h1",318,"e1")
      + '<div class="lista">' + "".join(f'<div class="item" id="it{i}"><svg viewBox="0 0 40 40"><path pathLength="1" d="M6 21 L16 31 L35 9"/></svg>{t}</div>' for i,t in enumerate(["IA aplicada a la clínica","Imágenes médicas y genómica","Hospitales inteligentes","Python y Power BI"])) + '</div>',
 "f": '<svg class="tray" viewBox="0 0 1080 1920"><path pathLength="1" d="M-40 1560 C 260 1500 420 1700 1120 1420"/><path pathLength="1" d="M-40 1660 C 300 1600 560 1800 1120 1540"/><path pathLength="1" d="M-40 260 C 320 120 700 260 1120 90"/></svg>'
      + '<img id="f0" class="logo-fin" src="assets/marca/biomedic-vertical-color.png" alt="BIOMEDIC LEARNING">'
      + tit("DIPLOMADO INTERNACIONAL","kick",662,"f1")
      + tit("Inteligencia Artificial,<br>Salud Digital y Ciencia<br>de Datos Clínicos","h2",716,"f2")
      + tit("En vivo · 228 horas · 5 certificados","dato",970,"f3")
      + tit("Conoce nuestros programas<br>y pregunta por el próximo inicio","sub2",1052,"f4")
      + tit("cgbacademy.com/biomedic","url",1178,"f5")
      + '<img id="f6" class="cgb" src="assets/marca/cgb-horizontal-color.png" alt="CGB Academy">',
}
secs = "".join(f'<section id="s{k}" class="esc">{cuerpo[k]}</section>\n' for k,_,_ in ESC)

js = []
q = lambda s: f'"{s}"'
for i,(k,a,b) in enumerate(ESC):
    if i:  # barrido de "escáner" de arriba abajo
        js.append(f'tl.set("#s{k}",{{autoAlpha:1}},{a-0.3});')
        js.append(f'tl.fromTo("#s{k}",{{clipPath:"inset(0% 0% 100% 0%)"}},{{clipPath:"inset(0% 0% 0% 0%)",duration:.6,ease:"power2.inOut",immediateRender:false}},{a-0.3});')
        js.append(f'tl.fromTo("#scan",{{y:-10,autoAlpha:1}},{{y:1920,autoAlpha:1,duration:.6,ease:"power2.inOut",immediateRender:false}},{a-0.3});')
        js.append(f'tl.set("#scan",{{autoAlpha:0}},{a+0.3});')
        js.append(f'tl.set("#s{ESC[i-1][0]}",{{autoAlpha:0}},{a+0.32});')
def entra(idd, t, **kw):
    js.append(f'tl.fromTo("#{idd}",{{y:40,autoAlpha:0}},{{y:0,autoAlpha:1,duration:.55,ease:"power3.out"}},{t});')
def palabras(idd, t, paso=.09):
    js.append(f'tl.fromTo("#{idd} span",{{y:46,autoAlpha:0}},{{y:0,autoAlpha:1,duration:.45,ease:"power3.out",stagger:{paso}}},{t});')
def zoom(n, a, b, s0, s1, x0=0, x1=0, y1=0, origen="50% 55%"):
    js.append(f'tl.fromTo("#img{n}",{{scale:{s0},x:{x0},y:0,transformOrigin:"{origen}"}},{{scale:{s1},x:{x1},y:{y1},duration:{b-a+.6},ease:"none"}},{max(a-.3,0)});')
# fotograma 0: gancho ya legible
js.append('tl.fromTo("#a1 span",{y:18},{y:0,duration:.5,stagger:.06,ease:"power3.out"},0);')
entra("a2",2.85)
zoom(2,0,4.95,1.16,1.03,-50,0,origen="40% 60%")
entra("b0",5.05); palabras("b1",5.4,.2); entra("b2",7.4); entra("b3",8.3)
zoom(3,4.95,10.35,1.02,1.12,origen="50% 62%")
js.append('tl.fromTo("#sb .aro",{scale:.2,opacity:1},{scale:2.2,opacity:0,duration:.9,ease:"power2.out",stagger:.16,repeat:2,repeatDelay:.3,immediateRender:false},7.6);')
js.append('tl.set("#sb .aro",{opacity:0},0);')
entra("c0",10.45); palabras("c1",11.9,.2); entra("c2",13.6)
zoom(4,10.35,15.6,1.0,1.18,0,40,origen="42% 40%")
palabras("d1",15.85,.13); entra("d2",17.15)
zoom(1,15.6,19.75,1.34,1.18,origen="50% 75%")
palabras("e1",19.95,.08)
zoom(0,19.75,24.45,1.0,1.09,origen="60% 55%")
for i in range(4):
    t = 21.0 + i*.6
    js.append(f'tl.fromTo("#it{i}",{{x:-60,autoAlpha:0}},{{x:0,autoAlpha:1,duration:.45,ease:"power3.out"}},{t});')
    js.append(f'tl.fromTo("#it{i} path",{{strokeDashoffset:1}},{{strokeDashoffset:0,duration:.4}},{t+.2});')
js.append('tl.fromTo("#logo",{autoAlpha:1},{autoAlpha:0,duration:.25,immediateRender:false},24.15);')
js.append('tl.fromTo("#f0",{scale:.86,autoAlpha:0},{scale:1,autoAlpha:1,duration:.6,ease:"back.out(1.4)"},24.6);')
for n,t in [("f1",25.1),("f2",25.65),("f3",27.2),("f4",28.5),("f5",30.0),("f6",30.6)]:
    entra(n,t)
js.append('tl.fromTo(".tray path",{strokeDashoffset:1},{strokeDashoffset:0,duration:3,ease:"power1.inOut",stagger:.35},24.6);')
js.append('tl.set({}, {}, 33.5);')

html = """<!doctype html>
<html lang="es" data-resolution="portrait"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face{font-family:"Montserrat";src:url("assets/fonts/Montserrat-Variable.ttf") format("truetype");font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#F9FAFB}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:"Montserrat",sans-serif;color:#092A60;background:#F9FAFB}
.esc{position:absolute;inset:0;background:#F9FAFB;overflow:hidden;visibility:hidden}
#sa{visibility:visible}
.foto{position:absolute;left:0;width:1080px;height:1920px}
.foto img{position:absolute;left:0;top:0;width:1080px;height:1920px}
.velo{position:absolute;left:0;right:0;top:-620px;height:1050px;background:linear-gradient(#F9FAFB 0,#F9FAFB 63%,rgba(249,250,251,.85) 79%,rgba(249,250,251,0) 100%)}
.t{position:absolute;left:72px;right:72px}
.h1{font-size:78px;line-height:1.08;font-weight:900;letter-spacing:-1.5px}
.h1 span{display:inline-block}
.sub{font-size:50px;line-height:1.2;font-weight:700;color:#146287}
.kick{font-size:34px;font-weight:800;letter-spacing:5px;color:#146287}
.preg{font-size:68px;line-height:1.12;font-weight:800;color:#146287}
.fuente{font-size:29px;font-weight:600;color:#092A60}
.aro{position:absolute;width:70px;height:70px;margin:-35px 0 0 -35px;border-radius:50%;border:6px solid #4DC4D3;opacity:0}
.lista{position:absolute;left:72px;top:540px;right:72px}
.item{display:flex;align-items:center;gap:24px;font-size:46px;font-weight:700;height:84px}
.item svg{width:52px;height:52px;fill:none;stroke:#146287;stroke-width:6;stroke-linecap:round;stroke-linejoin:round}
.item path,.tray path{stroke-dasharray:1}
#logo{position:absolute;left:72px;top:176px;width:470px}
#scan{position:absolute;left:0;top:0;width:1080px;height:8px;background:#4DC4D3;box-shadow:0 0 40px 12px rgba(77,196,211,.65);opacity:0;visibility:hidden}
.tray{position:absolute;inset:0;fill:none;stroke:#4DC4D3;stroke-width:5;opacity:.55}
.logo-fin{position:absolute;left:310px;top:185px;width:460px}
#sf .t{text-align:center;left:50px;right:50px}
.h2{font-size:62px;line-height:1.2;font-weight:900}
.dato{font-size:40px;font-weight:700;color:#146287}
.sub2{font-size:36px;line-height:1.35;font-weight:600}
.url{font-size:50px;font-weight:900}
.cgb{position:absolute;left:340px;top:1290px;width:400px}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="33.5" data-width="1080" data-height="1920">
__SECS__<img id="logo" src="assets/marca/biomedic-horizontal-color.png" alt="BIOMEDIC LEARNING">
<div id="scan"></div>
<audio id="mezcla" class="clip" src="assets/audio.wav" data-start="0" data-duration="33.5" data-track-index="3" data-volume="1"></audio>
</div>
<script>
window.__timelines=window.__timelines||{};
const tl=gsap.timeline({paused:true});
__JS__
window.__timelines["main"]=tl;
</script></body></html>
"""
open("index.html","w",encoding="utf-8").write(html.replace("__SECS__",secs).replace("__JS__","\n".join(js)))
