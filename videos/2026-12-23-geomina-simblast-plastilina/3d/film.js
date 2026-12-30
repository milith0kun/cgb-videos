// Línea de tiempo. t = segundo real (cámara y ruedas a 24 fps); q = pose sostenida (12 por segundo).
import {THREE,Motor,Morfo,muestra,clay,M,G,C,cl,lerp,ss,lin,eo,ei,back,bounce,kf,curva,nacer,sq,texto,saleTexto,vaTexto,cargarFuente,rnd,semilla,uBoil,ruido,W,H} from './engine.js'
import {Ingeniero} from './personaje.js'
import * as K from './mundo.js'
import {PAL,DUR} from './tiempos.js'
const w=(s,n=0)=>PAL.filter(p=>p.text.toLowerCase().normalize('NFD').replace(/[^a-z0-9]/g,'')===s)[n].start
const A={mas:w('mas'),mejor:w('mejor'),vol:w('voladura'),no:w('no'),nec:w('necesariamente'),desafio:w('desafio'),ing:w('ingenieria'),result:w('resultados'),efi:w('eficientes'),sin:w('sin'),inc:w('incrementar'),inne:w('innecesariamente'),costos:w('costos'),oper:w('operacionales'),aqui:w('aqui'),herr:w('herramientas'),jk:w('jk'),sb:w('simblast'),imp:w('importancia'),ana:w('analisis'),dis:w('diseno',0),este:w('este'),ocho:w('ocho'),enero:w('enero'),apr:w('aprende'),dis2:w('diseno',1),mallas:w('mallas'),calc:w('calculo'),factor:w('factor'),taller:w('taller'),grat:w('gratuito'),insc:w('inscribete'),geo:w('geomina')}
await cargarFuente();await document.fonts.load('800 60px Montserrat')
const img=src=>new Promise((r,e)=>{const i=new Image();i.onload=()=>r(i);i.onerror=e;i.src=src})
const[iLogo,iJK,iDoc]=await Promise.all(['../assets/marca/logo.png','../assets/marca/jk.png','../assets/docente.png'].map(img))
const tex=(cw,ch,f)=>{const c=document.createElement('canvas');c.width=cw;c.height=ch;f(c.getContext('2d'));const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;t.generateMipmaps=true;t.minFilter=THREE.LinearMipmapLinearFilter;return t}
const mo=new Motor(),s=mo.s,cam=mo.cam
// ---------- reparto
K.mina(s);const cami=K.camion(s),ex=K.excavadora(s,1.15),pe=K.perforadora(s,1.0),ex2=K.excavadora(s,.9)
ex.position.set(-3.6,1.55,-10.2);ex.rotation.y=-.5;pe.position.set(5.2,0,-5.9);pe.rotation.y=-.35;ex2.position.set(13.6,0,-5.0);ex2.rotation.y=2.6
const mesa=K.maqueta(s),q1=K.interrogacion();s.add(q1);const bal=K.balanza(s),I=new Ingeniero(s)
const bl=clay(C.blanco),li=clay(C.lima),tq=clay(C.turq)
const T=(str,x,y,z,o)=>{const g=texto(str,{mat:bl,...o});g.position.set(x,y,z);s.add(g);return g}
const t1=[T('¿MÁS',.5,6.55,-4.2,{t:1.05}),T('SIGNIFICA',.5,5.35,-4.2,{t:.86}),T('MEJOR?',.5,4.15,-4.2,{t:1.05,mat:li})]
const t2=[T('NO',.95,3.98,.6,{t:.62,mat:li}),T('NECESARIAMENTE.',.95,3.52,.6,{t:.30})]
const t3=[T('EFICIENCIA',.5,5.15,0,{t:.52,mat:li}),T('PRODUCTIVIDAD',.5,4.45,0,{t:.42}),T('COSTOS',.35,5.05,0,{t:.62}),T('OPERACIONALES',.35,4.42,0,{t:.42,mat:tq})]
const t4=[T('JK SIMBLAST',7.55,3.55,-.2,{t:.44}),T('INGENIERÍA +',7.55,3.10,-.2,{t:.29,mat:tq}),T('TECNOLOGÍA',7.55,2.70,-.2,{t:.29,mat:tq})]
// objetos de los platos
const oc=clay(0xe0b23c,{rough:.45}),oc2=clay(0xc8922a,{rough:.5}),g1=clay(C.esm),g2=clay(C.lima),pI=bal.userData.p[0].userData.c,pD=bal.userData.p[1].userData.c
const carga=[[K.lupa(),.05,.42,.12,.75,A.ing,[0,.3,0]],[K.plano(),-.12,.13,-.1,.72,A.ing+.55,[0,.4,.05]],[K.engranaje(.36,g1),.26,.50,-.16,1,A.result,[.0,-.3,.1]],[K.engranaje(.25,g2),-.32,.38,.16,1,A.efi,[0,.3,-.2]],[(()=>{const g=G();const e=K.excavadora(g,.36);e.rotation.y=.5;return g})(),.1,.20,.28,1,A.efi+.45,[0,0,0]]].map(([o,x,y,z,e,t,r])=>{const g=G(pD,x,y,z);g.add(o);o.rotation.set(...r);o.scale.setScalar(e);return{g,t}})
semilla(9);const mon=[];const tmon=[A.inc-.1,A.inc+.3,A.inc+.7,A.inne,A.inne+.35,A.costos,A.costos+.16,A.costos+.32,A.oper,A.oper+.14,A.oper+.28,A.oper+.42,A.oper+.56]
tmon.forEach((t,i)=>{const g=G(pI),c=K.moneda(.25,oc,oc2);g.add(c);const cap=Math.floor(i/5),a=i*2.4;mon.push({g,c,t,x:Math.cos(a)*(i%5?.30:.02),z:Math.sin(a)*(i%5?.30:.02),y:.06+cap*.085+(i%5)*.022,r:rnd()*6})})
const hero=K.moneda(.34,oc,oc2);s.add(hero)
const lap=K.laptop(s,tex(1024,632,c=>{const g=c.createLinearGradient(0,0,0,632);g.addColorStop(0,'#f6fbfc');g.addColorStop(1,'#d9ecee');c.fillStyle=g;c.fillRect(0,0,1024,632);const k=document.createElement('canvas');k.width=392;k.height=172;const x=k.getContext('2d');x.drawImage(iJK,8,118,392,172,0,0,392,172);const D=x.getImageData(0,0,392,172),d=D.data;for(let i=0;i<d.length;i+=4){const m=Math.min(d[i],d[i+1],d[i+2]),u=cl((m-190)/32);for(let j=0;j<3;j++)d[i+j]=lerp(d[i+j],255,u)}x.putImageData(D,0,0);c.globalCompositeOperation='multiply';c.imageSmoothingQuality='high';c.drawImage(k,132,148,760,760*172/392)}))
lap.position.set(8,0,.4)
const mb=K.maquetaBanco(s),ca=K.calculadora(s),cal=K.calendario(s);cal.position.set(8,0,.2)
// tablero final: nace del calendario
const TB=G(s,8,0,-.4),losa=K.caja(4.75,6.5,.28,clay(0x0a3a52),TB,0,4.27,0,.18,.02),cint=K.caja(4.75,1.32,.34,clay(C.esm),TB,0,6.86,.02,.16,.02);for(const x of[-1.5,1.5])K.cil(.1,.12,1.5,clay(C.gris),TB,x,.7,-.05,20)
const tt=(str,x,y,o)=>{const g=texto(str,{mat:bl,fondo:.24,...o});g.position.set(x,y,.22);TB.add(g);return g}
const cab=[tt('TALLER GRATUITO',0,6.92,{t:.42,}),tt('EN VIVO',0,6.40,{t:.40,mat:li})]
const tit=[tt('DISEÑO RÁPIDO DE',0,5.72,{t:.385}),tt('MALLAS EN BANCO',0,5.23,{t:.385}),tt('Y CÁLCULO DE FACTOR',0,4.82,{t:.27}),tt('DE POTENCIA EN',0,4.46,{t:.27}),tt('JK SIMBLAST',0,3.95,{t:.42,mat:tq})]
const fec=[tt('VIERNES',.0,3.33,{t:.36,al:'l'}),tt('DE ENERO',.0,2.94,{t:.36,al:'l'}),tt('DEL 2027',.0,2.55,{t:.36,al:'l'})]
const doc=[tt('DOCENTE',-.72,2.02,{t:.19,al:'l',mat:tq}),tt('ING. CARLOS SALAS',-.72,1.76,{t:.235,al:'l'}),tt('Especialista en',-.72,1.52,{t:.175,al:'l',b:.5}),tt('Perforación y Voladura',-.72,1.285,{t:.175,al:'l',b:.5})]
const mar=G(TB,-1.52,1.72,.24);{const m=clay(C.turq);const L=[[0,.58,1.24,.13],[0,-.58,1.24,.13],[-.56,0,.13,1.24],[.56,0,.13,1.24]];K.caja(1.1,1.1,.06,clay(C.verde),mar,0,0,0,.02,.004);L.forEach(([x,y,a,b])=>K.caja(a,b,.16,m,mar,x,y,.05,.06,.012))
  const p=new THREE.Mesh(new THREE.PlaneGeometry(1.0,1.0),new THREE.MeshBasicMaterial({map:tex(770,770,c=>{c.fillStyle='#0b6663';c.fillRect(0,0,770,770);c.drawImage(iDoc,0,20,770,770,0,0,770,770)}),fog:false,color:0xd8d8d8}));p.position.z=.045;p.userData.noMorph=1;mar.add(p)}
