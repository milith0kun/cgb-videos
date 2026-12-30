"""Genera index.html: 8 escenas con clips de Flow, textos anclados a la voz y subtitulos."""
import json, re
from pathlib import Path
P=Path(__file__).resolve().parent
T=[0,3.80,8.50,11.90,15.75,21.00,25.75,33.90,39.80]; DUR=T[-1]
W=json.loads((P/"assets/transcript.json").read_text(encoding="utf-8"))
vids=imgs=""
for i in range(8):
    a,b=T[i],T[i+1]
    vids+=f'<div class="cam" id="c{i+1}"><div class="punch" id="p{i+1}"><video id="v{i+1}" class="clip" src="assets/flow/s{i+1}f.mp4" data-start="{a}" data-duration="{b-a:.2f}" data-track-index="{i%2+1}" muted playsinline></video></div></div>\n'
def cap(i,a,b,html,cls="",y=380):
    return f'<div class="capa {cls}" id="{i}" data-a="{a}" data-b="{b}" style="top:{y}px">{html}</div>\n'
caps =cap("t1",0,2.3,'<div class="h x"><em class="v">HACKER</em>?</div>')
caps+=cap('t1b',2.3,3.75,'<div class="h x"><em class="v">NEO</em><br>MATRIX</div>',y=1210)
caps+=cap('t2',3.9,5.0,'<div class="h x">CÓDIGO<br><em class="v">VERDE</em></div>',y=380)
caps+=cap('t2b',5.08,6.7,'<div class="h x">LENTES<br><em class="c">OSCUROS</em></div>',y=380)
caps+=cap('t2c',6.84,8.4,'<div class="h x">CONTROL<br><em class="v">TOTAL</em></div>',y=380)
caps+=cap('t3',8.65,11.8,'<div class="h">¿FICCIÓN<br>O <em class="m">REALIDAD</em>?</div>',y=380)
caps+=cap('t4',12.75,15.65,'<div class="h x"><em class="c">VIDA REAL</em></div>',y=380)
caps+=cap("t5",15.85,20.95,'<div class="h s">CIBERSEGURIDAD <em class="c">REAL</em></div><div class="chips"><b id="k1">DETECTA</b><b id="k2">PRUEBA</b><b id="k3">PROTEGE</b></div>')
caps+=cap("t6",21.05,25.72,'<div class="h s"><em class="c">HERRAMIENTAS</em></div><div class="chips"><b id="k4">KALI LINUX</b><b id="k5">NMAP</b></div>')
for n,(k,t) in enumerate([("python",21.15),("thm",21.5),("metasploit",21.88),("azure",22.3),("burp",24.38),("wazuh",25.12)]):
    caps+=f'<div class="tool" data-t="{t:.2f}" style="left:{30+(n%3)*350}px;top:{1290+(n//3)*290}px"><img src="assets/logos/u-{k}.png" alt="{k}"></div>\n'
