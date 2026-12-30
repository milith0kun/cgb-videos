import * as T from 'three'
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js'
import {EffectComposer} from 'three/examples/jsm/postprocessing/EffectComposer.js'
import {RenderPass} from 'three/examples/jsm/postprocessing/RenderPass.js'
import {UnrealBloomPass} from 'three/examples/jsm/postprocessing/UnrealBloomPass.js'
import {OutputPass} from 'three/examples/jsm/postprocessing/OutputPass.js'
const {PI,sin,cos,abs}=Math
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x))
const sm=x=>{x=clamp(x);return x*x*x*(x*(x*6-15)+10)}
const win=(t,a,b)=>sm((t-a)/(b-a))
const lerp=(a,b,u)=>a+(b-a)*u
const kf=(t,k)=>{if(t<=k[0][0])return k[0][1];for(let i=1;i<k.length;i++)if(t<=k[i][0])return lerp(k[i-1][1],k[i][1],sm((t-k[i-1][0])/(k[i][0]-k[i-1][0])));return k[k.length-1][1]}
const D1=3.87
const W=innerWidth,H=innerHeight
const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true,powerPreference:'high-performance'})
R.setSize(W,H);R.setPixelRatio(1);R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.0;R.outputColorSpace=T.SRGBColorSpace
document.body.appendChild(R.domElement)
const scene=new T.Scene
scene.environment=new T.PMREMGenerator(R).fromScene(new RoomEnvironment(),.04).texture
scene.environmentIntensity=.55
const cam=new T.PerspectiveCamera(36,W/H,.1,150);scene.add(cam)
const key=new T.DirectionalLight(0xdff6ff,2.4);key.position.set(3,6,8);scene.add(key)
const rim=new T.DirectionalLight(0x3aa0ff,2.2);rim.position.set(-6,3,-5);scene.add(rim)
scene.add(new T.HemisphereLight(0x8fd8ff,0x0a1f4d,.9))
const composer=new EffectComposer(R);composer.addPass(new RenderPass(scene,cam))
const bloom=new UnrealBloomPass(new T.Vector2(W,H),.38,.55,.42);composer.addPass(bloom);composer.addPass(new OutputPass())

/* ---------- utilidades ---------- */
const CY=0x4dc4d3,EL=0x3de0ff,AM=0xffb02e,RD=0xff4a5a,NV=0x092a60
const tex=(w,h,fn)=>{const c=document.createElement('canvas');c.width=w;c.height=h;fn(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t}
const grp=(p,x=0,y=0,z=0)=>{const g=new T.Group;g.position.set(x,y,z);(p||scene).add(g);return g}
const add=(p,m)=>{p.add(m);return m}
const glowM=(c,o=1)=>new T.MeshBasicMaterial({color:c,toneMapped:false,transparent:o<1,opacity:o})
const addM=(c,o=1,map=null)=>new T.MeshBasicMaterial({color:c,map,toneMapped:false,transparent:true,opacity:o,blending:T.AdditiveBlending,depthWrite:false,side:T.DoubleSide})
const metal=new T.MeshStandardMaterial({color:0xa9c2e2,metalness:1,roughness:.22,envMapIntensity:1})
const body=new T.MeshStandardMaterial({color:0x143a7c,metalness:.55,roughness:.32,envMapIntensity:.8})
const bodyD=new T.MeshStandardMaterial({color:0x0b2352,metalness:.6,roughness:.4})
const glass=(o={})=>new T.MeshPhysicalMaterial({color:0x7fd0ff,metalness:0,roughness:.06,transmission:.85,thickness:.5,ior:1.45,clearcoat:1,transparent:true,envMapIntensity:1.2,emissive:0x0c5ec2,emissiveIntensity:.35,...o})
const soft=tex(128,128,(c)=>{const g=c.createRadialGradient(64,64,0,64,64,64);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.3,'rgba(255,255,255,.5)');g.addColorStop(1,'rgba(255,255,255,0)');c.fillStyle=g;c.fillRect(0,0,128,128)})
const spr=(p,col,s,op=1)=>{const m=new T.Sprite(new T.SpriteMaterial({map:soft,color:col,transparent:true,opacity:op,depthWrite:false,toneMapped:false,blending:T.AdditiveBlending}));m.scale.setScalar(s);p.add(m);return m}
const lbl=(p,w,h,tw,th,fn,o={})=>{const t=tex(tw,th,fn);const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map:t,transparent:true,toneMapped:false,depthWrite:false,...o}));p.add(m);return m}
const rr=(c,x,y,w,h,r)=>{c.beginPath();c.moveTo(x+r,y);c.arcTo(x+w,y,x+w,y+h,r);c.arcTo(x+w,y+h,x,y+h,r);c.arcTo(x,y+h,x,y,r);c.arcTo(x,y,x+w,y,r);c.closePath()}
const tube=(pts,r,mat,closed=false,seg=64)=>new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts,closed),seg,r,6,closed),mat)
/* visibilidad con escala: entra en a (dura da), sale en b */
const vis=(o,t,a,da,b=1e9,db=.7)=>{const s=win(t,a,a+da)*(1-win(t,b,b+db));o.visible=s>.002;const k=o.userData.base||1;o.scale.setScalar(Math.max(s,.0001)*k);return s}
const fade=(m,v)=>{m.material.opacity=v}
const ringT=tex(1024,1024,(c,w,h)=>{c.translate(512,512);c.strokeStyle='rgba(140,230,255,1)';for(let i=0;i<120;i++){c.lineWidth=i%10?2:5;c.beginPath();c.moveTo(0,-470);c.lineTo(0,-470+(i%10?16:34));c.stroke();c.rotate(PI*2/120)}
 c.lineWidth=4;c.beginPath();c.arc(0,0,440,0,7);c.stroke();c.lineWidth=2;c.beginPath();c.arc(0,0,400,0,7);c.stroke();c.setLineDash([60,40]);c.lineWidth=6;c.beginPath();c.arc(0,0,360,0,PI*1.3);c.stroke()})
const gridT=tex(512,512,(c,w,h)=>{c.clearRect(0,0,w,h);c.strokeStyle='rgba(77,196,211,.9)';c.lineWidth=2;for(let i=0;i<=16;i++){c.beginPath();c.moveTo(i*32,0);c.lineTo(i*32,h);c.stroke();c.beginPath();c.moveTo(0,i*32);c.lineTo(w,i*32);c.stroke()}
 const g=c.createRadialGradient(256,256,40,256,256,256);g.addColorStop(0,'rgba(0,0,0,1)');g.addColorStop(1,'rgba(0,0,0,0)');c.globalCompositeOperation='destination-in';c.fillStyle=g;c.fillRect(0,0,w,h)})

