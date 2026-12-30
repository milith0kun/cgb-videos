// Base del estilo «plastilina»: gancho con detonador → explosión → cartel con datos → CTA sobre el botón.
// t = segundo real (cámara, 24 fps); q = pose sostenida (12 por segundo). Las escenas centrales se escriben para cada guion:
// ver ../ejemplo de la plantilla (balanza, moneda, laptop, maquinaria) y el catálogo de objetos en mundo.js.
import {THREE,Motor,clay,M,G,C,cl,lerp,ss,lin,ei,eo,back,bounce,kf,curva,nacer,texto,saleTexto,vaTexto,cargarFuente,rnd,semilla,uBoil,ruido,W,H,paleta} from './engine.js'
import {Ingeniero} from './personaje.js'
import * as K from './mundo.js'
import {Voladuras} from './explosion.js'
import {PAL,DUR} from './tiempos.js'
import D from './contenido.js'
export const palabra=(s,n=0)=>PAL.filter(p=>p.text.toLowerCase().normalize('NFD').replace(/[^a-z0-9]/g,'')===s)[n].start
paleta(D.marca);await cargarFuente();await document.fonts.load('800 60px Montserrat')
const X=D.tiempos,R=X.revela,CT=X.cta,SA=X.salto,PU=SA+.47
const img=src=>new Promise((r,e)=>{const i=new Image();i.onload=()=>r(i);i.onerror=()=>e(Error('falta '+src));i.src=src})
const iLogo=await img('../assets/marca/logo.png'),iDoc=D.cartel.docente?.foto?await img(D.cartel.docente.foto):null
const foto=(i,w,x,y,z,par,h=w*i.height/i.width)=>{const c=document.createElement('canvas');c.width=1600;c.height=Math.round(1600*h/w);const k=c.getContext('2d');k.imageSmoothingQuality='high';k.drawImage(i,0,0,c.width,c.height);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({map:t,transparent:true,fog:false,color:0xe2e2e2,depthWrite:false}));m.position.set(x,y,z);par.add(m);return m}
const mo=new Motor(),s=mo.s,cam=mo.cam
D.fondo=='mina'?K.mina(s):K.estudio(s)
const I=new Ingeniero(s,D.personaje),dt=K.detonador(s),bot=K.boton(s);bot.position.set(8,0,1.2);dt.position.set(1.2,0,1.40)
const bl=clay(C.blanco),li=clay(C.lima),tq=clay(C.turq)
const cabe=(g,an)=>{g.scale.setScalar(Math.min(1,an/g.userData.an));return g}
const T=(str,x,y,z,t,m=bl,an=3.7)=>{const g=cabe(texto(str,{mat:m,t}),an);g.position.set(x,y,z);s.add(g);return g}
const t1=D.gancho.map((l,i)=>T(l.t,.95,5.2-i*.66,0,l.g||.60,l.lima?li:bl))
// ---------- cartel: panel liso y letra fina (Montserrat 600)
const liso=c=>clay(c,{bump:.06,rough:.62}),bF=liso(0xeef5f5),lF=liso(C.lima),tF=liso(C.turq),TB=G(s,8,0,-.4),CA=D.cartel
const pl=(w,h,d,c,y,z)=>M(K.RB(w,h,d,.035,4),liso(c),0,y,z,TB);pl(4.7,5.55,.16,C.panel,5.62,0);pl(4.7,.86,.18,C.esm,7.965,.01);pl(4.1,.022,.02,C.turq,4.93,.09)
for(const x of[-1.75,1.75])K.cil(.022,.022,9,clay(C.gris),TB,x,12.8,0,10,0)
const tt=(str,x,y,t,m=bF,al='c',an=4.25)=>{const g=cabe(texto(str,{mat:m,t,al,fondo:.10,b:.35,fino:1}),an);g.position.set(x,y,.10);TB.add(g);return g}
const filas=[[tt(CA.etiqueta,0,7.10,.245,lF),R+.4],...CA.titulo.map((l,i)=>[tt(l,0,6.60-i*.48,.37),R+1.0+i*.25]),...CA.sub.map((l,i)=>[tt(l,0,5.76-i*.27,.20),R+1.7+i*.2]),[tt(CA.destaca,0,5.06,.32,tF),R+2.1],
 [tt(CA.dia,-1.53,4.02,.98,lF,'c',1.5),R+.8],...CA.fecha.map((l,i)=>[tt(l,-.80,4.50-i*.25,.215,bF,'l',1.35),R+1.0+i*.12])]
