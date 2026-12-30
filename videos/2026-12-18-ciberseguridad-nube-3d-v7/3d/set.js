import * as T from 'three'
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js'
const {PI,sin,cos}=Math
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x))
const sm=x=>{x=clamp(x);return x*x*x*(x*(x*6-15)+10)}
const win=(t,a,b)=>sm((t-a)/(b-a))
const lerp=(a,b,u)=>a+(b-a)*u
/* interpolación suave entre claves [[t,v],...] */
const kf=(t,k)=>{if(t<=k[0][0])return k[0][1];for(let i=1;i<k.length;i++)if(t<=k[i][0])return lerp(k[i-1][1],k[i][1],sm((t-k[i-1][0])/(k[i][0]-k[i-1][0])));return k[k.length-1][1]}
const kv=(t,k)=>[0,1,2].map(c=>kf(t,k.map(([a,v])=>[a,v[c]])))
const W=innerWidth,H=innerHeight
const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true,powerPreference:'high-performance'})
R.setSize(W,H);R.setPixelRatio(1);R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.08;R.outputColorSpace=T.SRGBColorSpace
document.body.appendChild(R.domElement)
const scene=new T.Scene
scene.environment=new T.PMREMGenerator(R).fromScene(new RoomEnvironment(),.04).texture
const cam=new T.PerspectiveCamera(36,W/H,.1,120);scene.add(cam)
const sun=new T.DirectionalLight(0xffffff,2.2);sun.position.set(3,7,7);scene.add(sun)
scene.add(new T.HemisphereLight(0xeaf6ff,0x7fbfe8,1.1))

/* ---------- utilidades ---------- */
const tex=(w,h,fn)=>{const c=document.createElement('canvas');c.width=w;c.height=h;fn(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t}
const grp=(p,x=0,y=0,z=0)=>{const g=new T.Group;g.position.set(x,y,z);(p||scene).add(g);return g}
const add=(p,m)=>{p.add(m);return m}
function rrect(w,h,r){const s=new T.Shape,x=-w/2,y=-h/2;s.moveTo(x+r,y);s.lineTo(x+w-r,y);s.quadraticCurveTo(x+w,y,x+w,y+r);s.lineTo(x+w,y+h-r);s.quadraticCurveTo(x+w,y+h,x+w-r,y+h);s.lineTo(x+r,y+h);s.quadraticCurveTo(x,y+h,x,y+h-r);s.lineTo(x,y+r);s.quadraticCurveTo(x,y,x+r,y);return s}
function rbox(w,h,d,r,m,b=.03){const g=new T.ExtrudeGeometry(rrect(w-2*b,h-2*b,Math.max(r-b,.01)),{depth:d-2*b,bevelEnabled:true,bevelThickness:b,bevelSize:b,bevelSegments:4,curveSegments:10});g.translate(0,0,-(d-2*b)/2);return new T.Mesh(g,m)}
const glass=(c=0xffffff,o={})=>new T.MeshPhysicalMaterial({color:c,metalness:0,roughness:.05,transmission:1,thickness:.6,ior:1.45,clearcoat:1,attenuationColor:new T.Color(0x66bdf5),attenuationDistance:2.2,envMapIntensity:1.5,emissive:0x2f86e6,emissiveIntensity:.45,...o})
const pearl=(c=0xffffff,o={})=>new T.MeshPhysicalMaterial({color:c,roughness:.28,metalness:0,clearcoat:1,clearcoatRoughness:.12,sheen:1,sheenColor:new T.Color(0xcfeaff),...o})
const chrome=new T.MeshPhysicalMaterial({color:0xeaf5ff,metalness:1,roughness:.1,envMapIntensity:1.6})
const gold=new T.MeshPhysicalMaterial({color:0xffc94a,metalness:1,roughness:.18,envMapIntensity:1.5})
const glowM=c=>new T.MeshBasicMaterial({color:c,toneMapped:false})
const soft=tex(128,128,(c,w)=>{const g=c.createRadialGradient(64,64,0,64,64,64);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.35,'rgba(255,255,255,.55)');g.addColorStop(1,'rgba(255,255,255,0)');c.fillStyle=g;c.fillRect(0,0,128,128)})
const spr=(p,col,s,op=1)=>{const m=new T.Sprite(new T.SpriteMaterial({map:soft,color:col,transparent:true,opacity:op,depthWrite:false,toneMapped:false}));m.scale.setScalar(s);p.add(m);return m}
/* aparición/salida: escala suave */
const show=(o,t,a,da,b=1e9,db=.8)=>{const s=win(t,a,a+da)*(1-win(t,b,b+db));o.visible=s>.002;o.scale.setScalar(Math.max(s,.0001)*(o.userData.base||1));return s}
const ring=(p,r,w,c,y=0)=>{const m=new T.Mesh(new T.RingGeometry(r,r+w,64),new T.MeshBasicMaterial({color:c,transparent:true,opacity:.8,side:T.DoubleSide,depthWrite:false,toneMapped:false}));m.rotation.x=-PI/2;m.position.y=y;p.add(m);return m}

