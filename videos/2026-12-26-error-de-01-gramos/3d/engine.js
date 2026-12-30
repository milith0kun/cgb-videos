// Motor: cada fotograma es la media de N pasadas con lente, luces y píxel desplazados
// (profundidad de campo, penumbras y oclusión ambiental reales) + luz volumétrica marchada en el mapa de sombras.
import * as THREE from 'three'
import {MarchingCubes} from 'three/examples/jsm/objects/MarchingCubes.js'
import {FontLoader} from 'three/examples/jsm/loaders/FontLoader.js'
import {TextGeometry} from 'three/examples/jsm/geometries/TextGeometry.js'
export const uPas={value:0}
export {THREE}
export const W=1080,H=1920
export const C={petro:0x021D29,azul:0x072C40,verde:0x075B59,esm:0x008C89,turq:0x00D4CF,lima:0xC5F500,blanco:0xF2F7F7,roca:0x2b5560,ocre:0xd9a83a,piel:0xc98f68,gris:0x51707a,negro:0x0a1a20,plata:0x9fb8bd}
// marcas: GEOMINA según su guion aprobado; el resto según marca/MARCA.md (cian como único acento)
const AZ={petro:0x061A3F,azul:0x092A60,verde:0x146287,esm:0x146287,turq:0x4DC4D3,lima:0x4DC4D3,panel:0x092A60,blanco:0xF9FAFB}
export const paleta=m=>Object.assign(C,m=='geomina'?{panel:0x072f45}:AZ)
// ---------- utilidades de tiempo
export const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,u)=>a+(b-a)*u
export const ss=(a,b,t)=>{const u=cl((t-a)/(b-a));return u*u*(3-2*u)}
export const lin=(a,b,t)=>cl((t-a)/(b-a))
export const eo=u=>1-Math.pow(1-cl(u),3),ei=u=>Math.pow(cl(u),3)
export const back=(u,s=1.7)=>{u=cl(u)-1;return u*u*((s+1)*u+s)+1}
export const bounce=u=>{u=cl(u);const n=7.5625,d=2.75;return u<1/d?n*u*u:u<2/d?n*(u-=1.5/d)*u+.75:u<2.5/d?n*(u-=2.25/d)*u+.9375:n*(u-=2.625/d)*u+.984375}
// claves [t,v,ease?]: v número o arreglo
export function kf(t,ks){
  if(t<=ks[0][0])return ks[0][1]
  for(let i=1;i<ks.length;i++)if(t<ks[i][0]){
    const[a,va]=ks[i-1],[b,vb,e]=ks[i];let u=(t-a)/(b-a);u=e?e(u):u*u*(3-2*u)
    return Array.isArray(va)?va.map((x,j)=>lerp(x,vb[j],u)):lerp(va,vb,u)}
  return ks.at(-1)[1]}
// curva monótona por claves (cámara fluida sin rebasar)
export function curva(t,ks,k){
  const n=ks.length;if(t<=ks[0].t)return ks[0][k];if(t>=ks[n-1].t)return ks[n-1][k]
  let i=0;while(t>=ks[i+1].t)i++
  const f=j=>{const S=q=>{const h=ks[q+1].t-ks[q].t;return ks[q][k].map((x,c)=>(ks[q+1][k][c]-x)/h)}
    if(j==0||j==n-1)return ks[j][k].map(()=>0)
    const a=S(j-1),b=S(j),h0=ks[j].t-ks[j-1].t,h1=ks[j+1].t-ks[j].t
    return a.map((x,c)=>x*b[c]<=0?0:3*(h0+h1)/((2*h1+h0)/x+(h1+2*h0)/b[c]))}
  const m0=f(i),m1=f(i+1),h=ks[i+1].t-ks[i].t,u=(t-ks[i].t)/h,u2=u*u,u3=u2*u
  return ks[i][k].map((p,c)=>(2*u3-3*u2+1)*p+(u3-2*u2+u)*h*m0[c]+(-2*u3+3*u2)*ks[i+1][k][c]+(u3-u2)*h*m1[c])}