/* ---------- fondo: navy profundo, anillos HUD, rejilla y partículas ---------- */
const bgT=tex(8,512,(c,w,h)=>{const g=c.createLinearGradient(0,0,0,h);g.addColorStop(0,'#05163a');g.addColorStop(.5,'#082253');g.addColorStop(1,'#030d26');c.fillStyle=g;c.fillRect(0,0,w,h)})
const bgP=new T.Mesh(new T.PlaneGeometry(1,1),new T.MeshBasicMaterial({map:bgT,toneMapped:false,depthWrite:false}));bgP.position.z=-100;bgP.scale.set(100*2*Math.tan(18*PI/180)*W/H*1.3,100*2*Math.tan(18*PI/180)*1.3,1);cam.add(bgP)
const halo=spr(cam,0x1766c8,70,.4);halo.position.set(0,1.2,-99)
const hud=[];[[44,.13,.05],[30,.12,-.07],[58,.07,.03]].forEach(([s,o,sp],i)=>{const m=new T.Mesh(new T.PlaneGeometry(s,s),addM(0x7fd8ff,o,ringT));m.position.set(0,1.2,-80+i*8);cam.add(m);m.userData.sp=sp;hud.push(m)})
const floor=new T.Mesh(new T.PlaneGeometry(26,26),addM(0x4dc4d3,.38,gridT));floor.rotation.x=-PI/2;floor.position.y=-3.6;scene.add(floor);gridT.wrapS=gridT.wrapT=T.RepeatWrapping;
const motes=[];for(let i=0;i<70;i++){const s=spr(scene,i%4?0x7fe0ff:0xffffff,.1+((i*37)%10)/60,.5);s.userData={x:-6+((i*71)%120)/10,y:-5+((i*43)%100)/10,z:-6+((i*29)%80)/10,i};motes.push(s)}
const bokeh=[];for(let i=0;i<18;i++){const s=spr(scene,i%3?0x2e8fe0:0x5fd0ff,1.2+((i*37)%25)/10,.13);s.userData={x:-5+((i*71)%100)/10,y:-6+((i*43)%120)/10,z:-12-((i*29)%60)/6,i};bokeh.push(s)}
const flash=spr(scene,0x5fd0ff,9,0);flash.position.set(0,.2,0)
const shock=new T.Mesh(new T.RingGeometry(.97,1,96),addM(0x8fe8ff,.0));scene.add(shock)

const root=grp(scene,0,.25,0)

/* ============ ESCENA A · gancho: radar + ojo del atacante (0–3.4 s) ============ */
const A=grp(root,0,0,0)
const radar=grp(A,0,-1.15,0);radar.rotation.x=-.95
const radarT=tex(1024,1024,(c)=>{c.translate(512,512);const g=c.createRadialGradient(0,0,0,0,0,500);g.addColorStop(0,'rgba(12,70,150,.75)');g.addColorStop(1,'rgba(8,40,100,.55)');c.fillStyle=g;c.beginPath();c.arc(0,0,500,0,7);c.fill();c.strokeStyle='rgba(120,230,255,.9)';
 for(const r of [500,375,250,125]){c.lineWidth=r===500?8:3;c.beginPath();c.arc(0,0,r,0,7);c.stroke()}c.lineWidth=2;for(let i=0;i<4;i++){c.beginPath();c.moveTo(-500,0);c.lineTo(500,0);c.stroke();c.rotate(PI/4)}
 c.lineWidth=3;for(let i=0;i<72;i++){c.beginPath();c.moveTo(0,-500);c.lineTo(0,-500+(i%6?10:24));c.stroke();c.rotate(PI/36)}})
add(radar,new T.Mesh(new T.CircleGeometry(2.2,96),new T.MeshBasicMaterial({map:radarT,transparent:true,toneMapped:false,depthWrite:false})))
const rim1=add(radar,new T.Mesh(new T.TorusGeometry(2.22,.03,10,120),glowM(0x2bb8e0)));
const rimB=add(radar,new T.Mesh(new T.CylinderGeometry(2.3,2.45,.16,96,1,true),new T.MeshStandardMaterial({color:0x1d4f9a,metalness:.8,roughness:.25})));rimB.rotation.x=PI/2;rimB.position.z=-.08
const sweepT=tex(512,512,(c)=>{const g=c.createConicGradient(-PI/2-1.2,256,256);g.addColorStop(0,'rgba(61,224,255,0)');g.addColorStop(.19,'rgba(61,224,255,.85)');g.addColorStop(.1905,'rgba(61,224,255,0)');g.addColorStop(1,'rgba(61,224,255,0)');c.fillStyle=g;c.beginPath();c.arc(256,256,256,0,7);c.fill()})
const sweep=add(radar,new T.Mesh(new T.CircleGeometry(2.2,64),new T.MeshBasicMaterial({map:sweepT,transparent:true,toneMapped:false,depthWrite:false,blending:T.AdditiveBlending,opacity:.5})));sweep.position.z=.02
const blips=[[-1.1,.9],[.9,1.2],[1.3,-.7],[-.7,-1.1],[.2,-.2],[-1.5,-.3]].map(([x,y],i)=>{const s=spr(radar,EL,.5,0);s.position.set(x,y,.08);s.userData={x,y,i};return s})
const pin=grp(radar,.8,.55,.06)
const pinCore=add(pin,new T.Mesh(new T.SphereGeometry(.09,16,16),glowM(AM)));
const pinRing=add(pin,new T.Mesh(new T.RingGeometry(.2,.24,48),addM(AM,.95)));
const pinCol=add(pin,new T.Mesh(new T.CylinderGeometry(.015,.015,1.5,8),addM(AM,.6)));pinCol.rotation.x=PI/2;pinCol.position.z=.75
const lock=add(pin,new T.Mesh(new T.RingGeometry(.42,.47,4),addM(RD,0)));lock.rotation.z=PI/4
/* ojo */
const eye=grp(A,0,1.15,.4)
const eyePts=(()=>{const p=[];for(let i=0;i<=48;i++){const a=i/48*PI*2,x=cos(a)*1.5;const y=Math.sign(sin(a))*Math.pow(abs(sin(a)),.9)*.62*(1-.15*abs(cos(a)));p.push(new T.Vector3(x,y,0))}return p.slice(0,48)})()
const eyeLine=add(eye,tube(eyePts,.03,glowM(EL),true,120))
const eyeFill=add(eye,new T.Mesh(new T.ShapeGeometry(new T.Shape(eyePts.map(p=>new T.Vector2(p.x,p.y)))),new T.MeshBasicMaterial({color:0x0a2c66,transparent:true,opacity:.75,toneMapped:false,depthWrite:false})));eyeFill.position.z=-.01
const iris=add(eye,new T.Mesh(new T.RingGeometry(.3,.46,48),glowM(EL)));
const iris2=add(eye,new T.Mesh(new T.RingGeometry(.15,.18,48),glowM(0xffffff)));
const pupil=add(eye,new T.Mesh(new T.CircleGeometry(.14,32),glowM(0x021030)));pupil.position.z=.01
const eyeGlow=spr(eye,EL,3.2,.3)
const eyeBeam=add(A,new T.Mesh(new T.CylinderGeometry(.01,.5,3.2,24,1,true),addM(EL,.0)))
function updA(t){
 const v=win(t,0,.5)*(1-win(t,D1+3.0,D1+3.55));A.visible=v>.002;A.scale.setScalar(Math.max(v,.0001)*(1+.12*win(t,D1+2.9,D1+3.5)))
 radar.scale.setScalar((.2+.8*win(t,0,.9))*.8);radar.rotation.z=t*.05
 sweep.rotation.z=-t*2.2
 const qp=1+.2*Math.sin(PI*clamp((t-5.9)/.6));eye.scale.set(.8*qp,Math.max(win(t,.15,.8)*(1-.9*(sin(t*3.4)>.985?1:0)),.02)*.8,1);eye.position.y=1.2+sin(t*1.5)*.05
 iris.position.x=iris2.position.x=pupil.position.x=sin(t*1.4)*.22*(1-win(t,2.2,2.5))+.0
 eyeGlow.material.opacity=.25+.1*sin(t*5)
 eyeBeam.material.opacity=.0
 const aim=win(t,1.9,2.4);
 pinRing.scale.setScalar(1+.5*sin(t*6)*.3+aim*.6)
 lock.material.opacity=aim*.95;lock.scale.setScalar(2.4-1.4*aim);lock.rotation.z=PI/4+(1-aim)*1.4
 pinCol.material.opacity=.25+.45*aim
acards.forEach(c=>{const u=win(t,c.t0-.05,c.t0+.6)*(1-win(t,D1+2.85,D1+3.45));c.g.visible=u>.002;c.g.scale.setScalar(Math.max(u,.0001));c.g.position.set(c.pos.x,c.pos.y+sin(t*1.5+c.i)*.05,c.pos.z);c.g.rotation.y=(c.pos.x>0?-.16:.16)+sin(t*.8+c.i)*.05})
 blips.forEach((b,i)=>{const ang=Math.atan2(b.userData.y,b.userData.x);let d=((-sweep.rotation.z+PI/2+1.2)-(PI/2-ang+PI/2));const ph=((t*2.2+ang-PI/2)%(PI*2)+PI*2)%(PI*2);b.material.opacity=win(t,.6,1)*(.2+.8*Math.pow(1-ph/(PI*2),3));b.scale.setScalar(.42)})
}
/* ============ ESCENA B · OSINT: globo, arcos y tarjetas de datos (2.9–11.7 s) ============ */
const B=grp(root,0,.05,0)
const globe=grp(B,0,0,0)
const GR=1.55
add(globe,new T.Mesh(new T.SphereGeometry(GR*.985,64,48),new T.MeshStandardMaterial({color:0x0a2f6e,emissive:0x0b4ab0,emissiveIntensity:.18,roughness:.35,metalness:.4,transparent:true,opacity:.8})))
const wire=add(globe,new T.LineSegments(new T.WireframeGeometry(new T.SphereGeometry(GR,28,20)),new T.LineBasicMaterial({color:0x5fd8ff,transparent:true,opacity:.2,toneMapped:false})))
const land=(()=>{const c=document.createElement('canvas');c.width=512;c.height=256;const x=c.getContext('2d');x.fillStyle='#000';x.fillRect(0,0,512,256);x.fillStyle='#fff'
 for(const [lo,la,rx,ry] of [[-100,46,30,17],[-98,24,14,9],[-62,-14,13,26],[-70,-40,5,12],[14,50,18,9],[22,6,20,27],[24,-24,11,10],[84,48,40,18],[78,22,8,10],[112,10,12,8],[134,-25,13,9],[-42,72,11,6],[48,28,12,9]]){x.beginPath();x.ellipse((lo+180)/360*512,(90-la)/180*256,rx/360*512,ry/180*256,0,0,7);x.fill()}
 return x.getImageData(0,0,512,256)})()
