# v3: columna centrada con aire entre logo y texto, foto en la mitad inferior y efectos anclados a la voz
T = [0, 4.95, 10.35, 15.6, 19.75, 24.45, 33.5]
K = "abcdef"
def w(s, acc=()):
    out = []
    for linea_ in s.split("|"):
        ws = " ".join(f"<em>{p}</em>" if p.strip("¿?,.") in acc else p for p in linea_.split(" "))
        out.append(f'<span class="ln"><span class="w">{ws}</span></span>')
    return "".join(out)
def ecg(i, y):
    return f'<svg class="ecg" id="ecg{i}" viewBox="0 0 1080 120" style="top:{y}px"><path pathLength="1" d="M60 70 H400 L432 70 L452 30 L484 108 L514 12 L546 86 L566 70 H1020"/></svg>'
def foto(k, n, off, velo, hud="", origen="50% 60%"):
    h = f'<svg class="hud" viewBox="0 0 1080 1920">{hud}</svg>' if hud else ""
    motas = "".join(f'<i class="mota" style="left:{(i*263+90)%1040}px;top:{900+(i*397)%900}px;width:{8+(i*7)%22}px;height:{8+(i*7)%22}px"></i>' for i in range(5))
    return (f'<div class="cam" id="cam{k}" style="top:{off}px;transform-origin:{origen}"><div class="mano"><img src="assets/imagenes/cgb-cirugia-{n}.jpg" alt="">{h}</div></div>'
            f'<div class="motas" data-layout-ignore>{motas}</div>'
            f'<div class="velo" style="height:{velo+240}px;background:linear-gradient(#F9FAFB 0px,#F9FAFB {velo}px,rgba(249,250,251,0) {velo+240}px)"></div>')
def anillos(puntos, r=34):
    return "".join(f'<circle class="ring" cx="{x}" cy="{y}" r="{r}"/>' for x, y in puntos)
def esquinas(x, y, a, b):
    L = 46
    return f'<g class="mira"><path d="M{x} {y+L} V{y} H{x+L} M{x+a-L} {y} H{x+a} V{y+L} M{x+a} {y+b-L} V{y+b} H{x+a-L} M{x+L} {y+b} H{x} V{y+b-L}"/></g>'
def senal(idd, d):
    return f'<path class="via" id="{idd}" pathLength="1" d="{d}"/><path class="pulso" id="{idd}p" pathLength="1" d="{d}"/>'
def bloque(inner, y=400):
    return f'<div class="bloque" style="top:{y}px">{inner}</div>'

E = {
 "a": foto("a", 2, 170, 640, senal("s1", "M405 1418 C 430 1180, 700 1270, 900 975") + anillos([(405,1418),(900,975)]) + esquinas(470, 930, 220, 210), "45% 65%")
      + bloque(f'<div class="h1" id="a1">{w("Este cirujano no está|tocando al paciente", ("no","tocando"))}</div><div class="sub" id="a2">Opera desde una consola</div>') ,
 "b": foto("b", 3, 280, 660, anillos([(432,1170),(492,1176),(576,1176),(630,1166)], 30), "50% 60%")
      + bloque(f'<div class="kick" id="b0">CIRUGÍA ROBÓTICA</div><div class="h1" id="b1">{w("El robot no opera solo", ("no","solo"))}</div><div class="sub" id="b2">El especialista controla<br>cada movimiento</div><div class="fuente" id="b3">Fuente: Diario Información · 19 dic 2026</div>'),
 "c": foto("c", 4, 330, 620, senal("s2", "M172 990 L622 630") + senal("s3", "M225 1077 L690 750") + anillos([(172,990),(225,1077)], 28), "42% 45%")
      + bloque(f'<div class="kick" id="c0">EN LA COLUMNA</div><div class="h1" id="c1">{w("Se planifica en 3D", ("3D",))}</div><div class="sub" id="c2">y se guía en tiempo real</div>'),
 "d": foto("d", 1, 150, 700, "", "50% 75%")
      + bloque(f'<div class="h1 xl" id="d1">{w("Esto ya está|pasando", ("pasando",))}</div><div class="preg" id="d2">¿Lo entiendes<br>o solo lo miras?</div>'),
 "e": foto("e", 0, 500, 1020, "", "60% 55%")
      + bloque(f'<div class="h1" id="e1">{w("Deja de ser un extraño|en el tema", ("extraño",))}</div>')
      + '<div class="lista">' + "".join(f'<div class="item" id="it{i}"><svg viewBox="0 0 40 40"><path pathLength="1" d="M6 21 L16 31 L35 9"/></svg>{t}</div>' for i,t in enumerate(["IA aplicada a la clínica","Imágenes médicas y genómica","Hospitales inteligentes","Python y Power BI"])) + '</div>',
 "f": '<img id="f0" class="logo-fin" src="assets/marca/biomedic-vertical-color.png" alt="BIOMEDIC LEARNING">'
      + '<div class="bloque fin" style="top:740px"><div class="kick" id="f1">DIPLOMADO INTERNACIONAL</div>'
      + '<div class="h2" id="f2">Inteligencia Artificial,<br>Salud Digital y Ciencia<br>de Datos Clínicos</div>'
      + '<div class="dato" id="f3">En vivo · <b id="n1">228</b> horas · <b id="n2">5</b> certificados</div>'
      + '<div class="sub2" id="f4">Conoce nuestros programas<br>y pregunta por el próximo inicio</div>'
      + '<div class="url" id="f5">cgbacademy.com/biomedic<i id="raya"></i></div></div>'
      + '<img id="f6" class="cgb" src="assets/marca/cgb-horizontal-color.png" alt="CGB Academy">',
}
secs = "".join(f'<section id="s{k}" class="esc" style="z-index:{i+1}">{E[k]}</section>\n' for i,k in enumerate(K))