if(CA.docente)filas.push([tt('DOCENTE',-2.13,3.66,.145,tF,'l'),R+1.5],[tt(CA.docente.nombre,-2.13,3.40,.235,bF,'l',2.5),R+1.6],...CA.docente.cargo.map((l,i)=>[tt(l,-2.13,3.18-i*.2,.145,bF,'l',2.5),R+1.7+i*.1]))
const mar=iDoc&&foto(iDoc,2.08*iDoc.width/iDoc.height,1.36,3.885,.12,TB);const lg=w=>[w,w*iLogo.height/iLogo.width],[lw,lh]=lg(Math.min(2.4,.78*iLogo.width/iLogo.height));foto(iLogo,lw,0,7.965,.12,TB)
const LW=Math.min(3.9,1.5*iLogo.width/iLogo.height),LG=foto(iLogo,LW,8,7.05,1,s)
const t6=[T(D.cta.a,8,5.32,1,.60),T(D.cta.b,8,4.55,1,.72,li),...(D.cta.lema?[T(D.cta.lema,8,4.02,1,.27,tq)]:[])]
// ---------- voladuras: t, p (posición), e (escala), v (vida), k (sacudida), rocas, c (colores), frio (solo humo), atras (rocas lejos del texto)
const OS=[0x86a9ae,0x35606b],V=new Voladuras(s,[
 ...[-2.6,-.7,1.2,3.1,5.0].map((x,i)=>({t:X.detona+.04+i*.085,p:[x,.2,-6.2],e:1.75,v:1.5,k:.10,rocas:26})),
 {t:X.segunda,p:[1,.3,-5.2],e:3.3,v:2.1,k:.30,n:120,g:.8,rocas:60,c:OS},{t:X.segunda+.12,p:[-2.2,.2,-5.8],e:2.3,v:1.8,k:.05,c:OS},{t:X.segunda+.2,p:[4.4,.2,-5.8],e:2.3,v:1.8,k:.05,c:OS},
 {t:R-.30,p:[4.6,1.2,-1.5],e:3.7,v:1.3,k:.34,n:110,rocas:40,atras:1},
 // nube que tapa el cambio de escena: siempre cubre todo el cuadro antes del corte (R)
 ...[[0,1.2,2.6],[-1.4,3.2,2.2],[1.4,3.4,2.2],[0,5.2,1.8],[-1.7,.5,2.6],[1.6,.6,2.6],[0,3.6,2.4],[-.7,-.1,3.4],[.9,-.1,3.4]].flatMap((p,i)=>[1.0,8].map(x=>({t:R-.30+i*.03,p:[x+p[0],p[1],p[2]],e:2.1,v:.92,n:x==8?120:90,g:.72,frio:1,rocas:0}))),
 ...[4.7,11.3,5.6,10.4].map((x,i)=>({t:PU+.03+[0,.12,.5,.72][i],p:[x,3.2,-8.5],alto:D.fondo=='mina'?3.1:3.15,e:1.4,v:1.0,k:.03,rocas:D.fondo=='mina'?10:0,atras:1,c:i%2?[0xf2f7f7,C.turq]:[C.turq,C.esm]}))])
// ---------- cámara: [segundo, posición, mirada, fov, foco]. El cambio de escenario se hace en R, dentro de la nube.
const cA=[[0,[.85,1.75,6.4],[1.05,1.75,.6],[40],[1.2,1.6,1.2]],[X.detona+.05,[.85,1.80,6.6],[1.0,1.85,.5],[40],[1.2,1.6,1.2]],[X.detona+.55,[.9,2.5,11.2],[.95,3.25,0],[40],[1.2,1.9,.4]],[R,[.8,2.6,11.8],[.95,3.25,0],[40],[1.2,1.9,.4]]],
 cB=[[R,[8,3.6,15.4],[8,4.05,0],[38],[8,4,.2]],[R+1.8,[8,3.7,14.9],[8,4.08,0],[38],[8,4,.2]],[CT-1,[7.8,3.8,14.6],[8,4.08,0],[38],[8,4,.2]],[CT,[8,3.3,14.2],[8,3.8,1],[38],[8,2.4,1.3]],[PU,[8.4,3.0,14.2],[8.1,3.4,1],[38],[8,1.8,1.4]],[PU+.9,[8,3.2,15.2],[8,3.72,1],[38],[8,3.6,1.2]],[DUR,[8,3.45,14.6],[8,3.78,1],[38],[8,3.6,1.2]]]