const dots=[];for(let la=-80;la<=80;la+=3.4){const step=3.4/Math.max(.25,cos(la*PI/180));for(let lo=-180;lo<180;lo+=step){const px=Math.floor((lo+180)/360*511),py=Math.floor((90-la)/180*255);if(land.data[(py*512+px)*4]>128){const ph=lo*PI/180,th=la*PI/180;dots.push(GR*cos(th)*sin(ph),GR*sin(th),GR*cos(th)*cos(ph))}}}
const dg=new T.BufferGeometry();dg.setAttribute('position',new T.Float32BufferAttribute(dots,3))
const dotM=new T.PointsMaterial({color:0xbff4ff,size:.15,map:soft,transparent:true,depthWrite:false,blending:T.AdditiveBlending,toneMapped:false,sizeAttenuation:true})
add(globe,new T.Points(dg,dotM))
const atm=spr(globe,0x39c0ff,5.4,.5)
const orb1=add(B,new T.Mesh(new T.TorusGeometry(2.15,.012,8,140),glowM(EL,.8)));orb1.rotation.x=1.2;orb1.rotation.y=.3
const orb2=add(B,new T.Mesh(new T.TorusGeometry(2.45,.008,8,140),glowM(0xffffff,.5)));orb2.rotation.x=1.9;orb2.rotation.y=-.5
const ll=(lat,lon)=>{const th=lat*PI/180,ph=lon*PI/180;return new T.Vector3(GR*cos(th)*sin(ph),GR*sin(th),GR*cos(th)*cos(ph))}
const arcs=[[[40,-74],[51,0]],[[51,0],[35,139]],[[-23,-46],[6,3]],[[19,-99],[-34,18]],[[28,77],[1,103]],[[40,-74],[-23,-46]]].map(([a,b],i)=>{const p=ll(...a),q=ll(...b);const m=p.clone().add(q).multiplyScalar(.5).normalize().multiplyScalar(GR*(1.55+i*.04));const cv=new T.QuadraticBezierCurve3(p,m,q);const mesh=add(globe,new T.Mesh(new T.TubeGeometry(cv,40,.011,5),glowM(i%2?EL:0xffffff,.9)));const dot=spr(globe,0xffffff,.28,1);return {cv,mesh,dot,i}})
const pins=[[40,-74],[51,0],[35,139],[-23,-46],[6,3],[19,-99],[-34,18],[28,77],[1,103]].map(([a,b])=>{const s=spr(globe,0xffffff,.22,.95);s.position.copy(ll(a,b).multiplyScalar(1.01));return s})
/* lupa (mira sin tocar) */
const lens=grp(B,1.0,.4,2.4);lens.userData.base=.78
add(lens,new T.Mesh(new T.TorusGeometry(.62,.055,16,64),metal))
add(lens,new T.Mesh(new T.CircleGeometry(.6,48),addM(EL,.1)))
const lh=add(lens,new T.Mesh(new T.CylinderGeometry(.06,.075,.8,16),metal));lh.position.set(.5,-.78,0);lh.rotation.z=.6
add(lens,new T.Mesh(new T.TorusGeometry(.62,.012,8,64),glowM(EL)))
/* tarjetas de datos */
const iconDraw={
 www:(c,x,y)=>{c.beginPath();c.arc(x,y,34,0,7);c.moveTo(x-34,y);c.lineTo(x+34,y);c.moveTo(x,y-34);c.bezierCurveTo(x+24,y-16,x+24,y+16,x,y+34);c.bezierCurveTo(x-24,y+16,x-24,y-16,x,y-34);c.stroke()},
 mail:(c,x,y)=>{rr(c,x-38,y-27,76,54,8);c.stroke();c.beginPath();c.moveTo(x-36,y-22);c.lineTo(x,y+6);c.lineTo(x+36,y-22);c.stroke()},
 cam:(c,x,y)=>{rr(c,x-38,y-22,58,44,8);c.stroke();c.beginPath();c.moveTo(x+20,y-8);c.lineTo(x+40,y-20);c.lineTo(x+40,y+20);c.lineTo(x+20,y+8);c.stroke();c.beginPath();c.arc(x-9,y,10,0,7);c.stroke()}}
const cardT=(icon,l1,l2,col)=>tex(640,236,(c,w,h)=>{c.fillStyle='rgba(6,30,76,.9)';rr(c,6,6,w-12,h-12,34);c.fill();const g=c.createLinearGradient(0,0,w,h);g.addColorStop(0,'rgba(120,225,255,.35)');g.addColorStop(1,'rgba(20,90,200,.05)');c.fillStyle=g;rr(c,6,6,w-12,h-12,34);c.fill()
 c.strokeStyle=col;c.lineWidth=5;rr(c,6,6,w-12,h-12,34);c.stroke();c.lineWidth=5;c.lineCap='round';c.lineJoin='round';c.strokeStyle=col;iconDraw[icon](c,96,h/2)
 c.fillStyle='#fff';c.textBaseline='middle';c.font='800 50px Montserrat, sans-serif';c.fillText(l1,168,h/2-26);c.fillStyle=col;c.font='700 32px Montserrat, sans-serif';c.fillText(l2,168,h/2+34)})
