"""Escribe index.html. Usa las tomas de assets/flow (video) o assets/imagenes (imagen) si existen."""
import json
from pathlib import Path

P = Path(__file__).parent
W = json.loads((P / "assets/transcript.json").read_text(encoding="utf-8"))
T = 39.0


def ini(i):
    return round(W[i]["start"], 2)


# cortes de escena anclados a la voz
S1, S2, S3, SQ, SA, SC = ini(13), ini(23), ini(35), ini(47), ini(56) - 0.1, ini(76) - 0.1
CIIP = ini(53)


def toma(nombre, desde, hasta, pos="50% 50%"):
    dur = round(hasta - desde, 2)
    v, i = P / f"assets/flow/{nombre}.mp4", P / f"assets/imagenes/{nombre}.png"
    if v.exists():
        return (f'<video id="v-{nombre}" class="clip media" src="assets/flow/{nombre}.mp4" muted playsinline '
                f'data-start="{desde}" data-duration="{dur}" data-track-index="0" style="object-position:{pos}"></video>')
    if i.exists():
        return f'<img class="media" src="assets/imagenes/{nombre}.png" style="object-position:{pos}" alt="">'
    print("falta la toma", nombre)
    return '<div class="media falta"></div>'


def palabras(ids, clase="kp"):
    return " ".join(f'<span class="{clase}" data-t="{ini(i)}">{W[i]["text"]}</span>' for i in ids)


def frase(texto, a, b, clase="kp"):
    """Texto en pantalla del pedido; cada palabra entra con la palabra equivalente de la voz."""
    t = texto.split()
    ids = [a + round(n * (b - 1 - a) / (len(t) - 1)) for n in range(len(t))]
    return " ".join(f'<span class="{clase}" data-t="{ini(i)}">{x}</span>' for x, i in zip(t, ids))


ICONOS = {
    "tec": '<rect x="24" y="24" width="52" height="52" rx="8"/><rect x="39" y="39" width="22" height="22" rx="3"/>'
           '<path d="M36 24V8M50 24V8M64 24V8M36 92V76M50 92V76M64 92V76M24 36H8M24 50H8M24 64H8M92 36H76M92 50H76M92 64H76"/>',
    "ing": '<circle cx="50" cy="50" r="16"/><path d="M43 10h14l2 12 9 4 10-7 10 10-7 10 4 9 12 2v14l-12 2-4 9 7 10-10 10-10-7-9 4-2 12H43l-2-12-9-4-10 7-10-10 7-10-4-9-12-2V50l12-2 4-9-7-10 10-10 10 7 9-4z" transform="translate(5 3) scale(.9)"/>',
    "ges": '<path d="M12 88h76"/><rect x="18" y="56" width="14" height="24"/><rect x="43" y="40" width="14" height="40"/>'
           '<rect x="68" y="24" width="14" height="56"/><path d="M16 40L42 18l14 10 26-20M68 8h14v14"/>',
    "cib": '<path d="M50 8l34 12v26c0 24-15 38-34 46-19-8-34-22-34-46V20z"/><rect x="36" y="44" width="28" height="22" rx="4"/>'
           '<path d="M41 44v-6a9 9 0 0 1 18 0v6M50 52v7"/>',
    "red": '<circle cx="50" cy="50" r="12"/><circle cx="16" cy="20" r="8"/><circle cx="84" cy="20" r="8"/>'
           '<circle cx="16" cy="80" r="8"/><circle cx="84" cy="80" r="8"/><path d="M41 42L22 26M59 42l19-16M41 58L22 74M59 58l19 16"/>',
}


def icono(k, cls="ico"):
    return f'<svg class="{cls}" viewBox="0 0 100 100">{ICONOS[k]}</svg>'


barras = "".join(f'<rect class="bar" x="{30 + n * 52}" y="{190 - h}" width="34" height="{h}" rx="6"/>'
                 for n, h in enumerate([60, 96, 78, 132, 160]))

AREAS = [("tec", "Tecnología", 60), ("ing", "Ingeniería", 61), ("ges", "Gestión", 62), ("cib", "Ciberseguridad", 64)]
TA = [ini(i) for _, _, i in AREAS]
TB = ini(65)

areas = "".join(
    f'<div class="area" id="area{n}">{icono(k)}<b>{t}</b></div>' for n, (k, t, _) in enumerate(AREAS))

sfx = []


def son(archivo, t, vol):
    sfx.append(f'<audio id="sfx{len(sfx)}" class="clip" src="assets/sfx/{archivo}" data-start="{round(max(t, 0), 2)}" '
               f'data-track-index="{10 + len(sfx)}" data-volume="{vol}"></audio>')


