// Mundo de tierra: mina en miniatura con bancos en espiral, maquinaria y la partícula de oro (todo en una sola escena continua).
import {THREE,C,clay,mano,M,G,rnd,semilla,ruido,cl,lerp,ss,SC} from './engine.js'
import {camion,excavadora,perforadora,RB} from './mundo.js'
import {mergeGeometries} from 'three/examples/jsm/utils/BufferGeometryUtils.js'
import {metal} from './digital.js'
export const NB=8,HB=.92,RAX=13.5,RAZ=17
const fb=(x,z)=>ruido(x,1.7,z)*.6+ruido(x*2.1,5.2,z*2.1)*.3+ruido(x*4.3,9.1,z*4.3)*.15
// profundidad en bancos (0 arriba, NB en el fondo); dos lóbulos como un tajo real
function prof(x,z){const wx=x+1.9*fb(x*.13,z*.13),wz=z+1.9*fb(x*.13+20,z*.13)
  const r1=Math.hypot(wx/RAX,wz/RAZ),r2=Math.hypot((wx-7.5)/8.2,(wz-8)/8.2)
  const a=(1-r1)*11.2,b=(1-r2)*6.2+.4;const k=.9,h=cl(.5+.5*(a-b)/k);return lerp(b,a,h)+k*h*(1-h)}
export function altura(x,z,det=1){
  const q0=prof(x,z),th=Math.atan2(x,z)/6.28318;let y=0,cara=0
  if(q0>-.6){const w=ss(-.2,1,q0)*(1-ss(NB-1.3,NB-.2,q0)),q=cl(q0+th*w,0,NB-.02),f=Math.floor(q),u=q-f,s=ss(.62,.98,u);cara=u>.6&&q0<NB-.05?Math.sin(Math.PI*cl((u-.6)/.4)):0
    y=-(f+s-th*w*1)*HB}
  const lej=ss(17,42,Math.hypot(x,z*.85));y+=lej*(2.2+3.6*Math.max(0,fb(x*.06+3,z*.06)+.25))*(1+0)
  if(lej>.02){const p=.8,q=y/p,f=Math.floor(q);y=lerp(y,(f+ss(.55,1,q-f))*p,.65*lej)}
  if(det)y+=.10*fb(x*.8,z*.8)+(.035+.10*cara)*ruido(x*3.1,y*2,z*3.1)
  return[y,cara]}
export const PO=[-15.6,0,13.2] // donde está la partícula de oro
export function terreno(esc){
  const nx=520,nz=700,Lx=104,Lz=140,P=new Float32Array((nx+1)*(nz+1)*3),K=new Float32Array(P.length),I=new Uint32Array(nx*nz*6)
  // malla más fina cerca del tajo
  const map=(u,L)=>{const s=u*2-1;return Math.sign(s)*(.42*Math.abs(s)+.58*Math.abs(s)**3)*L/2}
  const c1=new THREE.Color(0x9c7a55),c2=new THREE.Color(0x3e2a1b),c3=new THREE.Color(0x6f4a2e),c4=new THREE.Color(0xbd9b72),k=new THREE.Color()
  let q=0;for(let j=0;j<=nz;j++)for(let i=0;i<=nx;i++){const x=map(i/nx,Lx),z=map(j/nz,Lz),[y,c]=altura(x,z);P[q]=x;P[q+1]=y;P[q+2]=z
    const e=.5+.5*fb(x*.5,z*.5),es=.5+.5*Math.sin(y*2.4+fb(x*.1,z*.1)*5);k.copy(c1).lerp(c4,e*.6);k.lerp(c2,cl(c*1.25)*(.70+.3*es));k.lerp(c3,.35*es*(1-c));K[q]=k.r;K[q+1]=k.g;K[q+2]=k.b;q+=3}
  q=0;for(let j=0;j<nz;j++)for(let i=0;i<nx;i++){const a=j*(nx+1)+i,b=a+nx+1;I[q++]=a;I[q++]=b;I[q++]=a+1;I[q++]=a+1;I[q++]=b;I[q++]=b+1}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(P,3));g.setAttribute('color',new THREE.BufferAttribute(K,3));g.setIndex(new THREE.BufferAttribute(I,1));g.computeVertexNormals()
  const t=M(g,clay(0xffffff,{vc:true,bump:1.5,rough:.95}),0,0,0,esc)
  // rocas al pie de los bancos y sueltas
  semilla(21);const rg=mano(new THREE.IcosahedronGeometry(1,2),.24,1.3);rg.computeVertexNormals();const N=2600,im=new THREE.InstancedMesh(rg,clay(0xffffff,{bump:1.5,rough:.95}),N),m4=new THREE.Matrix4(),qa=new THREE.Quaternion(),eu=new THREE.Euler()
  let n=0;for(let g2=0;g2<60000&&n<N;g2++){const x=(rnd()-.5)*50,z=(rnd()-.5)*56,q0=prof(x,z),[y,c]=altura(x,z,0),bor=c>.05&&c<.5;if(!bor&&rnd()>.03)continue;if(Math.hypot(x-PO[0],z-PO[2])<1.6)continue
    const s=.035+rnd()**4*(bor?.24:.16);eu.set(rnd()*6,rnd()*6,rnd()*6);m4.compose(new THREE.Vector3(x,altura(x,z)[0]+s*.3,z),qa.setFromEuler(eu),new THREE.Vector3(s*1.2,s*.85,s));im.setMatrixAt(n,m4);k.copy(c2).lerp(rnd()<.5?c1:c3,rnd());im.setColorAt(n++,k)}
  im.count=n;im.frustumCulled=false;im.castShadow=im.receiveShadow=true;esc.add(im);return{t,im}}
