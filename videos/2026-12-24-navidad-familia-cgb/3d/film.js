import * as T from 'three'
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js'
const CAB=Object.fromEntries(await Promise.all(['topo','gotita','buho'].map(async n=>[n,await(await fetch(`./cabezas-${n}.json`)).json()])))
import {R,M,mk,halo,brillo,baston,esfera,estrella,corazon,pino,regalo,casa,muneco,gorro,vagoneta,libros,guirnalda,monton} from './mundo.js'
const W=1080,H=1920,FPS=24,SS=1.5;window.DUR=26.25
const BAR=.875,cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),ss=(t,a,b)=>{const u=cl((t-a)/(b-a));return u*u*(3-2*u)},mix=(a,b,u)=>a+(b-a)*u,atras=u=>{u=cl(u)-1;return 1+2.7*u*u*u+1.7*u*u},golpe=(t,d=.3)=>Math.exp(-(((t%BAR)+BAR)%BAR)/d*1.6)
const io=u=>u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2
const r=new T.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});r.setSize(W*SS,H*SS,false);r.shadowMap.enabled=true;r.shadowMap.type=T.PCFSoftShadowMap;r.toneMapping=T.NeutralToneMapping;r.toneMappingExposure=1.02;r.setClearColor(0,0)
const sc=new T.Scene(),cam=new T.PerspectiveCamera(32,W/H,.1,80);{const pm=new T.PMREMGenerator(r);sc.environment=pm.fromScene(new RoomEnvironment(),.04).texture;sc.environmentIntensity=.38}
const hemi=new T.HemisphereLight('#fff1e6','#cfc0de',.95),sol=new T.DirectionalLight('#ffe9c8',2.0);sol.castShadow=true;sol.shadow.mapSize.set(2048,2048);Object.assign(sol.shadow.camera,{left:-5,right:5,top:6,bottom:-3,near:1,far:26});sol.shadow.radius=6;sol.shadow.bias=-.0006;sol.shadow.normalBias=.03
sc.add(hemi,sol,sol.target);[hemi,sol].forEach(l=>l.layers.enableAll())
const luces=[],vivos=[],lejos=o=>{o.traverse(q=>q.layers.set(1));return o}
// ---------- suelo ----------
{const g=new T.PlaneGeometry(110,16,440,60);g.rotateX(-Math.PI/2);const p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i),k=ss(-z,1.6,6);p.setY(i,(Math.sin(x*1.3+z)*.03+Math.sin(x*.55-z*1.7)*.04)*.6-.02+k*(.35+.3*Math.sin(x*.8)+.15*Math.sin(x*1.9+1)))}g.computeVertexNormals();const m=mk(g,M.nieve,24,0,-2);m.castShadow=false;sc.add(m)}
const est=x=>{const g=new T.Group();g.position.x=x;sc.add(g);return g},pon=(g,o,x,y,z,e=1,ry=0)=>{o.position.set(x,y,z);o.scale.multiplyScalar(e);o.rotation.y=ry;g.add(o);return o}
const X=[0,13,26,39,52]
// 0 · aldea
{const g=est(X[0]);pon(g,casa(M.galleta),-2.05,.1,-2.9,1.25,.35);pon(g,casa(M.rojo),2.1,.1,-3.3,1.3,-.35);const a=pino(2.55,{bolas:1,estr:1,luces});pon(g,a,0,.1,-3.4);vivos.push(t=>a.estrella.rotation.y=t*1.5);pon(g,pino(1.7),-1.25,.15,-4.6);pon(g,pino(1.9),1.15,.15,-4.9);const m=muneco();pon(g,m,1.62,0,-1.25,.8,-.35);vivos.push(t=>m.rotation.z=Math.sin(t*Math.PI*2/BAR/2)*.09);pon(g,regalo(.42,.4,.42,M.rojo,M.oro),-1.55,0,-.75,1,.4);pon(g,regalo(.3,.3,.3,M.verde,M.crema),-1.18,0,-.45,1,-.3)
 for(let i=0;i<9;i++)lejos(pon(g,pino(R(2.2,3.6)),-7+i*1.75+R(-.3,.3),-.1,R(-8.5,-7)));guirnalda(g,[-3,5.35,-2.2],[3,5.35,-2.2],.45,13,luces)}