/* ---------- fondo: degradado, ventanas flotantes y bokeh ---------- */
const bgT=tex(8,512,(c,w,h)=>{const g=c.createLinearGradient(0,0,0,h);g.addColorStop(0,'#0f4298');g.addColorStop(.55,'#0c3680');g.addColorStop(1,'#082a62');c.fillStyle=g;c.fillRect(0,0,w,h)})
const bgP=new T.Mesh(new T.PlaneGeometry(1,1),new T.MeshBasicMaterial({map:bgT,toneMapped:false,depthWrite:false}));bgP.position.z=-60;bgP.scale.set(60*2*Math.tan(18*PI/180)*W/H*1.2,60*2*Math.tan(18*PI/180)*1.2,1);cam.add(bgP)
const halo=spr(cam,0x2f8fe3,80,.45);halo.position.set(0,2,-59)
const panelT=tex(512,320,(c,w,h)=>{c.fillStyle='rgba(40,120,220,.28)';c.fillRect(0,0,w,h);c.fillStyle='rgba(77,200,255,.28)';c.fillRect(0,0,w,40);for(let i=0;i<3;i++){c.fillStyle=['#ff8a8a','#ffd166','#5ed0f0'][i];c.beginPath();c.arc(24+i*26,20,7,0,7);c.fill()}
 c.fillStyle='rgba(120,215,255,.55)';for(let i=0;i<5;i++)c.fillRect(30,70+i*30,120+((i*67)%200),12);c.fillStyle='rgba(77,210,255,.6)';for(let i=0;i<6;i++)c.fillRect(330+i*26,250-(30+((i*53)%120)),16,30+((i*53)%120));c.strokeStyle='rgba(77,210,255,.8)';c.lineWidth=4;c.strokeRect(2,2,w-4,h-4)})
const panels=[[-3.4,2.6,-7,.5,.2],[3.5,1,-8,.6,-.25],[-3.8,-1.6,-9,.7,.3],[3.4,-3.2,-7.5,.5,-.2],[0,4.8,-10,.8,0],[-1.2,-4.2,-9,.5,.15]].map(([x,y,z,s,r],i)=>{const m=new T.Mesh(new T.PlaneGeometry(4,2.5),new T.MeshBasicMaterial({map:panelT,transparent:true,opacity:.75,depthWrite:false,toneMapped:false}));m.position.set(x,y,z);m.scale.setScalar(s*1.3);m.rotation.y=r;scene.add(m);m.userData={x,y,i};return m})
const bokeh=[];for(let i=0;i<26;i++){const s=spr(scene,i%3?0x5fc8ff:0x2e8fe0,1+((i*37)%25)/8,.16+((i*13)%10)/60);s.position.set(-4+((i*71)%80)/10,-5+((i*43)%100)/10,-3-((i*29)%60)/6);s.userData={x:s.position.x,y:s.position.y,i};bokeh.push(s)}

const CY=0x4dd2ff
const circuitT=tex(512,512,(c,w,h)=>{c.strokeStyle='rgba(77,210,255,.95)';c.fillStyle='rgba(120,230,255,1)';c.lineWidth=3;let sd=7;const r=()=>{sd=(sd*9301+49297)%233280;return sd/233280};for(let i=0;i<26;i++){let x=Math.floor(r()*16)*32,y=Math.floor(r()*16)*32;c.beginPath();c.moveTo(x,y);for(let k=0;k<4;k++){if(r()<.5)x+=(r()<.5?-1:1)*32*(1+Math.floor(r()*3));else y+=(r()<.5?-1:1)*32*(1+Math.floor(r()*3));c.lineTo(x,y)}c.stroke();c.beginPath();c.arc(x,y,7,0,7);c.fill()}})
const gridT=tex(512,512,(c,w,h)=>{c.strokeStyle='rgba(77,210,255,.85)';c.lineWidth=2;for(let i=0;i<=8;i++){c.beginPath();c.moveTo(i*64,0);c.lineTo(i*64,h);c.stroke();c.beginPath();c.moveTo(0,i*64);c.lineTo(w,i*64);c.stroke()}c.fillStyle='rgba(160,240,255,1)';for(let i=0;i<9;i++)for(let j=0;j<9;j++)if((i*7+j*3)%5===0){c.beginPath();c.arc(i*64,j*64,6,0,7);c.fill()}})
const circMat=o=>new T.MeshBasicMaterial({map:circuitT,transparent:true,opacity:o,depthWrite:false,toneMapped:false})
const hexT=tex(128,128,(c,w,h)=>{const g=['0xA3','1F','0x7E','B2','0xC4','5D','0x91','E8'];c.fillStyle='#ffffff';c.fillRect(0,0,w,h);c.fillStyle='#1e6bff';c.font='bold 34px Consolas, monospace';c.textAlign='center';c.fillText(g[(Math.random()*8)|0],64,52);c.fillStyle='#2e9bff';c.fillText(g[(Math.random()*8)|0],64,98)})
/* ---------- logos ---------- */
const logoImg={};await Promise.all(['aws','azure','google-cloud'].map(async n=>{const i=new Image;i.src='../assets/logos/'+n+'.svg';await i.decode();logoImg[n]=i}))
const logoTex=n=>tex(512,512,(c)=>{c.drawImage(logoImg[n],40,40,432,432)})
function plate(p,n,sz=1.5){const g=grp(p);const base=add(g,rbox(sz,sz,.2,.34,pearl(0xffffff,{roughness:.12})));
 const l=add(g,new T.Mesh(new T.PlaneGeometry(sz*.82,sz*.82),new T.MeshBasicMaterial({map:logoTex(n),transparent:true,toneMapped:false})));l.position.z=.11
 const ped=add(g,new T.Mesh(new T.CylinderGeometry(sz*.62,sz*.7,.1,48),glass(0xdff3ff,{thickness:.3})));ped.position.y=-sz*.62;const gr=add(g,new T.Mesh(new T.TorusGeometry(sz*.66,.014,8,64),glowM(CY)));gr.rotation.x=PI/2;gr.position.y=-sz*.57;const gr2=add(g,new T.Mesh(new T.TorusGeometry(sz*.5,.01,8,64),glowM(CY)));gr2.rotation.x=PI/2;gr2.position.y=-sz*.57
 const sh=spr(g,0x2f8fd0,sz*2.6,.25);sh.position.set(0,-sz*.78,-.2);return g}

