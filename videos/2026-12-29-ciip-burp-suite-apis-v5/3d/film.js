// v5 · Taller de Auditoría Web y APIs: estilo tecnológico (HUD, circuitos, rejilla en perspectiva, capas 3D).
// Zonas fijas en 1080×1920: logo 90–250 · título 300–630 · ilustración 690–1480 · subtítulos 1560–1700.
import {PAL,DUR} from './tiempos.js'
const W=1080,H=1920,PI=Math.PI,TAU=PI*2
const limpia=s=>s.toLowerCase().normalize('NFD').replace(/[^a-z0-9]/g,'')
const pal=(s,n=0)=>PAL.filter(p=>limpia(p.text)===s)[n].start
for(const p of['900 80px','800 60px','600 40px'])await document.fonts.load(p+' Montserrat')
const img=s=>new Promise((r,e)=>{const i=new Image();i.onload=()=>r(i);i.onerror=()=>e(Error('falta '+s));i.src=s})
const [iLogo,iDoc,iBurp,iUI]=await Promise.all(['marca/logo-claro.png','docente-recorte.png','burp-3d.png','burp-ui.png'].map(f=>img('../assets/'+f)))
const cv=document.createElement('canvas');cv.width=W;cv.height=H;const x=cv.getContext('2d')
const CIAN='#4DC4D3',AZUL='#2F8CFF',BLANCO='#F9FAFB',NAVY='#092A60',ROJO='#FF5468',AMBAR='#FFC247',VERDE='#3DE0A0'
// ---------- utilidades
const cl=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),lin=(a,b,t)=>cl((t-a)/(b-a)),lerp=(a,b,u)=>a+(b-a)*u
const eo=u=>1-(1-cl(u))**3,io=u=>{u=cl(u);return u*u*(3-2*u)},back=u=>{u=cl(u)-1;return u*u*(2.6*u+1.6)+1}
const az=n=>{const s=Math.sin(n*127.1)*43758.5453;return s-Math.floor(s)}
const rgba=(h,a)=>`rgba(${parseInt(h.slice(1,3),16)},${parseInt(h.slice(3,5),16)},${parseInt(h.slice(5,7),16)},${a})`
const tx=(s,X,Y,px,c,{al='center',p=900,max=960,sp=0,glow=0}={})=>{x.save();x.font=`${p} ${px}px Montserrat`;x.letterSpacing=sp+'px';x.textAlign=al;x.textBaseline='middle';x.fillStyle=c;if(glow){x.shadowColor=c;x.shadowBlur=glow}x.fillText(s,X,Y,max);x.restore()}
const linea=(pts,c,g=3,glow=0)=>{x.save();x.strokeStyle=c;x.lineWidth=g;x.lineCap=x.lineJoin='round';if(glow){x.shadowColor=c;x.shadowBlur=glow}x.beginPath();pts.forEach((p,i)=>x[i?'lineTo':'moveTo'](p[0],p[1]));x.stroke();x.restore()}
const punto=(X,Y,r,c,glow=0)=>{x.save();x.fillStyle=c;if(glow){x.shadowColor=c;x.shadowBlur=glow}x.beginPath();x.arc(X,Y,r,0,TAU);x.fill();x.restore()}
const aro=(X,Y,r,c,g=3,a0=0,a1=TAU,glow=0)=>{x.save();x.strokeStyle=c;x.lineWidth=g;if(glow){x.shadowColor=c;x.shadowBlur=glow}x.beginPath();x.arc(X,Y,r,a0,a1);x.stroke();x.restore()}
const caja=(X,Y,w,h,r,relleno,borde,g=2,glow=0)=>{x.save();x.beginPath();x.roundRect(X-w/2,Y-h/2,w,h,r);if(relleno){x.fillStyle=relleno;x.fill()}if(borde){x.strokeStyle=borde;x.lineWidth=g;if(glow){x.shadowColor=borde;x.shadowBlur=glow}x.stroke()}x.restore()}
const esquinas=(X,Y,w,h,c,L=34,g=5)=>{for(const[i,j]of[[-1,-1],[1,-1],[1,1],[-1,1]]){const a=X+i*w/2,b=Y+j*h/2;linea([[a-i*L,b],[a,b],[a,b-j*L]],c,g,12)}}
// entrada: escala + opacidad + subida
const en=(t,a,X,Y,f,{d=.45,dy=50,s0=.82}={})=>{if(t<a)return;const u=lin(a,a+d,t),k=lerp(s0,1,back(u));x.save();x.globalAlpha*=eo(u*1.6);x.translate(X,Y+(1-eo(u))*dy);x.scale(k,k);f();x.restore()}
// título que se revela con un barrido de escaneo
const titulo=(t,a,s,Y,px,c,max=940)=>{if(t<a)return;x.font=`900 ${px}px Montserrat`;const w=Math.min(max,x.measureText(s).width),u=eo(lin(a,a+.45,t)),x0=W/2-w/2
  x.save();x.beginPath();x.rect(x0-30,Y-px,(w+60)*u,px*2);x.clip();tx(s,W/2,Y+(1-u)*14,px,c,{max,glow:c===BLANCO?0:22});x.restore()
  if(u<1){const xx=x0-30+(w+60)*u;linea([[xx,Y-px*.62],[xx,Y+px*.62]],CIAN,7,24)}}
