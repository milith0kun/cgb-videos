// Voladuras de plastilina: bolas limpias que crecen, suben y se encogen; fuego breve, rocas con trayectoria balística y polvo.
import {THREE,clay,mano,M,lerp,ss,eo,rnd,semilla} from './engine.js'
const O=new THREE.Object3D(),K=new THREE.Color(),k1=new THREE.Color(0xffb02e),k2=new THREE.Color(0xe2641e)
// bordes de algodón: cada pasada descarta píxeles al azar según el ángulo y la vida; la media da humo translúcido sin ordenar capas
export const uPas={value:0}
const HH='float hs(vec3 p){p=fract(p*.1031);p+=dot(p,p.yzx+33.33);return fract((p.x+p.y)*p.z);}'
function suave(m,borde){const old=m.onBeforeCompile;m.onBeforeCompile=(s,r)=>{old?.call(m,s,r);s.uniforms.uPas=uPas
  s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute float aOp;varying float vOp;varying vec3 vNo,vPo;').replace('#include <project_vertex>','#include <project_vertex>\nvOp=aOp;vNo=normalize(normalMatrix*mat3(instanceMatrix)*normal);vPo=-mvPosition.xyz;')
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying float vOp;varying vec3 vNo,vPo;uniform float uPas;'+HH).replace('#include <clipping_planes_fragment>',`#include <clipping_planes_fragment>\n{float nv=abs(dot(normalize(vNo),normalize(vPo)));float al=vOp*${borde?'smoothstep(.02,.72,nv)':'1.'};if(al<hs(vec3(gl_FragCoord.xy,uPas*7.31+vOp*91.)))discard;}`)}
  const ck=m.customProgramCacheKey;m.customProgramCacheKey=()=>'sv'+borde+m.type+(ck?ck.call(m):'');return m}
export class Voladuras{
  constructor(esc,L){
    const inst=(g,m,n,sh)=>{const o=new THREE.InstancedMesh(g,m,n);o.frustumCulled=false;o.castShadow=sh;o.receiveShadow=sh;o.setColorAt(0,K);esc.add(o);return o}
    this.h=inst(new THREE.SphereGeometry(1,26,18),suave(clay(0xffffff,{bump:.8}),1),5200,true);this.h.customDepthMaterial=suave(new THREE.MeshDepthMaterial({depthPacking:THREE.RGBADepthPacking}),0)
    this.f=inst(new THREE.SphereGeometry(1,20,14),suave(new THREE.MeshBasicMaterial({color:0xffffff,fog:false}),1),900,false)
    for(const o of[this.h,this.f]){o.geometry.setAttribute('aOp',o.op=new THREE.InstancedBufferAttribute(new Float32Array(o.instanceMatrix.count),1))}
    this.r=inst(mano(new THREE.IcosahedronGeometry(1,2),.22,1.7,3),clay(0xffffff,{bump:1}),900,true)
    this.luz=new THREE.PointLight(0xffa545,0,26,1.3);esc.add(this.luz);this.L=L
    L.forEach((b,j)=>{semilla(101+j*37);const e=b.e,c1=new THREE.Color(b.c?.[0]??0xc3d3d3),c2=new THREE.Color(b.c?.[1]??0x5f858c),n=Math.round((b.n??54)*2.9);b.v=b.v??1.5
      b.P=[...Array(n)].map((_,i)=>{const a=rnd()*6.283,baja=i%4==0,el=baja?rnd()*.10:.25+rnd()*1.25,R=baja?1.25+rnd()*.5:.35+rnd()*.75,z=rnd()
        return{d:[Math.cos(a)*Math.cos(el)*R*1.15,Math.sin(el)*R*1.25,Math.sin(a)*Math.cos(el)*R*.8],r:(baja?.20:.20)+rnd()**1.6*.30,t:.02+rnd()*.12,l:b.v*(.6+.45*rnd()),s:.25+rnd()*.5,c:c1.clone().lerp(c2,z)}})
      b.F=b.frio?[]:[...Array(40)].map(()=>{const a=rnd()*6.283,R=rnd()*.85;return{d:[Math.cos(a)*R,.10+rnd()*1.15,Math.sin(a)*R+.25],r:.12+rnd()*.24,l:.20+rnd()*.30}})
      b.R=[...Array(b.rocas??24)].map(()=>{const a=rnd()*6.283,h=.8+rnd()*2.0;return{v:[Math.cos(a)*h*1.15,(3.2+rnd()*3.6)*(b.atras?.5:1),b.atras?-Math.abs(Math.sin(a)*h):Math.sin(a)*h+.5],r:.035+rnd()**2*.13,g:[rnd()*9-4,rnd()*9-4,rnd()*6],c:new THREE.Color([0x2b5560,0x3a6f74,0x1c4a56,0x7f969a][Math.floor(rnd()*4)])}})})}
  set(q){let h=0,f=0,r=0,li=0;const pon=(o,i,x,y,z,s,c)=>{O.position.set(x,y,z);O.scale.setScalar(Math.max(1e-4,s));O.updateMatrix();o.setMatrixAt(i,O.matrix);o.setColorAt(i,c)}
    for(const b of this.L){const a=q-b.t,e=b.e;if(a<0||a>b.v*1.1+2.2)continue
      const[x,y,z]=b.p,su=y-(b.alto??0)
      for(const p of b.P){const u=a-p.t;if(u<0||u>p.l)continue;const g=1-Math.exp(-u*6.5),s=p.r*Math.pow(e,.68)*(b.g??1)*eo(u*5)*(1+.35*u/p.l);this.h.op.setX(h,(b.op??1)*(1-ss(.35,1,u/p.l)));O.rotation.set(p.s*9,p.t*40,0)
        K.copy(p.c);if(!b.frio)K.lerp(k2,.42*(1-ss(.05,.22,u)));pon(this.h,h++,x+p.d[0]*e*g,Math.max(su+s*.45,y+p.d[1]*e*g+p.s*u*e*.45),z+p.d[2]*e*g,s,K)}
      for(const p of b.F){if(a>p.l)continue;const u=a/p.l,g=1-Math.exp(-a*9);K.set(0xfff0b0).lerp(k1,ss(0,.4,u)).lerp(k2,ss(.4,1,u)).multiplyScalar(lerp(2.6,1.0,u));this.f.op.setX(f,1-ss(.35,1,u));pon(this.f,f++,x+p.d[0]*e*g,y+p.d[1]*e*g,z+p.d[2]*e*g,p.r*Math.pow(e,.75)*eo(a*14+.3),K)}
      for(const p of b.R){const G=9.2,k=Math.sqrt(e),vy=p.v[1]*k,rr=p.r*k,h0=y-su,T=(vy+Math.sqrt(vy*vy+2*G*h0))/G,u=Math.min(a,T),v=Math.min(Math.max(0,a-T),.32),fin=1-ss(b.v*.8+1.2,b.v*.8+1.7,a);if(fin<=0)continue
        const w=u+v*.4;O.rotation.set(p.g[0]*w,p.g[1]*w,p.g[2]*w);pon(this.r,r++,x+p.v[0]*k*w,Math.max(su+rr*.6,y+vy*u-G/2*u*u)+Math.sin(v/.32*Math.PI)*.12,z+p.v[2]*k*w,rr*fin,p.c)}
      if(!b.frio){const i=Math.exp(-a*6.5)*Math.min(190,e*e*42);if(i>li){li=i;this.luz.position.set(x,y+e*.6,z+e*.9)}}}
    this.luz.intensity=li
    for(const[o,n]of[[this.h,h],[this.f,f],[this.r,r]]){o.count=n;o.visible=n>0;o.instanceMatrix.needsUpdate=true;if(o.op)o.op.needsUpdate=true;if(o.instanceColor)o.instanceColor.needsUpdate=true}}
  temblor(t){return this.L.reduce((s,b)=>{const a=t-b.t;return a<0||a>1.2?s:s+(b.k??0)*Math.exp(-a*4.5)},0)}
}