// 1 · mina de tesoros (GEOMINA)
let carro;{const g=est(X[1]);for(const z of[-1.95,-1.15])mk(new T.BoxGeometry(12,.06,.07),M.oro,0,.13,z,g);for(let i=0;i<20;i++)mk(new T.BoxGeometry(.18,.07,1.2),M.madera,-5.7+i*.6,.08,-1.55,g);carro=vagoneta();pon(g,carro,0,.12,-1.55,.92)
 for(const l of[-1,1]){const c=pon(g,new T.Group(),l*1.75,0,-3.2);mk(new T.BoxGeometry(.32,4.6,.32),M.madera,0,2.2,0,c);mk(new T.SphereGeometry(.3,24,16),M.nieve,0,.1,.1,c)}const v=mk(new T.BoxGeometry(4.4,.36,.36),M.madera,0,4.35,-3.2,g);const n=mk(new T.CapsuleGeometry(.15,4,8,20),M.nieve,0,4.58,-3.2,g);n.rotation.z=Math.PI/2
 guirnalda(g,[-1.7,4.52,-2.95],[1.7,4.52,-2.95],.1,8,luces);for(let i=0;i<10;i++){const q=mk(new T.OctahedronGeometry(R(.13,.3)),[M.oro,M.cian,M.rojo][i%3],(i%2?1:-1)*R(1.05,1.8),R(.08,.2),R(-2.6,-.4),g);q.scale.y=1.6;q.rotation.set(R(-.4,.4),R(0,3),R(-.4,.4))}
 for(let i=0;i<6;i++)lejos(pon(g,pino(R(2.4,3.4)),-5+i*2,-.1,R(-8,-7)))}
// 2 · bosque de metas (CIIP)
{const g=est(X[2]);const b=libros();pon(g,b,-1.12,0,-1.7,.9);const e=estrella(.42);pon(g,e,-1.12,b.alto*.9+.55,-1.7);vivos.push(t=>{e.rotation.y=Math.sin(t*2.4)*.7;e.position.y=b.alto*.9+.55+.08*Math.sin(t*3.6)});halo('#ffd36b',2,-1.12,b.alto*.9+.5,-1.8,g,.5)
 pon(g,baston(2.45),1.05,0,-1.6,1,-.35);pon(g,baston(2.2),1.6,0,-1.1,1,.5);pon(g,regalo(.5,.45,.5,M.rojo,M.crema),1.25,0,-.75,1,.4)
 ;[[-1.25,3.7,.3,M.rojo],[-.55,4.3,.2,M.oro],[1.62,4.45,.27,M.crema],[1.75,3.45,.24,M.cian],[.2,4.55,.17,M.rojo]].forEach(([x,y,q,m],i)=>{const o=esfera(q,m),p=new T.Group();mk(new T.CylinderGeometry(.008,.008,6,6),M.oro,0,-1,0,p);o.position.y=-4-q*1.3;p.add(o);p.position.set(x,y+4,-2);g.add(p);vivos.push(t=>p.rotation.z=Math.sin(t*2.6+i)*.035)})
 for(let i=0;i<5;i++)pon(g,pino(R(1.8,2.6)),-2.4+i*1.2,.1,R(-4.6,-3.8));for(let i=0;i<8;i++)lejos(pon(g,pino(R(2.6,3.8)),-6+i*1.7,-.1,R(-8.5,-7)))}