let _s=7;export const rnd=()=>{_s=(_s*16807)%2147483647;return(_s-1)/2147483646}
export const semilla=s=>{_s=s}
const hh=(x,y,z)=>{const s=Math.sin(x*127.1+y*311.7+z*74.7)*43758.5453;return s-Math.floor(s)}
export function ruido(x,y,z){const i=Math.floor(x),j=Math.floor(y),k=Math.floor(z);let a=x-i,b=y-j,c=z-k;a=a*a*(3-2*a);b=b*b*(3-2*b);c=c*c*(3-2*c)
  const L=lerp;return L(L(L(hh(i,j,k),hh(i+1,j,k),a),L(hh(i,j+1,k),hh(i+1,j+1,k),a),b),L(L(hh(i,j,k+1),hh(i+1,j,k+1),a),L(hh(i,j+1,k+1),hh(i+1,j+1,k+1),a),b),c)*2-1}

// ---------- material de plastilina
export const uBoil={value:0}
// escaneo: dentro del radio la materia pasa a holograma con curvas de nivel
export const SC={r:{value:-1},c:{value:new THREE.Vector3()},a:{value:.16},g:{value:1}}
export const HASH='float hs(vec3 p){p=fract(p*.1031);p+=dot(p,p.yzx+33.33);return fract((p.x+p.y)*p.z);}'
const GL=`
varying vec3 vCp;uniform float uBump,uBoil,uEsc;uniform mat3 normalMatrix;
float h1(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float n3(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h1(i),h1(i+vec3(1,0,0)),f.x),mix(h1(i+vec3(0,1,0)),h1(i+vec3(1,1,0)),f.x),f.y),mix(mix(h1(i+vec3(0,0,1)),h1(i+vec3(1,0,1)),f.x),mix(h1(i+vec3(0,1,1)),h1(i+vec3(1,1,1)),f.x),f.y),f.z);}
float alt(vec3 p){
  float a=n3(p*2.6)*.030+n3(p*7.3+uBoil*.35)*.009+n3(p*34.)*.0022+n3(p*71.)*.0010;
  float m=smoothstep(.56,.74,n3(p*2.4+7.+uBoil*.05));
  vec3 q=p+.10*vec3(n3(p*3.7),n3(p*3.7+9.),n3(p*3.7+21.));
  a+=m*.0005*sin(length(q-floor(p*1.3)-.5)*230.);
  return a;}`