son("whoosh-corto-1.wav", ini(7) - 0.15, .5)
for t in (S1, S2, S3, SQ, SA, SC):
    son("whoosh-largo-1.wav", t - 0.25, .28)
for t in TA:
    son("pop-2.wav", t - 0.03, .3)
for n, t in enumerate((S2 + .5, S2 + 1.6, S2 + 2.8)):
    son("click-suave.wav", t, .35)
son("teclado-rafaga-corta.wav", TB + 0.2, .3)
son("swoosh-texto-1.wav", CIIP - 0.1, .4)

HTML = f"""<!doctype html>
<html lang="es" data-resolution="portrait">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face{{font-family:"Montserrat";src:url("assets/fonts/Montserrat-Variable.ttf") format("truetype");font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#061a3f}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:"Montserrat",sans-serif;color:#fff}}
.esc,.abs,canvas{{position:absolute;inset:0}}
.esc{{overflow:hidden;opacity:0}}
.cam{{position:absolute;inset:0;transform-origin:50% 40%}}
.media{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
#v-p1,#v-p2{{transform:scaleX(-1)}}
.falta{{background:radial-gradient(circle at 60% 35%,#1d5fd0,#061a3f 70%)}}
.tinte{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,26,63,.55) 0,rgba(6,26,63,0) 22%,rgba(6,26,63,0) 42%,rgba(4,18,48,.88) 72%,#041230 100%);}}
.azul{{position:absolute;inset:0;background:#1557d6;mix-blend-mode:soft-light;opacity:.55}}
.pie{{position:absolute;left:72px;width:880px;bottom:560px;font-size:62px;line-height:1.16;font-weight:800;text-shadow:0 4px 26px rgba(2,10,30,.9)}}
.pie .kp,.gancho .kp,.cta .kp{{display:inline-block;opacity:0}}
.gancho{{position:absolute;left:70px;width:940px;top:520px;text-align:center;font-size:88px;line-height:1.14;font-weight:900;text-shadow:0 6px 34px rgba(2,10,30,.85)}}
#tres{{display:block;font-size:330px;line-height:1.05;margin:10px 0}}
#logo{{position:absolute;right:56px;top:176px;width:340px;filter:drop-shadow(0 3px 14px rgba(2,10,30,.8))}}
.holo{{position:absolute;fill:rgba(40,130,255,.20);stroke:#dbeaff;stroke-width:3;filter:drop-shadow(0 0 18px rgba(60,160,255,.9))}}
.holo .bar{{fill:rgba(190,220,255,.75);stroke:none}}
.holo .fino{{fill:none}}
.centro{{position:absolute;left:60px;width:960px;text-align:center}}
#preg{{top:700px;font-size:92px;font-weight:900;line-height:1.14}}
#marcaq{{top:880px;font-size:132px;font-weight:900;white-space:nowrap}}
.ico{{fill:none;stroke:#fff;stroke-width:4.5;stroke-linecap:round;stroke-linejoin:round}}
#icoq{{position:absolute;left:420px;top:600px;width:240px;height:240px}}
.desenfoque{{filter:blur(16px) brightness(.62) saturate(1.2);transform:scale(1.08)}}
#tabwrap{{position:absolute;left:190px;top:330px;width:700px;height:1000px;perspective:1800px}}
#tablet{{position:absolute;inset:0;border-radius:58px;background:#02081a;border:4px solid #7fa8e8;box-shadow:0 40px 90px rgba(0,8,30,.75),0 0 70px rgba(30,110,255,.55);padding:22px}}
#pantalla{{position:relative;width:100%;height:100%;border-radius:40px;overflow:hidden;background:linear-gradient(165deg,#0b2f6e,#051638 55%,#030d26)}}
.area{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;opacity:0}}
.area .ico{{width:300px;height:300px;margin-bottom:60px}}
.area b{{font-size:68px;font-weight:800;letter-spacing:-1px}}
#puntos{{position:absolute;left:0;right:0;bottom:60px;display:flex;justify-content:center;gap:22px}}
#puntos i{{width:54px;height:8px;border-radius:4px;background:#fff;opacity:.28}}
#buscador{{position:absolute;left:44px;right:44px;top:200px;height:104px;border:3px solid #fff;border-radius:52px;display:flex;align-items:center;padding:0 34px;font-size:32px;font-weight:700;white-space:nowrap;opacity:0}}
#buscador svg{{width:46px;height:46px;margin-right:22px;flex:none;fill:none;stroke:#fff;stroke-width:9;stroke-linecap:round}}
#cursor{{display:inline-block;width:4px;height:46px;background:#fff;margin-left:6px}}
.cta{{position:absolute;left:40px;right:40px;top:400px;text-align:center;font-size:64px;line-height:1.2;font-weight:900}}
#logofin{{position:absolute;left:270px;top:340px;width:540px}}
#linea{{position:absolute;left:240px;top:1045px;width:600px;height:3px;background:#fff}}
#eslogan{{top:1100px;font-size:54px;font-weight:700;line-height:1.3;left:90px;width:900px}}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{T}" data-width="1080" data-height="1920">

<canvas id="fondo" width="1080" height="1920"></canvas>

<div class="esc" id="e0"><div class="gancho">
  <div>{palabras(range(0, 6))}</div>
  <div>{palabras([6])}<span class="kp" id="tres" data-t="{ini(7)}">3</span></div>
  <div>{frase("cosas que debes hacer...", 8, 13)}</div>
</div></div>

<div class="esc" id="e1"><div class="cam">{toma("p1", S1, S2)}<div class="azul"></div></div><div class="tinte"></div>
  <div class="pie">{frase("Primero, dominar las herramientas actuales que exige el mercado...", 13, 23)}</div></div>

<div class="esc" id="e2"><div class="cam">{toma("p2", S2, S3)}<div class="azul"></div></div>
  <svg class="holo" id="h1" style="left:30px;top:470px;width:250px;height:196px" viewBox="0 0 320 250"><rect x="4" y="4" width="312" height="220" rx="22"/>{barras}</svg>
  <svg class="holo" id="h2" style="left:745px;top:360px;width:300px;height:300px" viewBox="0 0 100 100" stroke-width="1"><rect x="2" y="2" width="96" height="96" rx="9" style="stroke-width:1"/><g style="stroke-width:1.6">{ICONOS["red"]}</g></svg>
  <svg class="holo" id="h3" style="left:735px;top:800px;width:310px;height:220px" viewBox="0 0 310 220"><rect x="4" y="4" width="302" height="212" rx="22"/><path class="fino" id="curva" d="M26 170 L80 130 L124 148 L176 84 L222 104 L284 44" pathLength="100"/><path class="fino" d="M26 192H284M26 36H130M26 58H96"/></svg>
  <div class="tinte"></div>
  <div class="pie">{frase("Segundo, aprender con proyectos reales y casos prácticos que te hagan destacar...", 23, 35)}</div></div>

<div class="esc" id="e3"><div class="cam">{toma("p3", S3, SQ)}<div class="azul"></div></div><div class="tinte"></div>
  <div class="pie">{frase("Y tercero, certificarte y actualizarte de forma constante para crecer sin límites.", 35, 47)}</div></div>

<div class="esc" id="e4">
  <div class="centro" id="preg">¿Y dónde puedes<br>aprender todo esto?</div>
  <div class="abs" id="rev">{icono("red", "ico").replace('class="ico"', 'class="ico" id="icoq"')}<div class="centro" id="marcaq">CIIP LATAM</div></div></div>

<div class="esc" id="e5"><div class="cam desenfoque">{toma("fondo-oficina", SA, SC)}</div><div class="azul"></div>
  <div id="tabwrap"><div id="tablet"><div id="pantalla">{areas}
    <div id="puntos"><i></i><i></i><i></i><i></i></div>
    <div id="buscador"><svg viewBox="0 0 100 100"><circle cx="42" cy="42" r="30"/><path d="M65 65l25 25"/></svg><span id="tecleo"></span><span id="cursor"></span></div>
    <div class="cta">{"".join(f'<span class="kp" data-t="{ini(i)}">{t}</span> ' for t, i in [("Capacítate", 65), ("100%", 66), ("virtual", 69), ("y", 70), ("en", 71), ("vivo", 72), ])}<br><span class="kp" data-t="{ini(73)}" style="white-space:nowrap">en CIIP LATAM</span></div>
  </div></div></div></div>

<div class="esc" id="e6">
  <img id="logofin" src="assets/marca/logo-vertical-blanco.png" alt="CIIP LATAM">
  <div id="linea"></div>
  <div class="centro" id="eslogan">Impulsando tu crecimiento profesional en Latinoamérica</div></div>

<img id="logo" src="assets/marca/logo-horizontal-blanco.png" alt="CIIP LATAM">

<audio id="voz" class="clip" src="assets/voz.mp3" data-start="0" data-track-index="1" data-volume="1"></audio>
<audio id="musica" class="clip" src="assets/musica.wav" data-start="0" data-track-index="2" data-volume="0.17"></audio>
{chr(10).join(sfx)}
</div>
<script>
(function(){{
var T={T}, cortes=[0,{S1},{S2},{S3},{SQ},{SA},{SC},T];
var tl=gsap.timeline({{paused:true}});
window.__timelines=window.__timelines||{{}};window.__timelines["main"]=tl;

// fondo tecnológico determinista: líneas de datos, red de nodos y partículas
var c=document.getElementById("fondo").getContext("2d");
function az(n){{var x=Math.sin(n*91.7+13.1)*43758.5453;return x-Math.floor(x);}}
var nodos=[];for(var i=0;i<46;i++)nodos.push([az(i)*1080,az(i+100)*1920,az(i+200)*6.28,14+az(i+300)*30]);
function pintar(t){{
  var fin=t>=cortes[6], viva=t>=cortes[4]&&t<cortes[5];
  var g=c.createRadialGradient(560,760,60,540,960,1350);
  g.addColorStop(0,fin?"#0d3479":viva?"#1763e8":"#1250bd");g.addColorStop(.55,fin?"#082255":"#0a2e78");g.addColorStop(1,"#030c24");
  c.fillStyle=g;c.fillRect(0,0,1080,1920);
  c.lineWidth=2;
  if(!fin){{for(var k=0;k<22;k++){{
    var y=az(k+7)*1920, x1=az(k+31)*700, x2=x1+180+az(k+57)*420, sube=(az(k+3)>.5?1:-1)*(60+az(k+9)*140);
    c.strokeStyle="rgba(120,185,255,.20)";c.beginPath();c.moveTo(-10,y);c.lineTo(x1,y);c.lineTo(x1+Math.abs(sube),y+sube);c.lineTo(x2+Math.abs(sube),y+sube);c.stroke();
    var f=(t*(.13+az(k)*.18)+az(k+90))%1, px=f*(x2+Math.abs(sube)), py=px<x1?y:(px<x1+Math.abs(sube)?y+sube*(px-x1)/Math.abs(sube):y+sube);
    c.fillStyle="rgba(215,235,255,.95)";c.shadowColor="#5fb0ff";c.shadowBlur=18;c.fillRect(px-14,py-3,28,6);c.shadowBlur=0;}}}}
  var pos=nodos.map(function(n){{return [n[0]+Math.sin(t*.35+n[2])*n[3],n[1]+Math.cos(t*.28+n[2])*n[3]];}});
  if(viva){{for(var a=0;a<pos.length;a++)for(var b=a+1;b<pos.length;b++){{var d=Math.hypot(pos[a][0]-pos[b][0],pos[a][1]-pos[b][1]);
    if(d<360){{c.strokeStyle="rgba(170,215,255,"+(.42*(1-d/360))+")";c.beginPath();c.moveTo(pos[a][0],pos[a][1]);c.lineTo(pos[b][0],pos[b][1]);c.stroke();}}}}}}
  pos.forEach(function(p,j){{c.fillStyle="rgba(190,225,255,"+(.25+.45*(.5+.5*Math.sin(t*1.7+j)))+")";c.beginPath();c.arc(p[0],p[1],fin?2+az(j)*4:3+az(j)*3,0,6.29);c.fill();}});
}}

var texto="Capacítate en CIIP LATAM", tecleo=document.getElementById("tecleo"), cursor=document.getElementById("cursor");
function cuadro(){{
  var t=tl.time();pintar(t);
  var n=Math.max(0,Math.min(texto.length,Math.floor((t-{TB}-.2)*24)));
  tecleo.textContent=texto.slice(0,n);cursor.style.opacity=(t*2%1<.55)?1:0;
}}
tl.to({{}},{{duration:T}},0);tl.eventCallback("onUpdate",cuadro);

// escenas: fundido con leve empuje
for(var e=0;e<7;e++){{
  var el="#e"+e, a=cortes[e], b=cortes[e+1];
  if(e===0)tl.set(el,{{opacity:1}},0);else tl.fromTo(el,{{opacity:0,scale:1.06}},{{opacity:1,scale:1,duration:.34,ease:"power2.out",immediateRender:false}},a-.14);
  if(e<6)tl.to(el,{{opacity:0,duration:.2}},b-.1);
}}
[[1,1.0,1.08],[2,1.08,1.01],[3,1.02,1.14]].forEach(function(z){{tl.fromTo("#e"+z[0]+" .cam",{{scale:z[1]}},{{scale:z[2],duration:cortes[z[0]+1]-cortes[z[0]],ease:"none"}},cortes[z[0]]);}});

// palabras sincronizadas con la voz
document.querySelectorAll(".kp").forEach(function(s){{
  if(s.id==="tres")return;
  tl.fromTo(s,{{opacity:0,y:34}},{{opacity:1,y:0,duration:.22,ease:"back.out(1.6)"}},Math.max(0,+s.dataset.t-.08));
}});
var t3={ini(7)};
tl.fromTo("#tres",{{opacity:0,scale:.45}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2.2)"}},t3-.08);
tl.to("#tres",{{scale:1.14,duration:cortes[1]-t3-.3,ease:"sine.out"}},t3+.22);

// hologramas con paralaje
[["#h1",{S2}+.45,-26,-40],["#h2",{S2}+1.55,30,30],["#h3",{S2}+2.75,44,-34]].forEach(function(h){{
  tl.fromTo(h[0],{{opacity:0,scale:.6,x:h[2]*3}},{{opacity:1,scale:1,x:0,duration:.45,ease:"back.out(1.5)"}},h[1]);
  tl.to(h[0],{{x:h[2],y:h[3],duration:{S3}-h[1]-.45,ease:"sine.inOut"}},h[1]+.45);
}});
tl.fromTo("#h1 .bar",{{scaleY:0,transformOrigin:"50% 100%"}},{{scaleY:1,duration:.6,stagger:.1,ease:"power2.out"}},{S2}+.75);
tl.fromTo("#curva",{{strokeDasharray:100,strokeDashoffset:100}},{{strokeDashoffset:0,duration:1.1}},{S2}+3.0);

// pregunta y revelación
tl.fromTo("#preg",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.35}},{SQ}+.02);
tl.to("#preg",{{opacity:0,y:-60,duration:.28,ease:"power2.in"}},{CIIP}-.3);
tl.fromTo("#marcaq",{{opacity:0,scale:.8}},{{opacity:1,scale:1,duration:.4,ease:"back.out(1.7)",immediateRender:false}},{CIIP}+.02);
tl.set("#rev",{{opacity:0}},0);tl.set("#rev",{{opacity:1}},{CIIP}-.05);
tl.fromTo("#icoq *",{{strokeDasharray:300,strokeDashoffset:300}},{{strokeDashoffset:0,duration:.8}},{CIIP}-.02);

// tablet: áreas, buscador y CTA
tl.fromTo("#tabwrap",{{y:260}},{{y:0,duration:.6,ease:"power3.out"}},{SA});
tl.fromTo("#tablet",{{rotationY:-18,rotationX:6}},{{rotationY:10,rotationX:0,duration:{SC}-{SA},ease:"sine.inOut"}},{SA});
var ta={json.dumps(TA)};
ta.forEach(function(t,i){{
  var fin=i<3?ta[i+1]-.12:{TB}-.15, a="#area"+i;
  tl.fromTo(a,{{opacity:0,x:220}},{{opacity:1,x:0,duration:.24,ease:"power3.out"}},i?t-.08:{SA}+.15);
  tl.to(a,{{opacity:0,x:-220,duration:.14,ease:"power2.in"}},fin);
  tl.fromTo(a+" .ico *",{{strokeDasharray:420,strokeDashoffset:420}},{{strokeDashoffset:0,duration:.6,immediateRender:false}},i?t-.05:{SA}+.2);
  tl.to("#puntos i:nth-child("+(i+1)+")",{{opacity:1,duration:.1}},i?t-.08:{SA}+.15);
  tl.to("#puntos i:nth-child("+(i+1)+")",{{opacity:.28,duration:.1}},fin+.1);
}});
tl.to("#puntos",{{opacity:0,duration:.2}},{TB}-.2);
tl.fromTo("#buscador",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.3}},{TB}-.05);
tl.set(".cta",{{y:0}},0);

// cierre
tl.to("#logo",{{opacity:0,duration:.2}},{SQ}+0);
tl.set("#logo",{{opacity:1}},{SA}+.1);tl.to("#logo",{{opacity:0,duration:.2}},{SC}-.15);
tl.fromTo("#logofin",{{opacity:0,y:40,scale:.92}},{{opacity:1,y:0,scale:1,duration:.6,ease:"power3.out"}},{SC}+.05);
tl.fromTo("#linea",{{scaleX:0}},{{scaleX:1,duration:.5,ease:"power2.inOut"}},{SC}+.55);
tl.fromTo("#eslogan",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.45}},{ini(78)}-.1);
tl.to("#musica",{{volume:0,duration:1.0}},T-1.05);
cuadro();
}})();
</script>
</body>
</html>
"""
(P / "index.html").write_text(HTML, encoding="utf-8")
print("index.html", S1, S2, S3, SQ, CIIP, SA, SC, TA, TB)