// 3 · rincón de la salud (BIOMEDIC)
let cora;{const g=est(X[3]);cora=corazon(.62);pon(g,cora,1.0,1.25,-1.9,1,-.3);mk(new T.CylinderGeometry(.5,.58,.6,40),M.crema,1,.2,-1.9,g);halo('#ffb3a8',2.6,1,1.3,-2.3,g,.55)
 const pt=[[-3,0],[-1.7,0],[-1.45,.25],[-1.2,0],[-1,0],[-.8,-.3],[-.5,1],[-.2,-.55],[0,0],[.3,0],[.55,.3],[.8,0],[3,0]].map(([x,y])=>new T.Vector3(x,2.42+y*.24,-2.7)),c=new T.CurvePath();for(let i=1;i<pt.length;i++)c.add(new T.LineCurve3(pt[i-1],pt[i]));const L=[];for(let i=0;i<64;i++){const q=c.getPoint(i/63),o=mk(new T.SphereGeometry(.048,12,9),new T.MeshBasicMaterial({color:'#e8203a'}),q.x,q.y,q.z,g);o.castShadow=false;L.push([o,halo('#ff6a6a',.36,q.x,q.y,q.z+.03,g,.7)])}
 vivos.push(t=>{const u=((t/BAR)%1)*64;L.forEach(([o,h],i)=>{const k=Math.exp(-Math.pow(((u-i+96)%64-32)/7,2));o.scale.setScalar(.8+k*1.1);h.material.opacity=.25+k*.75;h.scale.setScalar(.3+k*.5)});cora.scale.setScalar(1+.13*golpe(t,.25))})
 pon(g,regalo(.5,.5,.5,M.crema,M.rojo),-1.3,0,-1.2,1,.5);pon(g,regalo(.34,.34,.34,M.cian,M.crema),-1.62,0,-.6,1,-.2);pon(g,pino(2.3,{bolas:1,estr:1,luces}),-1.3,.05,-2.7);for(let i=0;i<8;i++)lejos(pon(g,pino(R(2.2,3.2)),-6+i*1.7,-.1,R(-8.5,-7)))}
// 4 · el gran regalo y la familia
let caja,interior;{const g=est(X[4]);caja=regalo(2.1,1.65,1.7,M.rojo,M.oro);pon(g,caja,0,0,-1.5);interior=halo('#ffd36b',4.5,0,1.5,-1.3,g,0);for(const l of[-1,1]){const a=pino(1.95,{bolas:1,estr:1,luces});pon(g,a,l*2.15,.05,-2.9);vivos.push(t=>a.estrella.rotation.y=t*1.4*l);pon(g,pino(1.6),l*2.9,.1,-1.9);pon(g,baston(1.35),l*1.72,0,-.95,1,l>0?2.7:.3)}
 ;[[-1.45,.46,M.verde,M.crema,.3],[1.42,.42,M.cian,M.crema,-.4],[-1.05,.3,M.crema,M.rojo,-.3],[1.08,.3,M.verde,M.oro,.5]].forEach(([x,w,a,b,q],i)=>pon(g,regalo(w,w*.9,w,a,b),x,0,i<2?-.45:-.1,1,q));for(let i=0;i<9;i++)lejos(pon(g,pino(R(2,2.8)),-7+i*1.75,-.1,R(-8.5,-7)));guirnalda(g,[-3.4,7.0,-2.2],[3.4,7.0,-2.2],.42,13,luces)}
// ---------- mascotas ----------
const sombra=(()=>{const k=document.createElement('canvas');k.width=k.height=128;const q=k.getContext('2d'),g=q.createRadialGradient(64,64,0,64,64,64);g.addColorStop(0,'rgba(88,62,104,.62)');g.addColorStop(.5,'rgba(88,62,104,.3)');g.addColorStop(1,'rgba(88,62,104,0)');q.fillStyle=g;q.fillRect(0,0,128,128);const t=new T.CanvasTexture(k);t.colorSpace=T.SRGBColorSpace;return t})()
const PX=1.75/740,mas={};const cargar=src=>new Promise((ok,no)=>{const i=new Image;i.onload=()=>ok(i);i.onerror=()=>no(Error(src));i.src=src})
for(const [n,rg] of[['topo',.285],['buho',.2],['gotita',.17]]){const tx=new T.Texture;tx.colorSpace=T.SRGBColorSpace;tx.generateMipmaps=true;tx.anisotropy=8;tx.minFilter=T.LinearMipmapLinearFilter
 const p=new T.Mesh(new T.PlaneGeometry(720*PX,1280*PX),new T.MeshBasicMaterial({map:tx,transparent:true,alphaTest:.04,toneMapped:false,side:T.DoubleSide}));p.position.y=(1088-640)*PX;p.castShadow=true
 const g=new T.Group,cu=new T.Group;g.add(cu);cu.add(p);const h=gorro(rg);h.traverse(o=>{if(o.isMesh){o.renderOrder=n=='gotita'?6:4}});cu.add(h);const nv=new T.Mesh(new T.PlaneGeometry(1.5,.62),new T.MeshBasicMaterial({map:sombra,transparent:true,depthWrite:false,toneMapped:false}));nv.rotation.x=-Math.PI/2;nv.position.set(0,.035,.02);nv.renderOrder=1;g.add(nv);p.renderOrder=n=='gotita'?5:3;sc.add(g);mas[n]={g,cu,p,h,tx,n,nv}}
