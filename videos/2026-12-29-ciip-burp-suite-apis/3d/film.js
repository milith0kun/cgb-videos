// Taller Auditoría Web y de APIs con Burp Suite (CIIP LATAM, 14-01-2027). Estilo plastilina, 39 s.
// casa (compra) → APIs → falla → Burp Suite + IA → cartel del taller → inscripción y sorteo
import {THREE,Motor,clay,mano,M,G,C,cl,lerp,ss,lin,ei,eo,back,curva,nacer,texto,saleTexto,vaTexto,cargarFuente,uBoil,ruido,W,H,paleta} from './engine.js'
import {Ingeniero} from './personaje.js'
import * as K from './mundo.js'
import {Voladuras} from './explosion.js'
import {PAL,DUR} from './tiempos.js'
export const palabra=(s,n=0)=>PAL.filter(p=>p.text.toLowerCase().normalize('NFD').replace(/[^a-z0-9]/g,'')===s)[n].start
paleta('ciip');await cargarFuente();await document.fonts.load('800 60px Montserrat');await document.fonts.load('600 40px Montserrat')
const img=src=>new Promise((r,e)=>{const i=new Image();i.onload=()=>r(i);i.onerror=()=>e(Error('falta '+src));i.src=src})
const [iLogo,iDoc,iBurp]=await Promise.all(['marca/logo.png','docente-recorte.png','burp.png'].map(f=>img('../assets/'+f)))
const ROJO=0xe5533d,NAR=0xee642d,AM=0xf2b632
const T1=palabra('las')-.12,T2=palabra('herramientas')-.4,T3=palabra('aprende')-.15,T4=palabra('inscribete')-.35,FA=palabra('falla')
const mo=new Motor(),s=mo.s,cam=mo.cam
const antes=s.children.length;K.estudio(s);const FONDO=s.children[antes].material
const vec=(x,y,z)=>new THREE.Vector3(x,y,z),S=(r,m,x,y,z,p)=>M(new THREE.SphereGeometry(r,24,16),m,x,y,z,p)
const bl=clay(C.blanco),tq=clay(C.turq),az=clay(C.azul),ac=clay(C.verde),os=clay(0x0b1c38),rj=clay(ROJO),am=clay(AM),gl=clay(0x8ff0ff,{emi:0x4DC4D3,ei:1.6}),gr=clay(0x8fa5bd)
// ---------- utilidades
function lienzo(w,h,draw){const c=document.createElement('canvas');c.width=w;c.height=h;const k=c.getContext('2d');draw(k,w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return{c,k,t}}
const plano=(t,w,h,p,x=0,y=0,z=0)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({map:t,transparent:true,fog:false,color:0xe4e4e4,depthWrite:false}));m.position.set(x,y,z);p.add(m);return m}
const foto=(i,w,p,x,y,z)=>{const h=w*i.height/i.width;return plano(lienzo(1400,Math.round(1400*h/w),(k,W2,H2)=>{k.imageSmoothingQuality='high';k.drawImage(i,0,0,W2,H2)}).t,w,h,p,x,y,z)}
const rr=(k,x,y,w,h,r,c)=>{k.fillStyle=c;k.beginPath();k.roundRect(x,y,w,h,r);k.fill()}
const tx=(k,s2,x,y,px,c,al='left',p=800)=>{k.font=`${p} ${px}px Montserrat`;k.textAlign=al;k.fillStyle=c;k.fillText(s2,x,y);k.textAlign='left'}
const T=(str,x,y,z,t,m=bl,p=s,an=4.6)=>{const g=texto(str,{mat:m,t});g.scale.setScalar(Math.min(1,an/g.userData.an));g.position.set(x,y,z);p.add(g);return g}
const sale=(g,q,a,b=99,paso=.022)=>{saleTexto(g,q,a,paso,.3);if(q>b)vaTexto(g,q,b,.22)}
const pop=(o,q,a,d=.35,e=1)=>nacer(o,q,a,d,e)
// ---------- 1. casa: compra desde el celular
const A=G(s),madera=clay(0xb9794c),sofa=G(A,-1.25,0,-1.9)
K.caja(2.6,.55,1.05,ac,sofa,0,.5,0,.22);K.caja(2.6,1.15,.34,ac,sofa,0,1.15,-.45,.17);for(const x of[-1.35,1.35])K.caja(.36,.95,1.1,ac,sofa,x,.62,0,.17);K.caja(.75,.6,.24,am,sofa,-.6,1.08,-.18,.12)
const mac=G(A,2.25,0,-2.3);K.cil(.34,.24,.55,clay(0xc4673f),mac,0,.28,0);for(let i=0;i<9;i++){const h=S(.3,clay(i%2?0x2f9e78:0x1f7a63),Math.sin(i*2.4)*.34,.85+i*.17,Math.cos(i*2.4)*.2,mac);h.scale.set(.55,1.1,.3);h.rotation.z=-Math.sin(i*2.4)*.7}
const vent=G(A,-1.55,4.0,-4);K.caja(2.0,2.2,.12,bl,vent,0,0,0,.08);K.caja(1.74,1.94,.06,clay(0x6fc7e8,{emi:0x2f7f9f,ei:.5}),vent,0,0,.08,.04);K.caja(.08,1.94,.05,bl,vent,0,0,.14,.02,0);K.caja(1.74,.08,.05,bl,vent,0,0,.14,.02,0);S(.22,am,.4,.45,.13,vent).scale.z=.3
const alf=M(new THREE.CylinderGeometry(2.4,2.4,.05,64),clay(0x1d4f8a),0,.025,.3,A);alf.scale.z=.62
const tel=G(A,.82,1.1,.1);K.cil(.75,.9,1.05,az,A,.82,.52,.1,40);K.caja(2.24,4.25,.3,os,tel,0,2.12,0,.3,.01)
const tienda=lienzo(600,1180,k=>{rr(k,0,0,600,1180,50,'#F9FAFB');rr(k,0,0,600,150,50,'#092A60');tx(k,'Mi tienda',300,100,56,'#fff','center')
  rr(k,50,200,500,470,36,'#dfeaf3');k.fillStyle='#146287';k.beginPath();k.moveTo(120,520);k.bezierCurveTo(130,380,230,360,280,440);k.bezierCurveTo(350,500,470,470,490,540);k.lineTo(490,560);k.lineTo(120,560);k.fill();rr(k,110,558,395,42,20,'#092A60');k.strokeStyle='#fff';k.lineWidth=14;for(let i=0;i<3;i++){k.beginPath();k.moveTo(265+i*42,455+i*18);k.lineTo(240+i*42,505+i*16);k.stroke()}
  tx(k,'Zapatillas',60,760,54,'#092A60');rr(k,60,795,360,30,15,'#c4d3e0');rr(k,60,845,260,30,15,'#c4d3e0');rr(k,50,930,500,170,85,'#4DC4D3');tx(k,'COMPRAR',300,1040,76,'#092A60','center')})