const antetitulo=(t,a,s,Y,c=CIAN)=>{if(t<a)return;const u=eo(lin(a,a+.4,t));x.save();x.globalAlpha*=u;x.font='700 36px Montserrat';x.letterSpacing='7px';const w=x.measureText(s).width;x.restore()
  x.save();x.globalAlpha*=u;tx(s,W/2+3,Y,36,c,{p:700,sp:7});linea([[W/2-w/2-26-70*u,Y],[W/2-w/2-26,Y]],c,4,10);linea([[W/2+w/2+26,Y],[W/2+w/2+26+70*u,Y]],c,4,10);x.restore()}
// ---------- fondo tecnológico
const vid=async t=>img('../assets/bg/f'+String(Math.min(960,Math.floor(t*24+1e-3)+1)).padStart(4,'0')+'.jpg')
const circuitos=[...Array(16)].map((_,i)=>{const iz=i%2==0,y=130+Math.floor(i/2)*232+az(i)*70,x0=iz?-10:W+10,d=iz?1:-1,a=40+az(i+3)*90,b=30+az(i+5)*80,s=az(i+7)<.5?-1:1;return[[x0,y],[x0+d*a,y],[x0+d*(a+b),y+s*b],[x0+d*(a+b+30+az(i+9)*60),y+s*b]]})
const enRuta=(p,u)=>{const L=p.slice(1).map((q,i)=>Math.hypot(q[0]-p[i][0],q[1]-p[i][1]));let d=u*L.reduce((a,b)=>a+b,0);for(let i=0;i<L.length;i++){if(d<=L[i])return[lerp(p[i][0],p[i+1][0],d/L[i]),lerp(p[i][1],p[i+1][1],d/L[i])];d-=L[i]}return p.at(-1)}
const nodos=[...Array(34)].map((_,i)=>({x:az(i)*W,y:az(i+40)*H,vx:(az(i+80)-.5)*26,vy:(az(i+120)-.5)*20}))
function fondo(t,v,tono,acento){
  x.drawImage(v,0,0,W,H)
  let g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,rgba('#020B1F',.93));g.addColorStop(.45,rgba(tono,.74));g.addColorStop(.8,rgba('#03102B',.86));g.addColorStop(1,rgba('#020817',.95));x.fillStyle=g;x.fillRect(0,0,W,H)
  g=x.createRadialGradient(W/2,1060,40,W/2,1060,760);g.addColorStop(0,rgba(acento,.30));g.addColorStop(1,rgba(acento,0));x.fillStyle=g;x.fillRect(0,0,W,H)
  // columnas de código muy tenues
  x.save();x.font='600 22px Consolas';x.textAlign='left';for(let c=0;c<6;c++){const X=[18,96,174,852,930,1008][c],off=(t*(40+c*11))%34;for(let r=0;r<58;r++){const k=Math.floor(t*(40+c*11)/34);x.fillStyle=rgba(CIAN,.05+.09*az((r-k)*7+c));x.fillText(['GET /api','200 OK','{ id }','0x7F3A','POST','token','JWT','401','/v1/user','SSL'][Math.floor(az((r-k)+c*31)*10)],X,r*34+off)}}x.restore()
  // circuitos con pulsos
  circuitos.forEach((p,i)=>{linea(p,rgba(acento,.30),3);punto(p.at(-1)[0],p.at(-1)[1],7,rgba(acento,.6));const u=(t*.55+az(i+2))%1;const q=enRuta(p,u);punto(q[0],q[1],5,acento,16)})
  // red de nodos
  const P=nodos.map(n=>[(n.x+n.vx*t+W*9)%W,(n.y+n.vy*t+H*9)%H]);for(let i=0;i<P.length;i++){punto(P[i][0],P[i][1],3,rgba(BLANCO,.35));for(let j=i+1;j<P.length;j++){const d=Math.hypot(P[i][0]-P[j][0],P[i][1]-P[j][1]);if(d<190)linea([P[i],P[j]],rgba(acento,.20*(1-d/190)),1.5)}}
  // suelo en perspectiva
  const hy=1470;x.save();x.beginPath();x.rect(0,hy,W,H-hy);x.clip();for(let i=-12;i<=12;i++)linea([[W/2+i*30,hy],[W/2+i*230,H]],rgba(acento,.26),2);for(let i=0;i<9;i++){const u=((i+t*.9)%9)/9,y=hy+(H-hy)*u*u;linea([[0,y],[W,y]],rgba(acento,.05+.32*u),2)}x.restore()
  linea([[0,hy],[W,hy]],rgba(acento,.45),2,14)
}
// ---------- piezas
const telefono=(X,Y,w,h,c=CIAN)=>{caja(X,Y,w,h,54,rgba('#061A44',.94),c,5,26);caja(X,Y-h/2+34,w*.34,20,10,rgba(c,.5))
  caja(X,Y-h*.17,w-80,h*.36,26,rgba(AZUL,.20),rgba(c,.5));const s=w/390;x.save();x.translate(X,Y-h*.17);x.scale(s,s);linea([[-120,40],[-105,-35],[-40,-45],[10,-5],[100,10],[125,40],[-120,40]],BLANCO,9,14);linea([[-30,-38],[-48,0]],c,7);linea([[0,-18],[-18,14]],c,7);x.restore()
  tx('Zapatillas',X-w/2+44,Y+h*.09,36*s,BLANCO,{al:'left',p:800});for(const[i,l]of[[0,.66],[1,.46]])caja(X-w/2+44+(w-88)*l/2,Y+h*.17+i*34,(w-88)*l,14,7,rgba(c,.35));caja(X,Y+h*.36,w-90,92,46,c);tx('COMPRAR',X,Y+h*.36+3,36*s,NAVY)}
