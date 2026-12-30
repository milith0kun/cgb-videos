<!doctype html>
<html lang="es" data-resolution="portrait">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face { font-family:"Montserrat"; src:url("assets/fonts/Montserrat-Variable.ttf") format("truetype"); font-weight:100 900; }
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#1a213f}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:"Montserrat",sans-serif}
@font-face { font-family:"Cartel"; src:url("assets/fonts/impact.ttf") format("truetype"); }
@font-face { font-family:"CartelSerif"; src:url("assets/fonts/georgia.ttf") format("truetype"); }
#camara{position:absolute;inset:0;transform-origin:540px 700px;will-change:transform}
#fondoZ{position:absolute;inset:0;transform-origin:540px 520px}
#fondo{position:absolute;left:0;top:0;width:1080px;height:1920px}
.pal{z-index:5;position:absolute;left:0;top:0;opacity:0;transform-origin:540px 1500px;filter:drop-shadow(0 0 3px rgba(26,33,63,.95)) drop-shadow(0 0 12px rgba(26,33,63,.8)) drop-shadow(0 6px 26px rgba(26,33,63,.65))}
.pal text{fill:#fff}
.pal.marca .g{fill:#4dc4d3}
.pal .s{font-family:"CartelSerif";font-size:76px}
.pal .g{font-family:"Cartel";font-size:184px}
.pal.osc{filter:drop-shadow(0 0 5px rgba(255,255,255,.95)) drop-shadow(0 0 16px rgba(255,255,255,.8)) drop-shadow(0 8px 18px rgba(26,33,63,.25))}
.pal.osc text{fill:#1a213f}
#grupo{position:absolute;inset:0;transform-origin:540px 520px}
#marco{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:0 0}
#persona{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover}
.ico{position:absolute;left:0;top:0;opacity:0;filter:drop-shadow(0 22px 24px rgba(10,14,35,.45))}
#marcoluz{position:absolute;inset:0;z-index:3;pointer-events:none;box-shadow:inset 0 0 80px 4px rgba(77,196,211,.72),inset 0 0 180px 18px rgba(20,98,135,.52),inset 0 0 340px 40px rgba(26,33,63,.30)}
#logo{position:absolute;left:750px;top:140px;width:284px;z-index:6}
#logo{filter:drop-shadow(0 3px 10px rgba(6,10,28,.55))}
#logoC{position:absolute;left:750px;top:140px;width:284px;z-index:6;filter:drop-shadow(0 0 10px rgba(255,255,255,.9))}
#flash{position:absolute;inset:0;background:#fff;opacity:0;z-index:7}
#fin{position:absolute;inset:0;z-index:8;opacity:0;background:radial-gradient(circle at 50% 42%,#1f3a6b,#1a213f 62%)}
#fin img{position:absolute} #f1{left:130px;top:620px;width:820px} #f2{left:350px;top:1500px;width:380px}
#fin p{position:absolute;left:0;width:1080px;text-align:center;font-weight:800;font-size:62px;line-height:1.3;color:#fff;top:1120px}
#fin p#web{top:1340px;font-size:44px;font-weight:700}
#fin b{color:#4dc4d3;font-weight:900}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="%%D%%" data-width="1080" data-height="1920">
  <div id="camara">
    <div id="fondoZ"><video id="fondo" class="clip" src="assets/fondo.mp4" data-start="0" data-duration="%%CORTE%%" data-track-index="0" muted playsinline></video></div>
    %%PALABRAS%%
    <div id="grupo">%%ICONOS%%
    </div>
  </div>
  <img id="logo" src="assets/marca/geomina-horizontal-blanco-cian.png" alt="GEOMINA LATAM">
  <img id="logoC" src="assets/marca/geomina-horizontal-color.png" alt="GEOMINA LATAM">
  <div id="marcoluz"></div>
  <div id="flash"></div>
  <div id="fin">
    <img id="f1" src="assets/marca/geomina-horizontal-blanco-cian.png" alt="GEOMINA LATAM">
    <p>Hasta la IA necesita<br><b>ingeniería minera</b></p>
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
var cam=$("camara"), x0=0;
// planos: [desde, escala inicial, escala final, x, y]
var PL=[[0,1.0,1.07,0,0],[1.68,1.13,1.15,0,0],[2.24,1.02,1.06,0,0],[3.5,1.06,1.14,0,0],[5.47,1.0,1.08,0,0],[7.84,1.12,1.16,-20,0],
 [9.76,1.02,1.05,30,0],[10.72,1.12,1.14,-30,0],[11.68,1.03,1.08,0,0],[13.2,1.0,1.1,0,0],[14.4,1.12,1.2,0,0],[17.4,1.0,1.06,0,0],
 [18.46,1.12,1.06,0,0],[19.45,1.02,1.08,0,0],[22.24,1.12,1.16,0,0],[24.48,1.0,1.05,0,0],[26.64,1.1,1.14,0,0],[30.0,1.0,1.04,0,0],
 [32.44,1.05,1.3,0,0],[35.32,1.0,1.08,0,0]];
function dibuja(t){
  var i=0; while(i<PL.length-1&&t>=PL[i+1][0]) i++;
  var p=PL[i], fin=i<PL.length-1?PL[i+1][0]:X.CORTE, k=paso(t,p[0],fin-p[0]);
  var zp=1+((p[1]+(p[2]-p[1])*k)-1)*0.7+(i?0.04*Math.exp(-(t-p[0])*14):0), s=1, x=0, y=0, rot=0, blur=0, flash=0;
  $("grupo").style.transform="scale("+zp+")"; $("fondoZ").style.transform="scale("+zp+")";
  X.C.forEach(function(c){
    var d=t-c[0], tipo=c[1]; if(Math.abs(d)>0.5) return;
    var q=d<0?Math.pow(lim(1+d/0.2),3):Math.pow(lim(1-d/0.28),3), lado=d<0?-1:1;
    if(tipo==="golpe"&&d>=0){s+=0.16*Math.exp(-d*9); x+=Math.sin(d*80)*14*Math.exp(-d*10)}
    if(tipo==="barridoX"){s+=0.34*q; x+=-lado*165*q; blur=Math.max(blur,26*q)}
    if(tipo==="barridoY"){s+=0.34*q; y-=150*q; blur=Math.max(blur,24*q)}
    if(tipo==="giro"){s+=0.5*q; rot+=lado*9*q; blur=Math.max(blur,14*q)}
    if(tipo==="zoom"){s+=(d<0?0.55:0.3)*q; blur=Math.max(blur,18*q); flash=Math.max(flash,0.35*Math.exp(-Math.abs(d)*16))}
  });
  if(t>=18.46&&t<19.3){var a=Math.exp(-(t-18.46)*6); x+=Math.sin(t*90)*22*a; y-=Math.abs(Math.cos(t*77))*18*a;}
  y-=560*s*Math.sin(Math.abs(rot)*Math.PI/180);
  $("marcoluz").style.opacity=(0.9+0.1*Math.sin(t*1.8))*(1-paso(t,X.CORTE,0.2));
  cam.style.transform="translate("+x+"px,"+y+"px) translateY(960px) rotate("+rot+"deg) translateY(-960px) scale("+s+")";
  var gris=t>=32.4&&t<35.32?paso(t,32.4,0.12):0;
  cam.style.filter="saturate("+(1-gris)+") contrast("+(1+0.12*gris)+") blur("+blur.toFixed(2)+"px)";
  $("flash").style.opacity=flash;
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
    el.style.transform="translate("+(cx-tam/2)+"px,"+(cy-tam/2)+"px) rotate("+(lado*(1-ent)*35)+"deg) scale("+(0.3+0.7*ent)+")";
    el.style.backgroundPosition=(-(f%8)*tam)+"px "+(-Math.floor(f/8)*tam)+"px";
  });
  var claro=t<5.47||t>=17.4, vis=1-paso(t,X.CORTE,0.1); $("logo").style.opacity=claro?0:vis; $("logoC").style.opacity=claro?vis:0;
  var fk=paso(t,X.CORTE,0.2); $("fin").style.opacity=fk;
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
