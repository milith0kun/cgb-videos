"""Escribe index.html. Tiempos anclados a assets/transcript.json (voz aprobada)."""
import json
import random
from pathlib import Path

P = Path(__file__).parent
W = json.loads((P / "assets/transcript.json").read_text(encoding="utf-8"))
T = 30.0
rnd = random.Random(29)


def at(i):
    return round(W[i]["start"], 2)


# ---------------- fondo de velas japonesas
velas, x, y = [], 0, 1500.0
for n in range(130):
    sube = rnd.random() < .62
    h = rnd.randint(40, 150)
    y = min(1750, max(420, y + (-h * .42 if sube else h * .36) + (14 if y < 700 else 0)))
    c = "#00E5FF" if sube else "#2f6fd6"
    velas.append(f'<path d="M{x+13} {y-h/2-34:.0f}V{y+h/2+34:.0f}" stroke="{c}" stroke-width="4"/>'
                 f'<rect x="{x}" y="{y-h/2:.0f}" width="26" height="{h}" rx="4" fill="{c}"/>')
    x += 46
    if n % 34 == 33:
        y = 1500
VELAS = "".join(velas)

# línea de velas que sube bajo el título
sube = []
for n, (h, b) in enumerate([(60, 0), (80, 30), (55, 70), (100, 90), (75, 150), (120, 170), (95, 240), (140, 270)]):
    cx = 40 + n * 96
    col = "#00E5FF" if n != 2 else "#2f6fd6"
    sube.append(f'<g class="sv"><path d="M{cx+22} {330-b-h-30}V{330-b+24}" stroke="{col}" stroke-width="6"/>'
                f'<rect x="{cx}" y="{330-b-h}" width="44" height="{h}" rx="6" fill="{col}"/></g>')
SUBE = "".join(sube)

chispas = "".join(
    f'<i class="ch" style="left:{rnd.randint(20,1050)}px;top:{rnd.randint(200,1850)}px;width:{s}px;height:{s}px"></i>'
    for s in (rnd.randint(4, 11) for _ in range(46)))


def bandera(k, cls="fl"):
    def franjas_v(a, b, c):
        return f'<rect width="20" height="40" fill="{a}"/><rect x="20" width="20" height="40" fill="{b}"/><rect x="40" width="20" height="40" fill="{c}"/>'
    cuerpo = {
        "mx": franjas_v("#006847", "#fff", "#ce1126") + '<circle cx="30" cy="20" r="6" fill="#8a6d2f"/>',
        "pe": franjas_v("#d91023", "#fff", "#d91023"),
        "co": '<rect width="60" height="20" fill="#fcd116"/><rect y="20" width="60" height="10" fill="#003893"/><rect y="30" width="60" height="10" fill="#ce1126"/>',
        "ec": '<rect width="60" height="20" fill="#ffdd00"/><rect y="20" width="60" height="10" fill="#0072ce"/><rect y="30" width="60" height="10" fill="#ef3340"/><ellipse cx="30" cy="20" rx="7" ry="9" fill="#7a5a2a" stroke="#e9d28a" stroke-width="2"/>',
        "pa": '<rect width="60" height="40" fill="#fff"/><rect x="30" width="30" height="20" fill="#d21034"/><rect y="20" width="30" height="20" fill="#005293"/><circle cx="15" cy="10" r="5" fill="#005293"/><circle cx="45" cy="30" r="5" fill="#d21034"/>',
        "bo": '<rect width="60" height="14" fill="#d52b1e"/><rect y="13" width="60" height="14" fill="#f9e300"/><rect y="27" width="60" height="13" fill="#007934"/>',
    }[k]
    return f'<svg class="{cls}" viewBox="0 0 60 40">{cuerpo}</svg>'


ICO_BOT = ('<g class="p"><path d="M50 26V14"/><circle cx="50" cy="10" r="5"/></g><rect class="p" x="18" y="26" width="64" height="52" rx="16"/>'
           '<g class="p"><circle cx="37" cy="50" r="7"/><circle cx="63" cy="50" r="7"/></g><path class="p" d="M38 66h24M8 44v18M92 44v18"/>')
