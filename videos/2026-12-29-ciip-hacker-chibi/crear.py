"""Genera index.html: 8 escenas con clips de Flow, textos anclados a la voz y subtitulos."""
import json, re
from pathlib import Path
P=Path(__file__).resolve().parent
T=[0,3.80,8.50,11.90,15.75,21.00,25.75,33.90,39.80]; DUR=T[-1]
W=json.loads((P/"assets/transcript.json").read_text(encoding="utf-8"))
vids=imgs=""
for i in range(8):
    a,b=T[i],T[i+1]
    vids+=f'<div class="cam" id="c{i+1}"><video id="v{i+1}" class="clip" src="assets/flow/s{i+1}f.mp4" data-start="{a}" data-duration="{b-a:.2f}" data-track-index="{i%2+1}" muted playsinline></video></div>\n'
def cap(i,a,b,html,cls="",y=380):
    return f'<div class="capa {cls}" id="{i}" data-a="{a}" data-b="{b}" style="top:{y}px">{html}</div>\n'
caps =cap("t1",0,3.75,'<div class="h">¿SER HACKER ES<br>COMO EN <em class="v">MATRIX</em>?</div>')
caps+=cap("t2",4.0,8.4,'<div class="h">CONTROLAR<br><em class="v">TODO</em> UN SISTEMA</div>')
caps+=cap("t3",8.65,11.8,'<div class="h">¿FICCIÓN<br>O <em class="c">REALIDAD</em>?</div>')
caps+=cap("t4",12.0,15.65,'<div class="h">EN LA<br><em class="c">VIDA REAL</em>…</div>')
caps+=cap("t5",15.85,20.95,'<div class="h s">CIBERSEGURIDAD <em class="c">REAL</em></div><div class="chips"><b id="k1">DETECTA</b><b id="k2">PRUEBA</b><b id="k3">PROTEGE</b></div>')
caps+=cap("t6",21.05,25.7,'<div class="h s">TUS <em class="c">HERRAMIENTAS</em></div>')
for n,(k,lab,t,x,y) in enumerate([("kali","KALI LINUX",22.64,45,1230),("nmap","NMAP",23.57,295,1230),("burp","BURP SUITE",24.38,545,1230),("wazuh","WAZUH",25.20,795,1230)]):
    caps+=f'<div class="tool" id="h{n}" data-t="{t-.08:.2f}" style="left:{x}px;top:{y}px"><img src="assets/logos/{k}.png" alt=""><span>{lab}</span></div>\n'
caps+=cap("t7",25.85,33.85,'<div class="kick">DIPLOMADO INTERNACIONAL</div><div class="h m">CIBERSEGURIDAD<br><em class="c">OFENSIVA, DEFENSIVA</em><br>Y HACKING ÉTICO</div>',y=370)
caps+=cap("t7b",28.9,33.85,'<div class="dato" id="d1"><em class="c">400</em> HORAS ACADÉMICAS</div><div class="dato" id="d2"><em class="c">8</em> CERTIFICACIONES</div><div class="dato" id="d3"><em class="c">100 %</em> EN VIVO</div><div class="ini" id="d4">INICIA EL 10 DE ENERO</div>',y=1270)
caps+=cap("t8",34.0,DUR,'<div class="h m">LOS LENTES OSCUROS<br>SON <em class="c">OPCIONALES</em></div>')
caps+=cap("t8b",36.3,DUR,'<div class="cta">¡ESPECIALÍZATE CON CIIP LATAM!</div><div class="web">cgbacademy.com</div>',y=1420)
# subtitulos (sin la escena 7, que ya muestra el texto, ni el remate)
subs=""; g=[]; n=0
for w in W:
    if 25.7<=w["start"]<36.3 and w["start"]>=25.7: continue
    g.append(w)
    if len(g)>=4 or re.search(r"[.?…,]$",w["text"]) or w is W[-1]:
        a=g[0]["start"]; i=W.index(w); b=min(g[-1]["end"]+.18,W[i+1]["start"] if i+1<len(W) else DUR,DUR)
        subs+=f'<div class="sub" id="s{n}" data-a="{a}" data-b="{b:.2f}">'+" ".join(f'<i data-t="{x["start"]}" data-e="{x["end"]}">{x["text"]}</i>' for x in g)+"</div>\n"; g=[]; n+=1