const puertas=[-1,1].map(d=>{const h=G(tel,d*1.01,2.12,.37),t=tienda.t.clone();t.repeat.set(.5,1);t.offset.set(d<0?0:.5,0);t.needsUpdate=true
  K.caja(1.0,3.9,.05,os,h,-d*.5,0,-.035,.02,0);plano(t,1.01,3.9,h,-d*.505,0,.005);return h})
const onda=M(new THREE.TorusGeometry(.3,.035,10,48),gl,0,.95,.46,tel)
const red=G(tel,0,2.12,.18);K.caja(2.0,3.9,.02,clay(0x04122b),red,0,0,0,.01,0)
const nodos=[[-.6,1.5],[.55,1.2],[0,.45],[-.65,-.25],[.62,-.4],[0,-1.15],[-.5,-1.6],[.55,-1.6]]
const barra=(a,b,m,p,r=.025)=>{const d=b.clone().sub(a),o=M(new THREE.CylinderGeometry(r,r,d.length(),8),m,0,0,0,p);o.position.copy(a).add(b).multiplyScalar(.5);o.quaternion.setFromUnitVectors(vec(0,1,0),d.normalize());return o}
const links=[[0,2],[1,2],[2,3],[2,4],[3,5],[4,5],[5,6],[5,7],[0,1]]
for(const[a,b]of links)barra(vec(...nodos[a],.08),vec(...nodos[b],.08),ac,red)
const bolas=nodos.map((p,i)=>S(i==2?.22:.13,i%3?gl:am,p[0],p[1],.12,red))
const via=links.map(()=>S(.075,bl,0,0,.16,red)),eng=[K.engranaje(.36,tq),K.engranaje(.25,am)];eng[0].position.set(.62,.35,.14);eng[1].position.set(-.62,.7,.14);red.add(...eng)
const paquete=(p,m=madera,e=1)=>{const g=G(p);K.caja(.55*e,.45*e,.45*e,m,g,0,0,0,.05,.008);K.caja(.12*e,.47*e,.47*e,tq,g,0,0,0,.01,0);return g}
const caj=paquete(A)
const chispas=[...Array(16)].map((_,i)=>K.caja(.13,.13,.04,[tq,am,bl,rj][i%4],A,0,0,0,.02,0))
const a1=T('¿COMPRASTE',0,6.55,.4,.68,bl,A),a2=T('POR INTERNET?',0,5.8,.4,.62,tq,A)
const a3=T('MIRA LO QUE',0,6.55,.4,.64,bl,A),a4=T('PASA DETRÁS',0,5.8,.4,.68,am,A)
const I=new Ingeniero(s,{casco:false,tiras:false,chaleco:0xf2b632,ropa:0x146287})
const I2=new Ingeniero(s,{casco:false,tiras:false,chaleco:0x1b2233,ropa:0x161c2b,piel:0xd69a72,pelo:0x111111})
const capucha=M(new THREE.SphereGeometry(.66,48,32,Math.PI/2+1.05,Math.PI*2-2.1,0,2.35),clay(0x161c2b,{side:2}),0,.50,-.04,I2.cab)
// ---------- 2 y 3. APIs entre tu app y el servidor; luego la falla
const B=G(s),cel=G(B,0,.75,.35);K.caja(1.25,1.95,.22,os,cel,0,.98,0,.2,.008);plano(tienda.t,1.07,1.76,cel,0,.98,.125)
const srv=G(B,0,4.15,0),luces=[];for(let i=0;i<3;i++){K.caja(2.1,.46,.8,i==1?az:ac,srv,0,i*.52,0,.12);for(let j=0;j<3;j++)luces.push(S(.055,j?gl:am,-.75+j*.2,i*.52,.43,srv));K.caja(.6,.08,.04,os,srv,.55,i*.52,.42,.01,0)}
const cur=d=>new THREE.CatmullRomCurve3([vec(d*.55,d<0?2.55:4.15,.3),vec(d*1.55,d<0?2.9:4.15,.4),vec(d*1.8,3.3,.45),vec(d*1.55,d<0?4.1:2.7,.4),vec(d*(d<0?1.0:.66),d<0?4.6:2.0,d<0?.2:.45)])
const Ci=cur(-1),Cd=cur(1)
const tramo=(c,a,b,m,p)=>{const pts=[...Array(25)].map((_,i)=>c.getPointAt(lerp(a,b,i/24)));return M(mano(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts),48,.13,14),.008,5),m,0,0,0,p)}
tramo(Ci,0,1,tq,B);tramo(Cd,0,.38,tq,B);tramo(Cd,.62,1,tq,B);const medio=tramo(Cd,.38,.62,tq,B),pm=Cd.getPointAt(.5)
const cara=(dib,w=.5,h=.4,m=bl)=>{const g=G();K.caja(w,h,.1,m,g,0,0,0,.05,.004);plano(lienzo(500,400,dib).t,w*.9,h*.9,g,0,0,.062);return g}
const carrito=k=>{k.strokeStyle='#092A60';k.lineWidth=34;k.lineJoin='round';k.beginPath();k.moveTo(60,80);k.lineTo(130,90);k.lineTo(175,265);k.lineTo(390,265);k.lineTo(435,140);k.lineTo(150,140);k.stroke();for(const x of[205,365]){k.fillStyle='#092A60';k.beginPath();k.arc(x,335,34,0,7);k.fill()}}
const tarjeta=k=>{rr(k,30,60,440,280,34,'#146287');rr(k,70,130,100,76,14,'#f2b632');for(let i=0;i<4;i++)rr(k,70+i*100,250,80,28,8,'#fff')}
const sobre=k=>{rr(k,40,80,420,250,20,'#fff');k.strokeStyle='#092A60';k.lineWidth=26;k.strokeRect(50,90,400,230);k.beginPath();k.moveTo(55,95);k.lineTo(250,240);k.lineTo(445,95);k.stroke()}
const carne=k=>{rr(k,30,60,440,280,34,'#4DC4D3');k.fillStyle='#092A60';k.beginPath();k.arc(140,160,54,0,7);k.fill();rr(k,70,225,140,80,40,'#092A60');for(let i=0;i<3;i++)rr(k,250,130+i*60,180-i*30,30,10,'#fff')}
const paquetes=[carrito,tarjeta,carrito,sobre,carne,sobre].map(f=>{const g=cara(f,.62,.5);B.add(g);return g})
const api=G(B,0,3.05,.6);M(mano(new THREE.CylinderGeometry(.86,.86,.3,48),.012,3),am,0,0,0,api).rotation.x=Math.PI/2;M(new THREE.TorusGeometry(.86,.09,12,60),bl,0,0,.15,api);const apit=texto('API',{t:.72,mat:az});apit.position.set(0,-.25,.33);api.add(apit)
const rot=(txt,p,x,y,z)=>{const c=lienzo(600,150,k=>{rr(k,4,4,592,142,70,'#F9FAFB');tx(k,txt,300,100,68,'#092A60','center')});return plano(c.t,1.5,.375,p,x,y,z)}
const e1=rot('TU APP',B,-1.55,1.4,.9),e2=rot('SERVIDOR',B,0,5.55,.5)
const b1=T('TUS APPS USAN',0,6.75,.4,.52,bl,B),b2=T('APIs',0,5.95,.4,.86,tq,B)
const c1=T('UNA FALLA',0,6.45,.6,.66,rj,B),c2=T('EXPONE TUS DATOS',0,5.8,.6,.46,bl,B)
const bicho=G(B);{const c=S(.34,rj,0,0,0,bicho);c.scale.set(1,1.2,.62);S(.2,os,0,.42,.02,bicho);barra(vec(0,.3,.21),vec(0,-.38,.2),os,bicho,.022);for(const[x,y]of[[-.15,.08],[.16,-.02],[-.11,-.2],[.13,.2]])S(.06,os,x,y,.19,bicho)
  for(const d of[-1,1]){for(const y of[.2,0,-.22])barra(vec(d*.27,y,0),vec(d*.55,y*1.6,.04),os,bicho,.035);barra(vec(d*.09,.55,0),vec(d*.27,.8,0),os,bicho,.025);S(.05,os,d*.27,.8,0,bicho);S(.05,bl,d*.08,.47,.19,bicho)}}