const LT=new THREE.Mesh(new THREE.PlaneGeometry(2.7,2.7*492/1600),new THREE.MeshBasicMaterial({map:tex(1600,492,c=>c.drawImage(iLogo,0,0)),transparent:true,fog:false,depthWrite:false}));LT.position.set(0,6.86,.24);LT.userData.noMorph=1;TB.add(LT)
const o8=texto('08',{t:1.5,mat:li,fondo:.26,b:.7});s.add(o8)
const bot=K.boton(s);bot.position.set(8,0,1.2)
const LG=new THREE.Mesh(new THREE.PlaneGeometry(3.9,3.9*492/1600),new THREE.MeshBasicMaterial({map:tex(1600,492,c=>c.drawImage(iLogo,0,0)),transparent:true,fog:false,depthWrite:false}));LG.position.set(8,7.05,1);s.add(LG)
const t6=[T('INSCRÍBETE',8,5.32,1,{t:.60}),T('GRATIS',8,4.55,1,{t:.72,mat:li}),T('NUNCA DEJES',8,4.08,1,{t:.27,mat:tq}),T('DE DESCUBRIR.',8,3.72,1,{t:.27,mat:tq})]
semilla(21);const pg=[];{const ge=[0,1,2].map(i=>new THREE.SphereGeometry(1,20,14)),ms=[clay(C.turq),clay(C.esm),clay(C.lima),clay(0x1b7f9c)];const N=54;for(let i=0;i<N;i++){const o=M(ge[i%3],ms[i%7==0?2:i%2?0:i%4?1:3],0,0,0,s);const a=i/N*Math.PI*2,ca2=Math.cos(a),sa=Math.sin(a),k=1/Math.pow(Math.abs(ca2)**5+Math.abs(sa)**5,.2);pg.push({o,to:[8+ca2*k*2.2,7.05+sa*k*.92,1+(rnd()-.5)*.1],r:.055+rnd()*.055,v:[(rnd()-.5)*4.4,3+rnd()*3.4,(rnd()-.2)*2.2],d:rnd()*.22})}}
// rocas de primer plano y polvo en suspensión
semilla(33);{const rg=K.RB(1,1,1,.4,6);for(const[x,y,z,e]of[[-4.6,.2,6.2,1.1],[4.6,.05,7.6,.7],[12.0,.2,6.4,1.0]]){const o=M(rg,clay(0x16505c),x,y,z,s);o.scale.set(e*1.4,e*.8,e);o.rotation.y=x}}
const po=new THREE.InstancedMesh(new THREE.SphereGeometry(1,6,5),new THREE.MeshBasicMaterial({color:0x6fd8d4}),170),pd=[...Array(170)].map(()=>[-6+rnd()*22,.2+rnd()*8,-4+rnd()*11,.005+rnd()*.008,rnd()*9]);po.frustumCulled=false;s.add(po)
const brillo=new THREE.PointLight(0xc9fbf5,0,6,1.6);s.add(brillo)
// ---------- metamorfosis
const mA=new Morfo(s,84),mB=new Morfo(s,76),mC=new Morfo(s,84),mD=new Morfo(s,96)
const X1=[6.55,7.62],X2=[17.12,18.0],X3=[23.72,24.42],X4=[32.72,33.5]
q1.position.set(0,1.50,0);bal.userData.inc(0);bal.updateMatrixWorld(true)
{const uno=G();const pA=muestra(q1,210,.12);const vis=[...carga,...mon].map(o=>o.g);vis.forEach(g=>g.parent.remove(g));const pB=muestra(bal,210,.12);carga.forEach(o=>pD.add(o.g));mon.forEach(o=>pI.add(o.g));mA.par(pA,pB,{centro:[0,2.05,0],lado:5.2,nudo:[0,1.6,0]})
 hero.position.set(8,.12,1.0);hero.rotation.set(0,0,0);lap.userData.abre(0);mB.par(muestra(hero,170,.075),muestra(lap,170,.12),{centro:[8,1.1,.5],lado:3.4,nudo:[8,.75,.6]})
 lap.userData.abre(0);cal.userData.hojas.forEach((h,i)=>cal.userData.pasa(i,0));mC.par(muestra(lap,200,.13),muestra(cal,200,.14),{centro:[8,1.5,.3],lado:3.9,nudo:[8,1.1,.4]})
 const mm=G();mm.add(TB);const o8p=[6.8,2.56,-.18];o8.position.set(...o8p);o8.scale.setScalar(.93);mm.add(o8);mD.par(muestra(mm,260,.26),muestra(bot,260,.19),{centro:[8,3.7,.6],lado:8.2,nudo:[8,1.7,1.0]});s.add(TB,o8)}
