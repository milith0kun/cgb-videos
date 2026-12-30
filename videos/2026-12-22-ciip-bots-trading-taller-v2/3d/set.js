// Escena 3D del taller: un día cotidiano con y sin bot. Todo es función de t (determinista).
import * as T from 'three'
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js'
const {PI,sin,cos,abs,max,min}=Math
const clamp=(x,a=0,b=1)=>min(b,max(a,x))
const sm=x=>{x=clamp(x);return x*x*x*(x*(x*6-15)+10)}
const win=(t,a,b)=>sm((t-a)/(b-a))
const back=x=>{x=clamp(x);const c=1.6;return 1+(c+1)*(x-1)**3+c*(x-1)**2}
const lerp=(a,b,u)=>a+(b-a)*u
const W=innerWidth,H=innerHeight
const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true,powerPreference:'high-performance'})
R.setSize(W,H);R.setPixelRatio(1);R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1;R.outputColorSpace=T.SRGBColorSpace
R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap
document.body.appendChild(R.domElement)
await document.fonts.load('900 60px Montserrat')
const scene=new T.Scene
scene.environment=new T.PMREMGenerator(R).fromScene(new RoomEnvironment(),.04).texture
scene.environmentIntensity=.55
const cam=new T.PerspectiveCamera(36,W/H,.1,120);scene.add(cam)
const sun=new T.DirectionalLight(0xffffff,2);sun.position.set(4,8,7);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048)
Object.assign(sun.shadow.camera,{left:-7,right:7,top:7,bottom:-7});sun.shadow.radius=6;scene.add(sun)
scene.add(new T.HemisphereLight(0xdcefff,0x0a2050,.9))
const rim=new T.PointLight(0x00e5ff,30,30);rim.position.set(-4,1,3);scene.add(rim)

const tex=(w,h,fn)=>{const c=document.createElement('canvas');c.width=w;c.height=h;fn(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t}
const grp=(p,x=0,y=0,z=0)=>{const g=new T.Group;g.position.set(x,y,z);(p||scene).add(g);return g}
const add=(p,m,x=0,y=0,z=0)=>{m.position.set(x,y,z);m.castShadow=true;m.receiveShadow=true;p.add(m);return m}
function rrect(w,h,r){const s=new T.Shape,x=-w/2,y=-h/2;s.moveTo(x+r,y);s.lineTo(x+w-r,y);s.quadraticCurveTo(x+w,y,x+w,y+r);s.lineTo(x+w,y+h-r);s.quadraticCurveTo(x+w,y+h,x+w-r,y+h);s.lineTo(x+r,y+h);s.quadraticCurveTo(x,y+h,x,y+h-r);s.lineTo(x,y+r);s.quadraticCurveTo(x,y,x+r,y);return s}
function rbox(w,h,d,r,m){const b=min(.06,d*.3,r*.5);const g=new T.ExtrudeGeometry(rrect(w-2*b,h-2*b,max(r-b,.01)),{depth:d-2*b,bevelEnabled:true,bevelThickness:b,bevelSize:b,bevelSegments:4,curveSegments:14});g.translate(0,0,-(d-2*b)/2);return new T.Mesh(g,m)}
const mat=(c,o={})=>new T.MeshPhysicalMaterial({color:c,roughness:.32,clearcoat:.8,clearcoatRoughness:.15,...o})
const glow=c=>new T.MeshBasicMaterial({color:c,toneMapped:false})
const flat=(map,o={})=>new T.MeshBasicMaterial({map,toneMapped:false,transparent:true,...o})
const cyl=(r1,r2,h,m)=>new T.Mesh(new T.CylinderGeometry(r1,r2,h,40),m)
const ball=(r,m)=>new T.Mesh(new T.SphereGeometry(r,40,28),m)
const soft=tex(128,128,c=>{const g=c.createRadialGradient(64,64,0,64,64,64);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.4,'rgba(255,255,255,.4)');g.addColorStop(1,'rgba(255,255,255,0)');c.fillStyle=g;c.fillRect(0,0,128,128)})
const spr=(p,col,s,op,x=0,y=0,z=0)=>{const m=new T.Sprite(new T.SpriteMaterial({map:soft,color:col,transparent:true,opacity:op,depthWrite:false,toneMapped:false}));m.scale.setScalar(s);m.position.set(x,y,z);p.add(m);return m}
const CY=0x00e5ff,pearl=mat(0xf4f9ff,{roughness:.22}),dark=mat(0x061838,{roughness:.18}),navy=mat(0x123c82),cian=mat(0x00c4cc),metal=mat(0xb9cfee,{metalness:.8,roughness:.25})
const txt=(c,s,x,y,px,col='#fff',al='center',wt=900)=>{c.fillStyle=col;c.textAlign=al;c.textBaseline='middle';c.font=`${wt} ${px}px Montserrat`;c.fillText(s,x,y)}