const llave=()=>{const g=G();M(new THREE.TorusGeometry(.17,.07,12,32),am,-.2,0,0,g);K.caja(.45,.1,.1,am,g,.18,0,0,.03,0);for(const x of[.25,.37])K.caja(.07,.14,.08,am,g,x,-.1,0,.02,0);return g}
const datos=[cara(tarjeta,.9,.66),cara(carne,.9,.66),llave(),cara(sobre,.8,.6),cara(tarjeta,.7,.52),llave()];datos.forEach(d=>B.add(d))
const DEST=[[-1.5,1.9,1.2],[1.55,1.0,1.3],[-.95,4.9,1.1],[1.65,4.6,.9],[.9,1.75,1.5],[-1.7,3.6,1.0]]
const alarma=G(srv,0,1.45,0);K.cil(.2,.24,.14,os,alarma,0,0,0);S(.19,clay(0xff6a4d,{emi:0xff3b20,ei:2.2}),0,.14,0,alarma)
// ---------- 4. Burp Suite + IA
const D=G(s);const mesa=G(D,.0,0,-.2);K.caja(5.0,.2,2.4,madera,mesa,0,1.42,0,.08);for(const x of[-2.2,2.2])K.caja(.2,1.35,.2,os,mesa,x,.68,.7,.06)
const ui=lienzo(1040,642,()=>{})
function pintaUI(t){const k=ui.k,q=palabra('identificar'),hit=t>q+.35
  rr(k,0,0,1040,642,0,'#071a3c');rr(k,0,0,1040,84,0,'#0f2c5c');k.drawImage(iBurp,18,14,143,56)
  ;['Proxy','Repeater','Intruder','Scanner'].forEach((n,i)=>{const on=i==(t<palabra('puedes')?0:t<q?1:3);if(on)rr(k,190+i*208,18,196,66,14,'#4DC4D3');tx(k,n,288+i*208,64,32,on?'#062046':'#cfe0f2','center')})
  const L=[['GET /api/v1/pedidos/1043','#4DC4D3'],['Host: tienda.example','#cfe0f2'],['Accept: application/json','#cfe0f2'],['',''],['HTTP/1.1 200 OK','#f2b632'],['{ "pedido": 1043,','#fff'],['  "cliente": "otro usuario",','#fff'],['  "total": 189.90 }','#fff']]
  const n=Math.floor(lin(T2+.2,T2+2.3,t)*L.length+.01);L.slice(0,n).forEach(([l,c],i)=>{if(i==6&&hit){rr(k,24,128+i*60-42,990,60,12,'#e5533d')}tx(k,l,46,128+i*60,40,c,'left',600)})
  if(t>palabra('apoyo')&&t<q+.35){const y=100+((t*520)%520);const gr2=k.createLinearGradient(0,y-60,0,y);gr2.addColorStop(0,'rgba(77,196,211,0)');gr2.addColorStop(1,'rgba(77,196,211,.55)');k.fillStyle=gr2;k.fillRect(0,y-60,1040,60)}
  ui.t.needsUpdate=true}
