// v2 · Taller de Auditoría Web y APIs: diorama de papel recortado en stop motion (capas con sombra real).
// Coordenadas en píxeles de 1080×1920; z = altura de la capa sobre el fondo.
import * as THREE from 'three'
import {PAL,DUR} from './tiempos.js'
const W=1080,H=1920,PI=Math.PI
const limpia=s=>s.toLowerCase().normalize('NFD').replace(/[^a-z0-9]/g,'')
const pal=(s,n=0)=>PAL.filter(p=>limpia(p.text)===s)[n].start
for(const p of['900 80px','800 60px','600 40px'])await document.fonts.load(p+' Montserrat')
const img=s=>new Promise((r,e)=>{const i=new Image();i.onload=()=>r(i);i.onerror=()=>e(Error('falta '+s));i.src=s})
const [iLogo,iDoc,iBurp,iUI]=await Promise.all(['marca/logo-claro.png','docente-recorte.png','burp-3d.png','burp-ui.png'].map(f=>img('../assets/'+f)))
const C={navy:'#092A60',azul:'#146287',cian:'#4DC4D3',hueso:'#FBF6EA',crema:'#F6EAD0',coral:'#EF6A55',sol:'#F7C548',menta:'#BFE6D3',celeste:'#CBEAF2',noche:'#22254A',naranja:'#EE642D',verde:'#2F9E78',piel:'#EDB48C',gris:'#AFC0CF',blanco:'#FFFFFF'}
// ---------- utilidades
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lin=(a,b,t)=>cl((t-a)/(b-a)),lerp=(a,b,u)=>a+(b-a)*u
const ss=(a,b,t)=>{const u=lin(a,b,t);return u*u*(3-2*u)},eo=u=>1-(1-cl(u))**3,back=(u,s=1.9)=>{u=cl(u)-1;return u*u*((s+1)*u+s)+1}
let sd=9;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647
const azar=(a,b)=>{const s=Math.sin(a*127.1+b*311.7)*43758.5453;return s-Math.floor(s)-.5}
const lienzo=(w,h)=>{const c=document.createElement('canvas');c.width=Math.ceil(w);c.height=Math.ceil(h);return c}
const grano=lienzo(256,256);{const k=grano.getContext('2d');for(let i=0;i<5200;i++){k.fillStyle=rnd()<.5?'rgba(255,255,255,.10)':'rgba(60,40,20,.09)';k.fillRect(rnd()*256,rnd()*256,1+rnd()*3,1)}}
const rr=(k,x,y,w,h,r,c)=>{k.fillStyle=c;k.beginPath();k.roundRect(x,y,w,h,r);k.fill()}
const cir=(k,x,y,r,c)=>{k.fillStyle=c;k.beginPath();k.arc(x,y,r,0,7);k.fill()}
const poli=(k,pts,c)=>{k.fillStyle=c;k.beginPath();pts.forEach((p,i)=>k[i?'lineTo':'moveTo'](...p));k.closePath();k.fill()}
const linea=(k,pts,c,g)=>{k.strokeStyle=c;k.lineWidth=g;k.lineCap=k.lineJoin='round';k.beginPath();pts.forEach((p,i)=>k[i?'lineTo':'moveTo'](...p));k.stroke()}
const tx=(k,s,x,y,px,c,al='center',p=900,max)=>{k.font=`${p} ${px}px Montserrat`;k.textAlign=al;k.textBaseline='middle';k.fillStyle=c;k.fillText(s,x,y,max)}
// borde rasgado
const rasgado=(k,x,y,w,h,c,a=7)=>{const p=[],n=(x0,y0,x1,y1)=>{const m=Math.max(2,Math.round(Math.hypot(x1-x0,y1-y0)/34));for(let i=0;i<m;i++)p.push([lerp(x0,x1,i/m)+(rnd()-.5)*a,lerp(y0,y1,i/m)+(rnd()-.5)*a])};n(x,y,x+w,y);n(x+w,y,x+w,y+h);n(x+w,y+h,x,y+h);n(x,y+h,x,y);poli(k,p,c)}
// ---------- escena
const r=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});r.setSize(W,H,false);r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFShadowMap
const scene=new THREE.Scene(),D=3200,cam=new THREE.PerspectiveCamera(2*Math.atan(960/D)*180/PI,W/H,100,8000)
scene.add(new THREE.AmbientLight(0xffffff,PI*.64))
const sol=new THREE.DirectionalLight(0xffffff,PI*.36/.68);sol.position.set(-600,900,1700);sol.castShadow=true;sol.shadow.mapSize.set(4096,4096)
Object.assign(sol.shadow.camera,{left:-1100,right:1100,top:1500,bottom:-1500,near:100,far:5000});sol.shadow.bias=-.0004;sol.shadow.normalBias=1.5;sol.shadow.radius=7;scene.add(sol)
const textura=c=>{const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t}
const malla=(c,w,h,sombra=true)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshLambertMaterial({map:textura(c),alphaTest:.5,alphaToCoverage:true,side:THREE.DoubleSide}));m.castShadow=sombra;m.receiveShadow=true;return m}
// pieza de papel: dibuja, añade reborde blanco de recorte y grano
function arte(w,h,draw,borde=12){const e=borde+4,a=lienzo(w+2*e,h+2*e),ka=a.getContext('2d');ka.translate(e,e);draw(ka,w,h)
  const c=lienzo(a.width,a.height),k=c.getContext('2d')
  if(borde){const s=lienzo(a.width,a.height),ks=s.getContext('2d');for(let i=0;i<24;i++)ks.drawImage(a,Math.cos(i/24*2*PI)*borde,Math.sin(i/24*2*PI)*borde);ks.globalCompositeOperation='source-in';ks.fillStyle='#FFFDF6';ks.fillRect(0,0,s.width,s.height);k.drawImage(s,0,0)}
  k.drawImage(a,0,0);k.globalCompositeOperation='source-atop';k.fillStyle=k.createPattern(grano,'repeat');k.fillRect(0,0,c.width,c.height);return c}