const cards=[['www','empresa.com','DOMINIO · DNS','#6fe6ff',[-.8,1.8,1.9],6.21],['mail','@empresa.com','CORREOS','#6fe6ff',[.85,.15,1.9],6.85],['cam','203.0.113.7','DISPOSITIVO EXPUESTO','#ffb02e',[-.8,-1.55,1.9],7.44]].map(([ic,a,b,col,pos,t0],i)=>{const g=grp(B,...pos);const m=add(g,new T.Mesh(new T.PlaneGeometry(1.5,1.5*236/640),new T.MeshBasicMaterial({map:cardT(ic,a,b,col),transparent:true,toneMapped:false,depthWrite:false})));
 const ln=new T.Mesh(new T.CylinderGeometry(.008,.008,1,6),addM(col==='#ffb02e'?AM:EL,.7));B.add(ln);return {g,m,ln,pos:new T.Vector3(...pos),t0,i}})
iconDraw.port=(c,x,y)=>{rr(c,x-38,y-26,76,52,8);c.stroke();for(let i=0;i<3;i++){c.beginPath();c.rect(x-24+i*20,y-10,12,20);c.stroke()}}
iconDraw.warn=(c,x,y)=>{c.beginPath();c.moveTo(x,y-34);c.lineTo(x+38,y+28);c.lineTo(x-38,y+28);c.closePath();c.stroke();c.beginPath();c.moveTo(x,y-10);c.lineTo(x,y+8);c.moveTo(x,y+18);c.lineTo(x,y+19);c.stroke()}
const acards=[['www','empresa.com','TUS DOMINIOS','#6fe6ff',[-.95,.55,1.9],3.05],['port','443 · 3389','PUERTOS ABIERTOS','#ffb02e',[.95,-.05,1.9],3.95],['warn','FALLA CRÍTICA','TUS FALLAS','#ff4a5a',[-.9,-.7,1.9],5.2]].map(([ic,a,b,col,pos,t0],i)=>{const g=grp(A,...pos);add(g,new T.Mesh(new T.PlaneGeometry(1.78,1.78*236/640),new T.MeshBasicMaterial({map:cardT(ic,a,b,col),transparent:true,toneMapped:false,depthWrite:false})));return {g,pos:new T.Vector3(...pos),t0,i}})
/* red de exposición (final de la escena) */
const web=add(B,new T.Mesh(new T.TorusGeometry(2.0,.01,8,100),glowM(EL,.0)));
function updB(t){
 const v=win(t,2.95,3.7)*(1-win(t,11.0,11.75));B.visible=v>.002;B.scale.setScalar(Math.max(v,.0001)*(1+.15*(1-win(t,2.95,3.7))))
 globe.rotation.y=t*.28-.6;wire.material.opacity=.18+.06*sin(t*2)
 orb1.rotation.z=t*.3;orb2.rotation.z=-t*.22
 arcs.forEach((a,i)=>{const u=win(t,3.5+i*.28,4.2+i*.28);a.mesh.visible=u>.01;a.mesh.scale.setScalar(.2+.8*u);a.mesh.material.opacity=.9*u;const p=((t*.45+i*.31)%1);a.dot.position.copy(a.cv.getPoint(p));a.dot.material.opacity=u;a.dot.scale.setScalar(.2+.12*sin(p*PI))})
 pins.forEach((p,i)=>{p.material.opacity=win(t,3.6+i*.12,4.1+i*.12)*(.6+.4*sin(t*4+i));p.scale.setScalar(.2+.06*sin(t*4+i))})
 /* lupa: aparece en «pasivo» y recorre el globo sin tocarlo */
 const lv=win(t,4.0,4.7)*(1-win(t,8.7,9.3));lens.visible=lv>.002;lens.scale.setScalar(Math.max(lv,.0001))
 lens.position.set(lerp(1.3,-.7,win(t,4.2,6.6))+(sin(t*.9)*.12),lerp(1.1,-.6,win(t,4.2,6.6))+sin(t*1.3)*.1,2.5);lens.rotation.z=-.2+sin(t*1.1)*.12
 cards.forEach(c=>{const u=win(t,c.t0-.1,c.t0+.8)*(1-win(t,10.95,11.6));c.g.visible=u>.002;const k=c.g.userData;const from=new T.Vector3(0,0,0);c.g.position.lerpVectors(from,c.pos,u);c.g.position.y+=sin(t*1.4+c.i)*.05;c.g.scale.setScalar(Math.max(u,.0001));c.g.rotation.y=(c.pos.x>0?-.18:.18)+sin(t*.9+c.i)*.06
  const a=c.g.position,b=new T.Vector3(c.pos.x*.55,c.pos.y*.55,.4).multiplyScalar(1);const d=a.clone().sub(b);c.ln.visible=u>.3;c.ln.position.copy(a.clone().add(b).multiplyScalar(.5));c.ln.scale.set(1,d.length(),1);c.ln.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),d.normalize());c.ln.material.opacity=.7*u})
 const wv=win(t,9.0,9.8)*(1-win(t,10.9,11.5));web.material.opacity=0;
 const pp=win(t,9.2,10.2);if(t>9.2&&t<10.4){shock.position.set(0,.3,.5);shock.rotation.set(0,0,0);shock.scale.setScalar(.6+pp*4.6);shock.material.opacity=.7*(1-pp)}
}
/* ============ ESCENA C · Nmap: topología de red + escaneo (11.4–19.9 s) ============ */
const C=grp(root,0,.3,0);C.rotation.x=.38;C.userData.base=1.12
const router=grp(C,0,0,0)
add(router,new T.Mesh(new T.CylinderGeometry(.5,.58,.22,40),body)).position.y=-.1
add(router,new T.Mesh(new T.TorusGeometry(.5,.025,8,60),glowM(EL))).rotation.x=PI/2
const rc=add(router,new T.Mesh(new T.SphereGeometry(.3,32,24,0,PI*2,0,PI/2),glass({color:0x6fe0ff,opacity:.85})));rc.position.y=0
for(const s of [-1,1]){const a=add(router,new T.Mesh(new T.CylinderGeometry(.022,.03,.7,8),metal));a.position.set(s*.32,.35,0);a.rotation.z=-s*.18}
const rs=spr(router,EL,2.0,.5)
function mkServer(){const g=grp();add(g,new T.Mesh(new T.BoxGeometry(.62,.95,.5),body));for(let i=0;i<4;i++){const s=add(g,new T.Mesh(new T.BoxGeometry(.5,.07,.02),glowM(i===1?CY:0x58b8ff)));s.position.set(0,.3-i*.2,.26);const d=add(g,new T.Mesh(new T.SphereGeometry(.02,8,8),glowM(0x7dff9a)));d.position.set(.2,.3-i*.2,.27)}return g}
function mkLaptop(){const g=grp();add(g,new T.Mesh(new T.BoxGeometry(.9,.05,.62),body)).position.y=-.1;const s=add(g,new T.Mesh(new T.BoxGeometry(.86,.56,.04),bodyD));s.position.set(0,.18,-.3);s.rotation.x=-.2;const sc=add(g,new T.Mesh(new T.PlaneGeometry(.76,.46),new T.MeshBasicMaterial({color:0x2c9bff,toneMapped:false})));sc.position.set(0,.18,-.275);sc.rotation.x=-.2;return g}
function mkDB(){const g=grp();for(let i=0;i<3;i++){const c=add(g,new T.Mesh(new T.CylinderGeometry(.42,.42,.22,40),body));c.position.y=-.3+i*.3;const r=add(g,new T.Mesh(new T.TorusGeometry(.42,.016,8,50),glowM(EL)));r.rotation.x=PI/2;r.position.y=-.3+i*.3+.11}return g}
function mkCam(){const g=grp();add(g,new T.Mesh(new T.CylinderGeometry(.2,.2,.7,24),body)).rotation.z=PI/2;const l=add(g,new T.Mesh(new T.CylinderGeometry(.14,.14,.08,24),glowM(EL)));l.rotation.z=PI/2;l.position.x=.38;const st=add(g,new T.Mesh(new T.CylinderGeometry(.04,.06,.4,8),metal));st.position.set(-.2,-.3,0);return g}
function mkIot(){const g=grp();add(g,new T.Mesh(new T.IcosahedronGeometry(.36,1),body));const r=add(g,new T.Mesh(new T.TorusGeometry(.5,.015,8,50),glowM(0xffffff,.8)));r.rotation.x=1.2;return g}
function mkPhone(){const g=grp();const b=add(g,new T.Mesh(new T.BoxGeometry(.38,.72,.05),body));const s=add(g,new T.Mesh(new T.PlaneGeometry(.32,.62),new T.MeshBasicMaterial({color:0x2c9bff,toneMapped:false})));s.position.z=.03;return g}
const nodeDefs=[[mkServer,[-1.55,.9,-.3],[22,80]],[mkLaptop,[1.5,.95,.1],[443]],[mkDB,[-1.6,-.55,.2],[3306,21]],[mkCam,[1.45,-.55,.3],[554,8080]],[mkIot,[.1,1.65,-.4],[23]],[mkPhone,[.15,-1.55,.4],[5060]]]
const portLab=n=>tex(160,80,(c,w,h)=>{c.fillStyle='rgba(6,30,76,.92)';rr(c,4,4,w-8,h-8,24);c.fill();const col=(n===3306||n===23||n===21)?'#ffb02e':'#6fe6ff';c.strokeStyle=col;c.lineWidth=4;rr(c,4,4,w-8,h-8,24);c.stroke();c.fillStyle=col;c.textAlign='center';c.textBaseline='middle';c.font='800 44px Montserrat, sans-serif';c.fillText(n,w/2,h/2+2)})
const nodes=nodeDefs.map(([mk,pos,ports],i)=>{const g=mk();g.position.set(...pos);C.add(g);const base=new T.Vector3(...pos)
 const lk=tube([new T.Vector3(0,-.05,0),new T.Vector3(pos[0]*.5,pos[1]*.5+.12,pos[2]*.5),new T.Vector3(...pos)],.012,glowM(EL,.8),false,24);C.add(lk)
 const pk=spr(C,0xffffff,.2,.9)
 const pl=ports.map((pn,k)=>{const a=k*2.2+i,r=.62;const pg=grp(C,pos[0]+cos(a)*r*.1,pos[1],pos[2]);const dot=add(pg,new T.Mesh(new T.SphereGeometry(.05,12,12),glowM((pn===3306||pn===23||pn===21)?AM:0x7dff9a)));const lab=lbl(pg,.34,.17,160,80,()=>{},{});lab.material.map=portLab(pn);lab.position.set(0,.0,0);
  const off=new T.Vector3(pos[0]>0?.62:-.62,(k?-.26:.26)+.12,.25);pg.userData={off,base,n:pn};return pg})
 return {g,lk,pk,pl,pos:base,i}})
