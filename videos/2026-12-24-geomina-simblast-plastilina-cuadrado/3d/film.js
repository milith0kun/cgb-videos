// Línea de tiempo. t = segundo real (cámara y ruedas a 24 fps); q = pose sostenida (12 por segundo).
import {THREE,Motor,Morfo,muestra,clay,M,G,C,cl,lerp,ss,lin,eo,ei,back,bounce,kf,curva,nacer,sq,texto,saleTexto,vaTexto,cargarFuente,rnd,semilla,uBoil,ruido,W,H} from './engine.js'
import {Ingeniero} from './personaje.js'
import * as K from './mundo.js'
import {Voladuras} from './explosion.js'
import {PAL,DUR} from './tiempos.js'
const w=(s,n=0)=>PAL.filter(p=>p.text.toLowerCase().normalize('NFD').replace(/[^a-z0-9]/g,'')===s)[n].start
const A={exp1:w('explosivo')+.60,mas:w('mas'),mejor:w('mejor'),vol:w('voladura'),no:w('no'),nec:w('necesariamente'),desafio:w('desafio'),ing:w('ingenieria'),result:w('resultados'),efi:w('eficientes'),sin:w('sin'),inc:w('incrementar'),inne:w('innecesariamente'),costos:w('costos'),oper:w('operacionales'),aqui:w('aqui'),herr:w('herramientas'),jk:w('jk'),sb:w('simblast'),imp:w('importancia'),ana:w('analisis'),dis:w('diseno',0),este:w('este'),ocho:w('ocho'),enero:w('enero'),apr:w('aprende'),dis2:w('diseno',1),mallas:w('mallas'),calc:w('calculo'),factor:w('factor'),taller:w('taller'),grat:w('gratuito'),insc:w('inscribete'),geo:w('geomina')}
await cargarFuente();await document.fonts.load('800 60px Montserrat')
const img=src=>new Promise((r,e)=>{const i=new Image();i.onload=()=>r(i);i.onerror=e;i.src=src})
const[iLogo,iJK,iDoc]=await Promise.all(['../assets/marca/logo.png','../assets/marca/jk.png','../assets/docente-recorte.png'].map(img))
const tex=(cw,ch,f)=>{const c=document.createElement('canvas');c.width=cw;c.height=ch;f(c.getContext('2d'));const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;t.generateMipmaps=true;t.minFilter=THREE.LinearMipmapLinearFilter;return t}
const mo=new Motor(),s=mo.s,cam=mo.cam
// ---------- reparto
K.mina(s);const cami=K.camion(s),ex=K.excavadora(s,1.15),pe=K.perforadora(s,1.0),ex2=K.excavadora(s,.9)
ex.position.set(-3.6,1.55,-10.2);ex.rotation.y=-.5;pe.position.set(5.2,0,-5.9);pe.rotation.y=-.35;ex2.position.set(13.6,0,-5.0);ex2.rotation.y=2.6
const mesa=K.maqueta(s),q1=K.interrogacion();s.add(q1);const bal=K.balanza(s),I=new Ingeniero(s)
const bl=clay(C.blanco),li=clay(C.lima),tq=clay(C.turq)
const T=(str,x,y,z,o)=>{const g=texto(str,{mat:bl,...o});g.position.set(x,y,z);s.add(g);return g}
const t1=[T('¿MÁS',.95,5.20,0,{t:.70}),T('EXPLOSIVO',.95,4.56,0,{t:.58,mat:li}),T('ES MEJOR',.95,3.93,0,{t:.52}),T('VOLADURA?',.95,3.31,0,{t:.52})]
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
const mb=K.maquetaBanco(s),ca=K.calculadora(s),dt=K.detonador(s),pena=M(K.roca(.42),clay(0x2b5560,{bump:1.4}),.4,.4,1.9,s)
// cartel final: panel liso, tipografía fina y docente recortado
const liso=(c,o={})=>clay(c,{bump:.06,rough:.62,...o}),bF=liso(0xeef5f5),lF=liso(C.lima),tF=liso(C.turq)
const TB=G(s,8,0,-.4),pl=(w,h,d,c,x,y,z)=>M(K.RB(w,h,d,.035,4),liso(c),x,y,z,TB)
pl(4.7,5.55,.16,0x072f45,0,5.62,0);pl(4.7,.86,.18,0x008C89,0,7.965,.01);pl(4.1,.022,.02,0x1b7f8c,0,4.93,.09)
for(const x of[-1.75,1.75])K.cil(.022,.022,9,clay(C.gris),TB,x,12.8,0,10,0)
const tt=(str,x,y,o)=>{const g=texto(str,{mat:bF,fondo:.10,b:.35,fino:1,...o});g.position.set(x,y,.10);TB.add(g);return g}
const cab=tt('TALLER GRATUITO · EN VIVO',0,7.10,{t:.245,mat:lF})
const tit=[tt('DISEÑO RÁPIDO DE',0,6.60,{t:.37}),tt('MALLAS EN BANCO',0,6.12,{t:.37}),tt('Y CÁLCULO DE FACTOR',0,5.76,{t:.20}),tt('DE POTENCIA EN',0,5.49,{t:.20}),tt('JK SIMBLAST',0,5.06,{t:.32,mat:tF})]
const o8=tt('08',-1.53,4.02,{t:.98,mat:lF}),fec=[tt('VIERNES',-.80,4.50,{t:.215,al:'l'}),tt('DE ENERO',-.80,4.25,{t:.215,al:'l'}),tt('DEL 2027',-.80,4.00,{t:.215,al:'l'})]
const doc=[tt('DOCENTE',-2.13,3.66,{t:.145,al:'l',mat:tF}),tt('Ing. Carlos Salas',-2.13,3.40,{t:.235,al:'l'}),tt('Especialista en',-2.13,3.18,{t:.145,al:'l'}),tt('Perforación y Voladura',-2.13,2.98,{t:.145,al:'l'})]
const mar=new THREE.Mesh(new THREE.PlaneGeometry(1.86,2.08),new THREE.MeshBasicMaterial({map:tex(1216,1360,c=>{c.imageSmoothingQuality='high';c.drawImage(iDoc,0,0,1216,1360)}),transparent:true,fog:false,color:0xdcdcdc,depthWrite:false}));mar.position.set(1.36,3.885,.12);TB.add(mar)
const LT=new THREE.Mesh(new THREE.PlaneGeometry(2.15,2.15*492/1600),new THREE.MeshBasicMaterial({map:tex(1600,492,c=>c.drawImage(iLogo,0,0)),transparent:true,fog:false,depthWrite:false}));LT.position.set(0,7.965,.12);TB.add(LT)
const bot=K.boton(s);bot.position.set(8,0,1.2)
const LG=new THREE.Mesh(new THREE.PlaneGeometry(3.9,3.9*492/1600),new THREE.MeshBasicMaterial({map:tex(1600,492,c=>c.drawImage(iLogo,0,0)),transparent:true,fog:false,depthWrite:false}));LG.position.set(8,7.05,1);s.add(LG)
const t6=[T('INSCRÍBETE',8,5.32,1,{t:.60}),T('GRATIS',8,4.55,1,{t:.72,mat:li}),T('NUNCA DEJES',8,4.08,1,{t:.27,mat:tq}),T('DE DESCUBRIR.',8,3.72,1,{t:.27,mat:tq})]
semilla(21);const pg=[];{const ge=[0,1,2].map(i=>new THREE.SphereGeometry(1,20,14)),ms=[clay(C.turq),clay(C.esm),clay(C.lima),clay(0x1b7f9c)];const N=54;for(let i=0;i<N;i++){const o=M(ge[i%3],ms[i%7==0?2:i%2?0:i%4?1:3],0,0,0,s);const a=i/N*Math.PI*2,ca2=Math.cos(a),sa=Math.sin(a),k=1/Math.pow(Math.abs(ca2)**5+Math.abs(sa)**5,.2);pg.push({o,to:[8+ca2*k*2.2,7.05+sa*k*.92,1+(rnd()-.5)*.1],r:.055+rnd()*.055,v:[(rnd()-.5)*4.4,3+rnd()*3.4,(rnd()-.2)*2.2],d:rnd()*.22})}}
// rocas de primer plano y polvo en suspensión
semilla(33);{const rg=K.RB(1,1,1,.4,6);for(const[x,y,z,e]of[[-4.6,.2,6.2,1.1],[4.6,.05,7.6,.7],[12.0,.2,6.4,1.0]]){const o=M(rg,clay(0x16505c),x,y,z,s);o.scale.set(e*1.4,e*.8,e);o.rotation.y=x}}
const po=new THREE.InstancedMesh(new THREE.SphereGeometry(1,6,5),new THREE.MeshBasicMaterial({color:0x6fd8d4}),170),pd=[...Array(170)].map(()=>[-6+rnd()*22,.2+rnd()*8,-4+rnd()*11,.005+rnd()*.008,rnd()*9]);po.frustumCulled=false;s.add(po)
const brillo=new THREE.PointLight(0xc9fbf5,0,6,1.6);s.add(brillo)
// ---------- voladuras
const TQ=[0x2fded6,0x0a9b97],LM=[0xf2f7f7,0x9fe0dc],B2=24.0
const V=new Voladuras(s,[
 ...[-2.6,-.7,1.2,3.1,5.0].map((x,i)=>({t:.21+i*.085,p:[x,.2,-6.2],e:1.75,v:1.5,k:.10,rocas:26})),
 {t:A.exp1,p:[1.0,.3,-5.2],e:3.3,v:2.1,k:.30,n:120,g:.8,rocas:60,c:[0x86a9ae,0x35606b]},{t:A.exp1+.12,p:[-2.2,.2,-5.8],e:2.3,v:1.8,k:.05,c:[0x86a9ae,0x35606b]},{t:A.exp1+.2,p:[4.4,.2,-5.8],e:2.3,v:1.8,k:.05,c:[0x86a9ae,0x35606b]},
 {t:6.72,p:[0,1.75,.1],alto:1.75,e:1.35,v:.95,k:.10,n:64,rocas:30},
 {t:6.72,p:[1.0,.3,2.3],e:1.0,v:.95,n:60,rocas:24},
 ...[[A.inc,1.6],[A.inne+.1,3.4],[A.inne+.55,-.4],[A.costos,2.6]].map(([t,x],i)=>({t,p:[x,3.2,-12.2],alto:3.1,e:1.5+i*.15,v:1.3,k:.045,rocas:14})),
 ...[4.6,6.3,8.0,9.7,11.4].map((x,i)=>({t:23.42+i*.075,p:[x,.2,-5.6],e:2.1,v:1.5,k:.10})),
 {t:23.72,p:[8,1.2,-1.5],e:3.7,v:1.35,k:.34,n:110,rocas:40,atras:1},
 ...[[8,1.2,2.6],[6.6,3.2,2.2],[9.4,3.4,2.2],[8,5.2,1.8],[6.3,.5,2.6],[9.6,.6,2.6],[8,3.6,2.4]].map((p,i)=>({t:23.70+i*.03,p,e:2.1,v:.92,n:150,g:.68,frio:1,rocas:0})),
 ...[[4.7,TQ],[11.3,LM],[5.6,LM],[10.4,TQ]].map(([x,c],i)=>({t:34.58+[0,.12,.5,.72][i],p:[x,3.2,-11.5],alto:3.1,e:1.55,v:1.0,c,k:.03,rocas:10,atras:1}))])