const piezas=[];let grupo=scene,orden=0
// x,y = centro en píxeles
function P(x,y,z,w,h,draw,borde){const c=arte(w,h,draw,borde),m=malla(c,c.width,c.height),g=new THREE.Group();g.add(m);grupo.add(g)
  const p={g,m,c,x,y,z:z+(orden++%40)*.12,id:piezas.length};piezas.push(p);return p}
const pon=(p,{x=p.x,y=p.y,z=p.z,s=1,sx=s,sy=s,rz=0,ry=0,rx=0,v=true}={},q=0)=>{p.g.visible=v&&sx>.01;const n=Math.round(q*12)
  p.g.position.set(x-W/2+azar(p.id,n)*1.4,H/2-y+azar(p.id+7,n)*1.4,z);p.g.scale.set(Math.max(.001,sx),Math.max(.001,sy),1);p.g.rotation.set(rx,ry,rz+azar(p.id+3,n)*.003)}
// entradas
const golpe=(p,q,a,o={})=>{const u=lin(a,a+.34,q),e=back(u,2.2),s=o.s??1;pon(p,{...o,s:s*lerp(2.3,1,eo(u)),z:(o.z??p.z)+260*(1-eo(u)),rz:(o.rz??0)+.35*(1-e)*(p.id%2?1:-1),v:q>=a&&(o.v??true)},q)}
const brota=(p,q,a,o={})=>{const e=back(lin(a,a+.4,q));pon(p,{...o,s:(o.s??1)*e,v:q>=a&&(o.v??true)},q)}
const cae=(p,q,a,o={})=>{const u=back(lin(a,a+.45,q),1.4);pon(p,{...o,y:(o.y??p.y)-900*(1-u),rz:(o.rz??0)+(1-u)*.5,v:q>=a&&(o.v??true)},q)}
const desliza=(p,q,a,d=1,o={})=>{const u=back(lin(a,a+.45,q),1.3);pon(p,{...o,x:(o.x??p.x)+d*1100*(1-u),v:q>=a&&(o.v??true)},q)}
const etiqueta=(txt,x,y,z,px,fg,bg,pad=34,max=940)=>{const k=lienzo(10,10).getContext('2d');k.font=`900 ${px}px Montserrat`;const tw=k.measureText(txt).width,f=Math.min(1,(max-2*pad)/tw),w=tw*f+2*pad,h=px*f*1.45
  return P(x,y,z,w,h,k=>{rasgado(k,3,3,w-6,h-6,bg);tx(k,txt,w/2,h/2+px*f*.03,px*f,fg)},9)}
// letras sueltas recortadas, una por pieza
const letras=(txt,x,y,z,px,fg,borde=14,max=960)=>{const k=lienzo(10,10).getContext('2d');k.font=`900 ${px}px Montserrat`;const f=Math.min(1,max/k.measureText(txt).width),p=px*f;k.font=`900 ${p}px Montserrat`;const tot=k.measureText(txt).width;let ac='';const L=[]
  for(const ch of txt){const x0=k.measureText(ac).width;ac+=ch;const a=k.measureText(ch).width;if(ch===' ')continue;L.push(P(x-tot/2+x0+a/2,y,8,a+4,p*1.12,c=>tx(c,ch,a/2+2,p*.6,p,fg),borde*f))}return L}
const suelta=(L,q,a,paso=.035,o={})=>L.forEach((l,i)=>golpe(l,q,a+i*paso,{...o,rz:0}))
// ---------- fondos (un color por escena) y cortinas de papel rasgado
const vc=lienzo(270,480),vx=vc.getContext('2d'),vt=textura(vc)
const fondo=new THREE.Mesh(new THREE.PlaneGeometry(1200,2133),new THREE.MeshBasicMaterial({map:vt,toneMapped:false}));fondo.position.z=-6;scene.add(fondo)
const sombraFondo=new THREE.Mesh(new THREE.PlaneGeometry(1600,2560),new THREE.ShadowMaterial({opacity:.22}));sombraFondo.position.z=-5;sombraFondo.receiveShadow=true;scene.add(sombraFondo)
let velo='#092A60'
const cuadro=async t=>{const i=await img('../assets/bg/f'+String(Math.min(960,Math.floor(t*24+1e-3)+1)).padStart(4,'0')+'.jpg');vx.globalAlpha=1;vx.drawImage(i,0,0);vx.globalAlpha=.7;vx.fillStyle=velo;vx.fillRect(0,0,270,480);vt.needsUpdate=true}
const T1=pal('las')-.2,TF=pal('falla')-.05,T2=pal('con',1)-.2,T3=pal('aprende')-.2,TA=pal('auditoria')-.2,TB=pal('burp',1)-.2,TI=pal('asistida')-.1,TD=pal('este')-.15,TH=pal('con',3)-.1,T4=pal('inscribete')-.3
const FONDOS=[[0,'#0E4C92'],[T1,'#146287'],[TF,'#061A44'],[T2,'#0B3D7A'],[T3,'#1363C6'],[TA,'#092A60'],[TB,'#0E4C92'],[TI,'#146287'],[TD,'#0B3D7A'],[TH,'#0E4C92'],[T4,'#092A60']]
// puntos y figuras que flotan en el fondo
const deco=[...Array(6)].map((_,i)=>P(i%2?62:1018,420+Math.floor(i/2)*520,6,34,34,(k,w)=>{const c=C.cian;if(i%3>=0)cir(k,17,17,15,c);else if(i%3==1)poli(k,[[23,2],[44,42],[2,42]],c);else{linea(k,[[23,6],[23,40]],c,13);linea(k,[[6,23],[40,23]],c,13)}},6))
const cortinas=FONDOS.slice(1).map(([,c],i)=>P(540,960,520,1500,2300,(k,w,h)=>rasgado(k,20,20,w-40,h-40,c,70),20))
// ---------- dibujos
const dibTel=(k,w,h)=>{rr(k,0,0,w,h,70,C.navy);rr(k,26,26,w-52,h-52,48,C.hueso);rr(k,w/2-80,40,160,34,17,C.navy);tx(k,'Mi tienda',w/2,140,46,C.navy);rr(k,60,200,w-120,300,30,C.celeste)
  poli(k,[[110,420],[130,300],[220,290],[270,350],[380,370],[420,420],[420,450],[110,450]],C.coral);rr(k,100,445,330,36,18,C.navy);for(let i=0;i<3;i++)linea(k,[[245+i*40,345+i*14],[222+i*40,390+i*12]],'#fff',12)
  tx(k,'Zapatillas',60,570,48,C.navy,'left');rr(k,60,615,320,24,12,C.gris);rr(k,60,660,230,24,12,C.gris);rr(k,60,730,w-120,140,70,C.cian);tx(k,'COMPRAR',w/2,803,60,C.navy)}