// ---------- cámara
const cm=[
 [0,[-11.0,6.4,8.2],[-8.6,1.2,-3.8],[42],[-7.5,1,-4.2]],
 [1.5,[-6.6,5.2,10.2],[-3.6,1.9,-2.6],[42],[-2.6,1,-3.4]],
 [2.9,[-1.2,3.4,12.3],[.55,3.55,0],[42],[.6,1.8,0]],
 [4.32,[.2,2.9,11.4],[.6,3.5,0],[42],[1.2,1.8,.6]],
 [5.0,[2.25,2.05,4.4],[1.6,1.86,.8],[38],[1.72,1.85,1.2]],
 [5.35,[2.15,2.1,4.7],[1.5,1.95,.8],[38],[1.72,1.85,1.2]],
 [5.75,[1.4,2.4,9.6],[.85,2.55,.5],[38],[1.6,1.9,1.0]],
 [6.5,[1.1,2.5,9.9],[.8,2.55,.4],[38],[1.2,1.9,.8]],
 [7.6,[-2.4,3.4,13.4],[.5,2.85,0],[40],[0,2,0]],
 [10.2,[-.2,2.8,13.9],[.6,2.85,0],[40],[.6,2,0]],
 [13.0,[2.6,2.7,13.8],[.6,2.85,0],[40],[.2,2,0]],
 [15.1,[.1,3.0,13.4],[.5,2.8,.1],[40],[-.6,2,.2]],
 [15.62,[-1.5,1.0,6.6],[-1.1,.95,1.2],[40],[-1.6,.6,1.6]],
 [16.2,[3.4,.72,7.1],[3.1,.8,2.0],[40],[2.6,.35,2.3]],
 [17.0,[7.0,1.1,8.6],[6.95,1.05,1.0],[40],[7.9,.3,1.1]],
 [17.7,[7.7,1.9,10.0],[7.35,1.4,.6],[40],[7.9,.8,.9]],
 [18.5,[8.7,2.1,10.6],[7.45,1.85,.4],[38],[7.3,1.4,.9]],
 [20.6,[7.6,2.3,11.2],[7.5,2.15,.4],[38],[7.4,1.5,.8]],
 [23.2,[6.0,2.5,10.9],[7.5,2.1,.4],[38],[7.6,1.5,.8]],
 [24.4,[7.3,1.9,8.6],[7.5,1.8,.3],[38],[7.9,1.4,.5]],
 [25.0,[7.9,1.8,7.0],[7.95,1.75,.3],[38],[8,1.6,.6]],
 [25.8,[8.0,2.4,9.6],[8,2.4,.3],[38],[8,2.2,.6]],
 [26.7,[8.0,3.5,12.9],[8,3.62,0],[38],[8,4,-.1]],
 [29.8,[8.35,3.6,12.6],[8,3.66,0],[38],[8,4,-.1]],
 [32.5,[7.75,3.7,12.4],[8,3.66,0],[38],[8,3.4,-.1]],
 [33.5,[8.7,2.9,14.0],[8.3,3.15,1.0],[38],[8.6,1.3,1.8]],
 [34.5,[8.4,3.0,14.2],[8.1,3.4,1.0],[38],[8,1.8,1.4]],
 [35.4,[8.0,3.2,15.2],[8,3.72,1],[38],[8,3.6,1.2]],
 [38.5,[8.0,3.45,14.6],[8,3.78,1],[38],[8,3.6,1.2]]].map(([t,p,l,f,o])=>({t,p,l,f,o}))