// hornea un grupo de piezas en una sola malla con color por vértice (así caben muchas máquinas)
export function hornea(g){g.updateMatrixWorld(true);const L=[];g.traverse(o=>{if(!o.isMesh)return;let e=o.geometry.clone();for(const a of Object.keys(e.attributes))if(!['position','normal'].includes(a))e.deleteAttribute(a);if(e.index)e=e.toNonIndexed();e.applyMatrix4(o.matrixWorld)
    const n=e.attributes.position.count,c=new Float32Array(n*3),k=o.material.color;for(let i=0;i<n;i++){c[i*3]=k.r;c[i*3+1]=k.g;c[i*3+2]=k.b}e.setAttribute('color',new THREE.BufferAttribute(c,3));L.push(e)})
  return mergeGeometries(L)}
export function maquinas(esc){
  const mt=clay(0xffffff,{vc:true,bump:.7,rough:.62}),g0=G();const cam=hornea(camion(g0)),g1=G(),ex=excavadora(g1);const poses=[-1.75,-1.45,-1.2].map((a,i)=>{ex.userData.a.rotation.z=a;ex.userData.a.parent.rotation.z=.75-i*.12;return hornea(ex)}),g2=G(),pe=hornea(perforadora(g2))
  const V=[],E=[]
  // camiones que suben y bajan por la rampa en espiral: se busca el punto del banco para cada ángulo
  const punto=(b,th)=>{let a=0,c=26;const s=Math.sin(th*6.28318),k=Math.cos(th*6.28318);const f=r=>{const x=s*r,z=k*r,q0=prof(x,z),w=ss(-.2,1,q0)*(1-ss(NB-1.3,NB-.2,q0));return q0+th*w};for(let i=0;i<26;i++){const m=(a+c)/2;f(m)>b+.30?a=m:c=m}return[s*a,k*a]}
  semilla(8);for(let i=0;i<17;i++){const b=[0,1,2,3,4,5,6,2,3,1,4,0,5,1,2,3,0][i],o=M(cam,mt,0,0,0,esc);o.scale.setScalar(.40);V.push({o,b,th:-.46+((i*.618)%1)*.92,v:(i%2?1:-1)*.0045})}
  for(const[x,z,r,s]of[[2,2,.4,.62],[-3.2,-3,2.4,.62],[6.8,8.6,3.6,.6],[-7.5,6,1,.58],[8.8,-5,4,.58],[-1,9.5,5.2,.58],[-13.9,12.2,.9,.62],[1.5,-6.8,2,.55]]){const o=M(poses[0],mt,x,altura(x,z)[0],z,esc);o.rotation.y=r;o.scale.setScalar(s);E.push({o,r})}
  for(const[x,z]of[[4.2,-1.5],[-5.8,1.8],[5.4,11.2]]){const o=M(pe,mt,x,altura(x,z)[0],z,esc);o.scale.setScalar(.5);o.rotation.y=x}
  // campamento y postes con luz cálida
  const ca=clay(0xd8c3a0),te=clay(0x8a5230);for(const[x,z,r]of[[17.5,-9,-.5],[19,-6.8,-.4],[18.6,-11.6,-.6]]){const h=G(esc,x,altura(x,z)[0],z);h.rotation.y=r;M(RB(2.0,.9,1.3,.08),ca,0,.45,0,h);const p=M(new THREE.CylinderGeometry(.95,.95,2.1,3),te,0,1.05,0,h);p.rotation.set(0,0,Math.PI/2);p.scale.set(.42,1,.85)}
  const lu=new THREE.MeshBasicMaterial({color:new THREE.Color(1,.62,.25).multiplyScalar(2.3)}),pg=new THREE.CylinderGeometry(.018,.024,.7,6),pm=clay(0x3a2a1e),bg=new THREE.SphereGeometry(.055,10,8);const luces=G(esc)
  for(let b=0;b<6;b++)for(let i=0;i<9;i++){const th=-.48+(i+.5*(b%2))/9*.96;const[x,z]=punto(b-.12,th),y=altura(x,z)[0];M(pg,pm,x,y+.33,z,luces);const s=M(bg,lu,x,y+.70,z,luces);s.castShadow=s.receiveShadow=false}
  // polvo suspendido
  return{set(t){ // t a doce poses por segundo
    for(const c of V){const th=c.th+c.v*t,[x,z]=punto(c.b,th),[x2,z2]=punto(c.b,th+(c.v>0?1:-1)*.006);c.o.position.set(x,altura(x,z,0)[0]+.03+.012*Math.abs(Math.sin(t*9+c.b)),z);c.o.rotation.y=Math.atan2(-(z2-z),x2-x)}
    E.forEach(({o,r},i)=>{const f=Math.floor(t*4+i*1.7)%6;o.geometry=poses[[0,1,2,2,1,0][f]];o.rotation.y=r+.45*Math.sin(t*1.1+i*2)});luces.visible=true}}}