const dibMano=(k,w,h)=>{rr(k,95,0,62,190,31,C.piel);rr(k,70,130,170,170,60,C.piel);for(let i=0;i<3;i++)rr(k,152+i*34,120+i*14,42,100,21,C.piel);rr(k,20,160,90,56,28,C.piel);rr(k,80,285,165,100,20,C.azul);rr(k,80,285,165,28,10,C.sol)}
const dibCaja=(k,w,h)=>{rr(k,0,30,w,h-30,14,'#C98A55');rr(k,0,30,w,44,14,'#B67943');rr(k,w/2-22,30,44,h-30,4,C.sol);poli(k,[[w/2-60,0],[w/2,32],[w/2+60,0],[w/2+40,40],[w/2-40,40]],C.sol)}
const engrane=(r0,c)=>(k,w)=>{const m=w/2;k.fillStyle=c;k.beginPath();for(let i=0;i<40;i++){const a=i/40*2*PI,rd=(i%4<2?1:.78)*r0;k[i?'lineTo':'moveTo'](m+Math.cos(a)*rd,m+Math.sin(a)*rd)}k.closePath();k.fill();cir(k,m,m,r0*.3,C.hueso)}
const sobre=c=>(k,w,h)=>{rr(k,0,0,w,h,16,c);linea(k,[[10,14],[w/2,h*.6],[w-10,14]],C.navy,10)}
const tarjeta=(k,w,h)=>{rr(k,0,0,w,h,24,C.azul);rr(k,26,40,66,50,10,C.sol);for(let i=0;i<4;i++)rr(k,26+i*54,h-52,42,18,6,'#fff')}
const llave=(k,w,h)=>{linea(k,[[80,55],[210,55]],C.sol,28);linea(k,[[175,55],[175,96]],C.sol,22);linea(k,[[208,55],[208,90]],C.sol,22);cir(k,60,55,52,C.sol);cir(k,60,55,22,C.noche)}
const carne=(k,w,h)=>{rr(k,0,0,w,h,24,C.cian);cir(k,66,66,34,C.navy);rr(k,26,105,82,50,24,C.navy);for(let i=0;i<3;i++)rr(k,130,45+i*34,100-i*18,18,8,'#fff')}
const robot=(k,w,h)=>{linea(k,[[w/2,60],[w/2,16]],C.navy,12);cir(k,w/2,18,20,C.coral);rr(k,20,55,w-40,210,80,C.hueso);rr(k,55,100,w-110,110,40,C.navy);cir(k,w/2-55,152,23,C.cian);cir(k,w/2+55,152,23,C.cian);linea(k,[[w/2-28,233],[w/2,245],[w/2+28,233]],C.navy,9);rr(k,0,125,34,70,16,C.cian);rr(k,w-34,125,34,70,16,C.cian);rr(k,70,270,w-140,80,26,C.cian);tx(k,'IA',w/2,312,48,C.navy)}
const lupa=(k,w,h)=>{linea(k,[[190,190],[282,282]],C.navy,52);cir(k,120,120,116,C.coral);cir(k,120,120,84,'rgba(203,234,242,1)');linea(k,[[70,100],[100,68]],'#fff',16)}
const escudo=(k,w,h)=>{poli(k,[[w/2,0],[w,46],[w-18,h*.66],[w/2,h],[18,h*.66],[0,46]],C.verde);linea(k,[[58,130],[104,178],[190,82]],'#fff',34)}
const ladron=(k,w,h)=>{cir(k,w/2,160,150,'#111633');rr(k,20,250,w-40,h-250,90,'#111633');cir(k,w/2,185,100,C.piel);rr(k,w/2-105,140,210,62,30,'#111633');cir(k,w/2-45,172,13,'#fff');cir(k,w/2+45,172,13,'#fff');linea(k,[[w/2-40,240],[w/2,226],[w/2+40,240]],'#111633',11)}
const flecha=c=>(k,w,h)=>poli(k,[[w*.3,0],[w*.7,0],[w*.7,h*.55],[w,h*.55],[w/2,h],[0,h*.55],[w*.3,h*.55]],c)
const grupoE=()=>{const g=new THREE.Group();scene.add(g);grupo=g;return g}
// ---------- 1. compra
const E1=grupoE()
const t1=letras('¿COMPRASTE',540,400,70,104,'#FFFFFF',0),t2=letras('POR INTERNET?',540,525,70,104,C.cian,0)
const t3=letras('MIRA LO QUE',540,400,70,104,'#FFFFFF',0),t4=letras('PASA DETRÁS',540,525,70,104,C.cian,0)
const tel=P(540,1090,40,500,920,dibTel),dentro=P(540,1090,50,448,868,(k,w,h)=>{rr(k,0,0,w,h,44,C.noche);const N=[[90,120],[330,190],[220,360],[80,500],[350,540],[210,690],[110,790],[340,790]];for(const[a,b]of[[0,2],[1,2],[2,3],[2,4],[3,5],[4,5],[5,6],[5,7],[0,1]])linea(k,[N[a],N[b]],C.cian,9);N.forEach((n,i)=>cir(k,...n,i==2?42:22,i%2?C.sol:C.cian))},0)
const eng1=P(720,920,75,210,210,engrane(100,C.sol)),eng2=P(390,1260,80,170,170,engrane(80,C.coral))
const bolita=[...Array(6)].map((_,i)=>P(540,1090,85,34,34,k=>cir(k,17,17,16,'#fff'),5))
const hojas=[-1,1].map(d=>{const t=arte(500,920,dibTel,12),m=lienzo(t.width/2,t.height);m.getContext('2d').drawImage(t,d<0?0:t.width/2,0,t.width/2,t.height,0,0,t.width/2,t.height)
  const g=new THREE.Group(),me=malla(m,m.width,m.height);me.position.x=-d*m.width/2;g.add(me);E1.add(g);return{g,d,w:m.width}})