const O=a=>a.map(([t,p,l,f,o])=>({t,p,l,f,o}));const cmA=O(cA),cmB=O(cB)
// ---------- interpretación. Parámetros en personaje.js (REP): manos hL/hR, boca mo/ms, cejas bl/br, mirada ex/ey, párpado lid
const HL=[-.5,.55,.16],HR=[.5,.55,.16],par=(t,ks)=>[kf(t,ks.map(([a,x,y,z])=>[a,[-x,y,z]])),kf(t,ks.map(([a,x,y,z])=>[a,[x,y,z]]))]
const bh=t=>.92-.34*kf(t,[[PU-.05,0],[PU+.05,1],[PU+.25,-.12],[PU+.43,.10],[PU+.6,0]])
function actua(t){const re=Math.sin(t*2.6)*.012,d=X.detona,z=X.segunda;let P
  if(t<R){const su=ss(d+.13,d+.25,t),ca=su*(1-ss(z+.85,z+1.25,t)),[hL,hR]=par(t,[[d-.11,.17,1.06,.62],[d,.17,.78,.62],[d+.11,.17,.78,.62],[d+.28,.66,1.5,.25],[d+.68,.50,1.72,.34],[z+1.0,.50,1.70,.34],[z+1.6,.30,.95,.55]])
    P={x:1.2,z:.75,hL,hR,hy:kf(t,[[z-.7,0],[z-.4,-.35],[z+.4,.45],[z+1,0]]),hp:kf(t,[[0,.10],[d,.16],[d+.25,-.05],[1,.12],[z+1.3,.02]]),hr:kf(t,[[z+1,0],[z+1.6,.16]]),ms:lerp(1.1,-.2,su),mw:lerp(1.1,.75,su),mo:kf(t,[[d+.11,0],[d+.23,1],[z+.1,.8],[z+1,.35],[z+1.5,0]]),bl:lerp(.2,1,ca),br:lerp(.2,1.1,su),bt:-.6*ca,lid:t>d+.4&&t<d+.75||t>z+.06&&t<z+.4?1:0,lean:kf(t,[[0,.10],[d,.24],[d+.25,-.10],[.9,.16],[z+.2,.24],[z+1,.04]]),ab:kf(t,[[d+.11,0],[d+.25,.26],[d+.41,0],[z+.05,0],[z+.18,.2],[z+.34,0]]),sq:1+re}
  }else if(t<SA){const g=ss(R+.8,R+1.1,t)*(1-ss(CT-.6,CT-.3,t)),i=Math.floor((t-R)/2.4)%2,a=g*(1-i),b=g*i
    P={x:8,z:1.35,y:.92,hy:.30*(b-a)*-1,hp:-.08*g,hr:Math.sin(t*3)*.02,ey:.6*g,bl:.6,br:.6,ms:1,mw:1.1,mo:g*(.25+.35*Math.abs(Math.sin(t*7))),hL:[lerp(-.5,-.64,b),lerp(.55,1.35,b),.36],hR:[lerp(.5,.64,a),lerp(.55,1.35,a),.36],sq:1+re}
  }else{const j=lin(SA,PU,t),h=Math.sin(j*Math.PI),r=Math.max(0,t-PU-.65),[hL,hR]=par(t,[[SA-.1,.5,.5,-.2],[SA+.17,.62,1.4,.1],[PU,.62,1.3,.2],[PU+.2,.62,.75,.25],[PU+.65,.62,1.15,.38]])
    P={x:8,z:1.35,y:j<1?h*1.15+.92:bh(t),hL,hR,bl:.8,br:.8,ms:1.15,mw:1.1,mo:t<PU+1.9?.6:0,hr:.09*Math.sin(r*2.4),hy:Math.sin(r*1.3)*.08,fL:[-.17,(j<1)*h*.12,-(j<1)*h*.08],fR:[.17,(j<1)*h*.05,(j<1)*h*.1],sq:1+re};if(r>0)P.hR=[.64+Math.sin(r*7.5)*.13,1.34,.36]}
  for(let b=1.35;b<DUR;b+=2.3)if(t>=b&&t<b+.17)P.lid=1
  return P}