const rack=(X,Y,w,c,t)=>{for(let i=0;i<3;i++){const y=Y+(i-1)*74;caja(X,y,w,62,14,rgba('#061A44',.95),c,4,18);for(let j=0;j<3;j++)punto(X-w/2+34+j*30,y,8,j==0?VERDE:c,Math.sin(t*9+i+j*2)>0?14:0);for(let j=0;j<7;j++)linea([[X+w/2-150+j*19,y-12],[X+w/2-150+j*19,y+12]],rgba(c,.6),6)}}
const globo=(X,Y,R,t,c)=>{aro(X,Y,R,rgba(c,.55),3);for(let i=0;i<6;i++){const a=i/6*PI+t*.5;x.save();x.strokeStyle=rgba(c,.32);x.lineWidth=2;x.beginPath();x.ellipse(X,Y,Math.abs(Math.cos(a))*R,R,0,0,TAU);x.stroke();x.restore()}for(const k of[-.6,0,.6])linea([[X-R*Math.cos(Math.asin(k)),Y+R*k],[X+R*Math.cos(Math.asin(k)),Y+R*k]],rgba(c,.32),2)}
const nucleoIA=(X,Y,R,t)=>{punto(X,Y,R*.56,rgba('#061A44',.95));aro(X,Y,R*.56,CIAN,4,0,TAU,20);for(let i=0;i<3;i++)aro(X,Y,R*(.74+i*.16),rgba(i==1?AZUL:CIAN,.9-i*.2),5-i,t*(1.6-i*.5)*(i%2?-1:1)+i*2,t*(1.6-i*.5)*(i%2?-1:1)+i*2+PI*(1.1-i*.2),14);tx('IA',X,Y+4,R*.5,BLANCO,{glow:18})}
const candado=(X,Y,s,ab,c)=>{x.save();x.translate(X,Y);x.scale(s,s);x.save();x.translate(46,-30);x.rotate(ab*.75);x.translate(-46,-ab*30);x.strokeStyle=c;x.lineWidth=24;x.lineCap='round';x.shadowColor=c;x.shadowBlur=24;x.beginPath();x.moveTo(-46,0);x.arc(0,-44,46,PI,0);x.lineTo(46,0);x.stroke();x.restore();caja(0,34,160,132,26,rgba('#1A0D2C',.97),c,6,24);punto(0,20,19,c,14);linea([[0,28],[0,66]],c,13);x.restore()}
const cursor=(X,Y,s=1)=>{x.save();x.translate(X,Y);x.scale(s,s);x.beginPath();[[0,0],[84,72],[48,75],[70,112],[47,121],[27,81],[0,104]].forEach((p,i)=>x[i?'lineTo':'moveTo'](...p));x.closePath();x.fillStyle=BLANCO;x.strokeStyle=NAVY;x.lineWidth=8;x.shadowColor=CIAN;x.shadowBlur=20;x.stroke();x.fill();x.restore()}
const logoBurp=(X,Y,w)=>{const h=w*iBurp.height/iBurp.width;x.save();x.shadowColor='rgba(255,110,40,.55)';x.shadowBlur=45;x.drawImage(iBurp,X-w/2,Y-h/2,w,h);x.restore()}
// interfaz real, con giro en perspectiva (por franjas) al entrar
const interfaz=(cx,cy,w,giro)=>{const h=w*iUI.height/iUI.width,N=60;x.save();x.shadowColor=CIAN;x.shadowBlur=30
  if(giro<.004){x.drawImage(iUI,cx-w/2,cy-h/2,w,h)}else{x.shadowBlur=0;const sh=iUI.height/N;for(let i=0;i<N;i++){const v=i/N,k=1-giro*.45*(1-v),y=cy-h/2+v*h*(1-giro*.3);x.drawImage(iUI,0,i*sh,iUI.width,sh,cx-w*k/2,y,w*k,h*(1-giro*.3)/N+1)}}
  x.restore();if(giro<.004)esquinas(cx,cy,w+22,h+22,CIAN,44,6)}