/* ---------- objetos 3D ---------- */
function makeCloud(p){const g=grp(p);const m=new T.MeshPhysicalMaterial({color:0xffffff,roughness:.32,clearcoat:.8,clearcoatRoughness:.2,emissive:0xcfeaff,emissiveIntensity:.35,transparent:true,opacity:.9,sheen:1,sheenColor:new T.Color(0xbfe6ff)})
 for(const [x,y,z,r] of [[-.95,-.12,0,.62],[-.38,.2,.05,.82],[.48,.16,0,.74],[1.02,-.12,0,.58],[0,-.3,.18,.72],[.5,-.3,.1,.55],[-.6,-.3,.1,.5]])add(g,new T.Mesh(new T.SphereGeometry(r,40,28),m)).position.set(x,y,z)
 return g}
function makeKey(p,s=1){const g=grp(p);g.scale.setScalar(s);const bow=add(g,new T.Mesh(new T.TorusGeometry(.5,.16,24,56),gold));
 const sh=add(g,new T.Mesh(new T.CylinderGeometry(.1,.1,1.9,24),gold));sh.rotation.z=PI/2;sh.position.x=1.45
 for(const [x,h] of [[1.95,.38],[2.2,.28]]){const t=add(g,rbox(.16,h,.18,.04,gold,.02));t.position.set(x,-.1-h/2,0)}
 return g}
function makeShield(p,mat){const g=grp(p);const s=new T.Shape;s.moveTo(0,1.2);s.lineTo(.95,.85);s.lineTo(.95,.1);s.bezierCurveTo(.95,-.6,.45,-1,0,-1.25);s.bezierCurveTo(-.45,-1,-.95,-.6,-.95,.1);s.lineTo(-.95,.85);s.closePath()
 const geo=new T.ExtrudeGeometry(s,{depth:.2,bevelEnabled:true,bevelThickness:.09,bevelSize:.09,bevelSegments:5,curveSegments:24});geo.translate(0,0,-.1)
 add(g,new T.Mesh(geo,mat||glass(0x9fdcff,{iridescence:1,iridescenceIOR:1.6,thickness:.8,attenuationColor:new T.Color(0x2e9bff),attenuationDistance:1.2})))
 const ck=add(g,new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3([new T.Vector3(-.42,.02,.26),new T.Vector3(-.12,-.32,.26),new T.Vector3(.46,.36,.26)],false,'catmullrom',.1),30,.09,12),glowM(0xffffff)))
 const rim=add(g,new T.Mesh(new T.TorusGeometry(1.05,.02,8,80),glowM(0x57d3ff)));rim.visible=false
 return g}
function makeServer(p){const g=grp(p);add(g,rbox(.72,1.15,.6,.14,pearl(0xe9f6ff)));
 for(let i=0;i<3;i++){const sl=add(g,rbox(.58,.22,.05,.06,glass(0xbfe7ff,{thickness:.1})));sl.position.set(0,.3-i*.3,.31);const led=add(g,new T.Mesh(new T.SphereGeometry(.035,12,12),glowM(0x35e0ff)));led.position.set(.2,.3-i*.3,.35);const ln=add(g,new T.Mesh(new T.BoxGeometry(.28,.025,.02),glowM(0x6fb7ec)));ln.position.set(-.08,.3-i*.3,.35)}
 return g}