function monta(t,q){uBoil.value=Math.floor(q*6)%4;V.set(t<X.detona+.04?-1:q+(t<1?t-q:0))
  dt.visible=q<R;dt.userData.baja(kf(q,[[X.detona-.11,0],[X.detona,1,ei]]));bot.visible=q>=R
  t1.forEach((g,i)=>{saleTexto(g,q,.56+i*.25,.022,.3);vaTexto(g,q,R-.45,.2)})
  TB.visible=q>=R&&q<CT-.1;if(TB.visible){TB.scale.setScalar(.95);TB.position.y=.745+6.5*(1-back(lin(R+.03,R+.55,t),1.1))+8*ei(lin(CT-.85,CT-.25,t));TB.rotation.z=.018*Math.sin((t-R)*3.1)*Math.exp(-(t-R)*.55);filas.forEach(([g,a])=>saleTexto(g,q,a,.014,.25));if(mar){const a=eo(lin(R+1.4,R+1.75,q));mar.material.opacity=a;mar.position.y=3.885-.25*(1-a)}}
  if(bot.visible){const h=(.92-bh(q))/.60,y=1-h*.95,k=Math.min(1.13,1/Math.sqrt(Math.max(.4,y)));bot.userData.b.scale.set(k,y,k)}
  const u=lin(PU+.5,PU+.85,q);LG.visible=u>0;LG.scale.setScalar(Math.max(.01,back(u,1.4)))
  saleTexto(t6[0],q,CT,.03,.34);saleTexto(t6[1],q,PU+.1,.04,.36);if(t6[2])saleTexto(t6[2],q,PU+1.3,.02,.3)}
// ---------- subtítulos (si hay voz) y logo. SIN: tramos sin subtítulos porque la pantalla ya lo dice
const SIN=[[0,R-.4],[R,99]],sub=[];{let c=[];const f=()=>{if(c.length)sub.push(c);c=[]};PAL.forEach(p=>{if(c.reduce((a,x)=>a+x.text.length+1,0)+p.text.length>31)f();c.push(p);if(/[.?!,]$/.test(p.text))f()});f()}
const cv=document.createElement('canvas');cv.width=W;cv.height=H;const cx=cv.getContext('2d')
function encima(t){const al=1-ss(R-.3,R-.1,t);if(al>0){cx.globalAlpha=al;const h=Math.min(150,300*iLogo.height/iLogo.width),w=h*iLogo.width/iLogo.height;cx.drawImage(iLogo,W-w-56,150,w,h);cx.globalAlpha=1}
  if(SIN.some(([a,b])=>t>=a&&t<b))return;const i=sub.findIndex((g,i)=>t>=g[0].start-.06&&t<Math.min(g.at(-1).end+.35,sub[i+1]?sub[i+1][0].start-.06:99));if(i<0)return
  cx.font='800 58px Montserrat';cx.lineJoin='round';const sp=cx.measureText(' ').width,L=[[]];let x0=0;for(const p of sub[i]){const a=cx.measureText(p.text).width;if(x0+a>880){L.push([]);x0=0}L.at(-1).push([p,a]);x0+=a+sp}
  L.forEach((l,j)=>{let x=(W-l.reduce((a,p)=>a+p[1]+sp,-sp))/2;for(const[p,a]of l){cx.lineWidth=13;cx.strokeStyle='#'+C.petro.toString(16).padStart(6,'0');cx.strokeText(p.text,x,1560+j*72);cx.fillStyle=t>=p.start-.03&&t<p.end+.05?'#'+C.turq.toString(16).padStart(6,'0'):'#F2F7F7';cx.fillText(p.text,x,1560+j*72);x+=a+sp}})}
window.DUR=DUR
window.dibuja=(t,N,cal=.95)=>{const q=Math.floor(t*12+1e-4)/12,cm=t<R?cmA:cmB,p=curva(t,cm,'p'),l=curva(t,cm,'l'),o=curva(t,cm,'o');mo.foco.set(...o);I.pose(actua(q));monta(t,q)
  cam.fov=curva(t,cm,'f')[0];cam.position.set(...p);const tb=V.temblor(t);cam.position.x+=.018*ruido(t*.7,1,1)+tb*ruido(t*13,2,5);cam.position.y+=.018*ruido(t*.7,9,1)+tb*ruido(t*13,8,5);cam.lookAt(...l);cam.rotation.z+=tb*.10*ruido(t*11,5,2);cam.updateProjectionMatrix()
  mo.ap=.055;mo.cen.set(lerp(l[0],o[0],.5),1.5,lerp(l[2],o[2],.5));mo.lr=mo.lk=1;mo.ex=1.02;mo.render(N,Math.round(q*12));cx.drawImage(mo.r.domElement,0,0);encima(t);return cv.toDataURL('image/jpeg',cal).split(',')[1]}
document.body.append(cv);window.LISTO=1