async function mascota(n,seg,x,z,{e=1,y=0,rot=0,squash=0}={}){const m=mas[n];m.g.visible=true;let f=Math.round(seg*24);f=((f%382)+382)%382;if(f>191)f=382-f;f=Math.min(191,f);if(m.f!==f){m.tx.image=await cargar(`../assets/m/${n}/${String(f).padStart(3,'0')}.webp`);m.tx.needsUpdate=true;m.f=f}
 m.g.position.set(x,0,z);m.g.scale.setScalar(e);m.cu.position.y=y;m.cu.rotation.z=rot;m.cu.scale.set(1+squash*.5,1-squash,1)
 const[hx,top,pend]=CAB[n][f],aj={topo:[0,46],buho:[0,44],gotita:[0,14]}[n],an=Math.atan(-pend)*-1*(n=='gotita'?.7:1);m.h.position.set((hx+aj[0]-360)*PX,(1088-top-aj[1])*PX,.1);m.h.rotation.z=cl(an,-.35,.35)+{topo:-.06,buho:.1,gotita:-.04}[n]
 {const al=Math.max(0,(1090-CAB[n][f][4])*PX+y);m.nv.scale.setScalar(1/(1+al*1.3));m.nv.material.opacity=1/(1+al*3);m.nv.position.x=(hx-360)*PX*.6}const q=CAB[n][Math.max(0,f-3)];m.h.pompon.rotation.z=cl((q[0]-hx)*.05+(top-q[1])*.03,-.8,.8)+.12*Math.sin(seg*7)}
// ---------- cámara: [t, x, y, z, miraY, balanceo] ----------
const D=(x,d,y,m,ro=0)=>[x,y,d,m,ro]
const K=[[3.0,...D(X[0]+.0,8.2,1.45,1.72,-.02)],[4.6,...D(X[0],9.6,1.5,1.95,0)],[6.78,...D(X[0]+.25,8.9,1.35,1.85,.015)],
 [7.22,...D(X[1]-.18,7.3,1.3,1.72,0)],[9.4,...D(X[1]+.15,6.5,1.2,1.6,-.02)],[9.84,...D(X[2]+.16,7.3,1.3,1.72,0)],[12.03,...D(X[2]-.12,6.5,1.2,1.6,.02)],[12.47,...D(X[3]-.16,7.3,1.3,1.72,0)],[14.66,...D(X[3]+.12,6.5,1.2,1.6,-.02)],
 [15.1,...D(X[4],8.2,1.7,1.75,0)],[17.42,...D(X[4],6.9,1.6,1.62,0)],[17.85,...D(X[4],9.2,1.5,2.05,0)],[19.1,...D(X[4],8.7,1.45,2.0,0)],[20.0,...D(X[4],11.9,1.5,2.84,0)],[26.25,...D(X[4],11.5,1.5,2.78,0)]]