export function clay(color,o={}){
  const m=new THREE.MeshStandardMaterial({color,roughness:o.rough??.74,metalness:o.metal??0,vertexColors:!!o.vc,side:o.side??THREE.FrontSide})
  if(o.emi){m.emissive.set(o.emi);m.emissiveIntensity=o.ei??1}
  m.userData.b={value:o.bump??1};m.userData.e={value:o.esc??1}
  m.onBeforeCompile=s=>{s.uniforms.uBump=m.userData.b;s.uniforms.uEsc=m.userData.e;s.uniforms.uBoil=uBoil;s.uniforms.uPas=uPas;s.uniforms.uSr=SC.r;s.uniforms.uSc=SC.c;s.uniforms.uSa=SC.a;s.uniforms.uSg=SC.g
    s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vCp,vWp;uniform float uEsc;')
      .replace('#include <begin_vertex>',`#include <begin_vertex>
      vCp=position*vec3(length(modelMatrix[0].xyz),length(modelMatrix[1].xyz),length(modelMatrix[2].xyz))*uEsc;
      #ifdef USE_INSTANCING
      vCp+=instanceMatrix[3].xyz*3.1;
      #endif
      {vec4 wq=vec4(position,1.);
      #ifdef USE_INSTANCING
      wq=instanceMatrix*wq;
      #endif
      vWp=(modelMatrix*wq).xyz;}`)
    s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vWp;uniform float uPas,uSr,uSa,uSg;uniform vec3 uSc;'+HASH+GL).replace('#include <clipping_planes_fragment>',`#include <clipping_planes_fragment>
      float dS=length(vWp.xz-uSc.xz)+.9*(n3(vWp*.8)-.5)+.25*(n3(vWp*4.)-.5),den=step(dS,uSr),lin=0.;
      {float q=vWp.y*2.5,fw=max(fwidth(q),1e-4);lin=(1.-smoothstep(fw*.7,fw*1.7,.5-abs(fract(q)-.5)))*(1.-smoothstep(.35,.9,fw));vec2 gq=vWp.xz*.5,gf=max(fwidth(gq),vec2(1e-4));vec2 ga=1.-smoothstep(gf*.6,gf*1.5,.5-abs(fract(gq)-.5));lin=max(lin,.35*max(ga.x,ga.y));}
      if(den>.5&&max(uSa,lin)<hs(vec3(gl_FragCoord.xy,uPas*7.31)))discard;`)
      .replace('#include <color_fragment>',`#include <color_fragment>
      diffuseColor.rgb*=.93+.12*n3(vCp*2.2+3.)+.03*n3(vCp*30.);`)
      .replace('#include <normal_fragment_maps>',`{float e=.006;float a0=alt(vCp);
      vec3 g=vec3(alt(vCp+vec3(e,0,0))-a0,alt(vCp+vec3(0,e,0))-a0,alt(vCp+vec3(0,0,e))-a0)/e;
      g=normalMatrix*g;g-=dot(g,normal)*normal;normal=normalize(normal-uBump*g);}`)
      // luz que se cuela en el borde: imita la translucidez de la cera
      .replace('#include <opaque_fragment>',`{float fr=pow(1.-saturate(dot(normal,normalize(vViewPosition))),3.);outgoingLight+=diffuseColor.rgb*fr*.10;
      if(den>.5)outgoingLight=vec3(.004,.022,.05)+dot(outgoingLight,vec3(.33))*vec3(.05,.35,.5)+lin*vec3(.05,.80,.95)*uSg;
      float bo=exp(-abs(dS-uSr)*2.2);outgoingLight+=step(0.,uSr)*bo*vec3(.05,1.1,1.35)*uSg*(.35+1.4*step(abs(dS-uSr),.14));}
      #include <opaque_fragment>`)}
  m.customProgramCacheKey=()=>'clay'+(o.vc?1:0)
  return m}
// deformación hecha a mano: mueve vértices con ruido por posición (no abre grietas)
export function mano(g,a=.02,f=3,s=0){const p=g.attributes.position
  for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i)
    p.setXYZ(i,x+a*ruido(x*f+s,y*f,z*f),y+a*ruido(x*f+31+s,y*f,z*f),z+a*ruido(x*f,y*f+57+s,z*f))}
  if(g.index)g.computeVertexNormals();return g}
export function M(g,m,x=0,y=0,z=0,par){const o=new THREE.Mesh(g,m);o.castShadow=o.receiveShadow=true;o.position.set(x,y,z);if(par)par.add(o);return o}
export const G=(par,x=0,y=0,z=0)=>{const g=new THREE.Group();g.position.set(x,y,z);if(par)par.add(g);return g}
// aplastar y estirar conservando volumen
export const sq=(o,s,k=1)=>{const y=Math.max(1e-3,k*s),x=k/Math.sqrt(Math.max(.15,s));o.scale.set(Math.max(1e-3,x),y,Math.max(1e-3,x))}
// nacer desde una bolita de plastilina
export function nacer(o,t,t0,d=.5,esc=1){const u=lin(t0,t0+d,t);o.visible=t>=t0;if(!o.visible)return
  o.scale.setScalar(Math.max(.001,back(u*1.25,1.3)*esc))}