ICO_BAR = ('<path d="M10 90h80"/><rect class="b" x="18" y="60" width="14" height="30"/><rect class="b" x="43" y="46" width="14" height="44"/>'
           '<rect class="b" x="68" y="30" width="14" height="60"/><path class="p" d="M14 44L40 24l14 9 30-24M68 9h16v16"/>')
ICO_IA = ('<rect x="24" y="24" width="52" height="52" rx="10"/><g class="p"><path d="M36 24V8M50 24V8M64 24V8M36 92V76M50 92V76M64 92V76'
          'M24 36H8M24 50H8M24 64H8M92 36H76M92 50H76M92 64H76"/></g><text x="50" y="62" text-anchor="middle">IA</text>')

tarjetas = "".join(
    f'<div class="card" id="c{n}" style="top:{500+n*262}px"><svg class="ico" viewBox="0 0 100 100">{ico}</svg>'
    f'<div class="ct">{txt}</div></div>'
    for n, (ico, txt) in enumerate([(ICO_BOT, "DISEÑAR TU<br><em>PROPIO BOT</em>"),
                                    (ICO_BAR, "ANALIZAR Y<br>OPTIMIZAR <em>ESTRATEGIAS</em>"),
                                    (ICO_IA, "APLICAR <em>IA</em> EN<br>TUS ESTRATEGIAS")]))

horas = "".join(
    f'<div class="fila" id="h{n}" style="top:{800+n*185}px"><div class="hora">{h}<small>p.m.</small></div>'
    f'<div class="paises">{"".join(f"<span>{bandera(k)}<b>{nom}</b></span>" for k, nom in ps)}</div></div>'
    for n, (h, ps) in enumerate([("5:00", [("mx", "México")]),
                                 ("6:00", [("pe", "Perú"), ("co", "Colombia"), ("ec", "Ecuador"), ("pa", "Panamá")]),
                                 ("7:00", [("bo", "Bolivia")])]))

# ---------------- subtítulos (solo donde la pantalla no repite la frase completa)
grupos = [(25, 30), (31, 34), (35, 39), (40, 45), (46, 49), (55, 57), (58, 61)]
subs = "".join(
    f'<div class="sub" id="s{g}">' + " ".join(f'<span id="sw{i}">{W[i]["text"]}</span>' for i in range(a, b + 1)) + "</div>"
    for g, (a, b) in enumerate(grupos))
subs_t = [[at(a), round(W[b]["end"] + .12, 2), [[i, at(i)] for i in range(a, b + 1)]] for a, b in grupos]

# ---------------- sonido
audios = [f'<audio id="voz" src="assets/voz.mp3" data-start="0" data-duration="28.72" data-track-index="3" data-volume="1"></audio>',
          '<audio id="musica" src="assets/musica.wav" data-start="0" data-duration="30" data-track-index="4" data-volume="0.2"></audio>']


def son(archivo, t, vol, dur):
    n = len(audios)
    audios.append(f'<audio id="sfx{n}" src="assets/sfx/{archivo}" data-start="{round(t,2)}" data-duration="{dur}" '
                  f'data-track-index="{5+n}" data-volume="{vol}"></audio>')


DUR = {p.name: None for p in (P / "assets/sfx").glob("*.wav")}
import wave
import contextlib
for nombre in DUR:
    with contextlib.closing(wave.open(str(P / "assets/sfx" / nombre))) as f:
        DUR[nombre] = int(f.getnframes() / f.getframerate() * 100) / 100