const beamT=tex(256,256,(c,w,h)=>{const g=c.createLinearGradient(0,0,w,0);g.addColorStop(0,'rgba(61,224,255,0)');g.addColorStop(.92,'rgba(61,224,255,.5)');g.addColorStop(1,'rgba(220,250,255,.95)');c.fillStyle=g;c.fillRect(0,0,w,h);const v=c.createLinearGradient(0,0,0,h);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(.5,'rgba(0,0,0,1)');v.addColorStop(1,'rgba(0,0,0,0)');c.globalCompositeOperation='destination-in';c.fillStyle=v;c.fillRect(0,0,w,h)})
const beam=add(C,new T.Mesh(new T.PlaneGeometry(1.6,4.4),new T.MeshBasicMaterial({map:beamT,transparent:true,toneMapped:false,depthWrite:false,blending:T.AdditiveBlending,side:T.DoubleSide})));beam.rotation.y=PI/2;beam.rotation.z=0
const beamL=add(C,new T.Mesh(new T.BoxGeometry(.03,4.4,.03),glowM(0xffffff)))
const panelRows=[['22/tcp','SSH','ABIERTO','#6fe6ff'],['80/tcp','HTTP','ABIERTO','#6fe6ff'],['443/tcp','HTTPS','ABIERTO','#6fe6ff'],['SO','Linux 5.x','DETECTADO','#7dff9a']]
const panel=grp(root,0,-1.5,2.6);panel.userData.base=.88
const panelBg=add(panel,new T.Mesh(new T.PlaneGeometry(4.0,1.5),new T.MeshBasicMaterial({map:tex(900,300,(c,w,h)=>{c.fillStyle='rgba(6,30,76,.88)';rr(c,6,6,w-12,h-12,36);c.fill();c.strokeStyle='#4dc4d3';c.lineWidth=5;rr(c,6,6,w-12,h-12,36);c.stroke();c.fillStyle='#4dc4d3';c.fillRect(30,60,w-60,3)}),transparent:true,toneMapped:false,depthWrite:false})))
const rows=panelRows.map(([a,b,c2,col],i)=>{const m=lbl(panel,3.6,.28,900,70,(c,w,h)=>{c.textBaseline='middle';c.font='800 38px Montserrat, sans-serif';c.fillStyle='#fff';c.fillText(a,10,h/2);c.fillStyle=col;c.fillText(b,300,h/2);c.textAlign='right';c.fillText(c2,w-10,h/2)});m.position.set(0,.37-i*.31,.01);return m})
function updC(t){
 const v=win(t,11.4,12.1)*(1-win(t,19.3,19.95));C.visible=v>.002;C.scale.setScalar(Math.max(v,.0001)*1.12*(1+.15*(1-win(t,11.4,12.1))));C.rotation.y=-.55+t*.07+sin(t*.4)*.12
 router.children[2].position.y=sin(t*2)*.02
 nodes.forEach((n,i)=>{const u=win(t,11.7+i*.16,12.5+i*.16);n.g.visible=u>.002;n.g.scale.setScalar(Math.max(u,.0001));n.g.position.y=n.pos.y+sin(t*1.2+i)*.05;n.g.rotation.y=sin(t*.7+i)*.4
  n.lk.visible=u>.3;n.lk.material.opacity=.8*u
  const p=((t*.5+i*.19)%1);n.pk.position.set(n.pos.x*p,(n.pos.y*.5+.1)*sin(p*PI)+n.pos.y*p*.5,n.pos.z*p);n.pk.material.opacity=u;n.pk.scale.setScalar(.16+.08*sin(p*PI))
  const hit=t>13.4+.0&&beam.position.x>n.pos.x-.05||t>15.9
  n.pl.forEach((pg,k)=>{const reveal=t>14.0+i*.32+k*.1?win(t,14.0+i*.32+k*.1,14.5+i*.32+k*.1):0;const out=1-win(t,19.0,19.5);const s=reveal*out;pg.visible=s>.002;pg.scale.setScalar(Math.max(s,.0001));pg.position.copy(n.g.position).add(pg.userData.off.clone().multiplyScalar(1));const dp=pg.children[0];dp.scale.setScalar(1+.35*sin(t*6+i+k))})
 })
 const bu=win(t,13.3,16.4);beam.visible=beamL.visible=t>13.25&&t<16.6;const bx=lerp(-2.7,2.7,bu);beam.position.x=bx;beamL.position.x=bx+.8;beam.material.opacity=1
 const pv=win(t,15.4,16.0)*(1-win(t,19.0,19.6));panel.visible=pv>.002;panel.scale.setScalar(Math.max(pv,.0001)*.88)
 rows.forEach((r,i)=>{const when=[15.52,16.53,17.1,17.4][i];const u=win(t,when,when+.45);r.visible=u>.01;r.material.opacity=u;r.position.x=(1-u)*-.3})
 nodes.forEach((n)=>{const f=clamp(1-abs(beam.position.x-n.pos.x)/.9)*(t>13.3&&t<16.6?1:0);n.g.traverse(o=>{if(o.material&&o.material.emissive&&!o.material.transmission){}});n.g.scale.multiplyScalar(1+.12*f)})
}
/* ============ ESCENA D · Nessus: escáner, riesgo y escudo (19.5–26.7 s) ============ */
const D=grp(root,0,.55,0)
const tower=grp(D,0,-.2,0)
add(tower,new T.Mesh(new T.BoxGeometry(1.25,2.7,1.0),body))
for(let i=0;i<7;i++){const s=add(tower,new T.Mesh(new T.BoxGeometry(1.05,.12,.02),glowM(i%3===1?CY:0x58b8ff)));s.position.set(0,1.05-i*.36,.52);const d=add(tower,new T.Mesh(new T.SphereGeometry(.03,8,8),glowM(0x7dff9a)));d.position.set(.46,1.05-i*.36,.53)}
const trim=add(tower,new T.Mesh(new T.BoxGeometry(1.31,.06,1.06),glowM(EL)));trim.position.y=1.38
const scn=grp(D,0,0,0)
const scanRing=add(scn,new T.Mesh(new T.TorusGeometry(1.15,.05,14,96),glowM(0xffffff)));scanRing.rotation.x=PI/2
const scanDisc=add(scn,new T.Mesh(new T.CircleGeometry(1.15,64),addM(EL,.2)));scanDisc.rotation.x=PI/2
const scanG=add(scn,new T.Mesh(new T.CylinderGeometry(1.15,1.15,.9,64,1,true),addM(EL,.05)));scanG.position.y=-.45
const sGlow=spr(scn,EL,3.4,.4)
const warnT=(col,txt)=>tex(256,256,(c,w,h)=>{c.translate(128,128);c.fillStyle=col;c.beginPath();c.moveTo(0,-100);c.lineTo(92,70);c.lineTo(-92,70);c.closePath();c.lineJoin='round';c.lineWidth=22;c.strokeStyle=col;c.stroke();c.fill();c.fillStyle='#071c47';c.font='900 120px Montserrat, sans-serif';c.textAlign='center';c.textBaseline='middle';c.fillText(txt,0,18)})
const okT=tex(256,256,(c,w,h)=>{c.translate(128,128);c.fillStyle='#4dc4d3';c.beginPath();c.arc(0,0,92,0,7);c.fill();c.strokeStyle='#071c47';c.lineWidth=24;c.lineCap='round';c.lineJoin='round';c.beginPath();c.moveTo(-44,2);c.lineTo(-10,38);c.lineTo(48,-34);c.stroke()})
const wm=[[-.8,1.0,.7,RD,0],[.82,.15,.7,AM,1],[-.7,-.6,.7,AM,1],[.75,-1.0,.7,RD,0],[.05,1.2,.7,0xffd24a,1]].map(([x,y,z,col,mid],i)=>{const g=grp(D,x*1.35,y*1.0+.2,z+.35);const c='#'+new T.Color(col).getHexString();const mk=(map)=>{const m=add(g,new T.Mesh(new T.PlaneGeometry(.56,.56),new T.MeshBasicMaterial({map,transparent:true,toneMapped:false,depthWrite:false})));return m}
 const w=mk(warnT(c,'!'));const ok=mk(okT);ok.visible=false;const ring=add(g,new T.Mesh(new T.RingGeometry(.34,.37,40),addM(col,.8)));return {g,w,ok,ring,col,i,y:g.position.y,x:g.position.x}})