const mano=P(720,1500,150,260,385,dibMano),caja=P(560,1250,120,190,180,dibCaja)
const chis=[...Array(18)].map((_,i)=>P(540,1340,110,26,46,(k,w,h)=>rr(k,0,0,w,h,8,[C.cian,C.coral,C.sol,C.azul][i%4]),4))
// ---------- 2 y 3. APIs y falla
const E2=grupoE()
const b1=letras('TUS APPS USAN',540,400,70,96,'#FFFFFF',0),b2=letras('APIs',540,530,70,128,C.cian,0)
const f1=letras('UNA FALLA',540,400,70,118,C.coral),f2=etiqueta('EXPONE TUS DATOS',540,535,75,58,C.navy,C.sol)
const camino=d=>new THREE.CatmullRomCurve3([[540+d*110,1390],[540+d*380,1240],[540+d*390,990],[540+d*240,820]].map(p=>new THREE.Vector3(p[0],p[1],0)))
const CI=camino(-1),CD=camino(1),puntos=[CI,CD].map(c=>[...Array(17)].map((_,i)=>{const p=c.getPointAt(i/16);return P(p.x,p.y,14,30,30,k=>cir(k,15,15,14,C.azul),6)}))
const srv=P(540,800,45,430,250,(k,w)=>{for(let i=0;i<3;i++){rr(k,0,i*86,w,76,22,[C.azul,C.navy,C.azul][i]);for(let j=0;j<3;j++)cir(k,44+j*40,38+i*86,12,j?C.cian:C.sol);rr(k,w-170,30+i*86,130,16,8,C.noche)}})
const app=P(540,1360,50,230,400,(k,w,h)=>{rr(k,0,0,w,h,40,C.navy);rr(k,14,14,w-28,h-28,30,C.hueso);tx(k,'Mi tienda',w/2,70,28,C.navy);rr(k,35,110,w-70,140,20,C.celeste);poli(k,[[55,215],[70,160],[110,160],[135,195],[180,205],[180,225],[55,225]],C.coral);rr(k,35,300,w-70,62,31,C.cian);tx(k,'COMPRAR',w/2,332,24,C.navy)})
const api=P(540,1125,70,280,280,(k,w)=>{cir(k,w/2,w/2,140,C.sol);cir(k,w/2,w/2,112,C.coral);tx(k,'API',w/2,w/2+6,104,'#fff')})
const n1=etiqueta('SERVIDOR',540,965,80,40,C.navy,C.hueso),n2=etiqueta('TU APP',205,1420,80,44,C.navy,C.hueso)
const cargas=[sobre(C.hueso),tarjeta,sobre(C.sol),carne,sobre(C.hueso),tarjeta].map((f,i)=>P(540,1000,90,f===tarjeta?170:150,f===tarjeta?110:104,f,8))
const rotura=P(850,1060,100,230,230,(k,w)=>{const p=[];for(let i=0;i<20;i++){const a=i/20*2*PI,rd=i%2?50:112;p.push([115+Math.cos(a)*rd,115+Math.sin(a)*rd])}poli(k,p,C.sol);tx(k,'!',115,120,100,C.coral)})
const sueltos=[[tarjeta,230,149,185,800],[carne,230,156,895,1040],[llave,235,112,185,1040],[sobre(C.hueso),210,147,895,800],[llave,235,112,300,1440],[tarjeta,230,149,185,1280]].map(([f,w,h,x,y])=>P(x,y,130,w,h,f,8))
const lad=P(900,1620,170,330,460,ladron),garra=P(780,1400,180,150,130,(k,w,h)=>{rr(k,20,25,120,90,40,C.piel);for(let i=0;i<3;i++)rr(k,0,22+i*32,80,28,14,C.piel)},7)
// ---------- 4. Burp Suite + IA
const E3=grupoE()
// interfaz real de Burp Suite (captura entregada por el usuario): completa y con acercamiento al hallazgo
const K=iUI.width/1200,UW=980,UH=UW*iUI.height/iUI.width
const ui=P(540,1050,40,UW,UH,(k,w,h)=>{k.save();k.beginPath();k.roundRect(0,0,w,h,20);k.clip();k.drawImage(iUI,0,0,w,h);k.restore()},10)
const recorte=(x,y,w,h,ancho,cx,cy,z)=>P(cx,cy,z,ancho,ancho*h/w,(k,W2,H2)=>{k.save();k.beginPath();k.roundRect(0,0,W2,H2,22);k.clip();k.drawImage(iUI,x*K,y*K,w*K,h*K,0,0,W2,H2);k.restore()},12)
const boton=recorte(862,529,128,26,460,500,1385,120),hallazgo=recorte(256,529,372,92,700,540,1385,130)
const ZU=.92,enUI=(x,y)=>[540+(x*UW/1200-UW/2)*ZU,940+(y*UW/1200-UH/2)*ZU]
const clic=P(800,1200,230,110,145,k=>poli(k,[[0,0],[106,92],[62,95],[90,140],[61,145],[37,102],[0,132]],C.navy),9)
const sello=P(540,520,90,560,560*iBurp.height/iBurp.width,(k,w,h)=>k.drawImage(iBurp,0,0,w,h),0)
const bot=P(890,720,150,300,350,robot),lu=P(540,1000,200,300,300,lupa,8),esc=P(820,1380,180,250,290,escudo)
const halla=etiqueta('ENCUENTRA LA FALLA',540,520,95,70,C.navy,C.sol)
// ---------- 5. datos del taller
const E4=grupoE()
const rayos=P(540,900,20,1700,1700,(k,w)=>{for(let i=0;i<24;i+=2)poli(k,[[850,850],[850+Math.cos(i/12*PI)*850,850+Math.sin(i/12*PI)*850],[850+Math.cos((i+1)/12*PI)*850,850+Math.sin((i+1)/12*PI)*850]],'#2F7FD6')},0)
const nuevo=etiqueta('APRENDE MÁS EN NUESTRO',540,560,80,52,C.navy,C.hueso),taller=letras('TALLER',540,790,90,190,'#FFFDF6',0)
const gratis=P(540,1110,110,860,330,(k,w,h)=>{rr(k,0,0,w,h,60,C.sol);k.strokeStyle=C.navy;k.lineWidth=14;k.strokeRect(34,34,w-68,h-68);tx(k,'GRATIS',w/2,h/2+10,170,C.navy)})
const a1=etiqueta('AUDITORÍA',540,560,80,118,'#FFFDF6',C.navy),a2=etiqueta('WEB',540,760,90,118,C.navy,C.sol),a3=etiqueta('Y DE APIs',540,960,100,108,'#FFFDF6',C.coral)
const nav=P(345,1320,60,420,300,(k,w,h)=>{rr(k,0,0,w,h,30,C.azul);rr(k,16,70,w-32,h-86,18,C.hueso);for(let i=0;i<3;i++)cir(k,40+i*34,38,11,'#fff');tx(k,'www',w/2,185,82,C.azul)})
const enchufe=P(755,1320,70,280,280,(k,w)=>{cir(k,140,140,140,C.cian);tx(k,'{ }',140,146,110,C.navy)})
const conH=etiqueta('CON',540,600,80,104,'#FFFDF6',C.azul),sello2=P(540,1000,120,760,760*iBurp.height/iBurp.width,(k,w,h)=>k.drawImage(iBurp,0,0,w,h),0)
const cinta=[-1,1].map(d=>etiqueta('PRÁCTICA · AUDITORÍA WEB · APIs ·',540,d<0?1240:1400,d<0?95:90,52,d<0?C.navy:'#fff',d<0?C.sol:C.coral,30,1300))
const s1=etiqueta('ASISTIDA POR',540,470,80,72,C.navy,C.hueso),s2=etiqueta('INTELIGENCIA',540,620,90,100,'#FFFDF6',C.navy),s3=etiqueta('ARTIFICIAL',540,780,100,100,'#FFFDF6',C.coral)
const bot2=P(540,1210,150,300,350,robot),orb=[...Array(5)].map((_,i)=>P(540,1210,130,110,110,(k)=>{cir(k,55,55,55,[C.sol,C.coral,C.cian,C.azul,C.verde][i]);tx(k,['{ }','✓','?','!','#'][i],55,59,54,'#fff')},7))
// calendario que se arranca
const cab=etiqueta('ENERO 2027',540,610,100,88,'#FFFDF6',C.coral,60)
const dia=d=>P(540,960,60+(14-d)*6,620,600,(k,w,h)=>{rr(k,0,0,w,h,36,C.hueso);for(const x of[150,470])cir(k,x,40,18,C.navy);tx(k,String(d),w/2,h/2+20,330,d==14?C.coral:C.navy);if(d==14)tx(k,'JUEVES',w/2,h-70,70,C.navy)})
const dias=[11,12,13,14].map(dia),aro=P(540,945,130,540,310,(k,w,h)=>{k.strokeStyle=C.azul;k.lineWidth=20;k.lineCap='round';k.beginPath();k.ellipse(w/2,h/2,w/2-14,h/2-14,-.06,.2,6.4);k.stroke()},0)
const este=etiqueta('APUNTA LA FECHA',540,420,110,62,C.navy,C.hueso),jue=etiqueta('JUEVES 14 DE ENERO',540,1420,140,66,'#FFFDF6',C.navy)
// horarios y docente
const polar=P(540,640,110,500,600,(k,w,h)=>{rr(k,0,0,w,h,18,C.hueso);rr(k,30,30,w-60,420,10,C.celeste);k.save();k.beginPath();k.rect(30,30,w-60,420);k.clip();const a=430/iDoc.height;k.drawImage(iDoc,w/2-iDoc.width*a/2,40,iDoc.width*a,430);k.restore();tx(k,'DOCENTE',w/2,485,30,C.coral);tx(k,'Ing. Galo Marcelo',w/2,527,38,C.navy);tx(k,'Sanmartín',w/2,570,38,C.navy)})
const tape=P(540,345,135,230,66,(k,w,h)=>rasgado(k,0,0,w,h,C.sol,10),0)
const esp=etiqueta('Especialista en backend, APIs y seguridad',540,985,120,34,'#FFFDF6',C.navy)
const bandera=(k,x,y,p)=>{k.save();k.beginPath();k.roundRect(x,y,66,44,7);k.clip();const[a,b,c]={pe:['#D91023','#fff','#D91023'],mx:['#006847','#fff','#CE1126'],bo:['#D52B1E','#F9E300','#007934'],ar:['#74ACDF','#fff','#74ACDF']}[p];const hz=p=='bo'||p=='ar';[a,b,c].forEach((col,i)=>{k.fillStyle=col;hz?k.fillRect(x,y+i*44/3,66,44/3+1):k.fillRect(x+i*22,y,23,44)});k.restore()}
const RELOJ=[['pe',6,'PERÚ','Ecuador · Colombia · Panamá',295,1175],['mx',5,'MÉXICO','',785,1175],['bo',7,'BOLIVIA','',295,1420],['ar',8,'ARGENTINA','',785,1420]].map(([f,h,n,sub,x,y],i)=>{
  const t=P(x,y,80+i*3,450,210,(k,w)=>{rr(k,0,0,w,210,30,i?C.hueso:C.sol);cir(k,100,105,80,C.navy);cir(k,100,105,66,'#fff');for(let j=0;j<12;j++){const a=j/12*2*PI;cir(k,100+Math.cos(a)*53,105+Math.sin(a)*53,4,C.navy)}
    bandera(k,200,26,f);tx(k,h+':00',200,112,62,C.navy,'left');tx(k,'p. m.',390,120,24,C.azul,'left',800);tx(k,n,200,162,30,C.coral,'left');if(sub)tx(k,sub,225,194,17,C.navy,'center',800)},8)
  const aguja=(l,g,c)=>{const q=P(x-125,y,140,g+4,l+4,k=>rr(k,2,0,g,l,g/2,c),0);q.m.position.y=l/2-6;return q}
  return{t,x,y,h,hh:aguja(46,13,C.navy),mm:aguja(62,9,C.coral)}})