const whip=t=>[[6.78,7.22],[9.4,9.84],[12.03,12.47],[14.66,15.1]].some(([a,b])=>t>a-.02&&t<b+.02)
function camara(t){let i=0;while(i<K.length-2&&t>K[i+1][0])i++;const a=K[i],b=K[i+1],u=cl((t-a[0])/(b[0]-a[0])),rap=b[0]-a[0]<.5,e=rap?(i==11?1-Math.pow(1-u,3):io(u)):u;const v=a.map((q,j)=>mix(q,b[j],e));let[,x,y,z,my,ro]=v
 z-=.16*golpe(t,.22)*(t<15||t>17.5?1:.0);if(t>17.5)ro+=.02*Math.sin((t-17.5)*42)*Math.exp(-(t-17.5)*7);cam.position.set(x+.1*Math.sin(t*1.1),y,z);cam.up.set(Math.sin(ro),Math.cos(ro),0);cam.lookAt(x,my,-.4);cam.updateMatrixWorld();sol.position.set(x-4,8,7);sol.target.position.set(x,1,-1);sol.target.updateMatrixWorld();return x}
// ---------- cielos (arriba, abajo) ----------
const CI=[['#ffd9b8','#fff6ea'],['#b30f24','#e2433f'],['#0f5a37','#3c9a5f'],['#ffdcd6','#fff7f0'],['#ffe2b0','#fffaf0']].map(p=>p.map(c=>new T.Color(c)))
const c2=document.createElement('canvas');c2.width=W;c2.height=H;const c=c2.getContext('2d',{willReadFrequently:false})
let bk=[];{for(let i=0;i<34;i++)bk.push([R(0,W),R(0,1250),R(20,70),R(0,6.28),R(.5,1.6),i%3])}
function cielo(x,t){const u=cl(x/13,0,4),i=Math.min(3,Math.floor(u)),k=ss(u-i,.3,.7),A=CI[i][0].clone().lerp(CI[i+1][0],k),B=CI[i][1].clone().lerp(CI[i+1][1],k),g=c.createLinearGradient(0,0,0,1350);g.addColorStop(0,'#'+A.getHexString());g.addColorStop(1,'#'+B.getHexString());c.fillStyle=g;c.fillRect(0,0,W,H)
 for(const[bx,by,q,f,v,co]of bk){const X=(((bx-x*60)%1240)+1240)%1240-80,a=.16+.14*Math.sin(t*v*2+f);c.fillStyle=`rgba(${['255,255,255','255,214,130','255,240,214'][co]},${a})`;c.beginPath();c.arc(X,by,q,0,6.3);c.fill()}}