J = []
def j(s): J.append(s)
def ft(sel, a, b, t, extra=""):
    j(f'tl.fromTo("{sel}",{{{a}}},{{{b}{extra}}},{t});')
# ---- transiciones
def muestra(k, t): j(f'tl.set("#s{k}",{{autoAlpha:1}},{t});')
def oculta(k, t): j(f'tl.set("#s{k}",{{autoAlpha:0}},{t});')
NR = ",immediateRender:false"
for i in range(1, 6):
    a, b, t = K[i-1], K[i], round(T[i]-.35, 2)
    muestra(b, t)
    ft(f"#s{a} .bloque,#s{a} .lista", "autoAlpha:1", "autoAlpha:0,duration:.25", round(t-.05,2), NR)
    ft(f"#s{b}", "autoAlpha:0,scale:1.14,filter:'blur(22px)'", "autoAlpha:1,scale:1,filter:'blur(0px)',duration:.7,ease:'power2.inOut'", t, NR)
    ft(f"#s{a}", "scale:1,filter:'blur(0px)'", "scale:1.1,filter:'blur(14px)',duration:.7,ease:'power2.inOut'", t, NR)
    oculta(a, round(T[i]+.37, 2))
    ft("#fuga", "xPercent:-130,opacity:1", "xPercent:130,opacity:1,duration:.8,ease:'power1.inOut'", t, NR)
ft("#logo", "autoAlpha:1", "autoAlpha:0,duration:.2", T[5]-.35, NR)
# ---- cámara: deriva continua y golpe de zoom en la palabra clave
def camara(k, a, b, s0, punch, sp, s1, x0=0, x1=0):
    a0 = max(a-.3, 0)
    ft(f"#cam{k}", f"scale:{s0},x:{x0}", f"scale:{s0+.04},x:0,duration:{round(punch-a0,2)},ease:'none'", a0, NR)
    ft(f"#cam{k}", f"scale:{s0+.04}", f"scale:{sp},duration:.35,ease:'back.out(2)'", punch, NR)
    ft(f"#cam{k}", f"scale:{sp},x:0", f"scale:{s1},x:{x1},duration:{round(b+.3-punch-.35,2)},ease:'none'", round(punch+.35,2), NR)
camara("a", 0, T[1], 1.14, 2.87, 1.08, 1.02, -40, 20)
camara("b", T[1], T[2], 1.0, 7.4, 1.11, 1.17, 30, -20)
camara("c", T[2], T[3], 1.02, 11.9, 1.12, 1.2, -30, 30)
camara("d", T[3], T[4], 1.14, 16.38, 1.3, 1.36, 40, -30)
camara("e", T[4], T[5], 1.0, 22.1, 1.07, 1.12)
# ---- textos
def palabras(idd, t, paso=.12):
    ft(f"#{idd} .w", "yPercent:110", "yPercent:0,duration:.75,ease:'power4.out',stagger:.14", t)
def sube(idd, t):
    ft(f"#{idd}", "y:28,autoAlpha:0", "y:0,autoAlpha:1,duration:.7,ease:'power3.out'", t)