// ---------- 6. inscripción y sorteo
const E5=grupoE()
const logoF=P(540,200,60,520,520*iLogo.height/iLogo.width,k=>k.drawImage(iLogo,0,0,520,520*iLogo.height/iLogo.width),0);logoF.m.castShadow=false
const i1=letras('¡INSCRÍBETE',540,450,90,116,'#FFFFFF',0),i2=letras('GRATIS!',540,605,100,150,C.cian,0)
const becas=etiqueta('SORTEO DE BECAS',540,790,100,70,C.navy,C.sol),medias=etiqueta('Y MEDIAS BECAS',540,900,110,58,'#FFFDF6',C.azul)
const tombola=P(540,1205,80,420,420,(k,w)=>{cir(k,210,210,210,C.cian);for(let i=0;i<8;i+=2){k.fillStyle=C.coral;k.beginPath();k.moveTo(210,210);k.arc(210,210,178,i*PI/4,(i+1)*PI/4);k.fill()}cir(k,210,210,62,C.sol);tx(k,'★',210,216,78,C.navy)})
const pie=P(540,1430,60,360,150,(k,w,h)=>{poli(k,[[70,0],[w-70,0],[w,h],[0,h]],C.navy)}),punta=P(540,985,150,70,70,flecha(C.navy),7)
const boletos=[...Array(8)].map((_,i)=>P(540,1205,130,150,80,(k,w,h)=>{rr(k,0,0,w,h,12,[C.sol,C.hueso,C.coral][i%3]);tx(k,i%2?'BECA':'½ BECA',w/2,h/2+3,30,C.navy)},6))
const fecha=etiqueta('JUEVES 14 DE ENERO · 6:00 p. m. PERÚ',540,1545,150,46,'#FFFDF6',C.navy)
const cursor=P(830,1620,230,130,170,(k)=>poli(k,[[0,0],[125,108],[72,112],[105,165],[72,170],[44,120],[0,155]],C.navy),10)
grupo=scene
// ---------- animación
const sal=(o,q,a,p=.035)=>suelta(o,q,a,p),esconde=(l,v)=>l.forEach(p=>p.g.visible=p.g.visible&&v)
const PU=pal('sorteo')+.35
function anima(t,q){piezas.forEach(p=>p.g.visible=false);const n=FONDOS.filter(f=>t>=f[0]).length-1
  velo=FONDOS[n][1]
  cortinas.forEach((c,i)=>{const T0=FONDOS[i+1][0],u=(t-T0)/.26;c.g.visible=Math.abs(u)<1;const d=i%3==2?0:(i%2?-1:1);pon(c,{x:540+d*u*1750,y:960+(d?0:-u*2300),rz:.05*(i%2?1:-1)},q);c.g.visible=Math.abs(u)<1})
  
  E1.visible=t<T1;E2.visible=t>=T1&&t<T2;E3.visible=t>=T2&&t<T3;E4.visible=t>=T3&&t<T4;E5.visible=t>=T4
  const pd=pal('detras'),pn=pal('nunca')
  if(E1.visible){sal(t1,q,.08);sal(t2,q,.42);sal(t3,q,pd);sal(t4,q,pd+.4);esconde([...t1,...t2],q<pd-.05);esconde([...t3,...t4],q>=pd)
    const ab=back(lin(pd,pd+.55,q),1.2),z=.84*(1+.08*ss(pn,T1,q))
    pon(tel,{y:1090,s:q<.35?z*(1+.04*Math.sin(q*18)):z},q);pon(dentro,{y:1090,s:z,v:q>=pd},q);tel.g.visible=true
    hojas.forEach(h=>{h.g.visible=q>=pd-.1;h.g.position.set(h.d*h.w*z,H/2-1090,56);h.g.scale.set(z,z,1);h.g.rotation.y=h.d*1.25*ab})
    ;[eng1,eng2].forEach((e,i)=>brota(e,q,pd+.2+i*.15,{s:z,rz:q*(i?-2.2:1.6)}))
    bolita.forEach((b,i)=>{const u=(q*.8+i/6)%1;pon(b,{x:540+Math.sin(i*2.4+u*6)*170*z,y:lerp(1430,760,u),v:q>pd+.3},q)})
    const to=ss(0,.14,q)*(1-ss(.5,.9,q));pon(mano,{x:lerp(860,590,to),y:lerp(1310,1250,to),s:.8,rz:.35-.2*to,v:q<pd+.1},q)
    const v=lin(.18,1.5,q);pon(caja,{x:540+Math.sin(v*PI)*330-v*200,y:lerp(1340,760,eo(v)),s:back(lin(.18,.5,q))*1.1,rz:v*7,v:q>=.18&&q<pd},q)
    chis.forEach((c,i)=>{if(i>=0)return;const a=q-.14,an=i/18*2*PI;pon(c,{x:540+Math.cos(an)*a*(520+(i%3)*150),y:1340+Math.sin(an)*a*560-500*a+900*a*a,rz:a*9+i,v:a>0&&a<1},q)})}
  if(E2.visible){const fa=TF,roto=q>=fa+.05,pa=pal('apis')-.2,pe=pal('expuesta')-.1
    sal(b1,q,T1+.15);sal(b2,q,pa,.07);esconde([...b1,...b2],q<fa);sal(f1,q,fa+.1);golpe(f2,q,pe)
    cae(srv,q,T1+.1);desliza(app,q,T1+.15,-1,{y:1370,s:.75});brota(n1,q,T1+.5);brota(n2,q,T1+.6,{v:q<fa});golpe(api,q,pa,{v:q<fa+.3,rz:Math.sin(q*4)*.08,y:1110,s:.74+.03*Math.sin(q*8)})
    puntos.forEach((L,j)=>L.forEach((p,i)=>{const caida=j==1&&roto&&i>4&&i<12,a=q-fa-(i-5)*.04;brota(p,q,T1+.35+i*.035,caida&&a>0?{y:p.y+a*a*1500,x:p.x+a*180}:{})}))
    cargas.forEach((c,i)=>{const d=i%2,u=(Math.max(0,q-T1)*.36+Math.floor(i/2)/3+d*.16)%1,p=(d?CD:CI).getPointAt(d?1-u:u);pon(c,{x:p.x,y:p.y,s:.85,rz:Math.sin(q*6+i)*.05,v:q>T1+.8&&!roto},q)})
    golpe(rotura,q,fa+.05,{v:q<fa+.8,s:1+.12*Math.sin(q*16),rz:q*1.5,x:CD.getPointAt(.5).x,y:CD.getPointAt(.5).y})
    const o=CD.getPointAt(.5);sueltos.forEach((s,i)=>{const u=lin(fa+.15+i*.13,fa+.75+i*.13,q);pon(s,{x:lerp(o.x,s.x,eo(u)),y:lerp(o.y,s.y,u)-Math.sin(u*PI)*220+Math.sin(q*3+i)*9,s:.3+.7*u,rz:(1-u)*5+(i%2?.07:-.07),v:u>0},q)})
    const en=back(lin(pe-.3,pe+.2,q),1.2);pon(lad,{x:lerp(1400,860,en),y:1290+Math.sin(q*5)*8,s:.72,v:q>pe-.3},q)
    const ag=ss(pe+.4,pe+1,q),ti=ss(pe+1.2,pe+1.9,q);pon(garra,{x:lerp(1150,840,ag),y:lerp(1450,1090,ag)+ti*150,v:q>pe+.4},q)
    if(ag>.9){const s=sueltos[1];pon(s,{x:s.x,y:s.y+ti*150,rz:0},q)}}
  if(E3.visible){const pb=pal('burp')-.25,pia=pal('inteligencia')-.2,pi=pal('identificar'),hit=q>pi+.35,pr=pal('puedes')
    const e=back(lin(T2+.15,T2+.6,q),1.2);pon(ui,{y:lerp(2500,940,e),s:ZU},q)
    golpe(sello,q,pb,{v:q<pi});golpe(halla,q,pi+.05)
    const ia=pal('artificial'),[bx,by]=enUI(940,546),va=ss(pia,ia,q),pulso=hopn(q,ia,.25)
    pon(clic,{x:lerp(1150,bx+40,va),y:lerp(1600,by+55,va),s:1-.2*pulso,v:q>pia&&q<pi},q)
    brota(boton,q,ia+.12,{v:q<pi+.3,s:1+.05*Math.sin(q*9)})
    brota(hallazgo,q,pi+.3)
    desliza(bot,q,pia,1,{x:895,y:1385+Math.sin(q*4)*6,s:.55,v:q<pi+.3})
    const m=lin(pb+.2,pia+.2,q)
    lu.g.visible=false;if(0)brota(lu,q,pb+.3,{x:lerp(280,760,m),y:930+Math.sin(m*PI*2)*130,z:200,v:q<pia+.2})
    if(0)golpe(esc,q,pal('vulnerabilidades')+.1,{x:165,y:1380,s:.72})}
  if(E4.visible){const tg=pal('gratuito')-.15
    if(t<TA){golpe(nuevo,q,T3+.15,{rz:0});sal(taller,q,pal('taller')-.2,.06);golpe(gratis,q,tg,{rz:0,s:1+.04*Math.sin(q*11)})}
    else{rayos.g.visible=nuevo.g.visible=gratis.g.visible=false;esconde(taller,false)}
    const en=(o,v)=>{if(!v)o.g.visible=false}
    const A=t>=TA&&t<TB;golpe(a1,q,TA+.1,{rz:0});desliza(a2,q,pal('web')-.15,-1,{rz:0});desliza(a3,q,pal('apis',1)-.35,1,{rz:0});brota(nav,q,TA+.45,{rz:0});brota(enchufe,q,TA+.65,{rz:q*1.2});[a1,a2,a3,nav,enchufe].forEach(o=>en(o,A))
    const B=t>=TB&&t<TI;golpe(conH,q,TB+.05);cinta.length=0;{const u=eo(lin(TB+.1,TB+.55,q));pon(sello2,{ry:(1-u)*PI*2,s:.3+.7*back(lin(TB+.1,TB+.55,q)),v:q>=TB+.1},q)}
    cinta.forEach((c,i)=>pon(c,{x:540+(i?1:-1)*(120-(q-TB)*260),rz:i?.07:-.07,v:q>=TB+.2},q));[conH,sello2,...cinta].forEach(o=>en(o,B))
    const I=t>=TI&&t<TD;golpe(s1,q,TI+.05,{rz:0});golpe(s2,q,pal('inteligencia',1)-.15,{rz:0});golpe(s3,q,pal('artificial',1)-.15,{rz:0})
    brota(bot2,q,TI+.2,{y:1210-hopn(q,TI+.8,.4)*90,rz:Math.sin(q*5)*.08});orb.forEach((o,i)=>{const a=q*2.2+i*2*PI/5;brota(o,q,TI+.4+i*.09,{x:540+Math.cos(a)*350,y:1210+Math.sin(a)*190,z:Math.sin(a)>0?200:90})});[s1,s2,s3,bot2,...orb].forEach(o=>en(o,I))
    const Dd=t>=TD&&t<TH,c14=pal('14')-.05;golpe(este,q,TD+.05);cae(cab,q,TD+.1)
    dias.forEach((d,i)=>{const ta=i<3?c14-.42+i*.14:99,a=q-ta;pon(d,a>0?{x:540+(i%2?1:-1)*a*1700,y:960+a*a*3000-a*600,rz:(i%2?-1:1)*a*4,z:d.z+a*300,v:a<.7}:{y:960,v:q>=TD+.15,rz:i<3?(i-1)*.025:0,s:i==3?1+.12*hopn(q,c14+.05,.35):1},q)})
    golpe(aro,q,c14+.25);golpe(jue,q,pal('enero')-.1,{rz:0});[este,cab,aro,jue,...dias].forEach(o=>en(o,Dd))
    const Hh=t>=TH;const u=back(lin(TH+.05,TH+.5,q),1.3);pon(polar,{y:lerp(-500,650,u),rz:-.05+Math.sin((q-TH)*5)*.09*Math.exp(-(q-TH)*1.6),v:Hh},q);golpe(tape,q,TH+.45,{rz:0,v:Hh});golpe(esp,q,TH+.55,{v:Hh});en(polar,Hh)
    RELOJ.forEach((R,i)=>{const a=TH+.3+i*.16,s=back(lin(a,a+.35,q)),v=Hh&&q>=a,giro=1-eo(lin(a,a+1,q))
      pon(R.t,{s,v},q);pon(R.hh,{x:R.x-125,s,v,rz:-(R.h/12)*2*PI+giro*4*PI},q);pon(R.mm,{x:R.x-125,s,v,rz:giro*24*PI},q)})}
  if(E5.visible){const so=pal('sorteo')-.15
    cae(logoF,q,T4+.1);sal(i1,q,T4+.2,.03);sal(i2,q,pal('inscribete')+.45,.05);golpe(becas,q,so,{rz:0,s:1+.03*Math.sin(q*9)});golpe(medias,q,so+.45,{rz:0})
    const gi=q<PU+1.4?lin(so,PU+1.4,q):1;brota(tombola,q,T4+.35,{rz:-eo(gi)*9*PI-(q>PU+1.4?(q-PU-1.4)*.5:0)});brota(pie,q,T4+.3);brota(punta,q,T4+.6,{y:988+Math.sin(q*14)*5})
    boletos.forEach((b,i)=>{const a=q-so-.2-i*.09,d=i%2?1:-1,v=a>0&&a<.85;pon(b,{x:540+d*a*(260+(i%4)*120),y:1220-a*(380-(i%3)*60)+a*a*760,rz:d*a*6+i,z:130+a*120,v},q)})
    golpe(fecha,q,pal('becas')+.2)
    const c=ss(PU+.4,PU+1.1,q),pulso=hopn(q,PU+1.15,.25);pon(cursor,{x:lerp(1250,930,c),y:lerp(1900,1680,c),s:1-.18*pulso,v:q>PU+.4},q)
    if(q>PU+1.15)pon(fecha,{s:1-.08*pulso+.015*Math.sin(q*7)},q)}
  // cámara en mano: deriva y empujón en cada cambio de escena
  const T0=FONDOS[n][0],k=Math.exp(-Math.max(0,t-T0)*3.2),largo=(FONDOS[n+1]?.[0]??DUR)-T0
  cam.position.set(Math.sin(t*.9)*8,Math.cos(t*.7)*6,D*(1-.022*((t-T0)/largo))+k*60);cam.lookAt(cam.position.x,cam.position.y,0);cam.updateProjectionMatrix()}
