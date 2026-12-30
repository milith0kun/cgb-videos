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
#base{position:absolute;left:0;top:0;width:1080px;height:1920px}
#velo{position:absolute;left:0;top:1180px;width:1080px;height:740px;z-index:2;background:linear-gradient(rgba(26,33,63,0),rgba(26,33,63,.52) 48%,rgba(26,33,63,.62) 68%,rgba(26,33,63,.30))}
#halo{position:absolute;inset:0;z-index:3;box-shadow:inset 0 0 70px 2px rgba(77,196,211,.42),inset 0 0 190px 14px rgba(20,98,135,.30)}
.pal{position:absolute;left:0;top:1420px;width:1080px;z-index:5;opacity:0;text-align:center;color:#fff;display:flex;flex-direction:column;align-items:center;transform-origin:540px 110px}
.pal .s{font-weight:600;font-size:42px;letter-spacing:.06em;line-height:1.3;white-space:nowrap;
  text-shadow:0 0 2px rgba(26,33,63,.9),0 2px 8px rgba(26,33,63,.95),0 0 14px rgba(255,255,255,.55),0 0 30px rgba(77,196,211,.9)}
.pal .g{font-weight:800;font-size:96px;letter-spacing:.02em;line-height:1.15;text-transform:uppercase;white-space:nowrap;
  text-shadow:0 0 2px #fff,0 0 12px rgba(255,255,255,.65),0 0 28px rgba(77,196,211,.95),0 0 60px rgba(77,196,211,.75),0 5px 18px rgba(26,33,63,.9)}
.pal.marca .g{color:#c9f4f8}
.logo{position:absolute;left:752px;top:150px;width:276px;z-index:6}
#logoB{filter:drop-shadow(0 0 2px rgba(26,33,63,.8)) drop-shadow(0 0 16px rgba(26,33,63,.75))}
#logoC{filter:drop-shadow(0 0 3px rgba(255,255,255,.95)) drop-shadow(0 0 16px rgba(255,255,255,.85))}
#credito{position:absolute;left:44px;top:1780px;z-index:6;font-size:28px;font-weight:600;color:#fff;text-shadow:0 1px 6px #1a213f,0 0 10px #1a213f;opacity:0}
#fin{position:absolute;inset:0;z-index:8;opacity:0;background:radial-gradient(circle at 50% 42%,#1f3a6b,#1a213f 62%)}
#fin img{position:absolute} #f1{left:170px;top:640px;width:740px} #f2{left:370px;top:1470px;width:340px}
#fin p{position:absolute;left:0;width:1080px;text-align:center;color:#fff}
#frase{top:1110px;font-weight:700;font-size:54px;line-height:1.35;text-shadow:0 0 18px rgba(77,196,211,.75),0 0 44px rgba(77,196,211,.45)}
#frase b{color:#c9f4f8;font-weight:800}
#web{top:1320px;font-size:40px;font-weight:600}
#web b{color:#4dc4d3}
#fuente{top:1760px;font-size:28px;font-weight:600;opacity:.82}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="%%D%%" data-width="1080" data-height="1920">
  <video id="base" class="clip" src="assets/base.mp4" data-start="0" data-duration="%%CORTE%%" data-track-index="0" muted playsinline></video>
  <div id="velo"></div>
  <div id="halo"></div>
  %%PALABRAS%%
  <img id="logoB" class="logo" src="assets/marca/geomina-horizontal-blanco-cian.png" alt="GEOMINA LATAM">
  <img id="logoC" class="logo" src="assets/marca/geomina-horizontal-color.png" alt="GEOMINA LATAM">
  <div id="credito">Foto: Вадим Смальков · CC BY-SA 4.0</div>
  <div id="fin">
    <img id="f1" src="assets/marca/geomina-horizontal-blanco-cian.png" alt="GEOMINA LATAM">
    <p id="frase">Hasta la IA necesita<br><b>ingeniería minera</b></p>
    <p id="web">Conoce más en <b>cgbacademy.com</b></p>
    <img id="f2" src="assets/marca/cgb-horizontal-blanco.png" alt="CGB Academy">
    <p id="fuente">Foto de cátodos: Вадим Смальков · CC BY-SA 4.0</p>
  </div>
  <audio id="mezcla" class="clip" src="assets/mezcla.wav" data-start="0" data-duration="%%D%%" data-track-index="3" data-volume="1"></audio>
</div>
<script>
(function(){
var X=%%DATOS%%, $=function(id){return document.getElementById(id)};
var lim=function(v){return Math.max(0,Math.min(1,v))}, paso=function(t,a,d){return lim((t-a)/d)};
var sale=function(k){return 1-Math.pow(1-k,3)};
function dibuja(t){
  X.P.forEach(function(w,n){
    var el=$("p"+n), on=t>=w[0]&&t<w[1];
    if(!on){el.style.opacity=0;el.style.visibility="hidden";return}
    el.style.visibility="visible";
    var e=t-w[0], ent=n===0?1:sale(paso(e,0,0.32)), out=paso(t,w[1]-0.12,0.12);
    el.style.opacity=ent*(1-out);
    el.style.transform="translateY("+((1-ent)*34)+"px) scale("+(0.97+0.05*e/(w[1]-w[0]))+")";
    var b=(1-ent)*16+out*10;
    el.style.filter=b>0.2?"blur("+b.toFixed(1)+"px)":"none";
    el.lastChild.style.letterSpacing=(0.02+0.12*(1-ent))+"em";
  });
  var claro=0; for(var i=0;i<X.L.length;i++){if(t>=X.L[i][0])claro=X.L[i][1]}
  var vis=1-paso(t,X.CORTE,0.15);
  $("logoB").style.opacity=claro?0:vis; $("logoC").style.opacity=claro?vis:0;
  $("credito").style.opacity=(t>=18.45&&t<19.45)?0.9:0;
  $("halo").style.opacity=(0.88+0.12*Math.sin(t*1.7))*vis;
  $("velo").style.opacity=vis;
  var fk=paso(t,X.CORTE-0.1,0.3); $("fin").style.opacity=fk; $("fin").style.visibility=fk>0?"visible":"hidden";
  $("f1").style.transform="scale("+(0.9+0.1*sale(paso(t,X.CORTE,0.7))+0.03*paso(t,X.CORTE,2.7))+")";
  $("frase").style.opacity=paso(t,X.CORTE+0.3,0.35);
  $("frase").style.filter="blur("+((1-paso(t,X.CORTE+0.3,0.45))*12).toFixed(1)+"px)";
  $("web").style.opacity=paso(t,X.CORTE+0.45,0.25);
  $("f2").style.opacity=paso(t,X.CORTE+0.8,0.3);
}
var tl=gsap.timeline({paused:true}), o={t:0};
tl.to(o,{t:X.D,duration:X.D,ease:"none",onUpdate:function(){dibuja(o.t)}});
window.__timelines=window.__timelines||{}; window.__timelines["main"]=tl; dibuja(0);
})();
</script>
</body>
</html>