const lap=K.laptop(D,ui.t);lap.position.set(0,1.52,-.25);lap.scale.setScalar(2.05);lap.userData.sc.material.color.set(0xeeeeee)
const marcaB=G(D,-.55,5.7,.2);K.caja(3.0,1.35,.18,bl,marcaB,0,0,0,.2,.006);foto(iBurp,2.7,marcaB,0,0,.1)
const masIA=G(D,1.6,5.65,.7);M(mano(new THREE.CylinderGeometry(.55,.55,.22,40),.01,4),tq,0,0,0,masIA).rotation.x=Math.PI/2;const iat=texto('+IA',{t:.4,mat:az});iat.position.set(0,-.14,.2);masIA.add(iat)
const robot=G(D);{const c=S(.55,bl,0,0,0,robot);c.scale.set(1.08,.95,.9);K.caja(.82,.42,.12,os,robot,0,.05,.47,.16,.004);for(const x of[-.18,.18])S(.085,gl,x,.07,.55,robot);K.cil(.025,.025,.3,gr,robot,0,.62,0);S(.11,am,0,.82,0,robot);for(const x of[-.62,.62]){S(.15,tq,x,-.05,0,robot)}K.cil(.2,.08,.22,tq,robot,0,-.62,0)}
const lupa=K.lupa();lupa.scale.setScalar(2.1);D.add(lupa)
const hall=T('ENCUENTRA FALLAS',0,5.7,.3,.48,am,D,4.1)
const escudo=G(D,1.5,2.0,1.7);{const f=new THREE.Shape();f.moveTo(0,.75);f.lineTo(.62,.48);f.quadraticCurveTo(.58,-.38,0,-.76);f.quadraticCurveTo(-.58,-.38,-.62,.48);f.closePath();const g=new THREE.ExtrudeGeometry(f,{depth:.16,bevelEnabled:true,bevelSize:.05,bevelThickness:.05,bevelSegments:3});M(g,tq,0,0,0,escudo);barra(vec(-.28,0,.27),vec(-.07,-.22,.27),bl,escudo,.075);barra(vec(-.07,-.22,.27),vec(.32,.25,.27),bl,escudo,.075)}
// ---------- 5. cartel
const TB=G(s,0,0,-.2),pl=(w,h,d,c,y,z)=>M(K.RB(w,h,d,.035,4),clay(c,{bump:.06,rough:.62}),0,y,z,TB)
pl(4.85,7.05,.16,0x0d3470,4.93,0);pl(4.85,1.0,.18,C.verde,7.95,.01);for(const x of[-1.8,1.8])K.cil(.022,.022,9,gr,TB,x,13,0,10,0)
foto(iLogo,2.5,TB,0,7.95,.12)
const tt=(str,x,y,t,m=bl,al='c',an=4.4)=>{const g=texto(str,{mat:m,t,al,fondo:.10,b:.35,fino:1});g.scale.setScalar(Math.min(1,an/g.userData.an));g.position.set(x,y,.10);TB.add(g);return g}
const pg=palabra('gratuito'),pa=palabra('auditoria'),pbu=palabra('burp',1),pia=palabra('inteligencia',1),pf=palabra('este')
const burpC=G(TB,.45,5.42,.14);K.caja(2.15,.95,.08,bl,burpC,0,0,0,.12,.004);foto(iBurp,1.95,burpC,0,0,.05)
const filas=[[tt('TALLER GRATUITO',0,7.02,.33,am),pg-.45],[tt('AUDITORÍA WEB',0,6.50,.44),pa],[tt('Y DE APIs',0,6.00,.44,tq),pa+.55],[tt('CON',-1.45,5.29,.36),pbu-.15],
 [tt('ASISTIDA POR',0,4.66,.23),pia-.7],[tt('INTELIGENCIA ARTIFICIAL',0,4.33,.27,tq),pia],
 [tt('14',-1.3,3.30,.95,am,'c',1.6),pf-.2],[tt('JUEVES',-.35,3.86,.25,tq,'l'),pf-.35],[tt('DE ENERO',-.35,3.53,.29,bl,'l'),pf-.1],[tt('DEL 2027',-.35,3.22,.25,bl,'l'),pf+.05],
 [tt('6:00 p. m. Perú · Ecuador · Colombia · Panamá',0,2.90,.19,bl),pia+.8],[tt('5:00 México · 7:00 Bolivia · 8:00 Argentina',0,2.62,.175,tq),pia+1.0],
 [tt('DOCENTE',-.6,2.20,.17,am,'l'),pia+1.2],[tt('Ing. Galo Marcelo',-.6,1.93,.23,bl,'l',2.8),pia+1.3],[tt('Sanmartín',-.6,1.67,.23,bl,'l',2.8),pia+1.4],[tt('Especialista en backend, APIs y seguridad',-.6,1.45,.125,tq,'l',2.8),pia+1.5]]