// ---------- nieve en pantalla ----------
const NI=Array.from({length:120},(_,i)=>{const p=Math.pow(R(),2.2);return{x:R(0,1200),y:R(0,2100),r:3+p*17,v:150+p*420,a:R(10,50),f:R(.6,1.6),k:R(0,6.28),o:R(.55,1)*(1-p*.5),p}})
function nieve(t,x,a=1){for(const n of NI){const X=(((n.x+n.a*Math.sin(t*n.f*2+n.k)-x*(120+n.p*500))%1200)+1200)%1200-60,Y=(n.y+n.v*t)%2060-60,g=c.createRadialGradient(X,Y,0,X,Y,n.r);g.addColorStop(0,`rgba(255,255,255,${n.o*a})`);g.addColorStop(.45,`rgba(255,255,255,${n.o*a*.8})`);g.addColorStop(1,'rgba(255,255,255,0)');c.fillStyle=g;c.beginPath();c.arc(X,Y,n.r,0,6.3);c.fill()}}
function chispa(x,y,z,a,g,col){c.save();c.translate(x,y);c.rotate(g);c.globalAlpha=cl(a);c.fillStyle=col;c.beginPath();c.moveTo(z,0);for(let i=1;i<=4;i++){const q=i*Math.PI/2;c.quadraticCurveTo(0,0,Math.cos(q)*z,Math.sin(q)*z)}c.fill();c.restore()}
const CO=Array.from({length:150},(_,i)=>({a:-Math.PI/2+R(-1.05,1.05),v:R(900,2500),w:R(12,26),h:R(16,42),g:R(-9,9),k:R(0,6.28),c:['#d3122b','#f2b632','#1f7a45','#ffffff','#4dc4d3','#f26d7d'][i%6],l:R(-60,60)}))
function confeti(t,t0,x0,y0){const u=t-t0;if(u<0||u>4.2)return;for(const p of CO){const e=(1-Math.exp(-2.4*u))/2.4,x=x0+Math.cos(p.a)*p.v*e+p.l*Math.sin(u*3+p.k),y=y0+Math.sin(p.a)*p.v*e+230*u*u*.62;if(y>2000)continue;c.save();c.translate(x,y);c.rotate(p.k+p.g*u*.6);c.scale(1,Math.cos(p.k+p.g*u));c.globalAlpha=1-ss(u,3.3,4.2);c.fillStyle=p.c;c.fillRect(-p.w/2,-p.h/2,p.w,p.h);c.restore()}}
// ---------- letras ----------
const L=(tx,y,z,t0,t1,o={})=>({tx,y,z,t0,t1,f:'Pacifico',col:'#d3122b',b:'#fff',bw:.13,sh:'rgba(95,10,25,.32)',x:540,mx:960,...o})
const m9=(tx,y,z,t0,t1,o={})=>L(tx,y,z,t0,t1,{f:'900 Montserrat',col:'#092a60',bw:.2,sh:'rgba(9,42,96,.18)',paso:.012,...o})
const OS={b:'#8a0b1d',col:'#fff'},OV={b:'#0b4026',col:'#fff'}
const TX=[m9('¿LISTOS PARA',345,78,-1,1.72),L('la Navidad?',555,172,-1,1.72),L('¡Que empiece',350,128,1.8,3.38),L('la magia!',555,176,1.98,3.38),
 m9('¡YA LLEGÓ',300,88,3.75,6.8),L('la Navidad!',515,182,3.95,6.8),
 m9('QUE DESCUBRAS',410,76,7.15,9.4,OS),L('grandes tesoros',590,150,7.42,9.4,{mx:920,...OS,col:'#ffe08a'}),
 m9('QUE ALCANCES',410,76,9.78,12.03,OV),L('todas tus metas',590,150,10.05,12.03,{mx:900,...OV,col:'#ffe08a'}),
 m9('QUE NUNCA TE FALTE',410,70,12.4,14.66),L('la salud',605,190,12.68,14.66),
 m9('Y NUESTRO',310,78,15.05,17.42),L('mejor regalo…',500,150,15.3,17.42),L('¡eres tú!',470,235,17.72,19.2),
 L('¡Feliz',262,165,19.3,99),L('Navidad!',505,200,19.6,99),m9('TE DESEA LA FAMILIA',628,47,20.6,99,{bw:.16})]
function letra(o,t){if(t<o.t0||t>o.t1+.2)return;c.font=o.f.includes(' ')?o.f.replace(' ',` ${o.z}px `):`${o.z}px ${o.f}`;c.textAlign='left';c.textBaseline='alphabetic';let w=c.measureText(o.tx).width,k=Math.min(1,(o.mx-(o.bw*o.z))/w);const sal=ss(t,o.t1,o.t1+.17),paso=o.paso??.035,pr=[...o.tx].map((ch,i,A)=>{const x=c.measureText(A.slice(0,i+1).join('')).width-c.measureText(ch).width,u=(t-o.t0-i*paso)/.36;return{ch,x:x+c.measureText(ch).width/2,u,e:atras(u)}}).filter(p=>p.u>0)
 c.save();c.translate(o.x,o.y);const lat=o.t1>90||t-o.t0>.7?.025*golpe(t,.2):0;c.scale(k*(1+lat)*(1-.6*sal),k*(1+lat)*(1-.6*sal));c.globalAlpha=1-sal;c.lineJoin='round';
 for(const cap of[0,1,2])for(const p of pr){c.save();c.translate(p.x-w/2,-o.z*.3);c.translate(0,(1-p.e)*-o.z*.55);c.rotate((1-cl(p.u))*-.35);c.scale(p.e,p.e);const q=c.measureText(p.ch).width/2;if(cap==0){c.strokeStyle=c.fillStyle=o.sh;c.lineWidth=o.z*o.bw*1.25;c.strokeText(p.ch,-q+o.z*.02,o.z*.3+o.z*.075)}else if(cap==1){c.strokeStyle=o.b;c.lineWidth=o.z*o.bw;c.strokeText(p.ch,-q,o.z*.3)}else{c.fillStyle=o.col;c.fillText(p.ch,-q,o.z*.3)}c.restore()}
 c.restore()}