// ---------- interpretación
const paso=(x0,x1,z0,z1,u,n,amp=.24)=>{const f=u*n*Math.PI,mv=u>0&&u<1?1:0,a=Math.sin(f),b=Math.sin(f+Math.PI);return{x:lerp(x0,x1,u),z:lerp(z0,z1,u),fL:[-.17,mv*Math.max(0,Math.cos(f))*.17,mv*a*amp],fR:[.17,mv*Math.max(0,-Math.cos(f))*.17,mv*b*amp],ab:mv*Math.abs(Math.cos(f))*.06,tilt:mv*a*.07,hL:[-.52,.62,.12-mv*a*.34],hR:[.52,.62,.12+mv*a*.34]}}
const mira=(x,z,tx,tz)=>Math.atan2(tx-x,tz-z)
const HL=[-.5,.55,.16],HR=[.5,.55,.16]
function actua(t){
  let P={}
  const resp=Math.sin(t*2.6)*.012
  if(t<5.5){
    P={x:1.72,z:.75,ry:kf(t,[[3.2,-.55],[4.2,.05]]),hy:kf(t,[[2.4,-.25],[3.1,-.45],[4.2,.0]]),hp:kf(t,[[0,.12],[3.3,.05],[4.2,-.03]]),hr:kf(t,[[2.9,0],[3.5,.20],[4.4,.13],[5.3,.16]]),ex:kf(t,[[2.4,-.4],[3.2,-1],[4.1,0],[4.9,0],[5.1,-.7],[5.35,-.7]]),ey:kf(t,[[2.6,-.2],[3.3,.8],[4.2,.2]]),
      br:kf(t,[[A.mejor,0],[A.mejor+.3,1.15]]),bl:kf(t,[[A.mejor,.2],[A.mejor+.3,-.35]]),ms:kf(t,[[2.8,.4],[3.6,-.3]]),mw:.75,mo:0,
      hR:kf(t,[[2.6,HR],[3.3,[.30,1.02,.62]]]),hL:kf(t,[[2.6,HL],[3.3,[-.30,.78,.42]]]),lean:kf(t,[[1.5,.06],[2.6,.14],[3.4,-.05]]),sq:1+resp}
  }else if(t<7.5){
    const n=t-A.no,d=t<A.nec+1.05?Math.sin((t-A.no)*13)*.27*ss(A.no-.02,A.no+.12,t)*(1-ss(A.nec+.7,A.nec+1.05,t)):0
    P={x:1.72,z:.75,ry:kf(t,[[5.5,.05],[6.7,-.1],[7.4,-.45]]),hy:d+kf(t,[[6.8,0],[7.3,-.45]]),hr:.02,hp:-.02,pt:t>5.55&&t<6.95?1:0,hR:kf(t,[[5.45,[.30,1.02,.62]],[5.72,[.60,1.30,.44],back],[6.85,[.60,1.27,.44]],[7.3,HR]]),hL:kf(t,[[5.5,[-.30,.78,.42]],[5.8,[-.44,.66,.05]]]),
      bl:kf(t,[[5.5,-.3],[5.75,.65]]),br:kf(t,[[5.5,1.1],[5.75,.65]]),ms:kf(t,[[5.5,-.3],[5.8,.95]]),mw:1.05,mo:t<A.nec+.95?[.55,.15,.5,.3,.6,.2][Math.floor(n*9)%6]||0:0,sq:kf(t,[[5.45,1],[5.6,.92],[5.78,1.06],[5.95,1]]),ex:kf(t,[[6.8,0],[7.2,-.8]]),lid:.08}
    if(P.pt)P.hR=[P.hR[0]+Math.sin((t-A.no)*13)*.10,P.hR[1],P.hR[2]]
  }else if(t<15.55){
    const u=lin(7.5,8.15,t),a=paso(1.72,2.2,.75,1.35,u,3);const sor=ss(A.costos-.1,A.costos+.2,t),ale=ss(A.result,A.result+.3,t)*(1-ss(A.inc,A.inc+.3,t))
    P={...a,ry:kf(t,[[7.5,.4],[8.2,-.75]]),hy:kf(t,[[8,-.1],[8.8,.25],[A.result,.1],[A.inc,-.25]]),ey:kf(t,[[8,.2],[9,.9],[A.efi,.5],[A.inc,.5],[A.costos,.9]]),ex:kf(t,[[A.efi,-.2],[A.inc+.2,-1],[15,-1]]),bl:lerp(ale*.6,1.0,sor),br:lerp(ale*.6,1.0,sor),bt:sor*-.7,mo:sor*.95+ale*.35,ms:lerp(.4+ale*.5,.1,sor),mw:lerp(1,.62,sor),lid:lerp(.12,0,sor),
      sq:(1+resp)*kf(t,[[A.costos-.12,1],[A.costos,.90],[A.costos+.15,1.09],[A.costos+.35,1]]),lean:-.10*sor,ab:(a.ab||0)+kf(t,[[A.costos,0],[A.costos+.12,.14],[A.costos+.28,0]])}
    if(u>=1){P.hL=kf(t,[[8.2,HL],[8.7,[-.34,.82,.46]],[A.costos-.05,[-.34,.82,.46]],[A.costos+.15,[-.56,1.22,.42]]]);P.hR=kf(t,[[A.result,HR],[A.result+.3,[.46,.86,.46]],[A.inc+.4,HR],[A.costos-.05,HR],[A.costos+.15,[.56,1.22,.42]]])}
  }else if(t<17.4){ // corre tras la moneda
    const u=lin(15.62,17.3,t),a=paso(2.2,6.2,1.35,.95,u,11,.32);P={...a,z:a.z+Math.sin(u*Math.PI)*-.35,ry:kf(t,[[15.5,.2],[15.75,1.5],[17.0,1.45],[17.3,.85]]),lean:.24*(1-ss(17,17.3,t)),hp:-.08,ex:.5,ey:-.5,mo:.55,ms:.6,bl:.6,br:.6,hL:[-.5,.86+a.hL[2]*.4,a.hL[2]+.12],hR:[.5,.86+a.hR[2]*.4,a.hR[2]+.12]}
  }else if(t<23.6){ // descubre la laptop
    const e=ss(18.25,18.7,t),j=ss(A.jk-.05,A.jk+.2,t);
    P={x:6.2,z:.95,ry:kf(t,[[17.3,.85],[18.4,.7],[20.4,.35],[22.6,.62]]),hy:kf(t,[[17.4,.25],[18.3,.42],[20.3,-.05],[21.0,.25],[22.4,.35]]),hp:kf(t,[[17.4,.24],[18.3,.10],[20,-.04],[21,.12]]),hr:kf(t,[[18.6,0],[19.4,-.12],[21,.05]]),ex:kf(t,[[17.4,.6],[20,.5],[20.4,0],[20.9,.8]]),ey:kf(t,[[17.4,-.8],[18.4,-.1],[20,.1],[21,-.5]]),bl:.3+e*.75,br:.3+e*.75,lid:lerp(.12,0,e),mo:e*.5+j*.45-ss(20.2,20.6,t)*.35,ms:.4+j*.6,mw:1,
      hL:kf(t,[[17.4,HL],[18.3,HL],[A.jk+.15,[-.56,1.16,.36],back],[20.0,[-.56,1.12,.36]],[20.5,HL]]),hR:kf(t,[[17.4,HR],[18.3,[.46,.8,.42]],[A.jk+.15,[.56,1.16,.36],back],[20.0,[.56,1.12,.36]],[20.4,[.56,.92,.50]],[A.ana,[.60,1.0,.50]],[23.0,[.60,.98,.50]],[23.25,[.62,1.18,.52]],[23.55,[.62,.72,.60]]]),
      ab:kf(t,[[A.jk,0],[A.jk+.17,.24],[A.jk+.34,0],[A.jk+.5,.16],[A.jk+.66,0]]),sq:kf(t,[[A.jk-.12,1],[A.jk,.88],[A.jk+.17,1.08],[A.jk+.36,.92],[A.jk+.5,1.05],[A.jk+.8,1+resp]]),lean:kf(t,[[17.4,.16],[18.2,.12],[18.6,-.05],[22.9,0],[23.3,.12],[23.7,.05]])}
  }else if(t<26.75){
    const u=lin(25.95,26.7,t),a=paso(6.2,4.8,.95,4.2,u,5,.3)
    P={...a,ry:u>0?mira(6.2,.95,4.8,4.2):kf(t,[[23.5,.6],[24.3,.35],[25.2,.15]]),hy:kf(t,[[23.7,.45],[25,.4],[25.8,.2]]),hp:kf(t,[[24.8,.05],[25.3,-.12]]),ey:kf(t,[[24.6,0],[25.2,.8]]),ex:.6,bl:.8,br:.8,mo:kf(t,[[A.ocho,.15],[A.ocho+.2,.8],[25.8,.4]]),ms:1,sq:kf(t,[[A.ocho-.1,1],[A.ocho+.02,.9],[A.ocho+.2,1.07],[A.ocho+.4,1]])}
    if(u<=0){P.hR=kf(t,[[23.6,[.62,.72,.60]],[24.4,HR],[A.ocho+.2,[.62,1.32,.32],back]]);P.hL=kf(t,[[24.8,HL],[A.ocho+.2,[-.6,.95,.3]]])}
  }else if(t<33.15){ // presenta el taller desde el primer plano
    const y=kf(t,[[26.85,-2.4],[27.12,-.82,back],[32.62,-.82],[32.95,-2.6]]),m1=ss(A.mallas-.1,A.mallas+.15,t)*(1-ss(28.0,28.2,t)),c1=ss(A.calc-.1,A.calc+.15,t)*(1-ss(30.15,30.35,t)),g=ss(A.taller-.05,A.taller+.2,t)
    P={x:8,z:3.4,y,ry:0,hy:.0+.38*(c1-m1)*.8+(g?Math.sin(t*2.2)*.12:0),hr:(m1-c1)*.10+Math.sin(t*3)*.02,ex:c1-m1,ey:-.3*(m1+c1)+g*.4,bl:.5+.4*g,br:.5+.4*g,ms:1,mw:1.1,mo:Math.max(.25*(m1+c1),g*(.35+.4*Math.abs(Math.sin(t*7)))*(t<32.1?1:.4)),
      hL:[lerp(-.5,-.62,Math.max(m1,g)),lerp(.55,lerp(1.2,1.42,g),Math.max(m1,g)),.40],hR:[lerp(.5,.62,Math.max(c1,g)),lerp(.55,lerp(1.2,1.42,g),Math.max(c1,g)),.40],sq:1+resp+kf(t,[[A.taller,0],[A.taller+.12,.07],[A.taller+.3,0]])}
  }else{ // corre, salta y pulsa
    const u=lin(33.15,33.98,t),a=paso(11.6,9.9,2.6,1.7,u,6,.3),j=lin(34.08,34.55,t)
    P={...a,ry:-1.35,lean:.12,hp:-.02,ex:0,mo:.45,ms:.9,bl:.6,br:.6}
    if(t>=33.98){const h=Math.sin(j*Math.PI);P={x:lerp(9.9,8,j),z:lerp(1.7,1.35,j),y:0,ab:0,ry:lerp(-1.35,-.05,ss(.25,1,j)),bl:.8,br:.8,ms:1,mw:1.1,mo:.8,lid:.05,sq:kf(t,[[33.98,1],[34.08,.80],[34.22,1.14],[34.5,1.05],[34.6,.76],[34.8,1.08],[35.0,1]]),hL:kf(t,[[34,[-.5,.5,-.2]],[34.25,[-.62,1.4,.1]],[34.55,[-.62,1.3,.2]],[34.75,[-.62,.75,.25]],[35.2,[-.60,1.02,.42]]]),hR:kf(t,[[34,[.5,.5,-.2]],[34.25,[.62,1.4,.1]],[34.55,[.62,1.3,.2]],[34.75,[.62,.75,.25]],[35.2,[.62,1.32,.35]]]),fL:[-.17,h*.12,-h*.08],fR:[.17,h*.05,h*.10]}
      P.y=j<1?h*1.05+j*.92:bh(t)
      if(t>35.2){const r=t-35.2;P.hR=[.64+Math.sin(r*7.5)*.13*(1-ss(37.6,38.2,t)),1.34,.36];P.hr=.09*Math.sin(r*2.4);P.mo=t<36.6?.5:.0;P.ms=1.15;P.sq=1+resp*1.3;P.hy=Math.sin(r*1.3)*.08}}
  }
  // parpadeos
  for(const b of[2.2,3.9,8.9,10.9,13.3,18.0,20.75,22.3,27.6,29.6,31.4,36.1])if(t>=b&&t<b+.17)P.lid=1
  return P}