function hopn(t,a,d){return Math.sin(PI*lin(a,a+d,t))}
// ---------- subtítulos y logo
const sub=[];{let c=[];const f=()=>{if(c.length)sub.push(c);c=[]};PAL.forEach(p=>{if(c.reduce((a,x)=>a+x.text.length+1,0)+p.text.length>30)f();c.push(p);if(/[.?!,]$/.test(p.text))f()});f()}
const cv=lienzo(W,H),cx=cv.getContext('2d')
function encima(t,q){if(t>=T4)return
  const w=360,h=w*iLogo.height/iLogo.width;cx.drawImage(iLogo,(W-w)/2,114,w,h)
  if(t>=T3)return
  const i=sub.findIndex((g,i)=>t>=g[0].start-.06&&t<Math.min(g.at(-1).end+.35,sub[i+1]?sub[i+1][0].start-.06:99));if(i<0)return
  cx.font='800 56px Montserrat';cx.textAlign='left';cx.textBaseline='alphabetic';cx.lineJoin='round';const sp=cx.measureText(' ').width,L=[[]];let x0=0;for(const p of sub[i]){const a=cx.measureText(p.text).width;if(x0+a>900){L.push([]);x0=0}L.at(-1).push([p,a]);x0+=a+sp}
  L.forEach((l,j)=>{let x=(W-l.reduce((a,p)=>a+p[1]+sp,-sp))/2;for(const[p,a]of l){cx.lineWidth=15;cx.strokeStyle='#092A60';cx.strokeText(p.text,x,1600+j*72);cx.fillStyle=t>=p.start-.03&&t<p.end+.05?'#4DC4D3':'#FFFDF6';cx.fillText(p.text,x,1600+j*72);x+=a+sp}})}
window.DUR=DUR
window.dibuja=async(t,N,cal=.95)=>{const q=Math.floor(t*12+1e-4)/12;anima(t,q);await cuadro(t);r.render(scene,cam);cx.drawImage(r.domElement,0,0);encima(t,q);return cv.toDataURL('image/jpeg',cal).split(',')[1]}
document.body.append(cv);window.LISTO=1