// ---------- texto 3D
let FU,F6
export const cargarFuente=async()=>{[FU,F6]=await Promise.all(['fuente','fuente-600'].map(async f=>new FontLoader().parse(await(await fetch(`./${f}.json`)).json())))}
export function texto(str,{t=.4,mat,fondo=.42,sep=.0,al='c',b=1,fino=0}={}){const FU_=fino?F6:FU;
  const g=new THREE.Group();g.userData.l=[];let x=0;const e=t/FU_.data.resolution
  for(const ch of str){const ha=FU_.data.glyphs[ch].ha*e+sep
    if(ch!==' '){const ge=new TextGeometry(ch,{font:FU_,size:t,depth:t*fondo,curveSegments:7,bevelEnabled:true,bevelThickness:t*.07*b,bevelSize:t*.028*b,bevelOffset:-t*.008,bevelSegments:4})
      ge.translate(-ha/2,0,-t*fondo/2);const m=M(ge,mat,x+ha/2,0,0);if(!fino){m.rotation.z=(rnd()-.5)*.045;m.rotation.y=(rnd()-.5)*.06}
      const w=new THREE.Group();w.position.copy(m.position);m.position.set(0,0,0);w.add(m);w.userData.r=rnd();g.add(w);g.userData.l.push(w)}
    x+=ha}
  g.userData.an=x;const d=al=='c'?-x/2:al=='r'?-x:0;for(const w of g.userData.l)w.position.x+=d
  return g}
export function saleTexto(g,t,t0,paso=.035,d=.42){g.visible=t>=t0;g.userData.l.forEach((w,i)=>nacer(w,t,t0+i*paso,d))}
export function vaTexto(g,t,t0,d=.3){if(t<t0)return;const u=lin(t0,t0+d,t);if(u>=1){g.visible=false;return}
  g.userData.l.forEach((w,i)=>{const v=cl(u*1.6-w.userData.r*.6);w.scale.setScalar(Math.max(.001,1-ei(v)))})}

// ---------- metamorfosis: nube de bolas de plastilina fundidas (metaballs)
const _v=new THREE.Vector3(),_a=new THREE.Vector3(),_b=new THREE.Vector3(),_c=new THREE.Vector3(),_n=new THREE.Vector3()
export function muestra(obj,n,r,seed=3){ // puntos dentro del volumen, en mundo
  semilla(seed);obj.updateWorldMatrix(true,true);const T=[];let tot=0
  obj.traverse(o=>{if(!o.isMesh||o.userData.noMorph)return;const g=o.geometry,p=g.attributes.position,ix=g.index,k=ix?ix.count:p.count,paso=Math.max(1,Math.floor(k/3/2500))
    const col=o.material.color
    for(let i=0;i<k-2;i+=3*paso){const id=j=>ix?ix.getX(j):j
      _a.fromBufferAttribute(p,id(i)).applyMatrix4(o.matrixWorld);_b.fromBufferAttribute(p,id(i+1)).applyMatrix4(o.matrixWorld);_c.fromBufferAttribute(p,id(i+2)).applyMatrix4(o.matrixWorld)
      _n.copy(_b).sub(_a).cross(_v.copy(_c).sub(_a));const ar=_n.length()*paso;if(ar<1e-9)continue
      tot+=ar;T.push([tot,_a.clone(),_b.clone(),_c.clone(),_n.clone().normalize(),col])}})
  const R=[]
  for(let i=0;i<n;i++){const q=(i+rnd())/n*tot;let lo=0,hi=T.length-1;while(lo<hi){const m=lo+hi>>1;T[m][0]<q?lo=m+1:hi=m}
    const[,A,B,C2,N,col]=T[lo];let u=rnd(),v=rnd();if(u+v>1){u=1-u;v=1-v}
    R.push({p:A.clone().addScaledVector(_v.copy(B).sub(A),u).addScaledVector(_v.copy(C2).sub(A),v).addScaledVector(N,-r*.75),c:col.clone(),r:r*(.85+.3*rnd())})}
  return R}