const bandera=(X,Y,p)=>{x.save();x.beginPath();x.roundRect(X,Y,62,42,7);x.clip();const[a,b,c]={pe:['#D91023','#fff','#D91023'],mx:['#006847','#fff','#CE1126'],bo:['#D52B1E','#F9E300','#007934'],ar:['#74ACDF','#fff','#74ACDF']}[p];const hz=p=='bo'||p=='ar';[a,b,c].forEach((col,i)=>{x.fillStyle=col;hz?x.fillRect(X,Y+i*14,62,15):x.fillRect(X+i*62/3,Y,22,42)});x.restore()}
// ---------- tiempos
const T1=pal('las')-.2,TF=pal('falla')-.05,T2=pal('con',1)-.2,T3=pal('aprende')-.2,TA=pal('auditoria')-.2,TB=pal('burp',1)-.2,TI=pal('asistida')-.1,TD=pal('este')-.15,TH=pal('con',3)-.1,T4=pal('inscribete')-.3
const CORTES=[0,T1,TF,T2,T3,TA,TB,TI,TD,TH,T4]
const TONO=['#0B3A86','#0A4A8F','#4A1038','#08356F','#0D47B0','#0A3D7C','#5A2410','#14306F','#0A4788','#0A3A6E','#0B3A86']
const ACENTO=[CIAN,CIAN,ROJO,CIAN,AZUL,CIAN,'#FF8A3D','#8B7CFF',AMBAR,CIAN,CIAN]
// ---------- escenas
function compra(t){const pd=pal('detras'),pn=pal('nunca')
  if(t<pd){titulo(t,.05,'¿COMPRASTE',395,108,BLANCO);titulo(t,.35,'POR INTERNET?',520,104,CIAN)}
  else{titulo(t,pd,'MIRA LO QUE',395,108,BLANCO);titulo(t,pd+.3,'PASA DETRÁS',520,104,CIAN)}
  const u=io(lin(pd,pd+.8,t))
  if(u<.02){en(t,0,540,1090,()=>telefono(0,0,390,740),{s0:.9})
    const c=pal('compras');if(t>c-.3){const v=io(lin(c-.3,c+.15,t));cursor(lerp(900,600,v),lerp(1500,1360,v),1-.18*Math.sin(PI*lin(c+.15,c+.4,t)));if(t>c+.2){const r=lin(c+.2,c+.8,t);aro(600,1362,20+r*130,rgba(CIAN,1-r),6)}}}
  else{ // capas en perspectiva: app → API → servidor
    const capa=(i,nom,f)=>{const Y=lerp(1090,830+i*280,u);x.save();x.translate(470,Y);x.transform(1,lerp(0,-.16,u),lerp(0,.55,u),lerp(1,.5,u),0,0);f();x.restore()
      const a=pd+.45+i*.18;if(t>a){linea([[760,Y],[830,Y]],CIAN,3,10);en(t,a,930,Y,()=>tx(nom,0,0,34,BLANCO,{p:800,max:200}),{dy:0})}}
    for(let i=2;i>=0;i--){if(i==2)capa(2,'SERVIDOR',()=>{caja(0,0,390,390,40,rgba('#061A44',.92),AZUL,7,24);rack(0,0,310,AZUL,t)})
      if(i==1)capa(1,'API',()=>{caja(0,0,390,390,40,rgba('#08306B',.9),CIAN,7,24);const N=[[-120,-90],[0,-130],[125,-60],[-60,20],[60,30],[-130,120],[30,140],[140,110]];for(const[a,b]of[[0,3],[1,3],[1,4],[2,4],[3,5],[3,6],[4,6],[4,7],[3,4]])linea([N[a],N[b]],CIAN,7,10);N.forEach((n,j)=>punto(n[0],n[1],j==3||j==4?26:17,j%2?AMBAR:CIAN,18))})
      if(i==0)capa(0,'APP',()=>telefono(0,0,390,lerp(740,430,u)))}
    for(let k=0;k<6;k++){const v=(t*.8+k/6)%1;if(u>.9)punto(470+Math.sin(k*2)*60,lerp(850,1370,k%2?v:1-v),10,k%2?AMBAR:BLANCO,22)}}}