for archivo, t, vol in [("whoosh-corto-1.wav", .02, .5), ("teclado-rafaga-corta.wav", 2.0, .35),
                        ("whoosh-largo-1.wav", 3.45, .35), ("swoosh-texto-1.wav", at(20) - .1, .4),
                        ("whoosh-largo-1.wav", at(25) - .35, .3), ("pop-2.wav", at(25), .4), ("pop-2.wav", at(31), .4),
                        ("pop-2.wav", at(35), .4), ("whoosh-largo-1.wav", at(40) - .35, .26),
                        ("whoosh-corto-1.wav", at(50) - .3, .3), ("pop-2.wav", at(52), .45),
                        ("click-suave.wav", at(55) + .15, .5), ("click-suave.wav", at(55) + .55, .5),
                        ("click-suave.wav", at(55) + .95, .5), ("whoosh-largo-1.wav", at(62) - .35, .3),
                        ("click-suave.wav", 27.9, .9), ("swoosh-texto-1.wav", 27.95, .4)]:
    son(archivo, t, vol, DUR[archivo])

A = {k: at(i) for k, i in dict(es=5, llega=11, gratuito=14, crea=17, bots=18, trading=20, opt=22, aprende=25,
                               analizar=31, ia=35, guia=40, angel=42, inv=46, este=50, v29=52, revisa=55, auto=62).items()}

CSS = """
@font-face{font-family:"Montserrat";src:url("assets/fonts/Montserrat-Variable.ttf") format("truetype");font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#04102e}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:"Montserrat",sans-serif;color:#fff;
 background:radial-gradient(ellipse 90% 55% at 70% 28%,#12458f 0,#092a60 38%,#04102e 100%)}
.esc,.abs{position:absolute;left:0;top:0;width:1080px;height:1920px}
#velas{position:absolute;left:0;top:0;opacity:.2}
.ch{position:absolute;border-radius:50%;background:#00E5FF;box-shadow:0 0 14px #00E5FF;opacity:.35}
.t{position:absolute;left:60px;width:960px;text-align:center;font-weight:900;line-height:1.06;text-shadow:0 8px 34px rgba(1,8,28,.85)}
em{font-style:normal;color:#00E5FF}
.w{display:inline-block}
#g1{top:430px;font-size:96px}
#g2{top:430px;font-size:104px}
#laptop{position:absolute;left:150px;top:930px;width:640px}
#flash{position:absolute;left:190px;top:780px;width:560px;height:560px;border-radius:50%;background:radial-gradient(circle,rgba(0,229,255,.55),rgba(0,229,255,0) 68%)}
#tg{top:440px;font-size:62px;letter-spacing:6px}
#cc{top:545px;font-size:74px}
#bt{top:640px;font-size:148px;color:#00E5FF;line-height:1}
#op{top:960px;font-size:62px}
#alg{top:1122px;font-size:38px;font-weight:600;font-style:italic;color:#cfe9ff}
#sube{position:absolute;left:120px;top:1190px;width:800px}
#apr{top:428px;font-size:52px;letter-spacing:5px;color:#00E5FF}
.card{position:absolute;left:70px;width:940px;height:236px;border-radius:38px;border:3px solid #00E5FF;
 background:linear-gradient(120deg,#0d3a7c,#071c47);box-shadow:0 0 44px rgba(0,229,255,.32);display:flex;align-items:center;padding:0 40px}
.ico{width:166px;height:166px;flex:none;fill:none;stroke:#00E5FF;stroke-width:5;stroke-linecap:round;stroke-linejoin:round;filter:drop-shadow(0 0 10px rgba(0,229,255,.8))}
.ico .b{fill:#00E5FF;stroke:none}
.ico text{font:900 30px Montserrat;fill:#fff;stroke:none}
.ct{margin-left:36px;font-size:49px;line-height:1.18;font-weight:900;white-space:nowrap}
.ct em{display:inline}
#aro{position:absolute;left:250px;top:400px;width:580px;height:580px;border-radius:50%;border:6px solid #00E5FF;box-shadow:0 0 60px rgba(0,229,255,.6)}
#foto{position:absolute;left:268px;top:418px;width:544px;height:544px;border-radius:50%;overflow:hidden;background:#062a66}
#foto img{position:absolute;left:-12px;top:-30px;width:568px}
#doc{top:1012px;font-size:36px;letter-spacing:8px;color:#00E5FF}
#doc .fl{width:66px;height:44px;vertical-align:middle;margin-left:22px;border-radius:6px}
#nom{top:1078px;font-size:66px}
#rol{top:1240px;font-size:38px;font-weight:600;line-height:1.4;color:#dcefff;left:80px;width:920px}
#cal{position:absolute;left:250px;top:360px;width:580px;height:640px;transform-origin:50% 0}
#hoja{position:absolute;left:0;top:0;width:580px;height:640px;border-radius:44px;overflow:hidden;background:#fff;color:#092a60;text-align:center;box-shadow:0 30px 80px rgba(0,6,30,.6),0 0 60px rgba(0,229,255,.45)}
#hoja .mes{height:146px;background:#00E5FF;font-size:62px;font-weight:900;line-height:146px;letter-spacing:4px}
#hoja .dia{font-size:54px;font-weight:800;margin-top:34px;letter-spacing:10px}
#num{font-size:300px;font-weight:900;line-height:1.04;font-variant-numeric:tabular-nums}
.anilla{position:absolute;top:-28px;width:30px;height:72px;border-radius:15px;background:#dbeaff;border:5px solid #092a60}
#gratis{top:1070px;font-size:74px;color:#00E5FF}
.fila{position:absolute;left:70px;width:940px;height:165px;border-radius:30px;background:#0a2d66;border:2px solid #00C4CC;display:flex;align-items:center;padding:0 32px}
.hora{width:300px;font-size:82px;font-weight:900;color:#00E5FF;white-space:nowrap;font-variant-numeric:tabular-nums}
.hora small{font-size:36px;margin-left:8px;color:#fff}
.paises{flex:1;display:flex;flex-wrap:wrap;gap:14px 0}
.paises span{display:flex;align-items:center;width:50%;font-size:35px}
.paises span:only-child{width:100%;font-size:44px}
.fl{width:54px;height:36px;margin-right:12px;border-radius:5px;flex:none}
#logofin{position:absolute;left:345px;top:200px;width:390px}
#fecha{top:690px;font-size:44px;color:#00E5FF}
#lema{top:780px;font-size:60px;line-height:1.2}
#boton{position:absolute;left:140px;top:975px;width:800px;height:160px;border-radius:80px;background:#00E5FF;color:#04102e;font-size:62px;font-weight:900;text-align:center;line-height:160px;box-shadow:0 0 70px rgba(0,229,255,.75)}
#onda{position:absolute;left:140px;top:975px;width:800px;height:160px;border-radius:80px;border:5px solid #00E5FF}
#cursor{position:absolute;left:770px;top:1070px;width:130px;filter:drop-shadow(0 8px 14px rgba(0,0,0,.6))}
#logo{position:absolute;right:52px;top:156px;width:196px;filter:drop-shadow(0 4px 16px rgba(1,8,28,.8))}
#bit{position:absolute;left:0;top:0;width:300px;height:360px}
#bit svg{width:300px;height:360px;overflow:visible}
.sub{position:absolute;left:40px;width:1000px;top:1508px;text-align:center;font-size:54px;font-weight:800;line-height:1.2;-webkit-text-stroke:10px #04102e;paint-order:stroke fill}
.sub span{display:inline-block}
#pie{position:absolute;left:0;top:1400px;width:1080px;height:520px;background:linear-gradient(180deg,rgba(4,16,46,0),#04102e 70%)}
"""

