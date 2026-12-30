<!doctype html>
<html lang="es" data-resolution="portrait">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face { font-family:"Montserrat"; src:url("assets/fonts/Montserrat-Variable.ttf") format("truetype"); font-weight:100 900; }
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#092a60}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:"Montserrat",sans-serif}
@font-face { font-family:"Cartel"; src:url("assets/fonts/impact.ttf") format("truetype"); }
@font-face { font-family:"CartelSerif"; src:url("assets/fonts/georgia.ttf") format("truetype"); }
#camara{position:absolute;inset:0;transform-origin:540px 700px;will-change:transform}
#fondoZ{position:absolute;inset:0;transform-origin:540px 520px}
#fondo{position:absolute;left:0;top:0;width:1080px;height:1920px}
#cortes img{position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:0;transform-origin:540px 520px}
.pal{z-index:5;position:absolute;left:0;top:0;opacity:0;transform-origin:540px 1500px;filter:drop-shadow(0 0 3px rgba(14,22,52,.95)) drop-shadow(0 0 12px rgba(14,22,52,.8)) drop-shadow(0 6px 26px rgba(14,22,52,.65))}
.pal text{fill:#fff}
.pal .s{font-family:"CartelSerif";font-size:76px}
.pal .g{font-family:"Cartel";font-size:184px}
.pal.osc{filter:drop-shadow(0 0 5px rgba(255,255,255,.95)) drop-shadow(0 0 16px rgba(255,255,255,.8)) drop-shadow(0 8px 18px rgba(14,22,52,.25))}
.pal.osc text{fill:#092a60}
#grupo{position:absolute;inset:0;transform-origin:540px 520px}
#marco{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:0 0}
#persona{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover}
.ico{position:absolute;left:0;top:0;opacity:0;filter:drop-shadow(0 0 4px rgba(255,255,255,.95)) drop-shadow(0 0 26px rgba(0,110,255,.95)) drop-shadow(0 20px 22px rgba(3,16,79,.55))}
#marcoluz{position:absolute;inset:0;z-index:3;pointer-events:none;box-shadow:inset 0 0 80px 4px rgba(45,185,255,.62),inset 0 0 180px 18px rgba(20,130,240,.40),inset 0 0 340px 40px rgba(10,80,200,.20)}
#logoC{position:absolute;left:650px;top:96px;width:390px;z-index:6;filter:drop-shadow(0 0 8px rgba(255,255,255,.95)) drop-shadow(0 0 22px rgba(255,255,255,.8))}
#flash{position:absolute;inset:0;background:#fff;opacity:0;z-index:7}
#fin{position:absolute;inset:0;z-index:8;opacity:0;background:radial-gradient(circle at 50% 42%,#1f3a6b,#092a60 62%)}
#fin img{position:absolute} #f1{left:220px;top:360px;width:640px} #f2{left:330px;top:1540px;width:420px}
#fin p{position:absolute;left:0;width:1080px;text-align:center;font-weight:800;font-size:62px;line-height:1.3;color:#fff;top:1110px}
#fin p#web{top:1340px;font-size:44px;font-weight:700}
#fin b{color:#4dc4d3;font-weight:900}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="%%D%%" data-width="1080" data-height="1920">
  <div id="camara">
    <div id="fondoZ"><video id="fondo" class="clip" src="assets/fondo.mp4" data-start="0" data-duration="%%CORTE%%" data-track-index="0" muted playsinline></video></div>
    <div id="cortes"><img id="c0" src="assets/cortes/c0.jpg" alt=""><img id="c1" src="assets/cortes/c1.jpg" alt=""><img id="c2" src="assets/cortes/c2.jpg" alt=""><img id="c3" src="assets/cortes/c3.jpg" alt=""></div>
    %%PALABRAS%%
    <div id="grupo">%%ICONOS%%
    </div>
  </div>
  <img id="logoC" src="assets/marca/ciip-horizontal-color.png" alt="CIIP LATAM">
  <div id="marcoluz"></div>
  <div id="flash"></div>
  <div id="fin">
    <img id="f1" src="assets/marca/ciip-vertical-cian-blanco.png" alt="CIIP LATAM">
    <p>Gasta también en<br><b>aprender algo nuevo</b></p>
    <p id="web">Conoce más en <b>cgbacademy.com</b></p>
    <img id="f2" src="assets/marca/cgb-horizontal-blanco.png" alt="CGB Academy">
  </div>
  <audio id="mezcla" class="clip" src="assets/mezcla.wav" data-start="0" data-duration="%%D%%" data-track-index="3" data-volume="1"></audio>
</div>
<script>
(function(){
var X=%%DATOS%%, $=function(id){return document.getElementById(id)};
var lim=function(v){return Math.max(0,Math.min(1,v))}, paso=function(t,a,d){return lim((t-a)/d)};
var sale=function(k){return 1-Math.pow(1-k,3)}, rebote=function(k){var c=2.2;return 1+(c+1)*Math.pow(k-1,3)+c*Math.pow(k-1,2)};
var CUTS=[12.7,18.63,26.63,38.93];
// planos: [desde, escala inicial, escala final, x, y]
var PL=[[0,1.0,1.07,0,0],[3.57,1.1,1.13,0,0],[5.22,1.02,1.06,0,0],[7.2,1.09,1.12,0,0],[8.8,1.0,1.08,0,0],[11.47,1.1,1.18,0,0],
 [12.7,1.0,1.06,0,0],[15.26,1.1,1.13,0,0],[17.02,1.02,1.06,0,0],[18.63,1.0,1.08,0,0],[22.05,1.12,1.18,0,0],[23.34,1.02,1.07,0,0],
 [26.63,1.0,1.05,0,0],[29.34,1.08,1.11,0,0],[30.3,1.0,1.04,0,0],[32.14,1.1,1.14,0,0],[36.14,1.14,1.2,0,0],[37.34,1.0,1.05,0,0],[38.93,1.0,1.03,0,0]];
function dibuja(t){
  var i=0; while(i<PL.length-1&&t>=PL[i+1][0]) i++;
  var suave=function(k){return k*k*(3-2*k)};
  var p=PL[i], fin=i<PL.length-1?PL[i+1][0]:X.CORTE, k=paso(t,p[0],fin-p[0]);
  var esc=function(q){return 1+(q-1)*0.7}, zp=esc(p[1]+(p[2]-p[1])*k);
  var corte=CUTS.indexOf(p[0])>=0;
  // dentro de la misma toma, el cambio de encuadre se desliza en vez de saltar
  if(i&&!corte) zp=esc(PL[i-1][2])+(zp-esc(PL[i-1][2]))*suave(paso(t,p[0],0.6));
  if(corte) zp+=0.035*(1-sale(paso(t,p[0],0.8)));
  $("grupo").style.transform="scale("+zp+")"; $("fondoZ").style.transform="scale("+zp+")";
  CUTS.forEach(function(c,n){
    var el=$("c"+n), d=t-c, j=0; while(j<PL.length-1&&c-0.01>=PL[j+1][0]) j++;
    if(d<0||d>=0.5){el.style.opacity=0;return}
    el.style.opacity=1-suave(d/0.5);
    el.style.transform="scale("+(esc(PL[j][2])+0.03*suave(d/0.5))+")";
    el.style.filter=n===0?"saturate(0) contrast(1.12)":"none";
  });
  $("marcoluz").style.opacity=(0.5+0.06*Math.sin(t*1.8))*(1-paso(t,X.CORTE,0.2));
  var gris=paso(t,11.5,0.3)*(t<12.7?1:0);
  $("fondoZ").style.filter="saturate("+(1-gris)+") contrast("+(1+0.12*gris)+")";
  X.P.forEach(function(w,n){
    var el=$("p"+n), on=t>=w[0]&&t<w[1]; if(!on){el.style.opacity=0;return}
    var e=t-w[0], ent=n===0?1:paso(e,0,0.3), out=paso(t,w[1]-0.1,0.1);
    el.style.opacity=Math.min(1,ent*2.5)*(1-out);
    el.style.transform="translateY("+((1-sale(ent))*90)+"px) scale("+((n===0?1:0.82+0.18*rebote(ent))*(1+0.025*e/(w[1]-w[0]))+0.12*out)+")";
  });
  X.I.forEach(function(c,n){
    var el=$("i"+n), on=t>=c[0]&&t<c[1]; if(!on){el.style.opacity=0;return}
    var e=t-c[0], ent=rebote(paso(e,0,0.38)), out=paso(t,c[1]-0.16,0.16), tam=c[5], lado=c[3]<540?-1:1;
    var cx=c[3]+lado*(1-sale(paso(e,0,0.3)))*330+lado*out*260, cy=c[4]+Math.sin(t*2.6+n)*16, f=Math.floor((e*20+n*7)%48);
    el.style.opacity=Math.min(1,e*9)*(1-out);
    el.style.transform="translate("+(cx-tam/2)+"px,"+(cy-tam/2)+"px) rotate("+(lado*(1-ent)*35)+"deg) scale("+((0.3+0.7*ent)*(1+0.05*Math.sin(t*5+n)))+")";
    el.style.backgroundPosition=(-(f%8)*tam)+"px "+(-Math.floor(f/8)*tam)+"px";
  });
  $("logoC").style.opacity=1-paso(t,X.CORTE-0.1,0.3);
  var fk=paso(t,X.CORTE-0.1,0.55); fk=fk*fk*(3-2*fk); $("fin").style.opacity=fk;
  $("f1").style.transform="scale("+(0.8+0.2*rebote(paso(t,X.CORTE,0.55))+0.03*paso(t,X.CORTE,2.4))+")";
  document.querySelector("#fin p").style.transform="translateY("+((1-sale(paso(t,X.CORTE+0.35,0.4)))*60)+"px)";
  document.querySelector("#fin p").style.opacity=paso(t,X.CORTE+0.35,0.3);
  $("web").style.transform="none"; $("web").style.opacity=paso(t,X.CORTE+0.6,0.3);
  $("f2").style.opacity=paso(t,X.CORTE+0.7,0.3);
}
var tl=gsap.timeline({paused:true}), o={t:0};
tl.to(o,{t:X.D,duration:X.D,ease:"none",onUpdate:function(){dibuja(o.t)}});
window.__timelines=window.__timelines||{}; window.__timelines["main"]=tl; dibuja(0);
})();
</script>
</body>
</html>