linea = cae = sube
def raya(idd, t): pass
ft("#a1 .w", "yPercent:12", "yPercent:0,duration:.7,ease:'power3.out',stagger:.1", 0); linea("a2", 2.87)
cae("b0", 5.04); palabras("b1", 5.45); linea("b2", 7.4); linea("b3", 7.6)
cae("c0", 10.45); palabras("c1", 11.85); linea("c2", 12.8)
palabras("d1", 15.85); sube("d2", 17.16)
palabras("e1", 19.95)
for i in range(4):
    t = 20.9 + i*.6
    ft(f"#it{i}", "x:-36,autoAlpha:0", "x:0,autoAlpha:1,duration:.6,ease:'power3.out'", t)
    ft(f"#it{i} path", "strokeDashoffset:1", "strokeDashoffset:0,duration:.35", t+.2)
# ---- gráficos sobre las fotos
def dibuja(sel, t, d=.8): ft(sel, "strokeDashoffset:1", f"strokeDashoffset:0,duration:{d},ease:'power2.inOut'", t)
def viaja(idd, t, veces): ft(f"#{idd}", "strokeDashoffset:.14,opacity:1", f"strokeDashoffset:-1,duration:1,ease:'power1.inOut',repeat:{veces},repeatDelay:.15", t, NR)
def ondas(k, t, n=2):
    j(f'tl.fromTo("#s{k} .ring",{{scale:.2,opacity:1,transformOrigin:"50% 50%"}},{{scale:2.3,opacity:0,duration:.8,ease:"power2.out",stagger:.14,repeat:{n},repeatDelay:.25,immediateRender:false}},{t});')
j('tl.set(".ring,.pulso",{opacity:0},0);')
ft("#sa .mira", "scale:2.2,opacity:0,transformOrigin:'50% 50%'", "scale:1,opacity:1,duration:.6,ease:'expo.out'", .9)
dibuja("#s1", 2.9); viaja("s1p", 3.0, 1); ondas("a", 3.0, 1)
ondas("b", 7.45, 2)
dibuja("#s2", 11.9); dibuja("#s3", 12.3); viaja("s2p", 13.0, 2); viaja("s3p", 13.25, 2); ondas("c", 11.9, 2)
# ---- cierre
ft("#f0", "scale:.92,autoAlpha:0", "scale:1,autoAlpha:1,duration:1,ease:'power3.out'", 24.55)
cae("f1", 25.1)
linea("f2", 25.65)
sube("f3", 27.2)
j('const c={v:0};tl.fromTo(c,{v:0},{v:1,duration:1.1,ease:"power2.out",onUpdate:()=>{document.getElementById("n1").textContent=Math.round(228*c.v);document.getElementById("n2").textContent=Math.round(5*c.v)}},27.2);')
linea("f4", 28.5)
sube("f5", 30.0)
ft("#raya", "scaleX:0", "scaleX:1,duration:.6,ease:'power3.out'", 30.35)
ft("#f6", "y:60,autoAlpha:0", "y:0,autoAlpha:1,duration:.6,ease:'expo.out'", 30.6)

for i, k in enumerate("abcde"):
    a, b = max(T[i]-.35, 0), T[i+1]+.35
    d = round(b-a, 2)
    ft(f"#cam{k} .mano", "x:-9,y:5,rotation:-.35,scale:1.025", f"x:9,y:-6,rotation:.35,scale:1.04,duration:{round(d/3,3)},ease:'sine.inOut',yoyo:true,repeat:2", round(a,2), NR)
    if k != "a": ft(f"#cam{k} img", "filter:'blur(16px) saturate(1.1) contrast(1.07) brightness(1.1)'", "filter:'blur(0px) saturate(1.1) contrast(1.07) brightness(1)',duration:1.1,ease:'power2.out'", round(a,2), NR)
    j(f'tl.fromTo("#s{k} .mota",{{y:60,opacity:0}},{{y:-150,opacity:.75,duration:{d},ease:"none",immediateRender:false}},{round(a,2)});')