function apis(t){const pa=pal('apis')-.2
  titulo(t,T1+.1,'TUS APPS USAN',395,98,BLANCO);titulo(t,pa,'APIs',540,150,CIAN)
  en(t,T1,540,1090,()=>globo(0,0,300,t,CIAN),{s0:.6,d:.7})
  const ruta=d=>[...Array(25)].map((_,i)=>{const u=i/24;return[540+d*Math.sin(PI*u)*360,lerp(830,1340,u)]})
  for(const d of[-1,1]){const R=ruta(d);linea(R.slice(0,Math.max(2,Math.round(25*eo(lin(T1+.3,T1+1,t))))),rgba(CIAN,.85),4,12)}
  if(t>T1+.8)for(let i=0;i<6;i++){const d=i%2?1:-1,u=.24+.52*(((t-T1)*.42+i/6)%1),R=ruta(d),q=enRuta(R,d>0?u:1-u);caja(q[0],q[1],128,54,12,rgba('#061A44',.97),d>0?AMBAR:CIAN,3,16);tx(['GET','200','POST','JSON','{ id }','token'][i],q[0],q[1]+2,25,BLANCO,{p:800})}
  en(t,T1+.15,540,800,()=>{rack(0,0,330,CIAN,t)});en(t,T1+.5,540,940,()=>tx('SERVIDOR',0,0,32,CIAN,{p:800,sp:6}))
  en(t,T1+.3,540,1350,()=>{x.scale(.42,.42);telefono(0,0,390,690)})
  en(t,pa,540,1090,()=>{const k=1+.04*Math.sin(t*8);x.scale(k,k);punto(0,0,96,CIAN,50);tx('API',0,6,70,NAVY)})}
function falla(t){const pe=pal('expuesta')-.1,fa=TF
  titulo(t,fa+.08,'UNA FALLA',400,128,ROJO);titulo(t,pe,'EXPONE TUS DATOS',535,76,BLANCO)
  for(let i=0;i<3;i++){const u=((t-fa)*.8+i/3)%1;aro(540,1040,170+u*330,rgba(ROJO,.55*(1-u)),4)}
  en(t,fa,540,790,()=>rack(0,0,330,ROJO,t))
  en(t,fa+.05,540,1060,()=>candado(Math.sin(t*40)*6*(1-lin(fa+.3,fa+.9,t)),0,1.25,back(lin(fa+.35,fa+.75,t)),ROJO))
  const datos=[['CORREO',215,990],['TARJETA',865,990],['CLAVE',215,1230],['DIRECCIÓN',865,1230],['DNI',370,1400],['PEDIDOS',710,1400]]
  datos.forEach(([n,X,Y],i)=>{const a=fa+.5+i*.16;if(t<a)return;const u=eo(lin(a,a+.6,t)),X1=lerp(540,X,u),Y1=lerp(1080,Y,u)+Math.sin(t*3+i)*6;linea([[540,1080],[X1,Y1]],rgba(ROJO,.45),3);x.save();x.globalAlpha=u;caja(X1,Y1,260,82,18,rgba('#24102F',.96),ROJO,3,18);punto(X1-96,Y1,9,ROJO,12);tx(n,X1+16,Y1+3,32,BLANCO,{p:800,max:180});x.restore()})}
function burp(t){const pb=pal('burp')-.25,ia=pal('artificial'),pia=pal('inteligencia')-.2,pi=pal('identificar')
  if(t<pi)en(t,T2+.2,540,490,()=>logoBurp(0,0,540),{dy:-80});else{antetitulo(t,pi,'ANÁLISIS CON IA',380);titulo(t,pi+.05,'ENCUENTRA LA FALLA',505,72,AMBAR)}
  const e=eo(lin(T2+.1,T2+.9,t)),cy=lerp(1500,955,e),UW=990,UH=UW*iUI.height/iUI.width,x0=540-UW/2,y0=955-UH/2,k=UW/1200
  x.save();x.globalAlpha=e;interfaz(540,cy,UW,1-e);x.restore()
  if(e>=1&&t<pi+.3){const u=(t*.7)%1,y=y0+UH*u;const g=x.createLinearGradient(0,y-70,0,y);g.addColorStop(0,rgba(CIAN,0));g.addColorStop(1,rgba(CIAN,.35));x.fillStyle=g;x.fillRect(x0,y-70,UW,70);linea([[x0,y],[x0+UW,y]],CIAN,3,16)}
  if(t>pia&&t<pi+.3){const bx=x0+925*k,by=y0+542*k,v=io(lin(pia,ia,t));cursor(lerp(930,bx+10,v),lerp(1420,by+8,v),.8-.14*Math.sin(PI*lin(ia,ia+.25,t)))
    if(t>ia+.1){const r=lin(ia+.1,ia+.7,t);aro(bx,by,14+r*90,rgba(CIAN,1-r),5);linea([[bx,by+16],[540,1330]],CIAN,3,12);en(t,ia+.12,540,1385,()=>{x.drawImage(iUI,862,529,128,26,-230,-47,460,94);esquinas(0,0,480,112,CIAN,28)})}}
  if(t>pia&&t<pi)en(t,pia,930,1390,()=>nucleoIA(0,0,80,t))
  if(t>pi+.3){const hx=x0+250*k,hy=y0+525*k;caja(hx+190*k,hy+50*k,390*k,120*k,8,null,ROJO,5,18);linea([[x0+440*k,hy+110*k],[540,1262]],ROJO,4,12)
    en(t,pi+.35,540,1390,()=>{x.drawImage(iUI,256,529,372,92,-330,-82,660,163);esquinas(0,0,690,190,ROJO,40,6)})}
  if(t>pal('vulnerabilidades'))en(t,pal('vulnerabilidades'),925,1275,()=>{punto(0,0,56,VERDE,34);linea([[-25,2],[-6,22],[28,-18]],NAVY,13)})}