/* fondo */
const bg=tex(8,512,(c,w,h)=>{const g=c.createLinearGradient(0,0,0,h);g.addColorStop(0,'#0a2a66');g.addColorStop(.5,'#103f8c');g.addColorStop(1,'#030d28');c.fillStyle=g;c.fillRect(0,0,w,h)})
const bgP=new T.Mesh(new T.PlaneGeometry(1,1),new T.MeshBasicMaterial({map:bg,toneMapped:false,depthWrite:false}));const hh=80*2*Math.tan(18*PI/180);bgP.scale.set(hh*W/H*1.2,hh*1.2,1);bgP.position.z=-80;cam.add(bgP)
const motes=[];for(let i=0;i<40;i++){const s=spr(scene,i%3?CY:0x3f8cff,.12+((i*37)%9)/30,.45,-5+((i*71)%100)/10,-6+((i*43)%120)/10,-3-((i*29)%50)/10);s.userData={y:s.position.y,i};motes.push(s)}

/* ---------- BIT ---------- */
function makeBit(){const g=grp()
 const head=grp(g,0,.45,0);add(head,rbox(1.75,1.4,1.05,.62,pearl));add(head,rbox(1.34,.86,.16,.4,dark),0,-.02,.52)
 const eyes=grp(head,0,.07,.62);for(const x of[-.3,.3]){const e=new T.Mesh(new T.CapsuleGeometry(.11,.14,8,20),glow(CY));e.position.x=x;eyes.add(e)}
 const smile=new T.Mesh(new T.TorusGeometry(.17,.028,10,40,PI),glow(CY));smile.rotation.z=PI;smile.position.set(0,-.19,.62);head.add(smile)
 for(const s of[-1,1]){const ear=add(head,cyl(.27,.27,.2,cian),s*.93,0,0);ear.rotation.z=PI/2}
 add(head,cyl(.035,.035,.34,metal),0,.86,0);add(head,ball(.12,glow(CY)),0,1.07,0);spr(head,CY,.9,.6,0,1.07,0)
 const body=add(g,new T.Mesh(new T.CapsuleGeometry(.42,.28,10,32),pearl),0,-.66,0);body.scale.z=.85
 add(g,new T.Mesh(new T.TorusGeometry(.14,.035,12,40),glow(CY)),0,-.56,.38)
 const hands=[-1,1].map(s=>{const h=grp(g,s*.86,-.6,.15);add(h,ball(.2,pearl));add(h,new T.Mesh(new T.TorusGeometry(.14,.03,10,32),glow(CY)),0,0,.17);return h})
 const thr=spr(g,CY,1.5,.55,0,-1.35,0);g.userData={eyes,hands,thr};return g}
const bit=makeBit()