BIT = """<svg viewBox="0 0 300 360">
<defs><linearGradient id="cas" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#a9c6ee"/></linearGradient>
<radialGradient id="luz"><stop offset="0" stop-color="#00E5FF" stop-opacity=".9"/><stop offset="1" stop-color="#00E5FF" stop-opacity="0"/></radialGradient></defs>
<g id="cuerpo">
<ellipse id="llama" cx="150" cy="335" rx="62" ry="30" fill="url(#luz)"/>
<path d="M150 62V30" stroke="#a9c6ee" stroke-width="9"/><circle cx="150" cy="26" r="34" fill="url(#luz)"/><circle cx="150" cy="26" r="13" fill="#00E5FF"/>
<rect x="96" y="226" width="108" height="92" rx="40" fill="url(#cas)"/><circle cx="150" cy="268" r="17" fill="#092a60"/><circle cx="150" cy="268" r="8" fill="#00E5FF"/>
<rect x="24" y="116" width="34" height="68" rx="16" fill="#00C4CC"/><rect x="242" y="116" width="34" height="68" rx="16" fill="#00C4CC"/>
<rect x="40" y="58" width="220" height="180" rx="76" fill="url(#cas)"/>
<rect x="66" y="94" width="168" height="108" rx="48" fill="#04102e" stroke="#00C4CC" stroke-width="4"/>
<g id="ojos" fill="#00E5FF"><rect x="98" y="122" width="30" height="42" rx="15"/><rect x="172" y="122" width="30" height="42" rx="15"/></g>
<g id="feliz" fill="none" stroke="#00E5FF" stroke-width="12" stroke-linecap="round"><path d="M96 150q17-28 34 0"/><path d="M170 150q17-28 34 0"/></g>
<path d="M126 178q24 18 48 0" fill="none" stroke="#00E5FF" stroke-width="7" stroke-linecap="round"/>
<g id="mi"><circle cx="34" cy="270" r="27" fill="url(#cas)"/><circle cx="34" cy="270" r="10" fill="#00C4CC"/></g>
<g id="md"><circle cx="266" cy="270" r="27" fill="url(#cas)"/><circle cx="266" cy="270" r="10" fill="#00C4CC"/></g>
</g></svg>"""