function taller(t){const tg=pal('gratuito')-.15
  antetitulo(t,T3+.15,'APRENDE MÁS EN NUESTRO',430)
  en(t,T3+.1,540,1000,()=>{for(let i=0;i<3;i++)aro(0,0,330+i*46,rgba(i==1?CIAN:AZUL,.8-i*.2),i==1?10:4,t*(i%2?-1.3:.9)+i,t*(i%2?-1.3:.9)+i+PI*1.45,18);for(let i=0;i<48;i++){const a=i/48*TAU+t*.3;linea([[Math.cos(a)*282,Math.sin(a)*282],[Math.cos(a)*300,Math.sin(a)*300]],rgba(CIAN,.6),4)}},{s0:.5})
  en(t,pal('taller')-.2,540,900,()=>tx('TALLER',0,0,152,BLANCO,{max:520,glow:14}))
  en(t,tg,540,1090,()=>{const k=1+.035*Math.sin(t*10);x.scale(k,k);caja(0,0,500,170,85,CIAN,null);tx('GRATIS',0,7,112,NAVY)},{s0:1.8})}
function auditoria(t){const w=pal('web')-.15,a=pal('apis',1)-.35
  titulo(t,TA+.05,'AUDITORÍA',400,128,BLANCO);titulo(t,w,'WEB',525,112,CIAN);titulo(t,a,'Y DE APIs',640,96,BLANCO)
  en(t,TA+.25,540,930,()=>{caja(0,0,780,380,28,rgba('#061A44',.94),CIAN,5,24);linea([[-390,-118],[390,-118]],rgba(CIAN,.6),3);for(let i=0;i<3;i++)punto(-350+i*38,-154,11,[ROJO,AMBAR,VERDE][i]);caja(60,-154,520,40,20,rgba(AZUL,.25));tx('https://tienda.example',60,-152,24,BLANCO,{p:600})
    ;['GET /api/v1/pedidos','Authorization: Bearer ••••','Content-Type: application/json','HTTP/1.1 200 OK'].forEach((s,i)=>{const v=Math.floor(s.length*lin(TA+.4+i*.3,TA+.9+i*.3,t));tx(s.slice(0,v),-345,-60+i*62,33,i==3?VERDE:BLANCO,{al:'left',p:600,max:700})})})
  const N=[[200,1330],[370,1420],[540,1300],[710,1420],[880,1330]];if(t>a){N.forEach((n,i)=>{if(i)linea([N[i-1],n],CIAN,5,12)});N.forEach((n,i)=>en(t,a+i*.1,n[0],n[1],()=>{punto(0,0,44,'#061A44');aro(0,0,44,CIAN,5,0,TAU,16);tx(['{}','ID','API','JWT','</>'][i],0,3,28,BLANCO)}));const u=(t*.7)%1,q=enRuta(N,u);punto(q[0],q[1],13,AMBAR,26)}}
function herramienta(t){antetitulo(t,TB,'PRÁCTICA CON',430,'#FFB27A')
  for(let i=0;i<3;i++){x.save();x.translate(540,1010);x.rotate(-.35+i*.35);x.strokeStyle=rgba(i==1?CIAN:'#FF8A3D',.55);x.lineWidth=3;x.beginPath();x.ellipse(0,0,470,170,0,0,TAU);x.stroke();const a=t*(1.7+i*.4)+i*2;punto(Math.cos(a)*470,Math.sin(a)*170,13,i==1?CIAN:'#FF8A3D',26);x.restore()}
  en(t,TB+.05,540,1010,()=>logoBurp(0,0,820),{s0:.35,d:.6})}