function makeLock(p){const g=grp(p);const body=add(g,rbox(1.9,1.5,.75,.3,glass(0xd6f1ff,{thickness:.9,attenuationColor:new T.Color(0x7cc9ff),attenuationDistance:1.6,iridescence:.6})))
 const core=add(g,rbox(1.3,1.0,.4,.2,pearl(0xffffff,{emissive:0x9fdcff,emissiveIntensity:.4})));core.position.z=.0
 const cp=add(g,new T.Mesh(new T.PlaneGeometry(1.2,.9),circMat(.65)));cp.position.z=.215;const kr=add(g,new T.Mesh(new T.TorusGeometry(.24,.016,8,40),glowM(CY)));kr.position.set(0,.12,.43);const kh=add(g,new T.Mesh(new T.CircleGeometry(.14,24),glowM(0x1e6bff)));kh.position.set(0,.12,.42);const kb=add(g,rbox(.1,.4,.02,.03,glowM(0x1e6bff),.005));kb.position.set(0,-.18,.42)
 const sh=grp(g,0,.74,0);const arc=add(sh,new T.Mesh(new T.TorusGeometry(.55,.15,20,48,PI),chrome));arc.position.y=.25
 for(const x of[-.55,.55]){const l=add(sh,new T.Mesh(new T.CylinderGeometry(.15,.15,.35,20),chrome));l.position.set(x,.075,0)}
 g.userData.sh=sh;g.userData.body=body;return g}
const avT=(c1,c2,i)=>tex(256,360,(c,w,h)=>{const g=c.createLinearGradient(0,0,w,h);g.addColorStop(0,c1);g.addColorStop(1,c2);c.fillStyle=g;c.fillRect(0,0,w,h);c.fillStyle='rgba(255,255,255,.95)';c.beginPath();c.arc(128,120,48,0,7);c.fill();c.beginPath();c.ellipse(128,250,78,62,0,PI,0);c.fill();c.fillStyle='rgba(255,255,255,.7)';c.fillRect(54,300,148,14);c.fillStyle='rgba(255,255,255,.4)';c.fillRect(80,326,96,10)})
function makeCard(p,i){const g=grp(p);add(g,rbox(1.2,1.7,.09,.16,glass(0xdff3ff,{thickness:.25})));const f=add(g,new T.Mesh(new T.PlaneGeometry(1.0,1.45),new T.MeshBasicMaterial({map:avT(['#1e6bff','#2e9bff','#0f7fbf'][i],['#5fd3ff','#8fe3ff','#4fc7e8'][i]),toneMapped:false})));f.position.z=.06;for(const sx of[-1,1])for(const sy of[-1,1]){const h1=add(g,new T.Mesh(new T.BoxGeometry(.26,.025,.012),glowM(CY)));h1.position.set(sx*.56,sy*.86,.1);const v1=add(g,new T.Mesh(new T.BoxGeometry(.025,.26,.012),glowM(CY)));v1.position.set(sx*.69,sy*.74,.1)}return g}