j('for(let i=0;i<402;i++){tl.set("#grano",{x:-((i*47)%110),y:-((i*83)%110)},i/12);}')
j('tl.set({}, {}, 33.5);')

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
.cam{position:absolute;left:0;width:1080px;height:1920px}
.cam img,.hud{position:absolute;left:0;top:0;width:1080px;height:1920px}
.hud{fill:none;stroke:#4DC4D3;stroke-linecap:round}
.via{stroke-width:7;stroke-dasharray:1}
.pulso{stroke:#fff;stroke-width:16;stroke-dasharray:.12 2;filter:drop-shadow(0 0 14px #4DC4D3)}
.ring{stroke-width:7}
.mira{stroke-width:8}
.velo{position:absolute;left:0;top:0;width:1080px}
.bloque{position:absolute;left:80px;width:920px;display:flex;flex-direction:column;align-items:center;text-align:center;gap:38px;perspective:900px}
.h1{font-size:76px;line-height:1.16;font-weight:900;letter-spacing:-1.5px}
.h1.xl{font-size:84px}
.ln{display:block;overflow:hidden;padding:0 8px 8px;margin-bottom:-8px}
.w{display:block}
.w em{font-style:normal;color:#146287}
.mano{position:absolute;inset:0}
.motas{position:absolute;inset:0}
.mota{position:absolute;border-radius:50%;background:radial-gradient(circle,rgba(255,255,255,.95),rgba(77,196,211,.35) 55%,rgba(77,196,211,0) 72%);opacity:0}
.haz{position:absolute;left:0;top:600px;width:420px;height:1500px;background:linear-gradient(100deg,rgba(255,255,255,0),rgba(255,255,255,.28),rgba(255,255,255,0));opacity:0}
#fuga{position:absolute;inset:0;z-index:25;background:linear-gradient(105deg,rgba(255,255,255,0) 25%,rgba(77,196,211,.28) 45%,rgba(255,255,255,.85) 52%,rgba(255,255,255,0) 75%);opacity:0;pointer-events:none}
#grano{position:absolute;left:0;top:0;width:1200px;height:2040px;z-index:28;opacity:.035;mix-blend-mode:multiply;pointer-events:none}
.w{display:inline-block}
.acc{color:#146287;background:linear-gradient(#4DC4D3,#4DC4D3) 0 100%/0% 10px no-repeat;padding-bottom:6px}
.sub{font-size:46px;line-height:1.3;font-weight:700;color:#146287}
.kick{font-size:34px;font-weight:800;letter-spacing:6px;color:#146287;margin-bottom:-10px}
.preg{font-size:66px;line-height:1.2;font-weight:800;color:#146287}
.fuente{font-size:28px;font-weight:600}
.lista{position:absolute;left:170px;top:640px;width:800px}
.item{display:flex;align-items:center;gap:28px;font-size:44px;font-weight:700;height:92px}
.item svg{width:54px;height:54px;fill:none;stroke:#146287;stroke-width:6;stroke-linecap:round;stroke-linejoin:round}
.item path,.ecg path{stroke-dasharray:1}
#logo{position:absolute;left:320px;top:104px;width:440px;z-index:20}
.ecg{position:absolute;left:0;width:1080px;height:120px;fill:none;stroke:#4DC4D3;stroke-width:5;stroke-linecap:round;stroke-linejoin:round}
#ecg0{top:262px;z-index:19;opacity:.9}
#flash{position:absolute;inset:0;background:#fff;opacity:0;z-index:30;pointer-events:none}
.logo-fin{position:absolute;left:330px;top:130px;width:420px}
.fin{gap:42px}
.h2{font-size:60px;line-height:1.25;font-weight:900}
.dato{font-size:40px;font-weight:700;color:#146287;font-variant-numeric:tabular-nums}
.sub2{font-size:36px;line-height:1.4;font-weight:600}
.url{position:relative;font-size:48px;font-weight:900;padding-bottom:14px}
#raya{position:absolute;left:0;right:0;bottom:0;height:9px;background:#4DC4D3;transform-origin:left}
.cgb{position:absolute;left:375px;top:1445px;width:330px}
#cama img{filter:saturate(1.1) contrast(1.07)}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="33.5" data-width="1080" data-height="1920">
__SECS__<img id="logo" src="assets/marca/biomedic-horizontal-color.png" alt="BIOMEDIC LEARNING">
<div id="fuga" data-layout-ignore></div>
<img id="grano" data-layout-ignore src="assets/grano.png" alt="">
<audio id="mezcla" class="clip" src="assets/audio.wav" data-start="0" data-duration="33.5" data-track-index="3" data-volume="1"></audio>
</div>
<script>
window.__timelines=window.__timelines||{};
const tl=gsap.timeline({paused:true});
__JS__
window.__timelines["main"]=tl;
</script></body></html>
"""
open("index.html","w",encoding="utf-8").write(html.replace("__ECG0__",ecg(0,262).replace('style="top:262px"','style="top:262px;z-index:19"')).replace("__SECS__",secs).replace("__JS__","\n".join(J)))