export class Morfo{
  constructor(esc,res=88){this.mc=new MarchingCubes(res,clay(0xffffff,{vc:true,bump:1.1}),false,true,260000);this.mc.isolation=80;this.w=new Float32Array(this.mc.size3);this.mc.castShadow=this.mc.receiveShadow=true;this.mc.frustumCulled=false;this.mc.visible=false;esc.add(this.mc)}
  bola(x,y,z,r,k){ // núcleo de soporte finito: la masa no se infla al fundirse
    const mc=this.mc,n=mc.size,R=r*1.7,R2=R*R,F=mc.field,P=mc.palette,Wt=this.w,a=v=>Math.max(2,Math.floor((v-R)*n)),b=v=>Math.min(n-2,Math.ceil((v+R)*n))
    for(let c=a(z);c<b(z);c++)for(let d=a(y);d<b(y);d++)for(let e=a(x);e<b(x);e++){const X=e/n-x,Y=d/n-y,Z=c/n-z,q=(X*X+Y*Y+Z*Z)/R2;if(q>=1)continue
      const f=(1-q)*(1-q),i=c*n*n+d*n+e;F[i]+=f*187;Wt[i]+=f;P[i*3]+=k.r*f;P[i*3+1]+=k.g*f;P[i*3+2]+=k.b*f}}
  par(A,B,{centro,lado,nudo}){ // empareja por altura para que la masa fluya
    const o=(a,b)=>a.p.y-b.p.y||a.p.x-b.p.x;A.sort(o);B.sort(o);this.A=A;this.B=B;this.centro=new THREE.Vector3(...centro);this.lado=lado;this.nudo=new THREE.Vector3(...nudo);return this}
  set(u,t){ // u 0..1
    const v=this.mc.visible=u>0&&u<1;if(!v)return
    const mc=this.mc,L=this.lado;mc.position.copy(this.centro);mc.scale.setScalar(L/2);mc.reset();this.w.fill(0)
    const n=this.A.length,k=new THREE.Color()
    for(let i=0;i<n;i++){const a=this.A[i],b=this.B[i],f=((i*7919)%n)/n
      const w=cl((u-.0-f*.22)/.78),e=w*w*w*(w*(w*6-15)+10),m=Math.pow(Math.sin(e*Math.PI),.7)
      const an=t*3+f*6.28,rad=.33*(.4+f)
      _a.copy(this.nudo);_a.x+=Math.cos(an)*rad;_a.z+=Math.sin(an)*rad;_a.y+=(f-.5)*.85
      _v.copy(a.p).lerp(b.p,e).lerp(_a,m*.72)
      k.copy(a.c).lerp(b.c,ss(.35,.75,e))
      const r=lerp(a.r,b.r,e)*(1+.25*m)/(L)
      this.bola((_v.x-this.centro.x)/L+.5,(_v.y-this.centro.y)/L+.5,(_v.z-this.centro.z)/L+.5,r,k)}
    const P=mc.palette,Wt=this.w;for(let q=0;q<Wt.length;q++)if(Wt[q]>0){P[q*3]/=Wt[q];P[q*3+1]/=Wt[q];P[q*3+2]/=Wt[q]}
    mc.update()}}