/* ---------- ESCENA 1 · gancho ---------- */
const cloud=makeCloud(scene)
const S1=grp(),plates=['aws','azure','google-cloud'].map((n,i)=>{const p=plate(S1,n,1.3);p.position.set([-1.6,0,1.6][i],-1.35,0);return p})
const beams=[-1.6,0,1.6].map(x=>{const g=grp(S1);const len=Math.hypot(x,2.2);const b=add(g,new T.Mesh(new T.CylinderGeometry(.018,.018,1,8),glowM(0x5cc8ff)));g.userData={x};return g})
const motes=[];for(let i=0;i<18;i++){const s=spr(S1,0x1e9bff,.22,.9);motes.push(s)}
/* ---------- ESCENA 2 · cimientos ---------- */
const S2=grp(),layers=[[0xaee0ff,-.55],[0x7fcdf6,-.12],[0xe8f7ff,.3]].map(([c,y],i)=>{const g=grp(S2);add(g,rbox(2.9,.3,1.9,.1,glass(c,{thickness:.5,attenuationDistance:1.2})));g.userData={y,i};const e=add(g,new T.Mesh(new T.BoxGeometry(2.7,.02,.02),glowM(0x57d3ff)));e.position.set(0,.16,.95);const cp=add(g,new T.Mesh(new T.PlaneGeometry(2.7,1.7),circMat(.55)));cp.rotation.x=-PI/2;cp.position.y=.165;return g})
const rings=[[1.95,0x2ea8ff,0],[1.95,0x1e6bff,1]].map(([r,c,k])=>{const m=new T.Mesh(new T.TorusGeometry(r,.07,16,80),new T.MeshPhysicalMaterial({color:c,emissive:c,emissiveIntensity:.5,roughness:.2,clearcoat:1}));S2.add(m);m.userData={k};return m})
const burst=[];for(let i=0;i<3;i++){const r=ring(S2,.5,.08,0x35b8ff);burst.push(r)}
/* ---------- ESCENA 3 · IAM ---------- */
const S3=grp(),cards=[0,1,2].map(i=>{const c=makeCard(S3,i);c.position.set([-1.45,0,1.45][i],1.7,0);const k=makeKey(c,.28);k.position.set(.28,-.7,.12);k.rotation.z=.4;c.userData={k};return c})
const checks=cards.map(c=>{const m=new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3([new T.Vector3(-.12,0,0),new T.Vector3(-.03,-.1,0),new T.Vector3(.14,.1,0)]),12,.035,8),glowM(0x22d3a6));m.position.set(-.38,.62,.1);c.add(m);return m})
const scan=new T.Mesh(new T.PlaneGeometry(4.6,.1),new T.MeshBasicMaterial({color:0x7fe6ff,transparent:true,opacity:.8,toneMapped:false}));S3.add(scan)
const panel=grp(S3,0,-.95,0);add(panel,rbox(3.9,2.3,.12,.22,pearl(0xffffff,{transparent:true,opacity:.62,roughness:.1})))
const tg=[0,1,2,3].map(i=>{const row=grp(panel,0,.78-i*.5,.1);const bar=add(row,rbox([1.2,1.5,.9,1.3][i],.14,.04,.05,pearl(0x9fcdf0),.01));bar.position.x=-.9;const tm=pearl(0x36c8f0,{emissive:0x36c8f0,emissiveIntensity:.35});const tr=add(row,rbox(.86,.34,.09,.17,tm,.02));tr.position.x=1.3;const kn=add(row,new T.Mesh(new T.SphereGeometry(.14,24,16),pearl(0xffffff)));kn.position.set(1.52,0,.08);return {tm,kn,on:[1,0,1,0][i],row}})
/* ---------- ESCENA 4 · cifrado ---------- */
const S4=grp(),key=makeKey(S4,1);key.rotation.set(PI/2,0,0);key.position.set(-.5,1.7,0);
const lockG=makeLock(S4);lockG.position.set(0,-.7,0)
const cubes=[...Array(10)].map((_,i)=>{const m=glass(0xffffff,{thickness:.3,map:hexT});const c=rbox(.3,.3,.3,.07,m);S4.add(c);return {c,m}})
const path=new T.CatmullRomCurve3([[-2.0,3.9,.3],[-1.1,3.2,.2],[-.6,2.5,0],[-.5,1.7,0],[-.3,.9,0],[0,.2,0],[0,-.4,0]].map(a=>new T.Vector3(...a)))
const flash4=spr(S4,0x2fa8ff,3.2,0);flash4.position.set(0,-.7,.9);const sw4=ring(S4,.4,.1,0x35b8ff);sw4.position.set(0,-.7,0);sw4.rotation.x=0
/* ---------- ESCENA 5 · redes ---------- */
const S5=grp(0,-.2,-.3),plat=add(S5,rbox(4.4,.18,3.2,.3,glass(0xd8f0ff,{thickness:.5})));plat.position.y=-.1;S5.scale.setScalar(.8)
const gp=add(S5,new T.Mesh(new T.PlaneGeometry(4.2,3.0),new T.MeshBasicMaterial({map:gridT,transparent:true,opacity:.55,depthWrite:false,toneMapped:false})));gp.rotation.x=-PI/2;gp.position.y=.008;const sweepG=grp(S5,0,.016,0);const sweep=add(sweepG,new T.Mesh(new T.CircleGeometry(1.75,40,0,.7),new T.MeshBasicMaterial({color:CY,transparent:true,opacity:.3,side:T.DoubleSide,depthWrite:false,toneMapped:false})));sweep.rotation.x=-PI/2
const rimM=glowM(0x45c9ff);for(const [w,d,x,z] of [[4.2,.05,0,1.5],[4.2,.05,0,-1.5],[.05,3,2.1,0],[.05,3,-2.1,0]]){const r=add(S5,new T.Mesh(new T.BoxGeometry(w,.05,d),rimM));r.position.set(x,0,z)}
const servers=[-1.3,0,1.3].map((x,i)=>{const s=makeServer(S5);s.position.set(x,.58,-.2+(i%2)*.15);return s})
const links=[[0,1],[1,2]].map(([a,b])=>{const l=add(S5,new T.Mesh(new T.CylinderGeometry(.025,.025,1.3,8),glowM(0x45c9ff)));l.rotation.z=PI/2;l.position.set(-.65+a*1.3,.2,-.05);return l})
const pk=[];for(let i=0;i<8;i++)pk.push(spr(S5,0x1e7bff,.2,.9))
const brickG=new T.BoxGeometry(.5,.26,.26),brickM=pearl(0xdff2ff,{emissive:0x8fd2ff,emissiveIntensity:.25})
const bricks=[];for(let r=0;r<3;r++){for(let c=0;c<8;c++)bricks.push([-1.92+c*.55+(r%2?.27:0),r,1.55,0]);for(let c=0;c<5;c++){bricks.push([2.12,r,-1.1+c*.55+(r%2?.27:0),1]);bricks.push([-2.12,r,-1.1+c*.55+(r%2?.27:0),1])}}
const wall=bricks.map(([x,r,z,s],i)=>{const b=new T.Mesh(brickG,brickM);b.position.set(x,.03+.28*r,z);if(s)b.rotation.y=PI/2;S5.add(b);b.userData={i,r,x,z};return b})
const dome=new T.Mesh(new T.SphereGeometry(3.0,56,32,0,2*PI,0,PI/2),new T.MeshPhysicalMaterial({color:0x8fdcff,emissive:0x35b8ff,emissiveIntensity:.4,transparent:true,opacity:.2,roughness:.1,side:T.DoubleSide,depthWrite:false,clearcoat:1}));dome.position.y=-.05;S5.add(dome);dome.add(new T.Mesh(new T.SphereGeometry(3.0,28,14,0,2*PI,0,PI/2),new T.MeshBasicMaterial({color:CY,wireframe:true,transparent:true,opacity:.3,depthWrite:false,toneMapped:false})))
const shock=ring(S5,2.4,.12,0xffffff,.05)
const shield5=makeShield(S5);shield5.position.set(0,2.9,0);shield5.userData.base=.7
const threat=new T.Mesh(new T.IcosahedronGeometry(.3,1),new T.MeshPhysicalMaterial({color:0xff5a6e,emissive:0xff3150,emissiveIntensity:.8,roughness:.3,flatShading:true}));S5.add(threat)
const shards=[...Array(14)].map((_,i)=>spr(S5,0xff6a7e,.18,0))
/* ---------- ESCENA 6 · cierre ---------- */
const S6=grp(),plates6=['aws','azure','google-cloud'].map((n,i)=>{const p=plate(S6,n,1.15);p.position.set([-1.45,0,1.45][i],.35,0);return p})
const shield6=makeShield(S6);shield6.position.set(0,1.9,1.1);shield6.userData.base=.36
const sparkles=[...Array(10)].map((_,i)=>spr(S6,0xffffff,.35,0))