const mar=foto(iDoc,1.0,TB,-1.55,1.97,.12)
// ---------- 6. inscripción y sorteo
const F=G(s),logoF=foto(iLogo,2.9,F,0,7.7,.3)
const f1=T('¡INSCRÍBETE',0,6.1,.5,.7,bl,F),f2=T('GRATIS!',0,5.12,.5,.98,am,F)
const f3=T('SORTEO DE BECAS',0,4.28,.5,.47,tq,F),f4=T('Y MEDIAS BECAS',0,3.77,.5,.45,bl,F),f5=T('JUEVES 14 DE ENERO · 6:00 p. m. PERÚ',0,3.27,.5,.23,bl,F,4.5)
const bot=K.boton(F);bot.position.set(0,0,.9);bot.scale.setScalar(.82)
const regalos=[-1,1].map(d=>{const g=G(F,d*1.9,0,.7);K.caja(.85,.75,.8,d<0?tq:rj,g,0,.38,0,.1);K.caja(.16,.77,.82,am,g,0,.38,0,.02,0);const t=G(g,0,.76,0);K.caja(.98,.22,.92,d<0?tq:rj,t,0,.11,0,.06);K.caja(.18,.24,.94,am,t,0,.11,0,.02,0);for(const x of[-.14,.14]){const l=M(new THREE.TorusGeometry(.13,.055,10,28),am,x,.34,0,t);l.rotation.y=x*2}g.userData.t=t;return g})
const birr=G(F);K.caja(.72,.08,.72,os,birr,0,.18,0,.02,0).rotation.y=.78;K.cil(.26,.29,.24,os,birr,0,.03,0);barra(vec(0,.24,0),vec(.45,.22,.2),am,birr,.02);S(.07,am,.45,.08,.2,birr)
const conf=[...Array(70)].map((_,i)=>K.caja(.12,.2,.03,[tq,am,bl,rj][i%4],F,0,0,0,.02,0))
// ---------- voladuras que cambian de escena
const PT=[[0,.2],[-1.5,1.2],[1.5,1.2],[0,2.6],[-1.5,3.8],[1.5,3.8],[0,4.9],[-1.3,6.2],[1.3,6.2],[0,7.4],[0,-.6]]
const nube=(T0,c)=>PT.map(([x,y],i)=>({t:T0-.30+i*.018,p:[x,y,2.4],e:1.95,v:.82,n:78,g:.8,frio:1,rocas:0,c,k:i?0:.12}))
const V=new Voladuras(s,[...nube(T1,[0xeaf6fb,0x4DC4D3]),...nube(T2,[0xd7e9f2,0x2f6f9a]),...nube(T3,[0xf2f7f7,0x4DC4D3]),
 {t:FA+.05,p:[pm.x,pm.y,.6],alto:3,e:1.25,v:.9,k:.22,rocas:22},{t:T4-.05,p:[0,1,-3],e:2.6,v:1.2,k:.2,rocas:30,atras:1}])
// ---------- cámara: [t,posición,mirada,fov,foco]
const O=a=>a.map(([t,p,l,f,o])=>({t,p,l,f:[f],o}))
const base=(t,dx=0,dy=0,dz=0,ly=3.7,f=38,o=[0,3,.4])=>[t,[dx,3.7+dy,14+dz],[0,ly,0],f,o]
const pd=palabra('detras'),pn=palabra('nunca'),pi=palabra('identificar')
const cams=[[0,O([[0,[.5,3.3,12.8],[.1,3.5,0],38,[.1,1.8,1]],base(.9,.25,0,-.2),base(pd,-.3,0,0),[pn,[.2,3.6,13.4],[.1,3.6,0],38,[.8,3,.4]],[T1,[.8,3.3,7.4],[.82,3.25,0],34,[.82,3.2,.4]]])],
 [T1,O([base(T1,-1.3,-.6,-1),base(T1+1.6,0,0,.4),base(FA-.2,.6,0,0),[FA+.5,[.3,3.6,13.6],[.2,3.65,0],38,[pm.x,3.2,.5]],base(palabra('expuesta'),-.4,0,0),base(T2,.3,.2,-.6)])],
 [T2,O([[T2,[1.6,3.9,11.6],[0,3.7,0],38,[0,3,0]],base(palabra('burp')+.6,0,.2,0),base(palabra('apoyo'),-.9,.2,-.2),[pi+.2,[.2,3.8,12],[0,3.55,0],37,[0,2.6,.3]],[pi+1.1,[.2,3.8,12.2],[0,3.55,0],37,[0,2.6,.3]],base(T3,.5,.1,-.4)])],
 [T3,O([base(T3,0,0,2.2,4.4,38,[0,4,0]),base(T3+1.2,0,0,.7,4.55,38,[0,4,0]),base(pia,-.3,0,.3,4.5,38,[0,4,0]),base(pf+1.5,.25,0,.5,4.55,38,[0,4,0]),base(T4,0,0,.3,4.5,38,[0,4,0])])],
 [T4,O([base(T4,0,-.3,-.8,3.9,38,[0,3,.6]),base(T4+1.3,0,0,.6,3.9,38,[0,3,.6]),base(DUR,.35,.1,0,3.9,38,[0,3,.6])])]]