const bh=t=>.92-.34*kf(t,[[34.5,0],[34.6,1],[34.8,-.12],[34.98,.10],[35.15,0]])
// ---------- utilería
const mt=new THREE.Matrix4()
function monta(t,q){
  uBoil.value=Math.floor(q*6)%4
  // camión
  const xc=lerp(-10.5,13,cl(t/6.6)),zc=-4.0+Math.cos(xc*.33)*.35;cami.visible=t<6.4;cami.position.set(xc,0,zc);cami.rotation.y=Math.sin(xc*.33)*.11;cami.userData.b.position.y=.025*Math.sin(q*31);cami.userData.b.rotation.z=.008*Math.sin(q*23);for(const r of cami.userData.r)r.rotation.z=-xc/.45
  for(const[e,f]of[[ex,0],[ex2,2]]){e.userData.t.rotation.y=.35*Math.sin(q*.8+f);e.userData.a.rotation.z=-1.75+.3*Math.sin(q*1.1+f)}pe.userData.b.position.y=1.0+.18*Math.sin(q*2.4);pe.visible=true
  // pregunta
  t1.forEach((g,i)=>{saleTexto(g,q,[A.mas-.05,A.mas+.55,A.mejor-.5][i],.03);vaTexto(g,q,4.36,.22)})
  nacer(q1,q,2.35,.75);const u1=lin(...X1,q);q1.visible=q1.visible&&u1<=0;mesa.visible=q<7.0;sq(mesa,1-.97*ei(lin(6.55,6.98,q)),1);q1.position.set(0,1.50,0);q1.rotation.y=Math.sin(q*2)*.22
  if(q>6.2&&q<6.6)sq(q1,1-.25*lin(6.2,6.5,q))
  t2.forEach((g,i)=>{saleTexto(g,q,i?A.nec-.05:A.no-.05,.028,.3);vaTexto(g,q,6.95,.3)})
  mA.set(u1,q)
  // balanza
  const u4=q<17;bal.visible=u1>=1;const inc=kf(q,[[7.6,.16],[7.85,-.10],[8.15,.04],[8.4,0],[A.ing,0],[A.ing+.3,-.07],[A.result,-.07],[A.result+.35,-.17],[A.efi,-.17],[A.efi+.35,-.26],[A.efi+.8,-.29],[A.inc,-.29],[A.inne,-.14],[A.costos,.0],[A.oper,.20],[A.oper+.7,.34],[A.oper+.9,.29],[15.2,.32]])
  bal.userData.inc(inc);const im=lin(7.62,8.0,q);bal.scale.set(1+.08*Math.sin(im*9)*(1-im),1-.12*Math.sin(im*9)*(1-im),1)
  carga.forEach(o=>nacer(o.g,q,o.t-.05,.45))
  mon.forEach(o=>{o.g.visible=q>=o.t;const u=lin(o.t,o.t+.3,q),v=bounce(u*.98);o.g.position.set(o.x,o.y+(1-v)*1.5,o.z);o.g.rotation.set((1-u)*2.5,o.r,(1-u)*1.6);if(u>=1)o.g.rotation.set(.05*Math.sin(o.r),o.r,.05*Math.cos(o.r))})
  t3.forEach((g,i)=>{const e=[A.efi-.05,A.efi+.6,A.costos-.05,A.oper-.05][i];saleTexto(g,q,e,.03,.36);vaTexto(g,q,i<2?A.inne+.45:15.05,.2)})
  // la moneda que conduce al software (24 fps: la cámara va con ella)
  hero.visible=t>=15.12&&q<X2[0];if(hero.visible){const f=lin(15.12,15.55,t),r=lin(15.55,16.98,t),e=1-Math.pow(1-r,1.35);const pa=new THREE.CatmullRomCurve3([[-1.75,.35,1.5],[-.4,.35,2.5],[2.4,.35,2.55],[5.4,.35,2.0],[8,.35,1.0]].map(p=>new THREE.Vector3(...p)))
    if(f<1){hero.position.set(lerp(-1.55,-1.75,f),lerp(2.15,.35,f*f)+Math.sin(f*Math.PI)*.35,lerp(.25,1.5,f));hero.rotation.set(Math.PI/2*f,0,-f*5)}
    else if(r<1){const p=pa.getPoint(e),d=pa.getTangent(e);hero.position.copy(p);hero.position.y=.35+Math.abs(Math.sin(r*14))*.16*(1-r)**2;hero.rotation.set(0,0,0);const z=new THREE.Vector3(-d.z,0,d.x).negate(),m=new THREE.Matrix4().makeBasis(new THREE.Vector3().copy(d),z.clone().normalize(),new THREE.Vector3(0,1,0));hero.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(d.clone().normalize(),z.normalize(),d.clone().normalize().cross(z)));hero.rotateY(e*28)}
    else hero.position.set(8,.12,1)}
  if(t>=16.98&&q<X2[0]){hero.rotation.set(.25*Math.sin(t*40)*(1-lin(16.98,17.12,t)),0,0)}
  mB.set(lin(...X2,q),q)
  const lv=q>=X2[1]&&q<X3[0];lap.visible=lv;const ab=kf(q,[[18.05,0],[18.62,1,back],[23.2,1],[23.55,0,ei]]);lap.userData.abre(ab);const sb=lin(18.0,18.3,q);lap.scale.set(1+.05*Math.sin(sb*9)*(1-sb),1-.2*Math.sin(sb*9)*(1-sb),1)
  const on=ss(A.jk-.12,A.jk+.08,q)*ss(.25,.7,ab);lap.userData.sc.material.color.setScalar(.02+on*1.02);brillo.intensity=lv?on*9:0;brillo.position.set(7.75,1.0,1.1)
  saleTexto(t4[0],q,A.sb-.35,.035);saleTexto(t4[1],q,A.imp-.1,.025);saleTexto(t4[2],q,A.imp+.3,.025);t4.forEach(g=>vaTexto(g,q,23.35,.3))
  // maqueta conceptual de malla: junto a la laptop y luego en la mano
  const mm=q>25;mb.visible=false;if(q>=A.ana-.1&&q<23.75){mb.position.set(8.55,0,2.0);mb.rotation.y=-.3;nacer(mb,q,A.ana-.1,.5,.92);if(q>23.45)sq(mb,1-.7*lin(23.45,23.75,q),1-lin(23.45,23.8,q))}
  if(mm&&q>=A.mallas-.15&&q<28.3){mb.position.set(6.98,.46,3.8);mb.rotation.y=.35;nacer(mb,q,A.mallas-.15,.4,.62);if(q>28.05)mb.scale.multiplyScalar(1-.9*lin(28.05,28.3,q))}
  const k0=mm?A.mallas:A.dis;mb.userData.k.forEach(([g,i])=>nacer(g,q,k0+i*.055,.3))
  ca.visible=false;if(q>=A.calc-.15&&q<30.4){ca.position.set(8.98,.46,3.8);ca.rotation.y=-.3;nacer(ca,q,A.calc-.15,.4,.62);if(q>30.15)ca.scale.multiplyScalar(1-.9*lin(30.15,30.4,q))}
  // calendario
  mC.set(lin(...X3,q),q);const cv=q>=X3[1]&&q<26.15;cal.visible=cv;cal.scale.setScalar(1);if(cv){const c=lin(X3[1],X3[1]+.3,q);cal.scale.set(1+.06*Math.sin(c*9)*(1-c),1-.10*Math.sin(c*9)*(1-c),1);for(let i=0;i<3;i++)cal.userData.pasa(i,lin(24.40+i*.13,24.60+i*.13,q));const d=cal.userData.dia,z=ss(A.ocho-.1,A.ocho+.05,q);d.scale.setScalar(1+z*.35);d.position.z=z*.06
    if(q>25.9)cal.scale.multiplyScalar(1-.5*lin(25.9,26.15,q))}
  // 08: sale de su casilla, crece y ocupa su lugar en el tablero
  const pd8=[8.0,1.10,.5];o8.visible=q>=A.ocho&&q<X4[0];if(o8.visible){const p=kf(q,[[A.ocho,pd8],[A.ocho+.45,[8.0,.62,1.5]],[25.95,[8.0,.66,1.5]],[26.6,[6.80,2.56,-.18]]]),e=kf(q,[[A.ocho,.08],[A.ocho+.45,.98,back],[25.95,1.02],[26.6,.93]]);o8.position.set(...p);const g=lin(A.ocho+.3,A.ocho+.8,q),y=1+.16*Math.sin(g*10)*(1-g);o8.scale.set(e/Math.sqrt(y),e*y,e);o8.rotation.y=kf(q,[[A.ocho,-1.2],[A.ocho+.5,0,back]])}
  // tablero
  const tv=q>=25.98&&q<X4[0];TB.visible=tv;if(tv){const u=lin(25.98,26.5,q),b=back(u,1.3);TB.scale.set(lerp(.48,1,b),lerp(.36,1,back(lin(26.02,26.6,q),1.5)),1)
    fec.forEach((g,i)=>saleTexto(g,q,26.5+i*.1,.02,.3));const tT=[A.dis2-.1,A.mallas-.05,A.calc-.1,A.factor+.35,29.95];tit.forEach((g,i)=>saleTexto(g,q,tT[i],.02,.3))
    saleTexto(cab[0],q,A.taller-.05,.022,.32);saleTexto(cab[1],q,A.grat+.25,.03,.32);nacer(mar,q,30.62,.4);doc.forEach((g,i)=>saleTexto(g,q,30.74+i*.09,.010,.24))
    const z=back(lin(26.7,27.0,q),1.4)*(1-ei(lin(30.12,30.36,q)));LT.visible=z>0;LT.scale.setScalar(Math.max(.01,z))}
  mD.set(lin(...X4,q),q)
  bot.visible=q>=X4[1];if(bot.visible){const c=lin(X4[1],X4[1]+.35,q);bot.scale.set(1+.06*Math.sin(c*9)*(1-c),1-.16*Math.sin(c*9)*(1-c),1);const h=(.92-bh(q))/.60;const y=1-h*.95;bot.userData.b.scale.set(1/Math.sqrt(Math.max(.4,y)),y,1/Math.sqrt(Math.max(.4,y)));bot.userData.b.scale.x=Math.min(1.13,bot.userData.b.scale.x);bot.userData.b.scale.z=Math.min(1.13,bot.userData.b.scale.z)}
  // partículas → marco del logotipo
  pg.forEach((p,i)=>{const a=q-34.55-p.d*.3;p.o.visible=a>=0;if(a<0)return;const u=ss(.25+p.d,.95+p.d,a),b=[8+p.v[0]*a,.8+p.v[1]*a*1.5-1.6*a*a,1.4+p.v[2]*a];p.o.position.set(...b.map((x,j)=>lerp(x,p.to[j],u)));const z=p.r*(1+.10*Math.sin(q*5+i))*eo(a*6);const e=1+.5*(1-u)*Math.sin(a*12+i);p.o.scale.set(z/Math.sqrt(e),z*e,z/Math.sqrt(e))})
  const lu=lin(35.15,35.55,q);LG.visible=lu>0;LG.scale.setScalar(Math.max(.01,back(lu,1.4)))
  saleTexto(t6[0],q,A.insc-.02,.03,.34);saleTexto(t6[1],q,34.72,.04,.36);saleTexto(t6[2],q,35.75,.02,.3);saleTexto(t6[3],q,35.98,.02,.3)
  pd.forEach((p,i)=>{const dz=Math.abs(p[2]-mo.foco.z),v=p[3]*(1-ss(1.6,3.2,dz));mt.makeScale(v,v,v);mt.setPosition(p[0]+Math.sin(t*.3+p[4])*.5,p[1]+Math.sin(t*.23+p[4]*2)*.35,p[2]+Math.cos(t*.27+p[4])*.4);po.setMatrixAt(i,mt)});po.instanceMatrix.needsUpdate=true}