/* ---------- pantallas ---------- */
const candles=(c,x0,y0,w,h,n,seed=5,line=false)=>{let v=.35,s=seed;const r=()=>(s=(s*9301+49297)%233280)/233280,pts=[];for(let i=0;i<n;i++){const o=v;v=clamp(v+(r()-.42)*.22,.08,.94);const x=x0+i*w/n,a=y0+h-o*h,b=y0+h-v*h;c.fillStyle=c.strokeStyle=v>=o?'#00e5ff':'#ff6b7d';c.lineWidth=3;c.beginPath();c.moveTo(x+w/n*.35,min(a,b)-18);c.lineTo(x+w/n*.35,max(a,b)+18);c.stroke();c.fillRect(x,min(a,b),w/n*.7,max(abs(b-a),8));pts.push([x+w/n*.35,(a+b)/2])}}
const chartT=tex(400,800,(c,w,h)=>{c.fillStyle='#04122e';c.fillRect(0,0,w,h);txt(c,'MERCADO EN VIVO',w/2,80,28,'#8fb8ee');candles(c,30,170,340,420,13);txt(c,'¿Y ahora?',w/2,690,48)})
const alertT=tex(400,800,(c,w,h)=>{c.fillStyle='#04122e';c.fillRect(0,0,w,h);candles(c,30,460,340,240,13);c.fillStyle='#ffffff';c.beginPath();c.roundRect(20,110,360,270,34);c.fill();txt(c,'BIT · tu bot',48,162,30,'#146287','left');txt(c,'Tu regla',w/2,238,54,'#092a60');txt(c,'se cumplió',w/2,302,54,'#092a60');txt(c,'Revísala cuando puedas',w/2,354,24,'#146287','center',700)})
const codeT=tex(600,400,(c,w,h)=>{c.fillStyle='#071c47';c.fillRect(0,0,w,h);const cols=['#00e5ff','#8fb8ee','#ffffff'];for(let i=0;i<9;i++){c.fillStyle=cols[i%3];c.beginPath();c.roundRect(50+(i%4)*30,45+i*36,140+((i*97)%260),14,7);c.fill()}})

function makePhone(p,map){const g=grp(p);add(g,rbox(1.5,3,.16,.24,dark));add(g,rbox(1.56,3.06,.08,.26,metal),0,0,-.04)
 const s=new T.Mesh(new T.PlaneGeometry(1.34,2.68),flat(map));s.position.z=.092;g.add(s);return g}
function desk(p){const g=grp(p,0,-2.35,0);add(g,rbox(7.4,3.6,.3,.3,mat(0x1c4f9e,{roughness:.45}))).rotation.x=-PI/2;return g}
function laptop(p){const g=grp(p);add(g,rbox(2.5,1.6,.12,.14,metal),0,.06,0).rotation.x=-PI/2
 const lid=grp(g,0,.1,-.78);lid.rotation.x=-.14;add(lid,rbox(2.5,1.65,.1,.14,metal),0,.82,0);const s=new T.Mesh(new T.PlaneGeometry(2.3,1.46),flat(codeT));s.position.set(0,.82,.058);lid.add(s);return g}
function books(p){const g=grp(p);[[0x00c4cc,0],[0xf4f9ff,.22],[0x3f8cff,-.15]].forEach(([c,r],i)=>add(g,rbox(1.35,.24,1,.05,mat(c)),0,.13+i*.25,0).rotation.y=r);return g}
function mug(p){const g=grp(p);add(g,cyl(.36,.31,.75,pearl),0,.38,0);add(g,new T.Mesh(new T.TorusGeometry(.22,.065,14,40),pearl),.38,.42,0);add(g,cyl(.31,.31,.03,mat(0x4a2b18)),0,.74,0)
 const st=[0,1,2].map(i=>spr(g,0xffffff,.35,.3,0,1,0));g.userData={st};return g}

/* ---------- escena 1: sin bot ---------- */
const s1=grp();desk(s1)
const lap1=laptop(s1);lap1.position.set(-1.15,-2.2,-.3);lap1.rotation.y=.35
const bk=books(s1);bk.position.set(1.85,-2.2,-.6)
const mg=mug(s1);mg.position.set(-2.1,-2.2,1)
const ph1=makePhone(s1,chartT);ph1.position.set(.75,-.55,.55)
const clock=grp(s1,-1.45,1.05,-.6);add(clock,cyl(.82,.82,.2,pearl)).rotation.x=PI/2;add(clock,new T.Mesh(new T.TorusGeometry(.84,.09,16,60),cian),0,0,.08)
for(let i=0;i<12;i++){const a=i*PI/6;add(clock,ball(.035,dark),sin(a)*.64,cos(a)*.64,.13)}
const hand=(l,w)=>{const g=grp(clock,0,0,.15);add(g,rbox(w,l,.05,w/2,dark),0,l/2-.06,0);return g}
const hMin=hand(.66,.07),hHour=hand(.44,.1)
const badges=[[1.7,.95,.7],[2.05,0,1],[1.55,1.6,.2]].map(([x,y,z])=>{const g=grp(s1,x,y,z);add(g,ball(.27,mat(0xff4d62,{emissive:0xff2b45,emissiveIntensity:.5})));const m=new T.Mesh(new T.PlaneGeometry(.4,.4),flat(tex(64,64,c=>txt(c,'!',32,35,52)),{depthTest:false}));m.position.z=.3;g.add(m);return g})