const COL=[[0,0x1a4a8c],[T1,0x092A60],[T2,0x0c4a6e],[T3,0x092A60],[T4,0x0b3a7a]],cA=new THREE.Color(),cR=new THREE.Color(0x4a1030)
// ---------- interpretación
const hop=(t,a,d=.42)=>Math.sin(Math.PI*lin(a,a+d,t))
function quien(t){const re=1+Math.sin(t*3)*.012
  if(t<T1){const toca=ss(0,.12,t)*(1-ss(.55,.8,t)),su=ss(pd,pd+.25,t)
    return{e:1.22,x:-1.05,z:1.45,y:hop(t,pd+.05)*.35,ry:.38-.1*su,sq:re,hy:kf2(t,[[0,.35],[.5,.35],[.9,-.15],[pd,.4]]),hp:-.1*su,mo:t<.9?.35:su*.9,ms:1,bl:su,br:su,lid:t>pd+1&&t<pd+1.15?1:.1,
      hL:su?[-.62,lerp(.55,1.15,su),.3]:[-.5,.55,.2],hR:[lerp(.5,lerp(.66,.6,su),1),lerp(lerp(.8,1.15,toca),1.2,su),lerp(.2,.62,toca)]}}
  if(t<T3){const pt=palabra('puedes'),ok=ss(pi+.6,pi+.9,t)
    return{e:1.08,x:-1.75,z:1.7,ry:.45,y:hop(t,pi+.65)*.45,sq:re,hy:.15,hp:-.14,mw:1.1,ms:1,mo:t>pt&&t<pt+.8?.4:ok*.6,bl:.5,br:.5,hL:[-.55,lerp(.55,1.4,ok),.3],hR:[.62,lerp(1.05,1.35,ok),.45]}}
  const j=lin(SA,PU,t),h=Math.sin(j*Math.PI),r=Math.max(0,t-PU-.4),sube=ss(SA,PU,t)
  return{e:.95,x:0,z:1.0,y:.74+h*.75,sq:re,ms:1.15,mw:1.1,mo:t>PU?.55:.25,bl:.8,br:.8,hL:t<SA?[-.55,.8,.3]:[-.62,1.35,.25],hR:r>0?[.64+Math.sin(r*7.5)*.13,1.34,.36]:[.62,lerp(.8,1.35,sube),.3]}}