function ia(t){titulo(t,TI+.05,'ASISTIDA POR',395,78,CIAN);titulo(t,pal('inteligencia',1)-.15,'INTELIGENCIA',505,110,BLANCO);titulo(t,pal('artificial',1)-.15,'ARTIFICIAL',632,110,BLANCO)
  const capas=[4,6,6,4],P=capas.map((n,i)=>[...Array(n)].map((_,j)=>[170+i*247,1080+(j-(n-1)/2)*128]))
  const u=lin(TI+.1,TI+.9,t)
  for(let i=0;i<3;i++)P[i].forEach((a,j)=>P[i+1].forEach((b,k)=>{if(u*3<i)return;linea([a,b],rgba('#8B7CFF',.28),2);const s=az(i*100+j*10+k);if(s<.3){const v=(t*.9+s*5)%1;punto(lerp(a[0],b[0],v),lerp(a[1],b[1],v),5,CIAN,14)}}))
  P.flat().forEach((n,i)=>en(t,TI+.1+i*.02,n[0],n[1],()=>{punto(0,0,22,'#0B1E4F');aro(0,0,22,Math.sin(t*5+i*1.7)>.4?CIAN:'#8B7CFF',5,0,TAU,16)}))
  en(t,TI+.5,540,1080,()=>nucleoIA(0,0,150,t))}
function fecha(t){const d=pal('14')-.05
  antetitulo(t,TD+.05,'APUNTA LA FECHA',410,AMBAR);titulo(t,TD+.2,'ENERO 2027',540,104,BLANCO)
  const u=eo(lin(TD+.1,d+.4,t));for(let i=0;i<60;i++){const a=-PI/2+i/60*TAU;linea([[540+Math.cos(a)*330,1050+Math.sin(a)*330],[540+Math.cos(a)*356,1050+Math.sin(a)*356]],i/60<u?AMBAR:rgba(BLANCO,.18),9,i/60<u?10:0)}
  aro(540,1050,292,rgba(CIAN,.7),4,t*1.2,t*1.2+PI*1.3,16);aro(540,1050,394,rgba(CIAN,.35),2,-t*.8,-t*.8+PI,8)
  const n=t<d?Math.min(13,1+Math.floor(13*lin(TD+.1,d,t))):14
  en(t,TD+.1,540,1035,()=>{const k=1+.12*Math.sin(PI*lin(d,d+.35,t));x.scale(k,k);tx(String(n),0,0,330,n==14?BLANCO:rgba(BLANCO,.65),{glow:n==14?30:0})})
  en(t,d+.2,540,1215,()=>tx('JUEVES',0,0,66,AMBAR,{sp:10}))}
function docente(t){en(t,TH,540,590,()=>{punto(0,0,218,'#0D3C78');x.save();x.beginPath();x.arc(0,0,214,0,TAU);x.clip();const a=455/iDoc.height;x.drawImage(iDoc,-iDoc.width*a/2,-218,iDoc.width*a,455);x.restore();aro(0,0,220,CIAN,6,0,TAU,24);aro(0,0,246,rgba(CIAN,.8),4,t*1.5,t*1.5+PI*.8,12);aro(0,0,246,rgba(AZUL,.9),4,t*1.5+PI,t*1.5+PI*1.8,12)},{s0:.4,d:.6})
  antetitulo(t,TH+.2,'DOCENTE',870);titulo(t,TH+.3,'Ing. Galo Marcelo Sanmartín',935,52,BLANCO);en(t,TH+.5,540,998,()=>tx('Especialista en backend, APIs y seguridad',0,0,32,CIAN,{p:600}))
  ;[['pe',6,'PERÚ · EC · CO · PA'],['mx',5,'MÉXICO'],['bo',7,'BOLIVIA'],['ar',8,'ARGENTINA']].forEach(([f,h,n],i)=>{const X=i%2?790:290,Y=1175+Math.floor(i/2)*220,a=TH+.45+i*.14
    en(t,a,X,Y,()=>{caja(0,0,450,185,22,rgba(i?'#061A44':'#0B5C78',.93),i?rgba(CIAN,.55):CIAN,i?3:5,i?0:22);bandera(-195,-62,f);tx(n,-118,-40,24,i?CIAN:BLANCO,{al:'left',p:800,max:310});const v=Math.min(h,Math.round(h*eo(lin(a,a+.6,t))))||1;tx(v+':00',-196,36,82,BLANCO,{al:'left'});tx('p. m.',92,48,34,CIAN,{al:'left',p:800})})})}