/* ---------- escena 2: la regla ---------- */
const s2=grp()
const block=(label1,label2,color,fg)=>{const g=grp(s2);add(g,rbox(3.9,1.15,.55,.3,mat(color,{roughness:.25})))
 const m=new T.Mesh(new T.PlaneGeometry(3.7,1.05),flat(tex(1110,315,c=>{txt(c,label1,555,95,74,fg);txt(c,label2,555,215,104,fg)})));m.position.z=.29;g.add(m);return g}
const bA=block('SI EL PRECIO','CRUZA LA LÍNEA',0xf4f9ff,'#092a60')
const bB=block('ENTONCES','AVÍSAME',0x00c4cc,'#03122f')
const link=add(s2,cyl(.09,.09,.6,glow(CY)),0,-1.05,0)

/* ---------- escena 3: probar con datos pasados ---------- */
const s3=grp()
const base=add(s3,rbox(5.3,3.1,.25,.25,mat(0x0e3474,{roughness:.4})),0,-2.1,0);base.rotation.x=-PI/2
const vals=[.9,1.25,.85,.7,1.1,1.6,1.9,1.5,1.35,1.95,2.4,2.2,2.75]
const avg=vals.map((v,i)=>{const s=vals.slice(max(0,i-3),i+1);return s.reduce((a,b)=>a+b,0)/s.length})
const bars=vals.map((v,i)=>{const o=i?vals[i-1]:.7,up=v>=o,x=-2.3+i*.383,g=grp(s3,x,-1.98,0)
 const m=mat(up?0x00d5ee:0xff6b7d,{emissive:up?0x007c8c:0x8c2030,emissiveIntensity:.35})
 const lo=min(o,v),hi=max(o,max(v,lo+.12));add(g,cyl(.02,.02,hi-lo+.5,m),0,(lo+hi)/2,0);add(g,rbox(.26,hi-lo,.26,.05,m),0,(lo+hi)/2,0);return g})
const curve=new T.CatmullRomCurve3(avg.map((v,i)=>new T.Vector3(-2.3+i*.383,-1.98+v,.32)))
const tube=add(s3,new T.Mesh(new T.TubeGeometry(curve,200,.045,10),glow(0xffffff)))
const marks=vals.map((v,i)=>i).filter(i=>i&&vals[i]>avg[i]&&vals[i-1]<=avg[i-1]).map(i=>{const g=grp(s3,-2.3+i*.383,-1.98+vals[i]+.75,.3);const c=add(g,new T.Mesh(new T.ConeGeometry(.22,.38,4),glow(0xffd54a)));c.rotation.x=PI;spr(g,0xffd54a,1,.6);g.userData={x:g.position.x,y:g.position.y};return g})
const scan=new T.Mesh(new T.PlaneGeometry(.12,4),new T.MeshBasicMaterial({color:CY,transparent:true,opacity:.55,depthWrite:false,toneMapped:false}));s3.add(scan)