const gaugeT=tex(1024,560,(c,w,h)=>{c.translate(512,500);c.fillStyle='rgba(6,30,76,.85)';c.beginPath();c.arc(0,0,470,PI,0);c.lineTo(400,0);c.arc(0,0,400,0,PI,true);c.closePath();c.fillStyle='rgba(6,30,76,.0)';
 const seg=(a0,a1,col)=>{c.strokeStyle=col;c.lineWidth=64;c.lineCap='butt';c.beginPath();c.arc(0,0,400,a0,a1);c.stroke()}
 seg(PI+.03,PI*1.33,'#4dc4d3');seg(PI*1.34,PI*1.66,'#ffb02e');seg(PI*1.67,PI*2-.03,'#ff4a5a')
 c.strokeStyle='rgba(255,255,255,.85)';c.lineWidth=5;c.lineCap='round';for(let i=0;i<=20;i++){const a=PI+i/20*PI;c.beginPath();c.moveTo(cos(a)*455,sin(a)*455);c.lineTo(cos(a)*(i%5?440:420),sin(a)*(i%5?440:420));c.stroke()}
 c.strokeStyle='rgba(120,230,255,.9)';c.lineWidth=6;c.beginPath();c.arc(0,0,480,PI,0);c.stroke()})
const gauge=grp(D,0,2.2,.8);gauge.userData.base=.9
add(gauge,new T.Mesh(new T.PlaneGeometry(2.9,1.58),new T.MeshBasicMaterial({map:gaugeT,transparent:true,toneMapped:false,depthWrite:false}))).position.y=.0
const needle=grp(gauge,0,-.7,.02)
const nd=add(needle,new T.Mesh(new T.ConeGeometry(.06,1.05,3),glowM(0xffffff)));nd.position.y=.52
add(needle,new T.Mesh(new T.SphereGeometry(.12,20,20),metal))
const bars=[['CRÍTICO','9.8','#ff4a5a',RD],['MEDIO','5.3','#ffb02e',AM],['BAJO','2.1','#4dc4d3',CY]].map(([a,b,col,hex],i)=>{const mk=(ok)=>tex(900,150,(c,w,h)=>{c.fillStyle='rgba(6,30,76,.9)';rr(c,5,5,w-10,h-10,40);c.fill();const cc=ok?'#4dc4d3':col;c.strokeStyle=cc;c.lineWidth=6;rr(c,5,5,w-10,h-10,40);c.stroke();c.fillStyle=cc;rr(c,34,38,150,74,26);c.fill();c.fillStyle='#071c47';c.font='900 40px Montserrat, sans-serif';c.textAlign='center';c.textBaseline='middle';c.fillText(ok?'OK':b,109,76);c.textAlign='left';c.fillStyle='#fff';c.font='800 46px Montserrat, sans-serif';c.fillText(ok?'CORREGIDO':a,214,76)})
 const g=grp(D,0,0,1);const m=add(g,new T.Mesh(new T.PlaneGeometry(2.7,.45),new T.MeshBasicMaterial({map:mk(false),transparent:true,toneMapped:false,depthWrite:false})));const m2=add(g,new T.Mesh(new T.PlaneGeometry(2.7,.45),new T.MeshBasicMaterial({map:mk(true),transparent:true,opacity:0,toneMapped:false,depthWrite:false})));m2.position.z=.002;return {g,m,m2,i}})