LAPTOP = """<svg id="laptop" viewBox="0 0 640 420">
<g id="tapa"><rect x="86" y="6" width="468" height="308" rx="22" fill="#061a44" stroke="#a9c6ee" stroke-width="8"/>
<g id="pant"><rect x="104" y="24" width="432" height="272" rx="10" fill="#082a63"/>
<g stroke="#2f6fd6" stroke-width="6" stroke-linecap="round"><path d="M130 58h120M130 82h70M400 270h100M360 248h140"/></g>
<text x="320" y="206" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="124" fill="#00E5FF">&lt;/&gt;</text></g></g>
<path d="M40 318h560l36 62q6 22-20 22H24q-26 0-20-22z" fill="#a9c6ee"/><path d="M250 330h140l10 20H240z" fill="#5d7fb4"/></svg>"""

CURSOR = '<svg id="cursor" viewBox="0 0 60 80"><path d="M6 4l46 40H32l12 26-13 6-12-27L6 62z" fill="#fff" stroke="#04102e" stroke-width="4" stroke-linejoin="round"/></svg>'

JS = """
const A = __A__, SUBS = __SUBS__;
const tl = gsap.timeline({paused:true});
const $ = s => document.querySelector(s), $$ = s => document.querySelectorAll(s);
// entrada: oculto desde 0 y aparece en t
function inn(s, t, from, d=.5, ease="power3.out"){
  tl.set(s,{opacity:0},0);
  tl.fromTo(s,Object.assign({opacity:0},from),{opacity:1,x:0,y:0,scale:1,rotation:0,duration:d,ease,immediateRender:false},t);
}
function scene(id, a, b){
  if(a>0){ tl.set(id,{opacity:0},0); tl.fromTo(id,{opacity:0,scale:.88},{opacity:1,scale:1,duration:.5,ease:"power3.out",immediateRender:false},a); }
  if(b<30){ tl.to(id,{opacity:0,scale:1.14,duration:.4,ease:"power3.in"},b-.3); }
}
gsap.set("#ea,#eb,#ec,#ed,#ee,#ef",{transformOrigin:"540px 760px"});
const cortes = [A.llega, A.aprende, A.guia, A.este, A.auto];
scene("#ea",0,cortes[0]); scene("#eb",cortes[0],cortes[1]); scene("#ec",cortes[1],cortes[2]);
scene("#ed",cortes[2],cortes[3]); scene("#ee",cortes[3],cortes[4]); scene("#ef",cortes[4],30);

// fondo
tl.fromTo("#velas",{x:0},{x:-2100,duration:3.8,ease:"power1.out"},0).to("#velas",{x:-4600,duration:26.2,ease:"none"},3.8);
$$(".ch").forEach((c,i)=>tl.fromTo(c,{y:0},{y:-90-(i%7)*45,duration:30,ease:"none"},0));
// destello de partículas en cada transición
cortes.forEach(t=>{ tl.to(".ch",{opacity:1,scale:2.2,duration:.25,ease:"power2.out",stagger:{amount:.12,from:"random"}},t-.3)
  .to(".ch",{opacity:.35,scale:1,duration:.45,ease:"power2.inOut"},t+.1); });

// gancho: visible desde el primer fotograma
tl.fromTo("#g1 .w",{y:34},{y:0,duration:.45,stagger:.12,ease:"back.out(1.7)"},0);
tl.to("#g1",{opacity:0,y:-60,duration:.3,ease:"power2.in"},A.es-.25);
inn("#g2",A.es-.02,{y:60,scale:.8},.45,"back.out(1.6)");
tl.fromTo("#laptop",{y:120,scale:.8},{y:0,scale:1,duration:.8,ease:"power3.out"},0);
gsap.set("#tapa",{transformOrigin:"50% 100%"}); tl.set("#tapa",{scaleY:.14},0).set("#pant",{opacity:0},0).set("#flash",{opacity:0},0);
tl.to("#tapa",{scaleY:1,duration:.55,ease:"back.out(1.4)"},1.35).to("#pant",{opacity:1,duration:.25},1.8)
  .to("#flash",{opacity:1,duration:.3},1.85).to("#flash",{opacity:.45,duration:1.2},2.3);
tl.to("#laptop",{scale:1.9,y:-190,transformOrigin:"50% 40%",duration:.55,ease:"power3.in"},A.llega-.55);

// título
inn("#tg",A.llega+.25,{y:-50,scale:1.3}); inn("#cc",A.crea-.55,{x:-120});
inn("#bt",A.bots-.05,{scale:.4},.6,"back.out(1.5)"); inn("#op",A.opt-.05,{y:60}); inn("#alg",A.opt+.75,{y:30});
tl.set(".sv",{opacity:0},0); tl.fromTo(".sv",{opacity:0,y:60},{opacity:1,y:0,duration:.35,stagger:.13,ease:"back.out(2)",immediateRender:false},A.trading);

// pilares
inn("#apr",A.aprende-.05,{y:40});
[A.aprende, A.analizar, A.ia].forEach((t,n)=>{
  inn("#c"+n,t-.08,{x:n%2?-700:700},.6,"power3.out");
  tl.set("#c"+n+" .p",{opacity:0},0);
  tl.fromTo("#c"+n+" .p",{opacity:0,scale:.4,transformOrigin:"50% 50%"},{opacity:1,scale:1,duration:.35,stagger:.14,ease:"back.out(2.4)",immediateRender:false},t+.25);
  if(n) tl.to("#c"+(n-1),{scale:.955,duration:.3,ease:"power2.inOut"},t);
});
tl.set("#c1 .b",{scaleY:0,transformOrigin:"50% 100%"},0).to("#c1 .b",{scaleY:1,duration:.45,stagger:.16,ease:"back.out(1.8)"},A.analizar+.25);
tl.to("#c2 .ico",{scale:1.14,duration:.22,yoyo:true,repeat:3,ease:"power1.inOut"},A.ia+.7);

// docente
inn("#aro",A.guia-.05,{scale:.3,rotation:-90},.7); inn("#foto",A.guia+.1,{scale:.7},.6);
tl.fromTo("#foto img",{scale:1},{scale:1.06,duration:5,ease:"none"},A.guia);
inn("#doc",A.guia+.3,{y:30}); inn("#nom",A.angel-.05,{y:50}); inn("#rol",A.inv-.05,{y:40});

// fecha y horarios
inn("#cal",A.este-.1,{y:-120,scale:.7},.55,"back.out(1.3)");
const n={v:1}; tl.to(n,{v:29,duration:A.v29-A.este+.1,ease:"power2.out",onUpdate:()=>$("#num").textContent=Math.round(n.v)},A.este);
tl.to("#num",{scale:1.14,duration:.2,yoyo:true,repeat:1,ease:"power2.out"},A.v29+.25);
inn("#gratis",A.v29+.45,{scale:.5},.45,"back.out(2)");
tl.to("#gratis",{opacity:0,duration:.25},A.revisa-.25);
tl.to("#cal",{scale:.62,y:-10,duration:.6,ease:"power3.inOut"},A.revisa-.25);
[0,1,2].forEach(i=>inn("#h"+i,A.revisa+.15+i*.4,{x:i%2?-500:500},.5));

// cierre
inn("#logofin",A.auto-.05,{scale:.75,y:40},.6); inn("#fecha",A.auto+.2,{y:30}); inn("#lema",A.auto+.35,{y:40});
inn("#boton",A.auto+.65,{scale:.5},.55,"back.out(1.8)"); inn("#cursor",27.2,{x:240,y:220},.65,"power2.inOut");
tl.to("#boton",{scale:.93,duration:.12,ease:"power2.in"},27.9).to("#boton",{scale:1,duration:.45,ease:"elastic.out(1,.5)"},28.02);
tl.to("#cursor",{scale:.82,duration:.12,yoyo:true,repeat:1},27.9);
tl.set("#onda",{opacity:0},0).fromTo("#onda",{opacity:1,scale:1},{opacity:0,scale:1.45,duration:.8,ease:"power2.out",immediateRender:false},27.98);
tl.to("#logo",{opacity:0,duration:.3},A.auto-.35);

// BIT: un solo guía que viaja por todo el video (x,y = centro)
gsap.set("#bit",{xPercent:-50,yPercent:-50});
tl.set("#bit",{x:-220,y:560,scale:.9,rotation:-22},0);
const ve=(t,x,y,s,d=.7,r=0)=>tl.to("#bit",{x,y,scale:s,rotation:r,duration:d,ease:"power3.inOut"},t);
tl.to("#bit",{x:850,y:850,scale:.95,rotation:0,duration:.95,ease:"back.out(1.2)"},0);
ve(A.es-.2,868,985,.82,.6,-7);
ve(A.llega-.3,880,1420,.8,.7,0);
ve(A.aprende-.45,196,286,.6);
ve(A.guia-.4,884,900,.62);
ve(A.este-.35,142,720,.58);
ve(A.revisa-.25,206,540,.62,.6);
ve(A.auto-.35,540,1332,.86,.75);
tl.fromTo("#cuerpo",{y:-9},{y:11,duration:.75,yoyo:true,repeat:39,ease:"sine.inOut"},0);
tl.fromTo("#llama",{opacity:.5},{opacity:1,duration:.25,yoyo:true,repeat:119,ease:"sine.inOut"},0);
const mano=(s,t,x,y,d=.35)=>tl.to(s,{x,y,duration:d,ease:"power2.inOut"},t);
mano("#md",.75,14,-110); for(let i=0;i<4;i++) mano("#md",1.1+i*.17,i%2?14:40,-110,.17); mano("#md",1.85,0,0);
mano("#mi",2.0,-60,20); mano("#mi",3.4,0,0);
mano("#mi",A.bots,-50,-70); mano("#mi",8.6,0,0);
[A.aprende,A.analizar,A.ia].forEach(t=>{ mano("#md",t,46,36,.25); mano("#md",t+.9,0,0,.3); });
mano("#mi",A.guia+.4,-44,-50); mano("#mi",A.este-.6,0,0);
mano("#md",A.revisa+.1,50,10); mano("#md",A.auto-.4,0,0);
mano("#mi",26.95,-10,-150); mano("#md",26.95,10,-150);
// ojos: parpadeo y sonrisa
tl.set("#feliz",{opacity:0},0);
[1.5,4.9,8.2,12.6,17.6,21.9,24.9].forEach(t=>tl.to("#ojos",{scaleY:.1,transformOrigin:"50% 50%",duration:.08,yoyo:true,repeat:1},t));
const feliz=(a,b)=>{ tl.set("#ojos",{opacity:0},a).set("#feliz",{opacity:1},a); if(b<30) tl.set("#ojos",{opacity:1},b).set("#feliz",{opacity:0},b); };
feliz(.8,1.45); feliz(3.0,3.7); feliz(A.ia+1,A.ia+2.2); feliz(26.9,30);

// subtítulos
SUBS.forEach(([a,b,ws],g)=>{
  tl.set("#s"+g,{opacity:0},0).set("#s"+g,{opacity:1},a).set("#s"+g,{opacity:0},b);
  ws.forEach(([i,t],k)=>{ tl.set("#sw"+i,{color:"#00E5FF"},t); const s=ws[k+1]; tl.set("#sw"+i,{color:"#ffffff"},s?s[1]:b); });
});
tl.set({}, {}, 30);
window.__timelines = window.__timelines || {};
window.__timelines["main"] = tl;
""".replace("__A__", json.dumps(A)).replace("__SUBS__", json.dumps(subs_t))