hero.position.set(7.75,.1,1.75);lap.userData.abre(0)
// ---------- cámara
const cm=[
 [0,[1.35,1.75,6.4],[1.55,1.75,.6],[40],[1.72,1.6,1.2]],
 [.22,[1.35,1.80,6.6],[1.5,1.85,.5],[40],[1.72,1.6,1.2]],
 [.70,[1.0,2.5,11.2],[.95,3.25,0],[40],[1.2,1.9,.4]],
 [3.85,[.8,2.6,11.8],[.95,3.25,0],[40],[1.2,1.9,.4]],
 [4.3,[.7,2.5,10.0],[.95,2.6,0],[40],[1.2,1.8,.6]],
 [4.9,[2.25,2.05,4.6],[1.6,1.86,.8],[38],[1.72,1.85,1.2]],
 [5.35,[2.15,2.1,4.8],[1.5,1.95,.8],[38],[1.72,1.85,1.2]],
 [5.75,[1.4,2.4,9.6],[.85,2.55,.5],[38],[1.6,1.9,1.0]],
 [6.5,[1.1,2.5,9.9],[.8,2.55,.4],[38],[1.2,1.9,.8]],
 [7.6,[-2.4,3.4,13.4],[.5,2.55,0],[35],[0,2,0]],
 [10.2,[-.2,2.8,13.9],[.6,2.50,0],[34],[.6,2,0]],
 [13.0,[2.6,2.7,13.8],[.6,2.50,0],[34],[.2,2,0]],
 [15.1,[.1,3.0,13.4],[.5,2.50,.1],[34],[-.6,2,.2]],
 [15.62,[-1.5,1.0,6.6],[-1.1,.95,1.2],[40],[-1.6,.6,1.6]],
 [16.2,[3.4,.72,7.1],[3.1,.8,2.0],[40],[2.6,.35,2.3]],
 [17.0,[7.0,1.1,8.6],[6.95,1.05,1.0],[40],[7.9,.3,1.1]],
 [17.7,[7.7,1.9,10.0],[7.35,1.4,.6],[40],[7.9,.8,.9]],
 [18.5,[8.7,2.1,10.6],[7.45,1.55,.4],[33],[7.3,1.4,.9]],
 [20.6,[7.6,2.3,11.2],[7.5,1.85,.4],[33],[7.4,1.5,.8]],
 [22.6,[7.0,2.5,11.2],[7.45,2.00,.4],[33],[7.2,1.5,.8]],
 [23.45,[7.4,2.6,12.2],[7.8,2.60,.2],[36],[7.2,1.4,.8]],
 [24.2,[8.0,3.6,15.4],[8,4.05,0],[36.3],[8,4,.2]],
 [26.0,[8.0,3.7,14.9],[8,4.08,0],[36.3],[8,4,.2]],
 [29.4,[8.35,3.8,14.7],[8,4.08,0],[36.3],[8,4,.2]],
 [32.5,[7.75,3.8,14.6],[8,4.08,0],[36.3],[8,4,.2]],
 [33.4,[8.0,3.3,14.2],[8,3.8,1],[38],[8,2.4,1.3]],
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
  if(t<5.5){ // pulsa el detonador; la voladura se le va de las manos
    const em=kf(t,[[0,0],[.06,0],[.17,1,ei]]),su=ss(.30,.42,t),ca=su*(1-ss(2.75,3.15,t)),du=ss(3.2,3.7,t);dt.userData.em=em
    P={x:1.72,z:.75,ry:kf(t,[[.3,0],[3.3,0],[3.8,-.5],[4.4,.05]]),hy:kf(t,[[1.2,0],[1.5,-.35],[2.3,.45],[2.9,.0],[3.8,-.45],[4.4,0]]),hp:kf(t,[[0,.10],[.17,.16],[.42,-.05],[1.0,.12],[3.2,.02]]),hr:kf(t,[[.3,0],[1.4,-.08],[2.2,.08],[3.3,0],[4.0,.18],[5.3,.16]]),ex:kf(t,[[1.2,0],[1.5,-.9],[2.0,.9],[2.7,0],[3.6,-1],[4.3,0],[4.9,0],[5.1,-.7]]),ey:kf(t,[[0,-.5],[.35,.3],[3.5,.8],[4.3,.2]]),
      br:lerp(lerp(.2,1.0,ca),1.15*du,du),bl:lerp(lerp(.2,1.0,ca),-.35*du,du),bt:-.6*ca,ms:lerp(lerp(1.1,-.1,su),-.3,du),mw:lerp(1.1,.75,su),mo:kf(t,[[.28,0],[.40,1],[2.0,.8],[2.9,.35],[3.4,0]]),lid:t>.55&&t<.95||t>A.exp1+.06&&t<A.exp1+.4?1:0,
      lean:kf(t,[[0,.10],[.17,.24],[.42,-.10],[.9,.16],[A.exp1,.12],[A.exp1+.2,.24],[2.9,.04],[3.6,-.05]]),ab:kf(t,[[.28,0],[.42,.26],[.58,0],[A.exp1+.05,0],[A.exp1+.18,.20],[A.exp1+.34,0]]),sq:1+resp-.05*ca,
      hL:kf(t,[[0,[-.17,1.06,.62]],[.17,[-.17,.78,.62]],[.28,[-.17,.78,.62]],[.45,[-.66,1.5,.25]],[.85,[-.50,1.72,.34]],[2.9,[-.50,1.70,.34]],[3.5,[-.30,.78,.42]]]),hR:kf(t,[[0,[.17,1.06,.62]],[.17,[.17,.78,.62]],[.28,[.17,.78,.62]],[.45,[.66,1.5,.25]],[.85,[.50,1.72,.34]],[2.9,[.50,1.70,.34]],[3.6,[.30,1.02,.62]]])}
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
  }else if(t<23.97){ // descubre la laptop
    const e=ss(18.25,18.7,t),j=ss(A.jk-.05,A.jk+.2,t);
    P={x:6.2,z:.95,ry:kf(t,[[17.3,.85],[18.4,.7],[20.4,.35],[22.6,.62]]),hy:kf(t,[[17.4,.25],[18.3,.42],[20.3,-.05],[21.0,.25],[22.4,.35]]),hp:kf(t,[[17.4,.24],[18.3,.10],[20,-.04],[21,.12]]),hr:kf(t,[[18.6,0],[19.4,-.12],[21,.05]]),ex:kf(t,[[17.4,.6],[20,.5],[20.4,0],[20.9,.8]]),ey:kf(t,[[17.4,-.8],[18.4,-.1],[20,.1],[21,-.5]]),bl:.3+e*.75,br:.3+e*.75,lid:lerp(.12,0,e),mo:e*.5+j*.45-ss(20.2,20.6,t)*.35,ms:.4+j*.6,mw:1,
      hL:kf(t,[[17.4,HL],[18.3,HL],[A.jk+.15,[-.56,1.16,.36],back],[20.0,[-.56,1.12,.36]],[20.5,HL],[22.7,HL],[22.95,[-.17,1.06,.62]],[23.2,[-.17,1.08,.62]],[23.33,[-.17,.78,.62]],[23.44,[-.17,.78,.62]],[23.6,[-.50,1.72,.34]]]),hR:kf(t,[[17.4,HR],[18.3,[.46,.8,.42]],[A.jk+.15,[.56,1.16,.36],back],[20.0,[.56,1.12,.36]],[20.4,[.56,.92,.50]],[A.ana,[.60,1.0,.50]],[22.7,[.60,.98,.50]],[22.95,[.17,1.06,.62]],[23.2,[.17,1.08,.62]],[23.33,[.17,.78,.62]],[23.44,[.17,.78,.62]],[23.6,[.50,1.72,.34]]]),
      ab:kf(t,[[A.jk,0],[A.jk+.17,.24],[A.jk+.34,0],[A.jk+.5,.16],[A.jk+.66,0]]),sq:kf(t,[[A.jk-.12,1],[A.jk,.88],[A.jk+.17,1.08],[A.jk+.36,.92],[A.jk+.5,1.05],[A.jk+.8,1+resp]]),lean:kf(t,[[17.4,.16],[18.2,.12],[18.6,-.05],[22.9,0],[23.33,.22],[23.6,.20]])}
  }else if(t<33.98){ // presenta el taller de pie sobre el botón
    const m1=ss(A.mallas-.1,A.mallas+.15,t)*(1-ss(28.0,28.2,t)),c1=ss(A.calc-.1,A.calc+.15,t)*(1-ss(30.15,30.35,t)),g=ss(A.taller-.05,A.taller+.2,t)*(1-ss(32.6,32.9,t)),o=ss(A.ocho-.1,A.ocho+.15,t)*(1-ss(25.7,26.0,t)),L=Math.max(m1,g),D=Math.max(c1,g,o)
    P={x:8,z:1.35,y:.92,ry:0,hy:.32*(c1-m1)+(g?Math.sin(t*2.2)*.12:0)-.1*o,hp:-.10*o,hr:(m1-c1)*.10+Math.sin(t*3)*.02,ex:c1-m1,ey:-.3*(m1+c1)+g*.4+o*.7,bl:.5+.4*g,br:.5+.4*g,ms:1,mw:1.1,mo:Math.max(.25*(m1+c1),.5*o,g*(.35+.4*Math.abs(Math.sin(t*7)))),
      hL:[lerp(-.5,-.64,L),lerp(.55,lerp(.98,1.42,g),L),.36],hR:[lerp(.5,.64,D),lerp(.55,lerp(.98,1.42,Math.max(g,o)),D),.36],sq:1+resp,lean:kf(t,[[33.5,0],[33.95,.12]])}
  }else{
    const j=lin(34.08,34.55,t);{const h=Math.sin(j*Math.PI);P={x:8,z:1.35,y:.92,ab:0,ry:-.05*j,bl:.8,br:.8,ms:1,mw:1.1,mo:.8,lid:.05,sq:kf(t,[[33.98,1],[34.08,.88],[34.22,1.06],[34.5,1.02],[34.6,.86],[34.8,1.04],[35.0,1]]),hL:kf(t,[[34,[-.5,.5,-.2]],[34.25,[-.62,1.4,.1]],[34.55,[-.62,1.3,.2]],[34.75,[-.62,.75,.25]],[35.2,[-.60,1.02,.42]]]),hR:kf(t,[[34,[.5,.5,-.2]],[34.25,[.62,1.4,.1]],[34.55,[.62,1.3,.2]],[34.75,[.62,.75,.25]],[35.2,[.62,1.32,.35]]]),fL:[-.17,h*.12,-h*.08],fR:[.17,h*.05,h*.10]}
      P.y=j<1?h*1.15+.92:bh(t)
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
  const xc=-10.5+3.56*(t-2.9),zc=-4.0+Math.cos(xc*.33)*.35;cami.visible=t>2.9&&t<9.8;cami.position.set(xc,0,zc);cami.rotation.y=Math.sin(xc*.33)*.11;cami.userData.b.position.y=.025*Math.sin(q*31);cami.userData.b.rotation.z=.008*Math.sin(q*23);for(const r of cami.userData.r)r.rotation.z=-xc/.45
  for(const[e,f]of[[ex,0],[ex2,2]]){e.userData.t.rotation.y=.35*Math.sin(q*.8+f);e.userData.a.rotation.z=-1.75+.3*Math.sin(q*1.1+f)}pe.userData.b.position.y=1.0+.18*Math.sin(q*2.4);pe.visible=t>8.6;pena.visible=t<7.0;{const u=lin(2.2,2.8,t),v=bounce(u);pena.position.set(.42,.34+(1-v)*6.5,2.15);pena.rotation.set((1-u)*2.2,.4,(1-u)*-2.6);pena.visible=t>2.2&&t<6.83}
  dt.visible=q<6.86||q>16.5&&q<23.95;{const h=q<10;dt.position.set(h?1.72:6.2+.70*Math.sin(.62),0,h?1.40:.95+.70*Math.cos(.62));dt.rotation.y=h?0:.62;dt.userData.baja(h?kf(q,[[0,0],[.06,0],[.17,1,ei]]):kf(q,[[23.2,0],[23.33,1,ei]]))}
  V.set(t<.21?-1:q+(t<1?t-q:0))
  // pregunta
  t1.forEach((g,i)=>{saleTexto(g,q,[.42,.62,2.10,2.35][i],.022,.3);vaTexto(g,q,3.84,.2)})
  nacer(q1,q,4.02,.5);q1.visible=q1.visible&&q<6.79;mesa.visible=q<6.86;mesa.scale.setScalar(1);q1.position.set(0,1.50,0);q1.rotation.y=Math.sin(q*2)*.22
  t2.forEach((g,i)=>{saleTexto(g,q,i?A.nec-.05:A.no-.05,.028,.3);vaTexto(g,q,6.62,.2)})
  // balanza
  const u4=q<17;bal.visible=q>=6.86&&q<23.9;const inc=kf(q,[[7.6,.16],[7.85,-.10],[8.15,.04],[8.4,0],[A.ing,0],[A.ing+.3,-.07],[A.result,-.07],[A.result+.35,-.17],[A.efi,-.17],[A.efi+.35,-.26],[A.efi+.8,-.29],[A.inc,-.29],[A.inne,-.14],[A.costos,.0],[A.oper,.20],[A.oper+.7,.34],[A.oper+.9,.29],[15.2,.32]])
  bal.userData.inc(inc);bal.scale.setScalar(1)
  carga.forEach(o=>nacer(o.g,q,o.t-.05,.45))
  mon.forEach(o=>{o.g.visible=q>=o.t;const u=lin(o.t,o.t+.3,q),v=bounce(u*.98);o.g.position.set(o.x,o.y+(1-v)*1.5,o.z);o.g.rotation.set((1-u)*2.5,o.r,(1-u)*1.6);if(u>=1)o.g.rotation.set(.05*Math.sin(o.r),o.r,.05*Math.cos(o.r))})
  t3.forEach((g,i)=>{const e=[A.efi-.05,A.efi+.6,A.costos-.05,A.oper-.05][i];saleTexto(g,q,e,.03,.36);vaTexto(g,q,i<2?A.inne+.45:15.05,.2)})
  // la moneda que conduce al software (24 fps: la cámara va con ella)
  hero.visible=t>=15.12&&q<23.9;if(hero.visible){const f=lin(15.12,15.55,t),r=lin(15.55,16.98,t),e=1-Math.pow(1-r,1.35);const pa=new THREE.CatmullRomCurve3([[-1.75,.35,1.5],[-.4,.35,2.5],[2.4,.35,2.55],[5.4,.35,2.75],[7.75,.35,1.75]].map(p=>new THREE.Vector3(...p)))
    if(f<1){hero.position.set(lerp(-1.55,-1.75,f),lerp(2.15,.35,f*f)+Math.sin(f*Math.PI)*.35,lerp(.25,1.5,f));hero.rotation.set(Math.PI/2*f,0,-f*5)}
    else if(r<1){const p=pa.getPoint(e),d=pa.getTangent(e);hero.position.copy(p);hero.position.y=.35+Math.abs(Math.sin(r*14))*.16*(1-r)**2;hero.rotation.set(0,0,0);const z=new THREE.Vector3(-d.z,0,d.x).negate(),m=new THREE.Matrix4().makeBasis(new THREE.Vector3().copy(d),z.clone().normalize(),new THREE.Vector3(0,1,0));hero.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(d.clone().normalize(),z.normalize(),d.clone().normalize().cross(z)));hero.rotateY(e*28)}
    else{const u=lin(16.98,17.2,t);hero.position.set(7.75,lerp(.35,.1,u*u),1.75);hero.rotation.set(Math.PI/2*(1-u*u),0,0)}}
  const lv=q>6&&q<23.9;lap.visible=lv;const ab=kf(q,[[17.25,0],[17.85,1]]);lap.userData.abre(ab);
  const on=ss(A.jk-.12,A.jk+.08,q)*ss(.25,.7,ab);lap.userData.sc.material.color.setScalar(.02+on*1.02);brillo.intensity=lv?on*9:0;brillo.position.set(7.75,1.0,1.1)
  saleTexto(t4[0],q,A.sb-.35,.035);saleTexto(t4[1],q,A.imp-.1,.025);saleTexto(t4[2],q,A.imp+.3,.025);t4.forEach(g=>vaTexto(g,q,23.0,.3))
  // maqueta conceptual de malla: junto a la laptop y luego en la mano
  const mm=q>25;mb.visible=false;if(q>=A.ana-.1&&q<23.9){mb.position.set(8.55,0,2.0);mb.rotation.y=-.3;nacer(mb,q,A.ana-.1,.5,.92);}
  if(mm&&q>=A.mallas-.15&&q<28.3){mb.position.set(6.95,.92,1.75);mb.rotation.y=.35;nacer(mb,q,A.mallas-.15,.4,.60);if(q>28.05)mb.scale.multiplyScalar(1-.9*lin(28.05,28.3,q))}
  const k0=mm?A.mallas:A.dis;mb.userData.k.forEach(([g,i])=>nacer(g,q,k0+i*.055,.3))
  ca.visible=false;if(q>=A.calc-.15&&q<30.4){ca.position.set(9.05,.92,1.75);ca.rotation.y=-.3;nacer(ca,q,A.calc-.15,.4,.68);if(q>30.15)ca.scale.multiplyScalar(1-.9*lin(30.15,30.4,q))}
  // cartel: baja con cables desde la nube de polvo y se retira izado
  TB.visible=q>=23.95&&q<33.2;if(TB.visible){const u=lin(23.98,24.5,t),v=lin(32.55,33.15,t);TB.scale.setScalar(.95);TB.position.y=.745+6.5*(1-back(u,1.1))+8*ei(v);TB.rotation.z=.018*Math.sin((t-24)*3.1)*Math.exp(-(t-24)*.55)
    saleTexto(cab,q,24.35,.008,.25);saleTexto(o8,q,A.ocho-.05,.08,.35);fec.forEach((g,i)=>saleTexto(g,q,A.ocho+.2+i*.12,.02,.25))
    {const a=eo(lin(25.7,26.05,q));mar.visible=a>0;mar.material.opacity=a;mar.position.y=3.885-.25*(1-a)}doc.forEach((g,i)=>saleTexto(g,q,25.8+i*.1,.010,.22))
    const tT=[25.15,25.4,26.05,26.25,26.45];tit.forEach((g,i)=>saleTexto(g,q,tT[i],.018,.25))}
  bot.visible=q>=23.95;if(bot.visible){const h=(.92-bh(q))/.60;const y=1-h*.95;bot.userData.b.scale.set(1/Math.sqrt(Math.max(.4,y)),y,1/Math.sqrt(Math.max(.4,y)));bot.userData.b.scale.x=Math.min(1.13,bot.userData.b.scale.x);bot.userData.b.scale.z=Math.min(1.13,bot.userData.b.scale.z)}
  // partículas → marco del logotipo
  pg.forEach((p,i)=>{const a=q-34.55-p.d*.3;p.o.visible=a>=0;if(a<0)return;const u=ss(.25+p.d,.95+p.d,a),b=[8+p.v[0]*a,.8+p.v[1]*a*1.5-1.6*a*a,1.4+p.v[2]*a];p.o.position.set(...b.map((x,j)=>lerp(x,p.to[j],u)));const z=p.r*(1+.10*Math.sin(q*5+i))*eo(a*6);const e=1;p.o.scale.set(z/Math.sqrt(e),z*e,z/Math.sqrt(e))})
  const lu=lin(35.15,35.55,q);LG.visible=lu>0;LG.scale.setScalar(Math.max(.01,back(lu,1.4)))
  saleTexto(t6[0],q,A.insc-.02,.03,.34);saleTexto(t6[1],q,34.72,.04,.36);saleTexto(t6[2],q,36.15,.02,.3);saleTexto(t6[3],q,36.32,.02,.3)
  pd.forEach((p,i)=>{const dz=Math.abs(p[2]-mo.foco.z),v=p[3]*(1-ss(1.6,3.2,dz));mt.makeScale(v,v,v);mt.setPosition(p[0]+Math.sin(t*.3+p[4])*.5,p[1]+Math.sin(t*.23+p[4]*2)*.35,p[2]+Math.cos(t*.27+p[4])*.4);po.setMatrixAt(i,mt)});po.instanceMatrix.needsUpdate=true}
// ---------- subtítulos y firma
const SIN=[[0,5.3],[5.4,7.45],[24.6,32.9],[33.3,99]],sub=[];{let c=[];const cierra=()=>{if(c.length)sub.push(c);c=[]};PAL.forEach((p,i)=>{const n=c.reduce((a,x)=>a+x.text.length+1,0);if(n+p.text.length>31)cierra();c.push(p);if(/[.?!,]$/.test(p.text))cierra()});cierra()
  for(let i=1;i<sub.length;i++)if(sub[i].length==1&&sub[i-1].length>2&&!/[.?!,]$/.test(sub[i-1].at(-1).text))sub[i].unshift(sub[i-1].pop())}
const cv=document.createElement('canvas');cv.width=W;cv.height=H;const cx=cv.getContext('2d')
function encima(t){
  const al=(1-ss(15.15,15.35,t)*(1-ss(17.1,17.4,t)))*(1-ss(23.75,23.95,t));if(al>0){cx.globalAlpha=al;const a=270;cx.drawImage(iLogo,W-a-48,48,a,a*492/1600);cx.globalAlpha=1}
  if(SIN.some(([a,b])=>t>=a&&t<b))return
  const i=sub.findIndex((g,i)=>t>=g[0].start-.06&&t<Math.min(g.at(-1).end+.35,sub[i+1]?sub[i+1][0].start-.06:99));if(i<0)return
  const g=cx.createLinearGradient(0,760,0,1080);g.addColorStop(0,'rgba(2,29,41,0)');g.addColorStop(1,'rgba(2,29,41,.72)');cx.fillStyle=g;cx.fillRect(0,760,W,320)
  cx.font='800 48px Montserrat';cx.textBaseline='alphabetic';cx.lineJoin='round';const L=[[]];const sp=cx.measureText(' ').width
  const an2=sub[i].map(p=>cx.measureText(p.text).width+sp),tot=an2.reduce((a,b)=>a+b,0);let corte=99,me=1e9;if(tot>880){let z=0;an2.forEach((a,k)=>{z+=a;const m=Math.max(z,tot-z);if(m<me){me=m;corte=k+1}})}
  sub[i].forEach((p,k)=>{if(k==corte)L.push([]);L.at(-1).push([p,an2[k]-sp])})
  L.forEach((l,j)=>{let x=(W-l.reduce((a,p)=>a+p[1]+sp,-sp))/2;const y=(L.length>1?948:1000)+j*58;for(const[p,a]of l){cx.lineWidth=11;cx.strokeStyle='#021D29';cx.strokeText(p.text,x,y);cx.fillStyle=t>=p.start-.03&&t<p.end+.05?'#00D4CF':'#F2F7F7';cx.fillText(p.text,x,y);x+=a+sp}})}
window.escena={mo,A,s}
window.dibuja=(t,N,cal=.95)=>{
  const q=Math.floor(t*12+1e-4)/12;const p=curva(t,cm,'p'),l=curva(t,cm,'l'),o=curva(t,cm,'o');mo.foco.set(...o);I.pose(actua(q));monta(t,q)
  cam.fov=curva(t,cm,'f')[0];cam.position.set(...p);cam.position.x+=.018*ruido(t*.7,1,1);cam.position.y+=.018*ruido(t*.7,9,1);const tb=V.temblor(t);cam.position.x+=tb*ruido(t*13,2,5);cam.position.y+=tb*ruido(t*13,8,5);cam.lookAt(...l);cam.rotation.z+=tb*.10*ruido(t*11,5,2);cam.updateProjectionMatrix()
  mo.foco.set(...o);mo.ap=kf(t,[[0,.05],[4,.05],[4.7,.045],[7.6,.075],[15.2,.075],[15.7,.06],[17.6,.05],[20,.07],[26,.05],[26.8,.05],[33.5,.06],[36,.07]])
  mo.cen.set(lerp(l[0],o[0],.5),1.5,lerp(l[2],o[2],.5));mo.lr=1;mo.lk=1;mo.ex=1.02+.008*(ruido(q*7,3,3))
  mo.render(N,Math.round(q*12));cx.drawImage(mo.r.domElement,0,0);encima(t);return cv.toDataURL('image/jpeg',cal).split(',')[1]}
document.body.append(cv);window.LISTO=1