/* escudo de cristal */
const shieldShape=(()=>{const s=new T.Shape;s.moveTo(0,1);s.bezierCurveTo(.5,.92,.9,.82,1.0,.72);s.bezierCurveTo(1.0,-.1,.7,-.75,0,-1.1);s.bezierCurveTo(-.7,-.75,-1.0,-.1,-1.0,.72);s.bezierCurveTo(-.9,.82,-.5,.92,0,1);return s})()
const shield=grp(D,0,3,1.2)
const shG=add(shield,new T.Mesh(new T.ExtrudeGeometry(shieldShape,{depth:.12,bevelEnabled:true,bevelSize:.05,bevelThickness:.05,bevelSegments:5,curveSegments:24}),glass({color:0x6fe0ff,opacity:.85,emissiveIntensity:.6})));shG.position.z=-.06
const shE=add(shield,new T.LineSegments(new T.EdgesGeometry(new T.ShapeGeometry(shieldShape),10),new T.LineBasicMaterial({color:0xffffff,toneMapped:false})));shE.position.z=.12
const shChk=add(shield,new T.Mesh(new T.PlaneGeometry(.9,.9),new T.MeshBasicMaterial({map:okT,transparent:true,toneMapped:false,depthWrite:false})));shChk.position.z=.2
shield.userData.base=.78
const sealRing=new T.Mesh(new T.RingGeometry(.97,1,96),addM(0x8fe8ff,0));D.add(sealRing)
function updD(t){
 const v=win(t,19.5,20.2)*(1-win(t,26.0,26.75));D.visible=v>.002;D.scale.setScalar(Math.max(v,.0001)*(1+.15*(1-win(t,19.5,20.2))));D.rotation.y=sin(t*.45)*.22
 tower.userData.base=.9;vis(tower,t,19.6,.8,26.0,.6);tower.position.y=.2+sin(t*1.1)*.03
 const su=win(t,19.7,20.2)*(1-win(t,22.4,22.9));scn.visible=su>.002;const sy=1.6*sin(clamp((t-19.9)/2.5)*PI*2*.9+.4);scn.position.y=sy+.2;scn.scale.setScalar(Math.max(su,.0001))
 scanRing.rotation.z=t*3;sGlow.material.opacity=.35+.1*sin(t*8)
 wm.forEach((w,i)=>{const when=[21.15,21.45,21.7,21.95,22.2][i];let u=win(t,when,when+.5);const fixed=win(t,25.5+i*.12,25.9+i*.12);w.g.visible=u>.002&&true;w.g.scale.setScalar(Math.max(u,.0001)*(1+.12*sin(t*5+i)*(1-fixed)));w.w.visible=fixed<.5;w.ok.visible=fixed>=.5;w.ring.material.color.setHex(fixed>.5?CY:w.col);w.ring.scale.setScalar(1+.35*sin(t*5+i)*(1-fixed)+fixed*.4*(1-win(t,26.0,26.4)));w.g.position.z=1.0+.2*i%1+.0;w.g.rotation.y=-sin(t*.45)*.22})
 const gu=win(t,22.55,23.2)*(1-win(t,25.6,26.2));gauge.visible=gu>.002;gauge.scale.setScalar(Math.max(gu,.0001)*.9);gauge.position.y=2.2+sin(t*1.3)*.04
 const na=lerp(1.35,-1.45,win(t,22.85,23.5))+.05*sin(t*14)*win(t,23.5,24)*(1-win(t,24.3,24.5));needle.rotation.z=na*(t>24.4?1:1)
 bars.forEach((b,i)=>{const u=win(t,23.65+i*.18,24.3+i*.18)*(1-win(t,25.9,26.4));const order=[0,1,2];const y0=[-1.9,-1.5,-1.7][i];const sorted=win(t,23.9,24.8);b.g.visible=u>.002;b.g.scale.setScalar(Math.max(u,.0001));b.g.position.y=lerp(y0,-1.45-i*.44,sorted);b.g.position.x=(1-u)*1.2
  const fx=win(t,25.55+i*.18,25.95+i*.18);b.m.material.opacity=1-fx;b.m2.material.opacity=fx})
 const sh=win(t,24.3,25.3);const sv=vis(shield,t,24.3,.5,26.0,.6);shield.position.y=lerp(3.1,.6,sh)+sin(t*2)*.04*(1-sh);shield.position.z=lerp(1.6,1.7,sh);shield.rotation.y=sin(t*1.3)*.25*(1-sh);shield.scale.multiplyScalar(lerp(.7,1,sh)*.8)
 shChk.visible=t>25.45;shChk.scale.setScalar(.6+.4*win(t,25.45,25.8))
 const sp=clamp((t-25.42)/.9);sealRing.position.set(0,.6,.9);sealRing.scale.setScalar(.4+sp*6);sealRing.material.opacity=sp>0&&sp<1?.9*(1-sp):0;sealRing.visible=true
}
/* ============ ESCENA E · cierre: tres pilares (26.4–30 s) ============ */
const E=grp(root,0,.25,0)
const medalT=(kind,name)=>tex(512,640,(c,w,h)=>{c.translate(256,260);const g=c.createRadialGradient(0,0,10,0,0,230);g.addColorStop(0,'rgba(28,120,220,.55)');g.addColorStop(1,'rgba(6,30,76,.92)');c.fillStyle=g;c.beginPath();c.arc(0,0,230,0,7);c.fill();c.strokeStyle='#6fe6ff';c.lineWidth=8;c.stroke();c.lineWidth=5;c.lineCap='round';c.lineJoin='round'
 if(kind==='osint'){c.beginPath();c.arc(-12,-12,82,0,7);c.stroke();c.beginPath();c.moveTo(-94,-12);c.lineTo(70,-12);c.moveTo(-12,-94);c.bezierCurveTo(30,-50,30,26,-12,70);c.bezierCurveTo(-54,26,-54,-50,-12,-94);c.stroke();c.lineWidth=14;c.beginPath();c.moveTo(48,48);c.lineTo(112,112);c.stroke()}
 if(kind==='nmap'){const P=[[0,-86],[-92,40],[92,40],[0,6]];c.beginPath();P.slice(0,3).forEach(([x,y],i)=>{c.moveTo(0,6);c.lineTo(x,y)});c.stroke();P.forEach(([x,y],i)=>{c.fillStyle=i===3?'#fff':'#6fe6ff';c.beginPath();c.arc(x,y,i===3?20:26,0,7);c.fill()})}
 if(kind==='nessus'){c.beginPath();c.moveTo(0,-98);c.bezierCurveTo(40,-90,74,-80,86,-66);c.bezierCurveTo(86,10,60,66,0,98);c.bezierCurveTo(-60,66,-86,10,-86,-66);c.bezierCurveTo(-74,-80,-40,-90,0,-98);c.stroke();c.lineWidth=14;c.beginPath();c.moveTo(-36,2);c.lineTo(-8,32);c.lineTo(40,-28);c.stroke()}
 c.setTransform(1,0,0,1,0,0);c.fillStyle='#fff';c.font='900 78px Montserrat, sans-serif';c.textAlign='center';c.textBaseline='middle';c.fillText(name,256,598)})
const meds=[['osint','OSINT'],['nmap','NMAP'],['nessus','NESSUS']].map(([k,n],i)=>{const g=grp(E);const disc=add(g,new T.Mesh(new T.CylinderGeometry(1.0,1.0,.14,72),new T.MeshPhysicalMaterial({color:0x1b4f9e,metalness:.9,roughness:.18,clearcoat:1,envMapIntensity:1.2})));disc.rotation.x=PI/2
 const rimm=add(g,new T.Mesh(new T.TorusGeometry(1.0,.04,12,96),glowM(EL)));
 const face=add(g,new T.Mesh(new T.PlaneGeometry(2.0,2.5),new T.MeshBasicMaterial({map:medalT(k,n),transparent:true,toneMapped:false,depthWrite:false})));face.position.set(0,-.25,.09);face.scale.setScalar(.9)
 g.userData={i};return g})