def w(texto):
    return " ".join(f'<span class="w">{x}</span>' for x in texto.split())


HTML = f"""<!doctype html>
<html lang="es" data-resolution="portrait">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{CSS}</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="30" data-width="1080" data-height="1920">
<svg id="velas" width="6000" height="1920" viewBox="0 0 6000 1920" data-layout-ignore>{VELAS}</svg>
<div class="abs" data-layout-ignore>{chispas}</div>

<div class="esc" id="ea">
 <div id="flash"></div>{LAPTOP}
 <div class="t" id="g1"><div>{w("¿HORAS FRENTE")}</div><div>{w("A LAS")} <em class="w">GRÁFICAS?</em></div></div>
 <div class="t" id="g2">¡ES HORA DE<br>CREAR <em>TU BOT!</em></div>
</div>
<div class="esc" id="eb">
 <div class="t" id="tg">TALLER GRATUITO</div>
 <div class="t" id="cc">CÓMO CREAR</div>
 <div class="t" id="bt">BOTS DE<br>TRADING</div>
 <div class="t" id="op">Y OPTIMIZAR TUS<br>ESTRATEGIAS</div>
 <div class="t" id="alg">Trading Algorítmico</div>
 <svg id="sube" viewBox="0 -30 800 390">{SUBE}</svg>
</div>
<div class="esc" id="ec"><div class="t" id="apr">APRENDERÁS A:</div>{tarjetas}</div>
<div class="esc" id="ed">
 <div id="aro"></div><div id="foto"><img src="assets/docente.png" alt="Angel Daniel Varela Pineda"></div>
 <div class="t" id="doc">DOCENTE{bandera("co")}</div>
 <div class="t" id="nom">ANGEL DANIEL<br>VARELA PINEDA</div>
 <div class="t" id="rol">Especialista e investigador en Inteligencia Artificial aplicada a la automatización financiera y modelos cuantitativos</div>
</div>
<div class="esc" id="ee">
 <div id="cal"><div id="hoja"><div class="mes">DICIEMBRE</div><div class="dia">MARTES</div><div id="num">29</div></div>
  <div class="anilla" style="left:110px"></div><div class="anilla" style="left:440px"></div></div>
 <div class="t" id="gratis">TALLER GRATIS</div>{horas}
</div>
<div class="esc" id="ef">
 <img id="logofin" src="assets/marca/ciip-vertical-blanco.png" alt="CIIP LATAM">
 <div class="t" id="fecha">MARTES 29 DE DICIEMBRE · GRATIS</div>
 <div class="t" id="lema">Automatiza tu trading<br>con <em>Bots e IA</em></div>
 <div id="onda"></div><div id="boton">INSCRÍBETE HOY</div>{CURSOR}
</div>

<img id="logo" src="assets/marca/ciip-vertical-blanco.png" alt="CIIP LATAM">
<div id="bit" data-layout-allow-overlap>{BIT}</div>
<div id="pie" data-layout-ignore></div>
{subs}
{chr(10).join(audios)}
</div>
<script>{JS}</script>
</body>
</html>"""
(P / "index.html").write_text(HTML, encoding="utf-8")
print("index.html", len(HTML))