caps+=cap("t7",25.85,33.85,'<div class="kick">DIPLOMADO INTERNACIONAL</div><div class="h d">CIBERSEGURIDAD<br><em class="c">OFENSIVA · DEFENSIVA</em><br>HACKING ÉTICO</div>',y=325)
caps+=cap("t7b",28.9,33.85,'<div class="dato" id="d1"><em class="c">400</em> HORAS</div><div class="dato" id="d2"><em class="c">8</em> CERTIFICACIONES</div><div class="dato" id="d3"><em class="c">100 %</em> EN VIVO</div><div class="ini" id="d4">INICIA 10 DE ENERO</div>',y=1420)
caps+=cap("t8",34.0,DUR,'<div class="h m">LENTES<br><em class="m">OPCIONALES</em></div>')
caps+=cap("t8b",36.3,DUR,'<div class="cta">ESPECIALÍZATE · CIIP LATAM</div><div class="web">cgbacademy.com</div>',y=1420)
subs=""; n=0
rain="".join(f'<div class="col" style="left:{x}px">'+"\n".join("01アカサタ10"[(k*7+n*3)%8] for k in range(18))+"</div>" for n,x in enumerate([14,62,118,940,992,1040]))
css="""@font-face{font-family:Neo;src:url("assets/fonts/AGENCYB.TTF")}
@font-face{font-family:Montserrat;src:url("assets/fonts/Montserrat-Variable.ttf");font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:#030b1c}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Neo;color:#fff;text-transform:uppercase}
.cam,.punch{position:absolute;inset:0;transform-origin:50% 55%}
.punch video{position:absolute;left:0;top:170px;width:1080px;height:1920px;object-fit:cover;-webkit-mask-image:linear-gradient(transparent 0,#000 300px);mask-image:linear-gradient(transparent 0,#000 300px)}
.velo{position:absolute;left:0;width:100%;pointer-events:none}
#va{top:0;height:700px;background:linear-gradient(rgba(3,11,28,.9),rgba(3,11,28,.55) 60%,transparent)}
#vb{bottom:0;height:620px;background:linear-gradient(transparent,rgba(3,11,28,.92))}
#rain{position:absolute;inset:0;overflow:hidden;pointer-events:none}.col{position:absolute;top:0;width:36px;font-size:36px;line-height:40px;text-align:center;color:#39FF14;opacity:.45;text-shadow:0 0 12px #39FF14;white-space:pre}
#logo{position:absolute;left:370px;top:120px;width:340px}
.capa{position:absolute;left:40px;width:1000px;text-align:center;opacity:0}
.h{font-size:128px;line-height:.98;letter-spacing:2px;text-shadow:0 0 10px rgba(0,240,255,.9),0 0 34px rgba(0,240,255,.55),0 6px 4px #000}
.h.m{font-size:108px}.h.s{font-size:110px}
.w{display:inline-block;margin:0 .13em}
em{font-style:normal}em.c,em.c .w{color:#00F0FF;text-shadow:0 0 12px #00F0FF,0 0 40px #00B7FF,0 6px 4px #000}
em.v,em.v .w{color:#39FF14;text-shadow:0 0 12px #39FF14,0 0 44px #39FF14,0 6px 4px #000}
em.m,em.m .w{color:#FF3BE0;text-shadow:0 0 12px #FF2BD6,0 0 44px #FF2BD6,0 6px 4px #000}
.kick{font-size:56px;letter-spacing:12px;margin-bottom:6px;color:#EEFF00;text-shadow:0 0 16px #EEFF00,0 4px 3px #000}
.chips{display:flex;justify-content:center;gap:28px;margin-top:22px;font-size:62px}.chips b{opacity:0;padding:4px 20px;border:4px solid currentColor;border-radius:8px;background:rgba(3,11,28,.7);box-shadow:0 0 22px currentColor,inset 0 0 14px currentColor}
#k1{color:#39FF14}#k2{color:#00F0FF}#k3{color:#FF3BE0}
.tool{position:absolute;width:320px;height:270px;display:flex;align-items:center;justify-content:center;opacity:0}.tool img{max-width:300px;max-height:260px;filter:drop-shadow(0 8px 10px rgba(0,0,0,.8)) drop-shadow(0 0 22px rgba(0,240,255,.55))}
.dato{font-size:50px;line-height:1.45;letter-spacing:2px;opacity:0;text-shadow:0 0 8px rgba(0,240,255,.5),0 3px 3px #000}.dato em{font-size:58px}
.ini{margin-top:14px;font-size:46px;letter-spacing:3px;color:#EEFF00;text-shadow:0 0 10px #EEFF00,0 3px 3px #000;opacity:0}
.h.x{font-size:150px}.h.d{font-size:70px;line-height:1.24;letter-spacing:3px;text-shadow:0 0 8px rgba(0,240,255,.45),0 4px 3px #000}.h.d em.c .w{text-shadow:0 0 8px rgba(0,240,255,.6),0 4px 3px #000}
#t7 .kick{font-size:38px;letter-spacing:9px;margin-bottom:6px;text-shadow:0 0 8px #EEFF00,0 3px 3px #000}#k4{color:#EEFF00}#k5{color:#00F0FF}
.cta{font-size:70px;text-shadow:0 0 14px #FF2BD6,0 0 36px #FF2BD6,0 4px 4px #000}.web{font-size:62px;color:#39FF14;text-shadow:0 0 16px #39FF14;text-transform:none}
.sub{position:absolute;left:60px;width:960px;top:1500px;text-align:center;font-size:88px;line-height:1.02;opacity:0;-webkit-text-stroke:12px #030b1c;paint-order:stroke fill}
.sub i{font-style:normal;display:inline-block;margin:0 .06em}
.flash{position:absolute;inset:0;background:#fff;opacity:0;pointer-events:none}
.barra{position:absolute;left:-500px;top:-300px;width:260px;height:2500px;opacity:0;transform:rotate(18deg);pointer-events:none;mix-blend-mode:screen}"""
js="""const tl=gsap.timeline({paused:true});
const ft=(el,a,b,t)=>tl.fromTo(el,a,{...b,immediateRender:false},t);
document.querySelectorAll(".h").forEach(h=>{const walk=n=>[...n.childNodes].forEach(c=>{if(c.nodeType===3){const f=document.createDocumentFragment();c.textContent.split(/(\\s+)/).forEach(p=>{if(!p)return;if(!p.trim()){f.append(" ");return}const s=document.createElement("span");s.className="w";s.textContent=p;f.append(s)});c.replaceWith(f)}else walk(c)});walk(h)});
document.querySelectorAll(".capa").forEach(e=>{const a=+e.dataset.a,b=+e.dataset.b,w=e.querySelectorAll(".w");
 if(a<=0){tl.set(e,{opacity:1},0)}else{tl.set(e,{opacity:1},a);if(w.length){ft(w,{opacity:0,y:e.id==="t7"?40:90,scale:e.id==="t7"?1.15:1.9,rotation:(i)=>i%2?9:-9},{opacity:1,y:0,scale:1,rotation:0,duration:.34,stagger:.09,ease:"back.out(2.2)"},a)}else{ft(e,{opacity:0,scale:.8},{opacity:1,scale:1,duration:.25},a)}}
 [[0,14],[.05,-12],[.1,8],[.15,0]].forEach(([d,x])=>tl.set(e,{x},a+.42+d));
 const m=Math.floor((b-a-.9)/.5);if(m>0)ft(e,{y:0},{y:-10,duration:.5,repeat:m-1,yoyo:true,ease:"sine.inOut"},a+.7);
 if(b<DUR)tl.to(e,{opacity:0,scale:1.15,duration:.14},b-.14)});
document.querySelectorAll(".sub").forEach(e=>{const a=+e.dataset.a,b=+e.dataset.b;ft(e,{opacity:0,scale:.7,y:30},{opacity:1,scale:1,y:0,duration:.16,ease:"back.out(2)"},a);if(b<DUR)tl.to(e,{opacity:0,duration:.07},b-.07)});
document.querySelectorAll(".sub i").forEach((e,i)=>{const c=["#39FF14","#00F0FF","#EEFF00","#FF3BE0"][i%4];tl.set(e,{color:c,scale:1.16,y:-6},+e.dataset.t);tl.set(e,{color:"#fff",scale:1,y:0},+e.dataset.e+.04)});
document.querySelectorAll(".tool").forEach((e,i)=>{const t=+e.dataset.t;ft(e,{opacity:0,scale:.1,y:200,rotation:-25},{opacity:1,scale:1,y:0,rotation:0,duration:.42,ease:"back.out(2.4)"},t);ft(e.querySelector("img"),{rotation:-4,y:0},{rotation:4,y:-14,duration:.4,repeat:Math.max(1,Math.floor((25.7-t-.45)/.4)),yoyo:true},t+.45);tl.to(e,{opacity:0,duration:.1},25.66)});
[["#k1",16.69],["#k2",18.59],["#k3",19.81],["#d1",29.1],["#d2",30.3],["#d3",31.5],["#d4",32.5],["#k4",22.64],["#k5",23.57]].forEach(([s,t],i)=>ft(s,{opacity:0,x:i%2?260:-260,scale:1.4},{opacity:1,x:0,scale:1,duration:.3,ease:"back.out(1.8)"},t));
T.slice(0,8).forEach((a,i)=>{const b=T[i+1],c="#c"+(i+1);ft(c,{scale:1.02},{scale:1.09,duration:b-a,ease:"none"},a);
 if(i)ft(c,{x:i%2?120:-120,rotation:i%2?2.5:-2.5},{x:0,rotation:0,duration:.34,ease:"expo.out"},a)});
[[1.2,1],[2.75,2],[5.1,2],[6.84,2],[9.66,3],[13.18,4],[17.07,5],[19.81,5],[23.57,6],[24.7,6],[35.26,8]].forEach(([t,n])=>{ft("#p"+n,{scale:1},{scale:1.11,duration:.1,ease:"power4.out"},t);tl.to("#p"+n,{scale:1,duration:.55,ease:"power2.inOut"},t+.35)});
[10.9,15.75,25.75].forEach(t=>[[0,22,-10],[.05,-20,12],[.1,14,8],[.15,-8,-6],[.2,0,0]].forEach(([d,x,y])=>tl.set("#root .cam",{x,y},t+d)));
[[3.8,"#39FF14"],[8.5,"#FF2BD6"],[11.9,"#EEFF00"],[15.75,"#00F0FF"],[21,"#39FF14"],[25.75,"#FF2BD6"],[33.9,"#00F0FF"]].forEach(([t,col])=>{tl.set("#bar",{background:col,boxShadow:"0 0 120px 60px "+col},t-.2);ft("#bar",{x:0,opacity:.85},{x:2200,opacity:.85,duration:.4,ease:"power2.in"},t-.2);tl.set("#bar",{opacity:0},t+.21)});
[[10.9,.85],[11.9,.7],[15.75,.45],[25.75,.5]].forEach(([t,o])=>{ft("#fl",{opacity:0},{opacity:o,duration:.07},t-.07);tl.to("#fl",{opacity:0,duration:.3},t)});
document.querySelectorAll(".col").forEach((e,i)=>ft(e,{y:-900-(i*137)%700},{y:1900,duration:2.4+(i%5)*.45,ease:"none",repeat:3},0));
tl.to("#rain",{opacity:0,duration:.2},11.8);
tl.set({}, {}, DUR);window.__timelines=window.__timelines||{};window.__timelines.main=tl;"""
html=f'''<!doctype html><html lang="es" data-resolution="portrait"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script><style>{css}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
{vids}<div id="rain" data-layout-ignore>{rain}</div><div class="velo" id="va"></div><div class="velo" id="vb"></div><img id="logo" src="assets/logos/ciip.png" alt="CIIP LATAM">
{caps}{subs}<div class="barra" id="bar" data-layout-ignore></div><div class="flash" id="fl"></div>
<audio id="mez" src="assets/mezcla.wav" data-start="0" data-duration="{DUR}" data-track-index="10" data-volume="1"></audio>
</div><script>const DUR={DUR},T={T};{js}</script></body></html>'''
(P/"index.html").write_text(html,encoding="utf-8"); print(n,"subtitulos")