function cierre(t){const so=pal('sorteo')-.15,PU=pal('sorteo')+.35
  en(t,T4+.05,540,195,()=>{const w=520,h=w*iLogo.height/iLogo.width;x.drawImage(iLogo,-w/2,-h/2,w,h)},{dy:-60})
  titulo(t,T4+.2,'¡INSCRÍBETE',430,118,BLANCO);titulo(t,pal('inscribete')+.45,'GRATIS!',575,146,CIAN)
  antetitulo(t,so,'SORTEO DE',710,AMBAR);titulo(t,so+.15,'BECAS Y MEDIAS BECAS',790,62,BLANCO)
  en(t,T4+.35,540,1110,()=>{const gi=eo(lin(so,PU+1.4,t))*5*TAU+t*.5;aro(0,0,240,rgba(CIAN,.4),2);aro(0,0,212,CIAN,8,gi,gi+PI*.7,22);aro(0,0,212,AMBAR,8,gi+PI,gi+PI*1.7,22)
    for(let i=0;i<8;i++){const a=gi+i*TAU/8,X=Math.cos(a)*165,Y=Math.sin(a)*165;punto(X,Y,38,i%2?'#0B5C78':'#7A4A0A');aro(X,Y,38,i%2?CIAN:AMBAR,3);tx(i%2?'BECA':'½',X,Y+2,i%2?18:36,BLANCO)}
    punto(0,0,88,'#061A44');aro(0,0,88,CIAN,5,0,TAU,20);tx('★',0,6,92,AMBAR,{glow:24})},{s0:.5})
  en(t,pal('becas')+.2,540,1400,()=>{const q=1+.04*Math.sin(PI*lin(PU+1.15,PU+1.4,t));x.scale(q,q);caja(0,0,720,100,50,CIAN);tx('INSCRÍBETE GRATIS',0,4,50,NAVY)})
  en(t,pal('becas')+.35,540,1505,()=>tx('JUEVES 14 DE ENERO · 6:00 p. m. PERÚ',0,0,38,BLANCO,{p:800}))
  if(t>PU+.4){const c=io(lin(PU+.4,PU+1.1,t));cursor(lerp(1120,850,c),lerp(1700,1362,c),.9-.16*Math.sin(PI*lin(PU+1.15,PU+1.4,t)));if(t>PU+1.2){const r=lin(PU+1.2,PU+1.9,t);aro(850,1362,20+r*140,rgba(BLANCO,1-r),5)}}}
const ESC=[compra,apis,apis,burp,taller,auditoria,herramienta,ia,fecha,docente,cierre];ESC[2]=falla
// ---------- subtítulos, logo y transición
const sub=[];{let c=[];const f=()=>{if(c.length)sub.push(c);c=[]};PAL.forEach(p=>{if(c.reduce((a,v)=>a+v.text.length+1,0)+p.text.length>30)f();c.push(p);if(/[.?!,]$/.test(p.text))f()});f()}
function subtitulos(t){if(t>=T3)return;const i=sub.findIndex((g,i)=>t>=g[0].start-.06&&t<Math.min(g.at(-1).end+.35,sub[i+1]?sub[i+1][0].start-.06:99));if(i<0)return
  x.save();x.font='800 56px Montserrat';x.textAlign='left';x.textBaseline='alphabetic';x.lineJoin='round';const sp=x.measureText(' ').width,L=[[]];let x0=0;for(const p of sub[i]){const a=x.measureText(p.text).width;if(x0+a>900){L.push([]);x0=0}L.at(-1).push([p,a]);x0+=a+sp}
  L.forEach((l,j)=>{let X=(W-l.reduce((a,p)=>a+p[1]+sp,-sp))/2;for(const[p,a]of l){x.lineWidth=14;x.strokeStyle='#04122E';x.strokeText(p.text,X,1610+j*72);x.fillStyle=t>=p.start-.03&&t<p.end+.05?CIAN:BLANCO;x.fillText(p.text,X,1610+j*72);X+=a+sp}});x.restore()}
window.DUR=DUR
window.dibuja=async(t,N,cal=.95)=>{const v=await vid(t);let n=CORTES.filter(c=>t>=c).length-1
  x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.shadowBlur=0
  fondo(t,v,TONO[n],ACENTO[n])
  const z=1+.025*lin(CORTES[n],CORTES[n+1]??DUR,t);x.save();if(n<10){x.translate(W/2,1060);x.scale(z,z);x.translate(-W/2,-1060)}ESC[n](t);x.restore()
  if(n<10){const w=360,h=w*iLogo.height/iLogo.width;x.drawImage(iLogo,(W-w)/2,105,w,h)}
  subtitulos(t)
  // transición: franjas desplazadas y línea de escaneo
  const d=CORTES.slice(1).map(c=>t-c).find(d=>Math.abs(d)<.13)
  if(d!==undefined){const f=1-Math.abs(d)/.13;for(let i=0;i<9;i++){const y=az(i+Math.floor(t*24))*H,h=20+az(i*3+Math.floor(t*24))*90,dx=(az(i*7+Math.floor(t*24))-.5)*150*f;x.drawImage(cv,0,y,W,h,dx,y,W,h);x.fillStyle=rgba(i%2?CIAN:AZUL,.16*f);x.fillRect(0,y,W,h*.25)}
    const y=(d+.13)/.26*H;linea([[0,y],[W,y]],CIAN,8*f+2,30)}
  return cv.toDataURL('image/jpeg',cal).split(',')[1]}
document.body.append(cv);window.LISTO=1