// ---------- render
export class Motor{
  constructor(){
    const r=this.r=new THREE.WebGLRenderer({antialias:false,preserveDrawingBuffer:true,powerPreference:'high-performance'})
    r.setSize(W,H,false);r.setPixelRatio(1);r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFShadowMap;r.toneMapping=THREE.NoToneMapping;r.outputColorSpace=THREE.LinearSRGBColorSpace
    r.info.autoReset=false
    const s=this.s=new THREE.Scene();this.cam=new THREE.PerspectiveCamera(38,W/H,.1,400);this.sd=45;this.exs=10;this.lift=new THREE.Vector3(.010,.008,.004);this.tv=new THREE.Vector3(.5,.32,.14);this.sat=1.1;this.vig=.62;this.bl=.55
    s.fog=new THREE.FogExp2(C.petro,.016);s.background=new THREE.Color(C.petro).multiplyScalar(1.4)
    const L=(c,i,ex,sz)=>{const l=new THREE.DirectionalLight(c,i);l.castShadow=true;l.shadow.mapSize.set(sz,sz);const k=l.shadow.camera;k.left=k.bottom=-ex;k.right=k.top=ex;k.near=1;k.far=90;l.shadow.bias=-.0006;l.shadow.normalBias=.035;l.shadow.radius=sz>1024?3.5:2;s.add(l,l.target);l.userData.ex=ex;return l}
    this.key=L(0xfff3e4,2.75,10,2048);this.rim=L(0x5ff0e6,1.7,10,2048);this.dom=L(0xc9f2f4,2.5,13,2048)
    this.key.dir=new THREE.Vector3(-.62,.8,.72);this.rim.dir=new THREE.Vector3(.75,.62,-.85)
    this.hemi=new THREE.HemisphereLight(0x9fdfe4,0x2c6a70,.62);s.add(this.hemi);this.fr=new THREE.DirectionalLight(0xffe9d8,.75);s.add(this.fr,this.fr.target)
    const rt=(w,h,t,d)=>new THREE.WebGLRenderTarget(w,h,{type:t,depthBuffer:!!d,minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter})
    this.a=rt(W,H,THREE.HalfFloatType,1);this.a.depthTexture=new THREE.DepthTexture(W,H,THREE.UnsignedIntType)
    this.ac=rt(W,H,THREE.FloatType);this.b1=rt(W/4,H/4,THREE.HalfFloatType);this.b2=rt(W/4,H/4,THREE.HalfFloatType)
    this.vol=rt(W/2,H/2,THREE.FloatType)
    this.qc=new THREE.OrthographicCamera(-1,1,1,-1,0,1);this.q=new THREE.Mesh(new THREE.PlaneGeometry(2,2));this.q.frustumCulled=false;this.qs=new THREE.Scene();this.qs.add(this.q)
    const V='varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}'
    const S=(u,f,add)=>new THREE.ShaderMaterial({uniforms:Object.fromEntries(Object.entries(u).map(([k,x])=>[k,{value:x}])),vertexShader:V,fragmentShader:'varying vec2 v;\n'+f,depthTest:false,depthWrite:false,transparent:!!add,blending:add?THREE.CustomBlending:THREE.NoBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneFactor,blendEquation:THREE.AddEquation})
    this.mAc=S({t:null,k:1},'uniform sampler2D t;uniform float k;void main(){vec3 c=texture2D(t,v).rgb;gl_FragColor=vec4(min(c,vec3(14.))*k,k);}',1)
    this.mVol=S({d:null,sm:null,iP:new THREE.Matrix4(),sM:new THREE.Matrix4(),o:new THREE.Vector3(),k:1,s:0},`#include <packing>
      uniform sampler2D d,sm;uniform mat4 iP,sM;uniform vec3 o;uniform float k,s;
      float h(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
      void main(){vec4 w=iP*vec4(v*2.-1.,texture2D(d,v).x*2.-1.,1.);vec3 e=w.xyz/w.w,r=e-o;float L=min(length(r),60.);r=normalize(r);float a=0.,j=h(gl_FragCoord.xy+s*17.3);
      for(int i=0;i<4;i++){float f=(float(i)+fract(j+s*.618))/4.;vec3 p=o+r*L*f;vec4 q=sM*vec4(p,1.);q.xyz/=q.w;float l=1.;if(all(greaterThan(q.xyz,vec3(0.)))&&all(lessThan(q.xyz,vec3(1.))))l=step(q.z-.002,unpackRGBAToDepth(texture2D(sm,q.xy)));a+=l*exp(-max(p.y,0.)*.10);}
      gl_FragColor=vec4(vec3(a/4.*L*k),k);}`,1)
    this.mBl=S({t:null,d:new THREE.Vector2(),um:0},'uniform sampler2D t;uniform vec2 d;uniform float um;void main(){vec3 c=vec3(0.);float w=0.;for(int i=-8;i<=8;i++){float g=exp(-float(i*i)/26.);vec3 x=texture2D(t,v+d*float(i)).rgb;c+=g*max(x-um,vec3(0.));w+=g;}gl_FragColor=vec4(c/w,1.);}')
    this.mFi=S({t:null,b:null,vo:null,ex:1,vk:.02,se:0,li:this.lift,tv:this.tv,sa:1.1,vi:.62,bk:.55},`uniform sampler2D t,b,vo;uniform float ex,vk,se,sa,vi,bk;uniform vec3 li,tv;
      float h(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
      vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
      void main(){vec2 p=v-.5;vec3 c=texture2D(t,v).rgb;float V=0.;for(int i=-2;i<=2;i++)for(int j=-2;j<=2;j++)V+=texture2D(vo,v+vec2(i,j)*vec2(5./1080.,5./1920.)).r;
      c+=V/25.*vk*tv;c+=texture2D(b,v).rgb*bk;c*=ex;c*=1.-vi*smoothstep(.28,.86,length(p*vec2(.95,.82)));
      c=aces(c*.92);c=mix(vec3(dot(c,vec3(.2,.7,.1))),c,sa);c=pow(c,vec3(1./2.2));c=mix(c,c*c*(3.-2.*c),.22);c+=li*(1.-c);
      c+=(h(gl_FragCoord.xy+se)-.5)*.022;gl_FragColor=vec4(c,1.);}`)
    this.vk=.0042;this.foco=new THREE.Vector3();this.cen=new THREE.Vector3();this.ap=.05;this.ex=1;this.lk=1;this.lr=1}
  quad(m,t){this.q.material=m;this.r.setRenderTarget(t);this.r.render(this.qs,this.qc)}
  render(N,pose=0,mov){
    const{r,s,cam}=this,g=r.getContext();r.info.reset()
    if(mov)mov(.5);const P=cam.position.clone(),Q=cam.quaternion.clone(),X=new THREE.Vector3(1,0,0).applyQuaternion(Q),Y=new THREE.Vector3(0,1,0).applyQuaternion(Q),Z=new THREE.Vector3(0,0,-1).applyQuaternion(Q)
    this.fr.position.copy(P);this.fr.position.y+=1;this.fr.target.position.copy(P).addScaledVector(Z,5);this.fr.target.updateMatrixWorld()
    const fd=Math.max(.5,this.foco.clone().sub(P).dot(Z)),fp=P.clone().addScaledVector(Z,fd)
    r.autoClear=true;r.setClearColor(0,0);for(const t of[this.ac,this.vol]){r.setRenderTarget(t);r.clear()}
    for(const l of[this.key,this.rim,this.dom]){const e=this.exs*(l.userData.ex/10),k=l.shadow.camera;if(k.right!==e){k.left=k.bottom=-e;k.right=k.top=e;k.near=this.sd*.02;k.far=this.sd*2.2;k.updateProjectionMatrix();l.shadow.normalBias=e*.006;l.shadow.bias=-.0005}}
    const ik=[this.key.intensity,this.rim.intensity,this.dom.intensity],h0=this.hemi.intensity,f0=this.fr.intensity,f=x=>x-Math.floor(x)
    const poner=(l,d,j,i,o)=>{ // desplaza la luz sobre un disco; ancla a la malla del mapa de sombras
      const D=d.clone().normalize(),U=new THREE.Vector3(0,1,0).cross(D).normalize(),V2=D.clone().cross(U)
      D.addScaledVector(U,(i-.5)*j).addScaledVector(V2,(o-.5)*j).normalize();l.position.copy(this.cen).addScaledVector(D,this.sd);l.target.position.copy(this.cen);l.target.updateMatrixWorld()}
    this.key.intensity=ik[0]*this.lk;this.rim.intensity=ik[1]*this.lr;this.hemi.intensity=h0*this.lk;this.fr.intensity=f0*this.lk
    for(let i=0;i<N;i++){
      const a=f(.5+i*.7548776662),b=f(.5+i*.569840291),c=f(.5+i*.8191725134),d=f(.5+i*.6710436067),e=f(.5+i*.5497004779)
      if(mov){mov(f(.5+i*.6180339887));P.copy(cam.position);Q.copy(cam.quaternion);X.set(1,0,0).applyQuaternion(Q);Y.set(0,1,0).applyQuaternion(Q)}
      const ra=Math.sqrt(a)*this.ap,th=b*6.28318
      cam.position.copy(P).addScaledVector(X,Math.cos(th)*ra).addScaledVector(Y,Math.sin(th)*ra)
      cam.quaternion.copy(Q);cam.updateMatrixWorld()
      // cizalla: el plano de foco queda quieto
      cam.updateProjectionMatrix();const pm=cam.projectionMatrix.elements,dx=Math.cos(th)*ra,dy=Math.sin(th)*ra
      pm[8]-=dx*pm[0]/fd-(c-.5)*2/W;pm[9]-=dy*pm[5]/fd-(d-.5)*2/H;cam.projectionMatrixInverse.copy(cam.projectionMatrix).invert()
      poner(this.key,this.key.dir,.42,c,e);poner(this.rim,this.rim.dir,.3,d,a)
      const el=Math.sqrt(1-.93*b),az=6.28318*e,ho=Math.sqrt(1-el*el);poner(this.dom,new THREE.Vector3(ho*Math.cos(az),el,ho*Math.sin(az)),0,.5,.5)
      this.dom.intensity=ik[2]*this.lk
      uPas.value=i+1;r.setRenderTarget(this.a);r.render(s,cam)
      this.mAc.uniforms.t.value=this.a.texture;this.mAc.uniforms.k.value=1/N;r.autoClear=false;this.quad(this.mAc,this.ac)
      const u=this.mVol.uniforms;u.d.value=this.a.depthTexture;u.sm.value=this.rim.shadow.map.texture;u.iP.value.copy(cam.matrixWorld).multiply(cam.projectionMatrixInverse);u.sM.value.copy(this.rim.shadow.matrix);u.o.value.copy(cam.position);u.k.value=1/N;u.s.value=i;this.quad(this.mVol,this.vol);r.autoClear=true
      if(i%8==7)g.flush()}
    ;[this.key.intensity,this.rim.intensity,this.dom.intensity]=ik;this.hemi.intensity=h0;this.fr.intensity=f0
    cam.position.copy(P);cam.quaternion.copy(Q);cam.updateProjectionMatrix();cam.updateMatrixWorld()
    const b=this.mBl.uniforms;b.t.value=this.ac.texture;b.um.value=.95;b.d.value.set(5/W,0);this.quad(this.mBl,this.b1)
    b.t.value=this.b1.texture;b.um.value=0;b.d.value.set(0,7/H);this.quad(this.mBl,this.b2);b.t.value=this.b2.texture;b.d.value.set(9/W,0);this.quad(this.mBl,this.b1);b.t.value=this.b1.texture;b.d.value.set(0,9/H);this.quad(this.mBl,this.b2)
    const u=this.mFi.uniforms;u.t.value=this.ac.texture;u.b.value=this.b2.texture;u.vo.value=this.vol.texture;u.ex.value=this.ex;u.vk.value=this.vk*this.lr;u.se.value=(pose*37)%997;u.sa.value=this.sat;u.vi.value=this.vig;u.bk.value=this.bl;this.quad(this.mFi,null)}}