const LG={};const logo=(n,x,y,w,t,t0,t1=99)=>{if(t<t0||t>t1+.2)return;const i=LG[n],e=t0<0?1:atras((t-t0)/.42),h=w*i.height/i.width;c.save();c.globalAlpha=cl((t-t0)/.12+(t0<0?1:0))*(1-ss(t,t1,t1+.17));c.translate(x,y);c.scale(e,e);c.imageSmoothingQuality='high';c.drawImage(i,-w/2,-h/2,w,h);c.restore()}
// ---------- escena en 3D ----------
async function mundo(t){for(const n in mas)mas[n].g.visible=false
 if(t<7.1){const b=t<4?atras((t-2.9)/.9):1;await mascota('topo',t-3.0+2.6,X[0]-.93,-.15);await mascota('buho',t-3.0+2.2,X[0]+.95,-.15);await mascota('gotita',Math.abs(3.5-(t-2.9)),X[0],.42)}
 else if(t>7&&t<9.62)await mascota('topo',t-7+2.7,X[1]+.0,.35)
 else if(t>=9.62&&t<12.25)await mascota('gotita',t-9.62+5.15,X[2],.35)
 else if(t>=12.25&&t<14.88)await mascota('buho',t-12.25+2.0,X[3]-.12,.35)
 else if(t>=17.5){const s=(n,d,x,z,k)=>{const u=cl((t-17.5-d)/.62),y=u<1?1.0*(1-u)+4*1.15*u*(1-u):0,q=t-17.5-d-.62,sq=q>0?.13*Math.exp(-q*9)*Math.cos(q*22):-.06*(1-u);return mascota(n,t-17.5+k,X[4]+x*io(u),mix(-1.4,z,u),{y,e:mix(.55,1,cl(u*1.5)),rot:(1-u)*-.5*Math.sign(x||.01),squash:sq})};await s('topo',.0,-.95,-.1,-.05+.1);await s('buho',.12,.97,-.1,.4);await s('gotita',.24,0,.45,-.1+.3)}
 vivos.forEach(f=>f(t));luces.forEach((h,i)=>h.material.opacity=.45+.55*Math.pow(.5+.5*Math.cos((t/BAR+(i%2)*.5)*6.283),2))
 carro.position.x=t<9.8?-3.3*Math.pow(1-ss(t,6.8,8.0),2):0;carro.ruedas.forEach(w=>w.rotation.z=-carro.position.x/.25);carro.position.y=.12+.025*golpe(t)
 const ag=t>15&&t<17.5?ss(t,15.2,17.4):0;caja.rotation.z=.05*ag*Math.sin(t*38);caja.scale.set(1+.05*ag*Math.sin(t*31),1-.07*ag*Math.sin(t*31),1+.05*ag*Math.sin(t*31));const o=t-17.5;if(o>0){caja.tapa.position.set(2.6*o,1.32+9.5*o-3*o*o,-1.2*o);caja.tapa.rotation.set(-2.2*o,1.2*o,-3*o);caja.tapa.visible=o<1.35}else{caja.tapa.position.set(0,1.32+.09*ag*Math.abs(Math.sin(t*19)),0);caja.tapa.rotation.set(0,0,.05*ag*Math.sin(t*27));caja.tapa.visible=true}
 interior.material.opacity=o>0?.95*Math.exp(-o*.9)+.12:.55*ag;interior.scale.setScalar(o>0?5.5:3.4)
 const x=camara(t);c.globalAlpha=1;cielo(x,t);cam.layers.set(1);r.render(sc,cam);c.filter='blur(7px)';c.globalAlpha=.8;c.drawImage(r.domElement,0,0,W,H);c.filter='none';c.globalAlpha=1;cam.layers.set(0);r.render(sc,cam);c.drawImage(r.domElement,0,0,W,H);nieve(t,x)}