// ---------- subtítulos y firma
const SIN=[[5.4,7.45],[24.6,32.9],[33.3,99]],sub=[];{let c=[];const cierra=()=>{if(c.length)sub.push(c);c=[]};PAL.forEach((p,i)=>{const n=c.reduce((a,x)=>a+x.text.length+1,0);if(n+p.text.length>31)cierra();c.push(p);if(/[.?!,]$/.test(p.text))cierra()});cierra()
  for(let i=1;i<sub.length;i++)if(sub[i].length==1&&sub[i-1].length>2&&!/[.?!,]$/.test(sub[i-1].at(-1).text))sub[i].unshift(sub[i-1].pop())}
const cv=document.createElement('canvas');cv.width=W;cv.height=H;const cx=cv.getContext('2d')
function encima(t){
  const al=ss(2.35,2.7,t)*(1-ss(15.15,15.35,t)*(1-ss(17.1,17.4,t)))*(1-ss(24.15,24.35,t));if(al>0){cx.globalAlpha=al;const a=300;cx.drawImage(iLogo,W-a-56,150,a,a*492/1600);cx.globalAlpha=1}
  if(SIN.some(([a,b])=>t>=a&&t<b))return
  const i=sub.findIndex((g,i)=>t>=g[0].start-.06&&t<Math.min(g.at(-1).end+.35,sub[i+1]?sub[i+1][0].start-.06:99));if(i<0)return
  const g=cx.createLinearGradient(0,1380,0,1920);g.addColorStop(0,'rgba(2,29,41,0)');g.addColorStop(1,'rgba(2,29,41,.72)');cx.fillStyle=g;cx.fillRect(0,1380,W,540)
  cx.font='800 58px Montserrat';cx.textBaseline='alphabetic';cx.lineJoin='round';const L=[[]];const sp=cx.measureText(' ').width
  const an2=sub[i].map(p=>cx.measureText(p.text).width+sp),tot=an2.reduce((a,b)=>a+b,0);let corte=99,me=1e9;if(tot>880){let z=0;an2.forEach((a,k)=>{z+=a;const m=Math.max(z,tot-z);if(m<me){me=m;corte=k+1}})}
  sub[i].forEach((p,k)=>{if(k==corte)L.push([]);L.at(-1).push([p,an2[k]-sp])})
  L.forEach((l,j)=>{let x=(W-l.reduce((a,p)=>a+p[1]+sp,-sp))/2;const y=1560+j*72;for(const[p,a]of l){cx.lineWidth=13;cx.strokeStyle='#021D29';cx.strokeText(p.text,x,y);cx.fillStyle=t>=p.start-.03&&t<p.end+.05?'#00D4CF':'#F2F7F7';cx.fillText(p.text,x,y);x+=a+sp}})}