css="""@font-face{font-family:Montserrat;src:url("assets/fonts/Montserrat-Variable.ttf");font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:#061A3F}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Montserrat;color:#fff}
.cam,.cam video{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover}
.velo{position:absolute;left:0;width:100%;pointer-events:none}
#va{top:0;height:720px;background:linear-gradient(rgba(3,12,28,.88),rgba(3,12,28,.55) 55%,transparent)}
#vb{bottom:0;height:720px;background:linear-gradient(transparent,rgba(3,12,28,.9))}
#logo{position:absolute;left:360px;top:120px;width:360px}
.capa{position:absolute;left:50px;width:980px;text-align:center;opacity:0}
.h{font-weight:900;font-size:86px;line-height:1.04;text-shadow:0 6px 30px rgba(0,0,0,.75)}.h.m{font-size:68px}.h.s{font-size:64px}
em{font-style:normal}em.c{color:#4DC4D3}em.v{color:#39FF14}
.kick{font-weight:800;font-size:38px;letter-spacing:4px;margin-bottom:18px;color:#EAF9FC}
.chips{display:flex;justify-content:center;gap:42px;margin-top:34px;font-size:46px;color:#4DC4D3}.chips b{opacity:0;font-weight:900}
.tool{position:absolute;width:240px;text-align:center;opacity:0}.tool img{width:180px;border-radius:40px;box-shadow:0 0 50px rgba(77,196,211,.8)}
.tool span{display:block;margin-top:16px;font-weight:900;font-size:32px;text-shadow:0 3px 14px #000}
.dato{font-weight:900;font-size:50px;line-height:1.35;opacity:0}.ini{margin-top:18px;font-weight:800;font-size:42px;color:#4DC4D3;opacity:0}
.cta{font-weight:900;font-size:46px}.web{margin-top:14px;font-weight:700;font-size:42px;color:#4DC4D3}
.sub{position:absolute;left:70px;width:940px;top:1500px;text-align:center;font-weight:800;font-size:60px;line-height:1.15;opacity:0;-webkit-text-stroke:10px #092A60;paint-order:stroke fill}
.sub i{font-style:normal;display:inline-block}
.flash{position:absolute;inset:0;background:#fff;opacity:0;pointer-events:none}"""
js="""const tl=gsap.timeline({paused:true});
const show=(el,a,b)=>{if(a<=0){tl.set(el,{opacity:1},0)}else{tl.fromTo(el,{opacity:0,y:40,scale:.94},{opacity:1,y:0,scale:1,duration:.32,ease:"back.out(1.7)",immediateRender:false},a)}
 if(b<DUR)tl.to(el,{opacity:0,duration:.14},b-.14)};
document.querySelectorAll(".capa,.sub").forEach(e=>show(e,+e.dataset.a,+e.dataset.b));
document.querySelectorAll(".sub i").forEach(e=>{tl.set(e,{color:"#4DC4D3"},+e.dataset.t);tl.set(e,{color:"#fff"},+e.dataset.e+.04)});
document.querySelectorAll(".tool").forEach(e=>{const t=+e.dataset.t;tl.fromTo(e,{opacity:0,scale:.2,rotation:-12},{opacity:1,scale:1,rotation:0,duration:.4,ease:"back.out(2)",immediateRender:false},t);tl.to(e,{opacity:0,duration:.14},25.6)});
[["#k1",16.69],["#k2",18.59],["#k3",19.81],["#d1",29.1],["#d2",30.3],["#d3",31.5],["#d4",32.5]].forEach(([s,t])=>tl.fromTo(s,{opacity:0,y:30},{opacity:1,y:0,duration:.3,immediateRender:false},t));
T.slice(0,8).forEach((a,i)=>{const b=T[i+1];tl.fromTo("#c"+(i+1),{scale:1},{scale:1.07,duration:b-a,ease:"none",immediateRender:false},a);
 if(i){tl.fromTo("#c"+(i+1),{x:i%2?70:-70},{x:0,duration:.35,ease:"power3.out",immediateRender:false},a)}});
[[10.9,.85],[11.9,.7],[15.75,.5],[25.75,.6],[33.9,.4]].forEach(([t,o])=>{tl.fromTo("#fl",{opacity:0},{opacity:o,duration:.07,immediateRender:false},t-.07);tl.to("#fl",{opacity:0,duration:.3},t)});
tl.set({}, {}, DUR);window.__timelines=window.__timelines||{};window.__timelines.main=tl;"""
html=f'''<!doctype html><html lang="es" data-resolution="portrait"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script><style>{css}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
{vids}<div class="velo" id="va"></div><div class="velo" id="vb"></div><img id="logo" src="assets/logos/ciip.png" alt="CIIP LATAM">
{caps}{subs}<div class="flash" id="fl"></div>
<audio id="mez" src="assets/mezcla.wav" data-start="0" data-duration="{DUR}" data-track-index="10" data-volume="1"></audio>
</div><script>const DUR={DUR},T={T};{js}</script></body></html>'''
(P/"index.html").write_text(html,encoding="utf-8"); print(n,"subtitulos")