const OR=[],origen=t=>t<1.75?1.0+t:5.5+(t-1.75)
async function escena(t){
 if(t>=2.9)await mundo(t)
 if(t<3.62){const f=Math.round(origen(t)*24);if(!OR[f])OR[f]=await cargar(`../assets/orig/${String(f).padStart(3,'0')}.jpg`)
  const u=cl((t-2.9)/.62),ra=1900*u*u*(1.6-.6*u),cx=540,cy=1080;c.save();if(t>2.9){c.beginPath();c.rect(0,0,W,H);c.arc(cx,cy,ra,0,6.2832,true);c.clip('evenodd')}
  const z=t<1.75?1+.035*golpe(t,.2)+t*.012:1.16+.05*golpe(t,.2)+.05*(t-1.75);c.translate(540,1250);c.scale(z,z);c.imageSmoothingQuality='high';c.drawImage(OR[f],-540,-1250,W,H);c.restore()
  if(t>2.9&&u<1){c.save();for(const[lw,a]of[[70,.25],[34,.5],[12,1]]){c.strokeStyle=`rgba(255,${lw>20?205:246},${lw>20?96:214},${a})`;c.lineWidth=lw;c.beginPath();c.arc(cx,cy,ra,0,6.3);c.stroke()}c.restore();for(let i=0;i<70;i++){const an=i*2.399,q=ra+Math.sin(i*7.1)*60;chispa(cx+Math.cos(an)*q,cy+Math.sin(an)*q,20+22*Math.abs(Math.sin(i*3.3)),1,i+t*5,i%3?'#ffd45e':'#fff')}}
  if(t>1.75){for(let i=0;i<46;i++){const v=((t-1.75)*(.5+(i%7)*.09)+i*.137)%1,an=i*2.399+t*2.4,q=(1-v)*620+30;chispa(cx+Math.cos(an)*q,cy+Math.sin(an)*q*1.05,(8+20*(i%5)/4)*(1-v*.4),ss(t,1.75,2.1)*Math.sin(v*3.14)*(1-u),t*4+i,i%3?'#f2b632':'#d3122b')}}
 }}
const tmp=document.createElement('canvas');tmp.width=W;tmp.height=H;const tc=tmp.getContext('2d')
window.dibuja=async(t,n,q=.95)=>{
 c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.filter='none'
 if(whip(t)&&n>1){const N=8;for(let i=0;i<N;i++){await escena(t+(i/N-.5)/FPS*.9);tc.globalAlpha=1/(i+1);tc.drawImage(c2,0,0)}c.drawImage(tmp,0,0)}else await escena(t)
 confeti(t,3.3,90,1560);confeti(t,3.3,990,1560);confeti(t,17.5,540,1120);confeti(t,19.6,60,1600);confeti(t,19.6,1020,1600)
 if(t>17.46&&t<18){c.fillStyle=`rgba(255,247,222,${.9*Math.exp(-Math.max(0,t-17.5)*11)})`;c.fillRect(0,0,W,H)}
 for(const o of TX)letra(o,t)
 logo('cgb-horizontal-color',540,190,330,t,-1,1.7);logo('geomina-horizontal-blanco',540,245,430,t,7.2,9.4);logo('ciip-horizontal-blanco',540,245,430,t,9.83,12.03);logo('biomedic-horizontal-color',540,245,430,t,12.45,14.66)
 logo('cgb-vertical-color',540,742,285,t,21.0);logo('geomina-vertical-color',205,958,185,t,21.9);logo('ciip-vertical-color',540,958,178,t,22.1);logo('biomedic-vertical-color',875,958,212,t,22.3)
 return c2.toDataURL('image/jpeg',q).split(',')[1]}
await Promise.all([document.fonts.load('100px Pacifico','¡é'),document.fonts.load('900 100px Montserrat','¡Ó'),...['cgb-horizontal-color','cgb-vertical-color','geomina-horizontal-blanco','geomina-vertical-color','ciip-horizontal-blanco','ciip-vertical-color','biomedic-horizontal-color','biomedic-vertical-color'].map(async n=>LG[n]=await cargar(`../assets/logos/${n}.png`))])
window.LISTO=true