function kf2(t,ks){if(t<=ks[0][0])return ks[0][1];for(let i=1;i<ks.length;i++)if(t<ks[i][0])return lerp(ks[i-1][1],ks[i][1],ss(ks[i-1][0],ks[i][0],t));return ks.at(-1)[1]}
const SA=palabra('sorteo')-.2,PU=SA+.55
function monta(t,q){uBoil.value=Math.floor(q*6)%4;V.set(q)
  const esc=t<T1?0:t<T2?1:t<T3?2:t<T4?3:4
  A.visible=esc==0;B.visible=esc==1;D.visible=esc==2;TB.visible=esc==3||(esc==4&&q<T4+.55);F.visible=esc==4
  cA.set(COL[esc][1]);if(esc==1)cA.lerp(cR,ss(FA,FA+.3,q)*(.8+.2*Math.sin(q*9)));FONDO.color.copy(cA)
  I.raiz.visible=esc!=1&&esc!=3&&!(esc==4&&q<T4+.45);I2.raiz.visible=false
  if(A.visible){const ab=back(lin(pd,pd+.5,q),1.4)
    puertas[0].rotation.y=-1.75*ab;puertas[1].rotation.y=1.75*ab;red.visible=q>=pd-.02
    const u=lin(.1,.55,q);onda.visible=q>.08&&q<.6;onda.scale.setScalar(.5+u*2.6)
    const v=lin(.18,1.5,q);caj.visible=q>.18&&q<pd;caj.position.set(lerp(.8,-.2,v)+Math.sin(v*3.14)*1.0,lerp(2.15,4.8,eo(v))+Math.sin(v*3.14)*.4,1.3);caj.rotation.set(v*5,v*7,v*3);caj.scale.setScalar(.4+back(lin(.18,.5,q))*.9)
    chispas.forEach((c,i)=>{const a=q-.12,an=i/16*6.283;c.visible=a>0&&a<1.1;c.position.set(.8+Math.cos(an)*a*(1.6+(i%3)*.5),2.05+Math.sin(an)*a*2+1.6*a-2.6*a*a,1.0);c.rotation.set(a*9+i,a*7,i)})
    nodos.forEach((p,i)=>bolas[i].scale.setScalar(1+.22*Math.sin(q*7+i*1.7)));via.forEach((o,i)=>{const[a,b]=links[i],u2=(q*.9+i*.23)%1;o.position.set(lerp(nodos[a][0],nodos[b][0],u2),lerp(nodos[a][1],nodos[b][1],u2),.2)});eng[0].rotation.z=q*1.8;eng[1].rotation.z=-q*2.6
    sale(a1,q,.12,pd-.2);sale(a2,q,.45,pd-.15);sale(a3,q,pd+.1,pn+.15);sale(a4,q,pd+.45,pn+.2)}
  if(B.visible){const roto=q>=FA+.08,pe=palabra('expuesta')
    pop(cel,q,T1-.1,.4);pop(srv,q,T1+.25,.45);pop(api,q,palabra('apis')-.2,.45,.74+.045*Math.sin(q*6));api.visible=api.visible&&q<FA;pop(e1,q,T1+.45);pop(e2,q,T1+.7);e1.visible=e1.visible&&q<FA
    paquetes.forEach((p,i)=>{const d=i%2,u=(Math.max(0,q-T1)*.34+Math.floor(i/2)/3+d*.16)%1,pos=(d?Cd:Ci).getPointAt(u);p.position.copy(pos);p.position.z+=.22;p.rotation.z=Math.sin(q*5+i)*.18;p.visible=q>T1+.5&&!(roto&&d&&u>.4)})
    luces.forEach((l,i)=>l.visible=roto?(Math.floor(q*6)%2==0):Math.sin(q*9+i*2.3)>-.5)
    const cae=lin(FA+.08,FA+1.0,q);medio.position.set(cae*.5,-6*cae*cae+.8*cae,cae*.8);medio.rotation.z=0;medio.visible=cae<1
    const bu=ss(T2-6.3,FA,q),pp=Cd.getPointAt(lerp(.95,.5,ss(palabra('pero'),FA,q)));bicho.visible=q>palabra('pero')-.1;bicho.position.set(pp.x+Math.sin(q*22)*.03,pp.y+(roto?.15:0),1.0);bicho.rotation.z=roto?Math.sin(q*3)*.25:-.5+Math.sin(q*14)*.12;bicho.scale.setScalar(1.15*back(lin(palabra('pero')-.1,palabra('pero')+.25,q))*(roto?1.15:1))
    datos.forEach((d,i)=>{const u=lin(FA+.15+i*.13,FA+.9+i*.13,q);d.visible=u>0;const[x,y,z]=DEST[i];d.position.set(lerp(pm.x,x,eo(u)),lerp(pm.y,y,u)+Math.sin(u*3.14)*.9+Math.sin(q*3+i)*.06,lerp(.6,z,u));d.rotation.set(0,(1-u)*6,Math.sin(q*2+i)*.2+(i%2?.2:-.2));d.scale.setScalar(.35+.65*u)})
    pop(alarma,q,FA+.2)
    sale(b1,q,T1+.15,FA-.45);sale(b2,q,palabra('apis')-.1,FA-.4);sale(c1,q,FA-.05);sale(c2,q,pe-.1)}
  if(D.visible){const pb=palabra('burp'),pia0=palabra('inteligencia');pintaUI(q)
    pop(lap,q,T2-.1,.45,2.05);lap.userData.abre(back(lin(T2+.05,T2+.6,q),1.1))
    pop(marcaB,q,pb-.25,.45);marcaB.rotation.z=.04*Math.sin(q*3)*(q<pi?1:0);pop(masIA,q,pia0-.05,.45);masIA.rotation.z=Math.sin(q*4)*.1
    marcaB.visible=marcaB.visible&&q<pi-.05;masIA.visible=masIA.visible&&q<pi-.05;sale(hall,q,pi+.05)
    const ent=eo(lin(pia0-.35,pia0+.35,q)),va=ss(pi-.3,pi+.35,q)
    robot.visible=q>pia0-.35;robot.position.set(lerp(4,1.75,ent)-va*.45+Math.sin(q*2.3)*.1*(1-va),lerp(6,4.3,ent)-va*.35+Math.sin(q*4)*.08,1.3);robot.rotation.set(.12,-.35,Math.sin(q*3)*.08)
    lupa.visible=robot.visible;lupa.position.set(lerp(robot.position.x-.85,lerp(-.9,.55,ss(pia0+.2,pi+.3,q)),ss(pia0+.2,pia0+.7,q)),lerp(4.3,lerp(3.55,2.65,va),ss(pia0+.2,pia0+.7,q))+Math.sin(q*7)*.07*(1-va),1.75)
    pop(escudo,q,palabra('vulnerabilidades')+.15,.45,1.05);escudo.rotation.y=Math.sin(q*3)*.25}
  if(TB.visible){TB.position.y=6.8*(1-back(lin(T3+.02,T3+.55,q),1.1))+9.5*ei(lin(T4,T4+.5,q));TB.rotation.z=.016*Math.sin((t-T3)*3.1)*Math.exp(-(t-T3)*.6)
    filas.forEach(([g,a])=>saleTexto(g,q,a,.012,.25));pop(burpC,q,pbu,.4);const u=eo(lin(pia+1.1,pia+1.5,q));mar.visible=u>0;mar.material.opacity=u;mar.position.y=1.97-.25*(1-u)}
  if(F.visible){const ps=palabra('participa')
    pop(logoF,q,T4+.15,.45);saleTexto(f1,q,T4+.3,.028,.34);saleTexto(f2,q,T4+.95,.045,.36);saleTexto(f3,q,palabra('sorteo'),.022,.3);saleTexto(f4,q,palabra('sorteo')+.45,.022,.3);saleTexto(f5,q,palabra('becas')+.3,.012,.3)
    f2.scale.setScalar(f2.scale.x*1);f2.rotation.z=q>PU?Math.sin((q-PU)*5)*.03:0
    pop(bot,q,T4+.2,.4,.82);const apl=q>PU?.3*Math.exp(-(q-PU)*4)*Math.cos((q-PU)*14):0;bot.userData.b.scale.set(1+apl*.4,1-apl,1+apl*.4)
    regalos.forEach((g,i)=>{pop(g,q,ps+i*.18,.4);const o=back(lin(palabra('sorteo')+i*.12,palabra('sorteo')+.5+i*.12,q),2);g.userData.t.position.y=.76+o*.55;g.userData.t.rotation.z=(i?-1:1)*o*.45;g.position.y=hop(q,ps+.5+i*.2)*.25})
    const bb=lin(palabra('becas')-.1,palabra('becas')+.5,q);birr.visible=bb>0;birr.position.set(-1.9,1.2+eo(bb)*1.25+Math.sin(q*3)*.07,1.0);birr.rotation.set(.25,q*1.4,0);birr.scale.setScalar(.95*back(bb))
    conf.forEach((c,i)=>{const a=q-PU-(i%7)*.03,an=i*2.399,v=1.2+(i%9)*.32;c.visible=a>0&&a<3.2;c.position.set(Math.cos(an)*v*Math.min(a,1.3),2.0+Math.sin(an*1.3)*1.2*Math.min(a,.6)+(3+(i%5))*a-2.6*a*a,1.2+Math.sin(an)*.8);c.rotation.set(a*8+i,a*6,a*5)})}}