const hud=grp(scene,0,.9,-3.2);const hudR=[[2.6,.03,PI*1.5,.5],[3.2,.02,PI*1.2,-.35],[3.8,.025,PI*1.7,.22]].map(([r,w,a,sp])=>{const m=new T.Mesh(new T.RingGeometry(r,r+w,96,1,0,a),new T.MeshBasicMaterial({color:CY,transparent:true,opacity:.55,side:T.DoubleSide,depthWrite:false,toneMapped:false}));hud.add(m);m.userData.sp=sp;return m})
const GL=['01101','0xA3F9','AES-256','TLS 1.3','</>','SHA256','IAM','{ }','10110','VPC','KMS','::1','0xFF','ssh','IPv6','10011']
const glyphs=GL.map((g,i)=>{const t=tex(160,64,(c,w,h)=>{c.fillStyle='rgba(120,225,255,1)';c.font='bold 34px Consolas, monospace';c.textAlign='center';c.fillText(g,80,44)});const m=new T.Sprite(new T.SpriteMaterial({map:t,transparent:true,opacity:.4,depthWrite:false,toneMapped:false}));m.scale.set(.85,.34,1);scene.add(m);m.userData={x:(i%2?1:-1)*(1.8+((i*37)%12)/10),z:-2.5-((i*17)%30)/10,o:i/16,s:.18+((i*13)%10)/50};return m})
const orbit=grp(cloud,0,0,0);const onodes=[];{const rg=add(orbit,new T.Mesh(new T.TorusGeometry(1.85,.014,8,96),glowM(CY)));rg.rotation.x=PI/2+.25;const pts=[];for(let i=0;i<8;i++){const a=i/8*PI*2,r=1.85;const n=add(orbit,new T.Mesh(new T.SphereGeometry(.07,14,14),glowM(0xbff3ff)));n.position.set(cos(a)*r,sin(a)*r*.0,sin(a)*r);n.userData.a=a;onodes.push(n)}}
orbit.rotation.x=.25
function tech(t){hudR.forEach((m,i)=>{m.rotation.z=t*m.userData.sp+i*2});glyphs.forEach(g=>{const u=((t*g.userData.s+g.userData.o)%1);g.position.set(g.userData.x,-5+u*10,g.userData.z);g.material.opacity=.42*sin(u*PI)});orbit.rotation.y=t*.5;sweepG.rotation.y=-t*2.2;const f=[0xbff3ff];}
/* ---------- línea de tiempo ---------- */
const CAM=[[0,[0,.5,14.6],[0,.7,0]],[6.3,[.9,.8,12.8],[0,.8,0]],[11.9,[-.7,.6,13.2],[0,.6,0]],[17,[0,1.1,13.6],[0,.5,0]],[21.1,[0,3.0,12.6],[0,.1,0]],[26,[0,.6,13.6],[0,.8,0]],[35,[0,.5,12.9],[0,.9,0]]]
window.drawSet=t=>{
 const cp=kv(t,CAM.map(k=>[k[0],k[1]])),cl=kv(t,CAM.map(k=>[k[0],k[2]]))
 cp[1]+=.4;cl[1]+=.4;cam.position.set(...cp);cam.lookAt(...cl)
 panels.forEach(m=>{m.position.y=m.userData.y+sin(t*.5+m.userData.i)*.12});bokeh.forEach(s=>{s.position.y=s.userData.y+sin(t*.35+s.userData.i)*.35;s.position.x=s.userData.x+cos(t*.25+s.userData.i)*.2})
 /* nube principal */
 const sc=(.45+.55*win(t,0,1.3))*(1-win(t,11.6,12.4))+win(t,26.3,27.1)
 cloud.visible=sc>.002;cloud.scale.setScalar(Math.max(sc,.0001)*kf(t,[[0,1.15],[6,1.15],[7,.8],[11,.8],[26,.85],[35,.95]]))
 cloud.position.set(0,kf(t,[[0,1.7],[5.8,1.7],[7,2.3],[11,2.3],[26,1.8],[35,1.9]])+sin(t*1.1)*.08,0);cloud.rotation.y=sin(t*.5)*.18
 /* S1 */
 S1.visible=t<6.9
 plates.forEach((p,i)=>{const a=[2.3,3.62,4.44][i];const s=win(t,a,a+.8)*(1-win(t,6.1,6.8));p.visible=s>.002;p.scale.setScalar(Math.max(s,.0001));p.position.y=-1.0+(1-win(t,a,a+.8))*-.8+sin(t*1.2+i)*.06;p.rotation.y=sin(t*.8+i)*.12})
 beams.forEach((g,i)=>{const a=[2.5,3.8,4.6][i],u=win(t,a,a+.7)*(1-win(t,6.1,6.6)),x=g.userData.x;const sx=0,sy=1.25,ex=x,ey=-.5;const cx=sx+(ex-sx)*win(t,a,a+.7),cy=sy+(ey-sy)*win(t,a,a+.7);const dx=cx-sx,dy=cy-sy,L=Math.hypot(dx,dy);g.visible=u>.01&&L>.01;g.position.set((sx+cx)/2,(sy+cy)/2,0);g.rotation.z=Math.atan2(-dx,dy);g.children[0].scale.set(1,Math.max(L,.001),1)})
 motes.forEach((s,i)=>{const k=i%3,a=[2.5,3.8,4.6][k],on=win(t,a+.4,a+.8)*(1-win(t,6.1,6.5));const u=((t*.5+i*.17)%1);const x=[-1.6,0,1.6][k];s.position.set(x*u,lerp(1.25,-.5,u),.1);s.visible=on>.01;s.material.opacity=.9*on*sin(u*PI)})
 /* S2 */
 S2.visible=t>5.8&&t<12.9
 layers.forEach((g,i)=>{const a=6.8+i*.45,u=win(t,a,a+.7),o=1-win(t,11.6,12.4);g.visible=u*o>.002;g.scale.setScalar(Math.max(o,.0001));g.position.set(0,g.userData.y-.1+(1-u)*3.6,0);g.rotation.y=(1-u)*.5+sin(t*.5)*.06})
 rings.forEach((m,i)=>{const u=win(t,9.5,10.3)*(1-win(t,11.6,12.4));m.visible=u>.002;m.scale.setScalar(Math.max(u,.0001));m.position.y=-.1;m.rotation.set(PI/2+(i?.5:-.5)+sin(t)*.05,0,t*(i?-.5:.5));const p=sin(t*5-i*2.2)*.5+.5;m.material.emissiveIntensity=.35+.5*p*win(t,9.5,10)})
 burst.forEach((r,i)=>{const a=6.8+i*.45+.6,u=clamp((t-a)/1.0);r.visible=u>0&&u<1;r.position.y=.5-i*.4;r.scale.setScalar(.5+u*4);r.material.opacity=.8*(1-u)})
 /* S3 */
 S3.visible=t>11.9&&t<17.8
 cards.forEach((c,i)=>{const a=12.2+i*.28;show(c,t,a,.8,16.9,.7);c.position.y=1.7+(1-win(t,a,a+.8))*-1.2+sin(t*1.1+i)*.05;c.rotation.y=sin(t*.7+i)*.1+(1-win(t,a,a+.9))*.6;const kp=win(t,14.83+i*.2,15.3+i*.2);c.userData.k.scale.setScalar(.28*Math.max(kp,.001));c.userData.k.visible=kp>.01})
 checks.forEach((m,i)=>{const u=win(t,14.5+i*.25,14.9+i*.25);m.visible=u>.01;m.scale.setScalar(Math.max(u,.001))})
 const sp=win(t,14.0,14.9);scan.visible=sp>0&&sp<1;scan.position.set(0,lerp(2.75,.7,sp),.15);scan.material.opacity=.8*sin(sp*PI)
 show(panel,t,12.9,.9,16.9,.7);panel.position.y=-.95+(1-win(t,12.9,13.8))*-1
 tg.forEach((r,i)=>{const u=win(t,15.49+i*.14,16.0+i*.14);const on=r.on?1:1-u;r.tm.color.setHex(0x36c8f0).lerp(new T.Color(0xaec4dc),1-on);r.tm.emissiveIntensity=.35*on;r.kn.position.x=lerp(1.08,1.52,on)})
 /* S4 */
 S4.visible=t>16.6&&t<22.2
 show(key,t,16.9,.8,21.0,.8);key.position.y=1.7+sin(t*1.3)*.07;key.rotation.set(PI/2,0,-.25+sin(t*1.1)*.18)
 show(lockG,t,18.2,.9,21.0,.8);lockG.rotation.y=sin(t*.6)*.18
 const close=win(t,20.1,20.45);lockG.userData.sh.position.y=.74+(1-close)*.45;lockG.userData.sh.rotation.z=(1-close)*.5
 cubes.forEach((o,i)=>{const u=clamp((t-17.6-i*.12)/1.75);o.c.visible=u>0&&u<.985;const p=path.getPoint(u);o.c.position.copy(p);o.c.rotation.set(t*1.5+i,t*1.1,i);const enc=win(u,.42,.5);o.m.color.setHex(0xffffff).lerp(new T.Color(0x2a7bff),enc);o.m.attenuationColor.setHex(0x66bdf5).lerp(new T.Color(0x1e5bff),enc);o.c.scale.setScalar(.9*(1-win(u,.9,.985)))})
 const fl=clamp((t-20.2)/1.0);flash4.material.opacity=fl>0?.7*Math.sin(clamp(fl)*PI):0;flash4.scale.setScalar(2+fl*3);sw4.visible=fl>0&&fl<1;sw4.scale.setScalar(.4+fl*7);sw4.material.opacity=.8*(1-fl);sw4.position.set(0,-.7,.5)
 /* S5 */
 S5.visible=t>20.9&&t<27.3
 const pu=win(t,20.9,21.8)*(1-win(t,26.3,27.0));plat.visible=pu>.002;S5.children.forEach(o=>{if(o.geometry&&o.geometry.type==='BoxGeometry'&&o!==undefined&&o.material===rimM)o.visible=pu>.01});rimM.transparent=true;rimM.opacity=pu*pu
 plat.scale.setScalar(Math.max(pu,.0001))
 servers.forEach((s,i)=>{show(s,t,21.7+i*.3,.8,26.3,.8);s.position.y=.58+(1-win(t,21.7+i*.3,22.5+i*.3))*-.9})
 links.forEach((l,i)=>{const u=win(t,23.0+i*.2,23.6+i*.2)*(1-win(t,26.3,26.9));l.visible=u>.01;l.scale.set(1,Math.max(u,.001),1)})
 pk.forEach((s,i)=>{const lk=i%2,u=(t*.6+i*.23)%1;const on=win(t,23.4,23.8)*(1-win(t,26.3,26.8));s.visible=on>.01;s.position.set(lerp(-1.3+lk*1.3,.0+lk*1.3,u),.2,-.05);s.material.opacity=.9*on*sin(u*PI)})
 wall.forEach(b=>{const u=win(t,23.79+b.userData.i%9*.04,24.35+b.userData.i%9*.04)*(1-win(t,26.3,26.9));b.visible=u>.002;b.scale.setScalar(Math.max(u,.0001));b.position.y=.03+.28*b.userData.r+(1-u)*.8})
 const th=clamp((t-23.9)/1.0);threat.visible=th>0&&t<25.0;const tp=new T.Vector3(lerp(-3.4,-.4,sm(th)),lerp(1.6,.6,sm(th)),lerp(5,2.3,sm(th)));if(t>24.7)tp.add(new T.Vector3(sin(t*60)*.03,0,0));threat.position.copy(tp);threat.rotation.set(t*3,t*2,0);threat.scale.setScalar(1-win(t,24.88,25.2))
 const dv=win(t,24.88,25.6)*(1-win(t,26.4,27.0));dome.visible=dv>.002;dome.scale.setScalar(Math.max(dv,.0001));dome.material.opacity=.26+.08*sin(t*3)
 const sk=clamp((t-24.88)/1.0);shock.visible=sk>0&&sk<1;shock.scale.setScalar(.3+sk*1.4);shock.material.opacity=.9*(1-sk)
 show(shield5,t,24.6,.9,26.3,.7);shield5.position.y=2.9+sin(t*1.5)*.08;shield5.rotation.y=sin(t*.9)*.35
 shards.forEach((s,i)=>{const u=clamp((t-24.88)/.9);s.visible=u>0&&u<1;s.material.opacity=.9*(1-u);const a=i/14*PI*2;s.position.set(-.4+cos(a)*u*1.6,.6+sin(a)*u*1.2,2.3)})
 /* S6 */
 S6.visible=t>26.2
 plates6.forEach((p,i)=>{const a=26.5+i*.22;show(p,t,a,.8);p.position.y=.35+(1-win(t,a,a+.8))*-.8+sin(t*1.2+i)*.05;p.rotation.y=sin(t*.8+i)*.1})
 show(shield6,t,26.5,.9);shield6.position.y=1.55+sin(t*1.4)*.06;shield6.rotation.y=sin(t*.9)*.3
 sparkles.forEach((s,i)=>{const u=((t-26.5)*.6+i*.1)%1;s.material.opacity=win(t,26.5,27)*.8*sin(u*PI);s.position.set(cos(i*2.1)*2.2,1.6+sin(i*1.7)*1.3,1);s.scale.setScalar(.2+.3*sin(u*PI))})
 tech(t)
 R.render(scene,cam)
 return R.domElement.toDataURL('image/jpeg',.94).split(',')[1]
}