/* ---------- escena 4: el bot vigila mientras sigues con lo tuyo ---------- */
const s4=grp();desk(s4)
const lap4=laptop(s4);lap4.position.set(-1.5,-2.2,-.5);lap4.rotation.y=.4
const bk4=books(s4);bk4.position.set(-1.9,-2.2,1)
const mg4=mug(s4);mg4.position.set(2.2,-2.2,-.3)
const ph4=makePhone(s4,alertT);ph4.position.set(.55,-.55,.7)
const rings=[0,1,2].map(()=>{const m=new T.Mesh(new T.TorusGeometry(1,.025,8,80),new T.MeshBasicMaterial({color:CY,transparent:true,depthWrite:false,toneMapped:false}));s4.add(m);m.position.set(.55,-.55,.4);return m})

/* ---------- escena 5: calendario ---------- */
const s5=grp()
const cal=grp(s5);add(cal,rbox(2.7,2.9,.45,.3,pearl))
const calF=new T.Mesh(new T.PlaneGeometry(2.55,2.75),flat(tex(510,550,c=>{c.fillStyle='#00e5ff';c.beginPath();c.roundRect(0,0,510,130,[44,44,0,0]);c.fill();txt(c,'DICIEMBRE',255,70,56,'#04102e');txt(c,'MARTES',255,192,50,'#092a60');txt(c,'29',255,370,270,'#092a60');txt(c,'GRATIS',255,512,46,'#146287')})));calF.position.z=.235;cal.add(calF)
for(const x of[-.75,.75]){const r=add(cal,new T.Mesh(new T.TorusGeometry(.2,.06,12,32),metal),x,1.45,0);r.rotation.y=PI/2}
const plat=add(s5,cyl(2.5,2.7,.22,mat(0x1c4f9e)),0,-2.45,0);const plr=add(s5,new T.Mesh(new T.TorusGeometry(2.55,.035,10,100),glow(CY)),0,-2.33,0);plr.rotation.x=PI/2