// ---------- subtítulos y logo
const sub=[];{let c=[];const f=()=>{if(c.length)sub.push(c);c=[]};PAL.forEach(p=>{if(c.reduce((a,x)=>a+x.text.length+1,0)+p.text.length>30)f();c.push(p);if(/[.?!,]$/.test(p.text))f()});f()}
const cv=document.createElement('canvas');cv.width=W;cv.height=H;const cx=cv.getContext('2d')
function encima(t){if(t<T3-.2){const w=340,h=w*iLogo.height/iLogo.width;cx.drawImage(iLogo,(W-w)/2,112,w,h)}
  if(t>=T3-.1)return
  const gd=cx.createLinearGradient(0,1420,0,H);gd.addColorStop(0,'rgba(4,16,40,0)');gd.addColorStop(1,'rgba(4,16,40,.75)');cx.fillStyle=gd;cx.fillRect(0,1420,W,H-1420)
  const i=sub.findIndex((g,i)=>t>=g[0].start-.06&&t<Math.min(g.at(-1).end+.35,sub[i+1]?sub[i+1][0].start-.06:99));if(i<0)return
  cx.font='800 58px Montserrat';cx.lineJoin='round';const sp=cx.measureText(' ').width,L=[[]];let x0=0;for(const p of sub[i]){const a=cx.measureText(p.text).width;if(x0+a>900){L.push([]);x0=0}L.at(-1).push([p,a]);x0+=a+sp}
  L.forEach((l,j)=>{let x=(W-l.reduce((a,p)=>a+p[1]+sp,-sp))/2;for(const[p,a]of l){cx.lineWidth=13;cx.strokeStyle='#061A3F';cx.strokeText(p.text,x,1592+j*74);cx.fillStyle=t>=p.start-.03&&t<p.end+.05?'#4DC4D3':'#F9FAFB';cx.fillText(p.text,x,1592+j*74);x+=a+sp}})}
window.DUR=DUR
window.dibuja=(t,N,cal=.95)=>{const q=Math.floor(t*12+1e-4)/12,cm=cams.filter(c=>t>=c[0]).at(-1)[1],p=curva(t,cm,'p'),l=curva(t,cm,'l'),o=curva(t,cm,'o');mo.foco.set(...o)
  const P=quien(q);I.raiz.scale.setScalar(P.e);I.pose(P);I2.raiz.visible=false
  monta(t,q)
  if(t>=T1&&t<T2&&q>FA+.5){I2.raiz.visible=true;const en=eo(lin(FA+.5,FA+1.1,q)),g=ss(FA+1.3,FA+1.8,q);I2.raiz.scale.setScalar(1.05);I2.pose({x:lerp(4,1.5,en),z:1.7,ry:-.55,hy:-.15,bl:-.2,br:-.2,bt:1,ms:.9,mw:.8,hL:[-.78,lerp(.7,1.15,g),.45],hR:[.5,.6,.2]})}
  cam.fov=curva(t,cm,'f')[0];cam.position.set(...p);const tb=V.temblor(t);cam.position.x+=.018*ruido(t*.7,1,1)+tb*ruido(t*13,2,5);cam.position.y+=.018*ruido(t*.7,9,1)+tb*ruido(t*13,8,5);cam.lookAt(...l);cam.rotation.z+=tb*.10*ruido(t*11,5,2);cam.updateProjectionMatrix()
  mo.ap=.045;mo.cen.set(l[0],2.5,0);mo.lr=mo.lk=1;mo.ex=1.04;mo.render(N,Math.round(q*12));cx.drawImage(mo.r.domElement,0,0);encima(t);return cv.toDataURL('image/jpeg',cal).split(',')[1]}
document.body.append(cv);window.LISTO=1