// parche de detalle extremo: la partícula de oro sobre la roca
export function macro(esc){const g=G(esc,PO[0],altura(PO[0],PO[2])[0]+.012,PO[2]),R=1.35,n=300,ge=new THREE.PlaneGeometry(R*2,R*2,n,n);ge.rotateX(-Math.PI/2);const p=ge.attributes.position,K=new Float32Array(p.count*3),a=new THREE.Color(0x4d3626),b=new THREE.Color(0x8f6b4a),k=new THREE.Color(),y0=altura(PO[0],PO[2])[0]
  const hh=(x,z)=>.030*ruido(x*5,2,z*5)+.017*ruido(x*13,4,z*13)+.009*ruido(x*31,6,z*31)
  for(let i=0;i<p.count;i++){const s0=Math.sign(p.getX(i)),x0=p.getX(i)/R,z0=p.getZ(i)/R,x=R*Math.sign(x0)*(.3*Math.abs(x0)+.7*Math.abs(x0)**2.4),z=R*Math.sign(z0)*(.3*Math.abs(z0)+.7*Math.abs(z0)**2.4),r=Math.hypot(x,z);const f=1-ss(.85,1.3,r);const t=altura(x+PO[0],z+PO[2])[0]-y0
    p.setXYZ(i,x,(t+hh(x,z)+.02)*1-(1-f)*.12,z);k.copy(a).lerp(b,cl(.5+.6*ruido(x*9,1,z*9)+.4*ruido(x*40,1,z*40)));K[i*3]=k.r;K[i*3+1]=k.g;K[i*3+2]=k.b}
  ge.setAttribute('color',new THREE.BufferAttribute(K,3));ge.computeVertexNormals();M(ge,clay(0xffffff,{vc:true,bump:1.3,rough:.92,esc:9}),0,0,0,g)
  semilla(33);const base=[0,1,2,3].map(s=>{const e=mano(new THREE.IcosahedronGeometry(1,4),.34,1.15,s*7);mano(e,.07,4.2,s);e.computeVertexNormals();return e}),m4=new THREE.Matrix4(),q=new THREE.Quaternion(),eu=new THREE.Euler()
  const mr=clay(0xffffff,{bump:1.5,rough:.9,esc:9});base.forEach((e,s)=>{const N=240,im=new THREE.InstancedMesh(e,mr,N);for(let i=0;i<N;i++){const r=.10+Math.sqrt(rnd())*1.05,an=rnd()*6.283,x=Math.cos(an)*r,z=Math.sin(an)*r,t=.005+rnd()**4.5*.075;eu.set(rnd()*6,rnd()*6,rnd()*6);m4.compose(new THREE.Vector3(x,altura(x+PO[0],z+PO[2])[0]-y0+hh(x,z)+.02+t*.35,z),q.setFromEuler(eu),new THREE.Vector3(t*1.25,t*.8,t));im.setMatrixAt(i,m4);k.copy(a).lerp(b,rnd()).multiplyScalar(.7+rnd()*.6);im.setColorAt(i,k)}im.castShadow=im.receiveShadow=true;im.frustumCulled=false;g.add(im)})
  // roca madre
  const ro=mano(new THREE.IcosahedronGeometry(.13,24),.036,9,3);mano(ro,.010,30,5);ro.scale(1.25,.72,1.05);ro.computeVertexNormals();const rk=M(ro,clay(0x5f432e,{bump:1.6,rough:.88,esc:9}),0,.055,0,g)
  // pepita: oro arriba, costra terrosa abajo
  const oro=mano(new THREE.IcosahedronGeometry(.036,40),.013,30,2);mano(oro,.0040,85,8);mano(oro,.0014,260,4);oro.scale(1.2,.82,1);oro.computeVertexNormals();const pe=M(oro,metal({costra:1,esc:1}),.012,.158,.028,g);pe.rotation.set(.15,.5,-.12)
  const mo=metal({esc:1.4});for(let i=0;i<46;i++){const r=i<9?.05+rnd()*.07:.16+rnd()*.5,an=rnd()*6.283,x=Math.cos(an)*r,z=Math.sin(an)*r,t=.0022+rnd()**3*.011,o=M(base[i%4],mo,x,0,z,g);o.scale.set(t*1.3,t*.8,t);o.rotation.set(rnd()*6,rnd()*6,0);o.position.y=i<9?.055+.095*Math.sqrt(Math.max(0,1-(r/.155)**2))+.004:altura(x+PO[0],z+PO[2])[0]-y0+hh(x,z)+.024+t*.4}
  return{g,centro:new THREE.Vector3(PO[0]+.012,altura(PO[0],PO[2])[0]+.012+.160,PO[2]+.028)}}