/* ---------- animación ---------- */
const TIM=window.TIM
const groups=[s1,s2,s3,s4,s5],cuts=[0,TIM.escribe,TIM.prueba,TIM.deja,TIM.aprende,30]
const BIT=[[0,6,.6,1,.5],[2.3,6,.6,1,.5],[3.1,2,1.35,1.2,.55],[TIM.escribe+.3,0,.95,.4,.76],[TIM.prueba+.35,-1.7,1.55,.4,.55],[TIM.deja+.4,-1.35,.75,.9,.72],[TIM.aprende+.5,1.25,-.75,1.3,.66],[TIM.martes-.2,1.25,-.75,1.3,.66],[TIM.inscribete+.4,1.3,-.8,1.3,.68],[30,1.3,-.8,1.3,.68]]
function at(t){let i=1;while(i<BIT.length-1&&t>BIT[i][0])i++;const a=BIT[i-1],b=BIT[i],u=sm((t-max(a[0],b[0]-.75))/(b[0]-max(a[0],b[0]-.75)));return[1,2,3,4].map(k=>lerp(a[k],b[k],u))}
window.drawSet=t=>{
 cam.position.set(sin(t*.33)*1.5,1.7+sin(t*.21)*.25,16-.5*sin(t*.16));cam.lookAt(0,-.35,0)
 motes.forEach(s=>{s.position.y=s.userData.y+((t*.25+s.userData.i*.37)%2)-1})
 groups.forEach((g,i)=>{const a=cuts[i],b=cuts[i+1],inn=i?win(t,a-.3,a+.3):1,out=win(t,b-.3,b+.25);g.visible=inn>.001&&out<.999;g.position.x=(1-inn)*8-out*8;g.position.y=-.45;if(i===4){g.position.y=.3;g.scale.setScalar(.8)};g.rotation.y=(1-inn)*-.7+out*.7})
 // 1: el reloj corre y el celular reclama atención
 hMin.rotation.z=-t*5.2;hHour.rotation.z=-t*.45-1
 const buzz=(t>1.4&&t<3.4)?sin(t*75)*.045*(sin(t*9)>-.2):0
 ph1.rotation.set(-.06,-.22+sin(t*1.2)*.12,buzz);ph1.position.y=-.55+sin(t*2)*.05
 badges.forEach((b,i)=>{const s=back((t-1.5-i*.45)/.35);b.visible=t>1.5+i*.45;b.scale.setScalar(max(s,.001)*(1+.08*sin(t*9+i)))})
 ;[mg,mg4].forEach(m=>m.userData.st.forEach((s,i)=>{const u=(t*.45+i/3)%1;s.position.set(sin(u*6+i)*.12,.9+u*1.1,0);s.material.opacity=.3*sin(u*PI)}))
 // 2: bloques de la regla que encajan
 const a=back((t-TIM.escribe-.05)/.55),b=back((t-TIM.regla)/.55)
 bA.position.set(lerp(-7,0,a),-.55,0);bA.rotation.y=(1-a)*1.6+sin(t*1.3)*.07
 bB.position.set(lerp(7,0,b),-1.95+(t>TIM.regla+.5?0:0),0);bB.rotation.y=(1-b)*-1.6+sin(t*1.3+1)*.07;bB.position.y=-1.85
 link.position.y=-1.2;link.scale.setScalar(max(.001,win(t,TIM.regla+.35,TIM.regla+.6)))
 // 3: barrido sobre los datos pasados
 const u=win(t,TIM.prueba+.1,TIM.pasados+.55),sx=lerp(-2.6,2.7,u)
 bars.forEach((g,i)=>{const s=back((t-TIM.prueba+.15-i*.045)/.35);g.scale.y=max(.001,s)})
 tube.geometry.setDrawRange(0,Math.floor(tube.geometry.index.count*u/60)*60)
 scan.position.set(sx,-.1,.45);scan.visible=u>.001&&u<.999
 marks.forEach(m=>{const k=back((sx-m.userData.x)/.5);m.visible=sx>m.userData.x;m.scale.setScalar(max(.001,k));m.position.y=m.userData.y+sin(t*6)*.07})
 s3.rotation.y+=-.28+.45*win(t,TIM.prueba,TIM.deja)
 // 4: llega el aviso
 const al=t>TIM.vigile,bz=(t>TIM.vigile&&t<TIM.vigile+1.1)?sin(t*80)*.05:0
 ph4.rotation.set(-.06,-.18+sin(t*1.1)*.1,bz);ph4.scale.setScalar(1+.1*win(t,TIM.vigile,TIM.vigile+.3))
 rings.forEach((r,i)=>{const k=((t-TIM.vigile)*.9+i/3)%1;r.visible=al;r.scale.setScalar(1+k*1.6);r.material.opacity=.8*(1-k)})
 // 5: calendario
 const c=back((t-TIM.aprende-.1)/.7)
 cal.position.set(-.8,-.75+sin(t*1.7)*.06,0);cal.scale.setScalar(max(.001,c)*(1+.07*sin(PI*win(t,TIM.martes,TIM.martes+.6))));cal.rotation.y=(1-win(t,TIM.aprende,TIM.aprende+.9))*-3+.22+sin(t*.9)*.14
 // BIT
 const[x,y,z,s]=at(t);bit.position.set(x,y+sin(t*3)*.08-.45*(1-win(t,TIM.aprende-.3,TIM.aprende+.3)),z);bit.scale.setScalar(s);bit.visible=x<5.5
 bit.rotation.set(sin(t*1.7)*.04,clamp(-x*.22,-.45,.45)+sin(t*1.1)*.12,sin(t*2.1)*.04)
 const blink=[2.9,5.4,8,11,13.7,16.8].some(k=>abs(t-k)<.07);bit.userData.eyes.scale.y=blink?.12:1
 const wave=(a,b)=>win(t,a,a+.25)*(1-win(t,b,b+.25))
 const w=wave(2.7,3.7)+wave(TIM.inscribete,TIM.inscribete+1.6)
 bit.userData.hands[1].position.set(.86+w*.22+sin(t*14)*.14*w,-.6+w*1.05,.15)
 const pt=wave(TIM.vigile,TIM.aprende-.4)+wave(TIM.martes,TIM.martes+1.3)
 bit.userData.hands[0].position.set(-.86-pt*.22,-.6+pt*.45,.15+pt*.5)
 bit.userData.thr.material.opacity=.45+.15*sin(t*17)
 R.render(scene,cam);return R.domElement.toDataURL('image/jpeg',.95).slice(23)}