window.escena={mo,A,s}
window.dibuja=(t,N,cal=.95)=>{
  const q=Math.floor(t*12+1e-4)/12;const p=curva(t,cm,'p'),l=curva(t,cm,'l'),o=curva(t,cm,'o');mo.foco.set(...o);I.pose(actua(q));monta(t,q)
  cam.fov=curva(t,cm,'f')[0];cam.position.set(...p);cam.position.x+=.018*ruido(t*.7,1,1);cam.position.y+=.018*ruido(t*.7,9,1);cam.lookAt(...l);cam.updateProjectionMatrix()
  mo.foco.set(...o);mo.ap=kf(t,[[0,.05],[4,.05],[4.7,.045],[7.6,.075],[15.2,.075],[15.7,.06],[17.6,.05],[20,.07],[26,.05],[26.8,.05],[33.5,.06],[36,.07]])
  mo.cen.set(lerp(l[0],o[0],.5),1.5,lerp(l[2],o[2],.5));mo.lr=ss(-.5,.7,t);mo.lk=lerp(.03,1,ss(.35,1.5,t));mo.ex=1.02+.008*(ruido(q*7,3,3))
  mo.render(N,Math.round(q*12));cx.drawImage(mo.r.domElement,0,0);encima(t);return cv.toDataURL('image/jpeg',cal).split(',')[1]}
document.body.append(cv);window.LISTO=1