const eS=grp(E,0,.25,.5);eS.userData.base=.5
add(eS,new T.Mesh(new T.ExtrudeGeometry(shieldShape,{depth:.12,bevelEnabled:true,bevelSize:.05,bevelThickness:.05,bevelSegments:5,curveSegments:24}),glass({color:0x6fe0ff,opacity:.85,emissiveIntensity:.7}))).position.z=-.06
add(eS,new T.LineSegments(new T.EdgesGeometry(new T.ShapeGeometry(shieldShape),10),new T.LineBasicMaterial({color:0xffffff,toneMapped:false}))).position.z=.12
add(eS,new T.Mesh(new T.PlaneGeometry(.9,.9),new T.MeshBasicMaterial({map:okT,transparent:true,toneMapped:false,depthWrite:false}))).position.z=.2
const link=add(E,new T.Mesh(new T.TorusGeometry(1.0,.012,8,120),glowM(0xffffff,.7)))
const eGlow=spr(E,0x39b8ff,6.2,0)
function updE(t){
 const v=win(t,26.4,27.2);E.visible=v>.002;E.scale.setScalar(Math.max(v,.0001));
 const form=win(t,26.45,27.35)
 meds.forEach((g,i)=>{const a0=i/3*PI*2+t*(1.6*(1-form)+.0),r0=1.8;const tri=[[0,1.75],[-1.2,-.5],[1.2,-.5]][i];const px=lerp(cos(a0)*r0,tri[0],form),py=lerp(sin(a0)*r0*.7,tri[1],form),pz=lerp(sin(a0)*1.5,0,form);g.position.set(px,py+sin(t*1.3+i)*.05*form,pz);g.rotation.y=lerp(a0*.4,sin(t*.8+i)*.12,form);g.scale.setScalar(lerp(.35,.7,form)*(1+.05*sin(t*2+i)*form))})
 vis(eS,t,27.95,.8);eS.rotation.y=sin(t*1.4)*.25;eS.position.y=.25+sin(t*1.6)*.05
 link.visible=form>.2;link.scale.setScalar(lerp(.2,1.45,form));link.position.y=.25;link.rotation.z=t*.4;link.material.opacity=.7*form
 eGlow.material.opacity=0
}

/* ---------- ambiente y cámara ---------- */
function ambient(t){
 hud.forEach((m,i)=>{m.rotation.z=t*m.userData.sp*(i%2?-1:1)})
 floor.material.map.offset.y=(t*.03)%1;floor.material.opacity=.38*(1-.5*win(t,26.4,27.5))
 motes.forEach(m=>{const d=m.userData;m.position.set(d.x+sin(t*.4+d.i)*.2,((d.y+t*.35)%10)-5,d.z);m.material.opacity=.2+.4*abs(sin(t*.8+d.i))})
 bokeh.forEach(b=>{const d=b.userData;b.position.set(d.x+sin(t*.2+d.i)*.4,d.y+cos(t*.15+d.i)*.4,d.z)})
 halo.material.opacity=.38
 /* destello y onda en cada cambio de escena */
 const fl=Math.max(...[2.95,11.4,19.5,26.4].map(a=>Math.sin(clamp((t-a+.15)/.9)*PI)*(t>a-.15&&t<a+.75?1:0)))
 flash.material.opacity=.45*fl;flash.scale.setScalar(6+fl*5)
}
function camera(t0){const t=t0<2.95?t0:(t0<D1+2.95?2.95:t0-D1);
 const z=kf(t,[[0,13.6],[2.9,12.4],[3.8,12.9],[11.2,12.6],[12.2,12.2],[19.6,12.6],[20.4,12.4],[26.2,12.2],[30,13.2]])
 const ox=sin(t*.38)*.55+kf(t,[[0,.4],[3,-.3],[11.5,.5],[19.5,-.4],[26.4,.0]]),oy=kf(t,[[0,.9],[2.9,.3],[3.6,.55],[11.4,.35],[12,1.1],[19.6,.9],[20.2,.3],[26.4,.2],[30,.0]])
 cam.position.set(ox,oy,z);cam.position.x+=t0>2.95&&t0<D1+2.95?sin(t0*.6)*.12:0;cam.lookAt(0,.2+kf(t,[[0,.1],[12,-.1],[20,.0]]),0)
}
const AN=[[0, 0], [0.429, 0.352], [0.571, 0.467], [0.786, 0.62], [0.929, 0.711], [1.214, 1.014], [1.357, 1.101], [1.5, 1.254], [1.929, 2.019], [2.5, 2.26], [2.643, 2.347], [3.429, 2.951], [3.714, 3.041], [4.429, 3.795], [4.643, 3.937], [5.0, 4.33], [5.643, 4.91], [5.857, 5.074], [6.143, 5.323], [6.857, 5.918], [7.143, 5.975], [7.429, 6.26], [8.0, 6.721], [8.286, 6.919], [8.571, 7.247], [9.571, 7.943], [10.357, 8.894], [11.054, 9.534], [11.482, 10.08], [12.125, 10.725], [12.554, 11.173], [12.768, 11.315], [13.411, 11.927], [14.339, 12.766], [14.625, 13.009], [14.839, 13.146], [15.268, 13.624], [16.125, 14.345], [16.411, 14.472], [16.839, 14.843], [17.625, 15.294], [18.268, 15.936], [19.411, 16.532], [19.768, 17.33], [20.625, 17.86], [21.125, 18.428], [21.268, 18.581], [21.482, 18.811], [21.696, 18.896], [22.125, 19.39], [22.554, 19.739], [23.174, 20.404], [23.817, 20.975], [24.031, 21.116], [24.46, 21.506], [25.531, 22.376], [25.817, 22.468], [26.031, 22.544], [26.103, 22.698], [26.888, 23.411], [27.103, 23.44], [27.246, 23.535], [27.817, 24.007], [28.96, 25.025], [29.317, 25.409], [30.388, 26.486], [30.746, 26.705], [30.888, 26.795], [31.388, 27.437], [31.674, 27.579], [32.246, 28.109], [32.531, 28.3], [32.96, 28.699], [33.674, 29.298], [33.888, 29.383], [34.174, 29.563], [34.799, 30.293], [35.085, 30.35], [35.299, 30.616], [35.585, 30.951], [35.799, 31.104], [36.085, 31.35], [36.513, 31.858], [37.156, 32.317], [37.371, 32.47], [37.871, 32.933], [38.299, 33.465], [38.513, 33.596]];const SL=0.918032786885246
const mapT=t=>{if(t<=0)return t;for(let i=1;i<AN.length;i++)if(t<=AN[i][0]){const [a0,b0]=AN[i-1],[a1,b1]=AN[i];return b0+(t-a0)*(b1-b0)/(a1-a0)}const L=AN[AN.length-1];return L[1]+(t-L[0])*SL}
window.drawSet=t4=>{const t=mapT(t4);
 const tt=t-D1;ambient(t<2.95?t:tt);updA(t);updB(tt);updC(tt);updD(tt);updE(tt);camera(t)
 const fin=win(t,29.4,30);bloom.strength=.38+.06*sin(t*.7)
 composer.render()
 return R.domElement.toDataURL('image/jpeg',.94).split(',')[1]
}
