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
#fondoZ{position:absolute;inset:0;transform-origin:540px 640px}
#fondo{position:absolute;left:0;top:0;width:1080px;height:1920px}
#luces{position:absolute;inset:0;pointer-events:none}
#luces .tono{position:absolute;inset:0;background:
  radial-gradient(ellipse 560px 640px at 50% 34%, rgba(96,220,240,.42), rgba(96,220,240,0) 72%),
  linear-gradient(90deg,rgba(6,16,44,.55),rgba(6,16,44,0) 32%,rgba(6,16,44,0) 68%,rgba(6,16,44,.55)),
  linear-gradient(180deg,rgba(6,16,44,.35),rgba(6,16,44,0) 24%,rgba(6,16,44,0) 70%,rgba(6,12,34,.6))}
#luces .tubo{position:absolute;width:14px;border-radius:9px;background:#e6fdff;
  box-shadow:0 0 14px 5px rgba(120,235,255,.95),0 0 56px 22px rgba(30,190,240,.62),0 0 150px 60px rgba(10,120,220,.45)}
.pal{position:absolute;left:0;top:0;opacity:0;transform-origin:540px 300px;filter:drop-shadow(0 0 16px rgba(255,255,255,.55)) drop-shadow(0 0 48px rgba(190,244,255,.45)) drop-shadow(0 14px 26px rgba(6,10,28,.3))}
.pal.cobre{filter:drop-shadow(0 0 18px rgba(255,236,200,.8)) drop-shadow(0 0 56px rgba(255,190,110,.65))}
.pal text{fill:#fff}
.pal .s{font-family:"CartelSerif";font-size:78px}
.pal .g{font-family:"Cartel";font-size:264px}
#grupo{position:absolute;inset:0;transform-origin:540px 640px}
#marco{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:0 0}
#persona{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover}
.ico{position:absolute;left:0;top:0;opacity:0;filter:drop-shadow(0 22px 24px rgba(10,14,35,.45))}
#fx{position:absolute;left:0;top:0;z-index:4}
#pie{position:absolute;left:0;bottom:0;width:1080px;height:420px;z-index:5;background:linear-gradient(rgba(14,18,40,0),rgba(14,18,40,.8))}
#logo{position:absolute;left:750px;top:52px;width:284px;z-index:6;filter:drop-shadow(0 4px 12px rgba(6,10,28,.45))}
#flash{position:absolute;inset:0;background:#fff;opacity:0;z-index:7}
#fin{position:absolute;inset:0;z-index:8;opacity:0;background:radial-gradient(circle at 50% 42%,#1f3a6b,#1a213f 62%)}
#fin img{position:absolute} #f1{left:130px;top:620px;width:820px} #f2{left:350px;top:1500px;width:380px}
#fin p{position:absolute;left:0;width:1080px;text-align:center;font-weight:800;font-size:62px;line-height:1.3;color:#fff;top:1120px}
#fin b{color:#4dc4d3;font-weight:900}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="%%D%%" data-width="1080" data-height="1920">
  <div id="camara">
    <div id="fondoZ"><video id="fondo" class="clip" src="assets/fondo.mp4" data-start="0" data-duration="%%CORTE%%" data-track-index="0" muted playsinline></video></div>
    <div id="luces"><div class="tono"></div>
      <div class="tubo" id="l0" style="left:34px;top:330px;height:1000px"></div><div class="tubo" id="l1" style="left:128px;top:520px;height:520px"></div>
      <div class="tubo" id="l2" style="left:1032px;top:330px;height:1000px"></div><div class="tubo" id="l3" style="left:938px;top:520px;height:520px"></div>
    </div>
    %%PALABRAS%%
    <div id="grupo">%%ICONOS%%
      <div id="marco"><video id="persona" class="clip" src="assets/persona.webm" data-start="0" data-duration="%%CORTE%%" data-track-index="1" muted playsinline></video></div>
    </div>
  </div>
  <canvas id="fx" width="1080" height="1920"></canvas>
  <div id="pie"></div>
  <img id="logo" src="assets/marca/geomina-horizontal-blanco-cian.png" alt="GEOMINA LATAM">
  <div id="flash"></div>
  <div id="fin">
    <img id="f1" src="assets/marca/geomina-horizontal-blanco-cian.png" alt="GEOMINA LATAM">
    <p>Hasta la IA necesita<br><b>ingeniería minera</b></p>
    <img id="f2" src="assets/marca/cgb-horizontal-blanco.png" alt="CGB Academy">
  </div>
  <audio id="mezcla" class="clip" src="assets/mezcla.wav" data-start="0" data-duration="%%D%%" data-track-index="3" data-volume="1"></audio>
</div>
<script>
(function(){
var X=%%DATOS%%, $=function(id){return document.getElementById(id)};
var lim=function(v){return Math.max(0,Math.min(1,v))}, paso=function(t,a,d){return lim((t-a)/d)};
var sale=function(k){return 1-Math.pow(1-k,3)}, rebote=function(k){var c=2.2;return 1+(c+1)*Math.pow(k-1,3)+c*Math.pow(k-1,2)};
var cam=$("camara"), fx=$("fx").getContext("2d");
function azar(n){var x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)}
// planos: [desde, escala inicial, escala final, x, y]
var PL=[[0,1.0,1.07,0,0],[1.68,1.13,1.15,0,0],[2.24,1.02,1.06,0,0],[3.5,1.06,1.14,0,0],[5.47,1.0,1.08,0,0],[7.84,1.12,1.16,-20,0],
 [9.76,1.02,1.05,30,0],[10.72,1.12,1.14,-30,0],[11.68,1.03,1.08,0,0],[13.2,1.0,1.1,0,0],[14.4,1.12,1.2,0,0],[17.4,1.0,1.06,0,0],
 [18.46,1.12,1.06,0,0],[19.45,1.02,1.08,0,0],[22.24,1.12,1.16,0,0],[24.48,1.0,1.05,0,0],[26.64,1.1,1.14,0,0],[30.0,1.0,1.04,0,0],
 [32.44,1.05,1.3,0,0],[35.32,1.0,1.08,0,0]];
function estrella(x,y,r,a){if(a<=0||r<=0)return;fx.save();fx.translate(x,y);fx.globalAlpha=a;fx.fillStyle="#fff";fx.shadowColor="#bff6ff";fx.shadowBlur=24;fx.beginPath();
  for(var k=0;k<8;k++){var q=k%2?r*0.16:r,g=k*Math.PI/4;fx[k?"lineTo":"moveTo"](Math.cos(g)*q,Math.sin(g)*q)}fx.closePath();fx.fill();fx.restore()}
function dibuja(t){
  var i=0; while(i<PL.length-1&&t>=PL[i+1][0]) i++;
  var p=PL[i], fin=i<PL.length-1?PL[i+1][0]:X.CORTE, k=paso(t,p[0],fin-p[0]);
  var zp=1+((p[1]+(p[2]-p[1])*k)-1)*0.7+(i?0.04*Math.exp(-(t-p[0])*14):0), s=1, x=0, y=0, rot=0, blur=0, flash=0;
  $("marco").style.transform="translateY(200px)";
  $("grupo").style.transform="scale("+zp+")"; $("fondoZ").style.transform="scale("+zp+")";
  // luces: respiran y laten en cada cambio de plano
  var lat=X.C.reduce(function(v,c){var d=t-c[0]; return d>=0?Math.max(v,Math.exp(-d*5)):v},0);
  for(var l=0;l<4;l++){var el=$("l"+l); el.style.opacity=Math.min(1,0.72+0.14*Math.sin(t*2.1+l*1.9)+0.3*lat)*(l%2?0.75:1); el.style.transform="scaleY("+(1+0.05*lat)+")"}
  X.C.forEach(function(c){
    var d=t-c[0], tipo=c[1]; if(Math.abs(d)>0.5) return;
    var q=d<0?Math.pow(lim(1+d/0.2),3):Math.pow(lim(1-d/0.28),3), lado=d<0?-1:1;
    if(tipo==="golpe"&&d>=0){s+=0.16*Math.exp(-d*9); flash=Math.max(flash,0.22*Math.exp(-d*24)); x+=Math.sin(d*80)*14*Math.exp(-d*10)}
    if(tipo==="barridoX"){s+=0.34*q; x+=-lado*165*q; blur=Math.max(blur,26*q)}
    if(tipo==="barridoY"){s+=0.34*q; y-=150*q; blur=Math.max(blur,24*q)}
    if(tipo==="giro"){s+=0.5*q; rot+=lado*9*q; blur=Math.max(blur,14*q)}
    if(tipo==="zoom"){s+=(d<0?0.55:0.3)*q; blur=Math.max(blur,18*q); flash=Math.max(flash,0.85*Math.exp(-Math.abs(d)*16))}
  });
  if(t>=18.46&&t<19.3){var a=Math.exp(-(t-18.46)*6); x+=Math.sin(t*90)*22*a; y-=Math.abs(Math.cos(t*77))*18*a; flash=Math.max(flash,0.3*Math.exp(-(t-18.46)*18))}
  y-=560*s*Math.sin(Math.abs(rot)*Math.PI/180);
  cam.style.transform="translate("+x+"px,"+y+"px) translateY(960px) rotate("+rot+"deg) translateY(-960px) scale("+s+")";
  var gris=t>=32.4&&t<35.32?paso(t,32.4,0.12):0;
  cam.style.filter="saturate("+(1.04-1.04*gris)+") contrast("+(1.04+0.14*gris)+") blur("+blur.toFixed(2)+"px)";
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
  fx.clearRect(0,0,1080,1920);
  // anillo y esquirlas de cobre en la revelación
  var e=t-18.46;
  if(e>=0&&e<1.4){
    var r=1200*sale(lim(e/0.6)); fx.strokeStyle="#f09a5c"; fx.lineWidth=40*(1-lim(e/0.6))+1; fx.globalAlpha=1-lim(e/0.6);
    fx.beginPath(); fx.arc(540,230,r,0,6.283); fx.stroke();
    for(var j=0;j<90;j++){var g=azar(j)*6.283, v=500+900*azar(j+100), px=540+Math.cos(g)*v*e, py=330+Math.sin(g)*v*e+700*e*e;
      if(py<330&&Math.abs(px-540)<200) continue;
      fx.globalAlpha=1-lim(e/1.4); fx.fillStyle=j%3?"#e8955a":"#ffd2ae"; fx.save(); fx.translate(px,py); fx.rotate(g+e*8); fx.fillRect(-14,-5,28*azar(j+7)+8,10); fx.restore()}
  }
  // polvo de cobre mientras se habla de recursos
  if(t>18.9&&t<26.6){fx.fillStyle="#f0a872"; for(var j=0;j<34;j++){var py=1500-((t*(60+90*azar(j))+azar(j+3)*1500)%1500), px=(j%2?30:830)+azar(j+9)*220; fx.globalAlpha=0.55*lim((t-18.9)*2)*lim((26.6-t)*2); fx.beginPath(); fx.arc(px,py,3+5*azar(j+5),0,6.283); fx.fill()}}
  // líneas de velocidad en los cambios
  X.C.forEach(function(c){var d=t-c[0]; if(d<-0.08||d>0.18) return; fx.fillStyle="#fff";
    for(var j=0;j<22;j++){var yy=azar(j+c[0])*1920, xx=((azar(j+2*c[0])*1600+d*5200)%1600)-300; fx.globalAlpha=0.55*(1-Math.abs(d-0.05)/0.13); if(fx.globalAlpha>0&&d<0.18) fx.fillRect(xx,yy,180+260*azar(j),3)}});
  // confeti en la despedida
  var f=t-35.32; if(f>=0&&t<38.6){for(var j=0;j<70;j++){var px=azar(j)*1080+Math.sin(f*3+j)*30, py=-80-azar(j+1)*700+f*(520+260*azar(j+2)); fx.globalAlpha=1; fx.fillStyle=["#4dc4d3","#f09a5c","#ffffff","#146287"][j%4]; fx.save(); fx.translate(px,py); fx.rotate(f*5+j); fx.fillRect(-9,-5,18,10+4*Math.sin(f*9+j)); fx.restore()}}
  fx.globalAlpha=1;
  X.C.forEach(function(c,n){var d=t-c[0]; if(d<-0.12||d>0.7) return;
    for(var j=0;j<16;j++){var ini=-0.12+azar(n*31+j)*0.35, k=(d-ini)/0.34; if(k<=0||k>=1) continue;
      estrella(60+azar(n*17+j)*960, 160+azar(n*13+j+5)*1250, (20+44*azar(j+n))*Math.sin(Math.PI*k), Math.sin(Math.PI*k))}});
  X.P.forEach(function(w,n){var d=t-w[0]; if(d<0||d>0.6||t>=X.CORTE) return;
    for(var j=0;j<5;j++){var k=(d-j*0.06)/0.36; if(k<=0||k>=1) continue; estrella(90+azar(n*7+j)*900, 300+azar(n*11+j)*380, 34*Math.sin(Math.PI*k), Math.sin(Math.PI*k))}});
  fx.globalAlpha=1;
  $("logo").style.opacity=1-paso(t,X.CORTE,0.1);
  var fk=paso(t,X.CORTE,0.2); $("fin").style.opacity=fk;
  $("f1").style.transform="scale("+(0.8+0.2*rebote(paso(t,X.CORTE,0.55))+0.03*paso(t,X.CORTE,2.4))+")";
  document.querySelector("#fin p").style.transform="translateY("+((1-sale(paso(t,X.CORTE+0.35,0.4)))*60)+"px)";
  document.querySelector("#fin p").style.opacity=paso(t,X.CORTE+0.35,0.3);
  $("f2").style.opacity=paso(t,X.CORTE+0.7,0.3);
}
var tl=gsap.timeline({paused:true}), o={t:0};
tl.to(o,{t:X.D,duration:X.D,ease:"none",onUpdate:function(){dibuja(o.t)}});
window.__timelines=window.__timelines||{}; window.__timelines["main"]=tl; dibuja(0);
})();
</script>
</body>
</html>
