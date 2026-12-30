// Mundo digital: bloques, sondajes, lingotes, plataforma y placas de software.
import {THREE,clay,mano,M,G,rnd,semilla,ruido,cl,lerp,ss,eo,ei,back,uPas,HASH,SC} from './engine.js'
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js'
const O=new THREE.Object3D(),K=new THREE.Color(),V3=(x,y,z)=>new THREE.Vector3(x,y,z)
export let ENV=null
export function entorno(r){const s=new THREE.Scene();s.background=new THREE.Color(.05,.055,.07);const p=(c,i,x,y,z,w,h)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({color:new THREE.Color(c).multiplyScalar(i),side:2}));m.position.set(x,y,z);m.lookAt(0,0,0);s.add(m)}
  p(0xffe2b8,9,-5,6,4,6,4);p(0xfff4e0,5,5,3,6,2.2,6);p(0x4DC4D3,5,6,2,-5,3,6);p(0xffc98a,3,0,-4,6,8,1.5);p(0xffffff,6,0,8,-2,4,3);p(0x146287,2.2,-6,0,-5,4,7)
  const g=new THREE.PMREMGenerator(r);ENV=g.fromScene(s,.03).texture;return ENV}
const VAR='varying vec3 vLp,vWp;',MUNDO=`{vec4 wq=vec4(position,1.);
#ifdef USE_INSTANCING
wq=instanceMatrix*wq;
#endif
vLp=position;vWp=(modelMatrix*wq).xyz;}`
// oro: metal con grano; costra=tierra pegada; dis=disolución holográfica
export function metal({costra=0,esc=1,color=0xffcb5a}={}){const m=new THREE.MeshStandardMaterial({color,metalness:1,roughness:.27,envMap:ENV,envMapIntensity:costra?.62:1.5});m.userData.d={value:0};m.userData.h={value:0}
  m.onBeforeCompile=s=>{s.uniforms.uPas=uPas;s.uniforms.uD=m.userData.d;s.uniforms.uHo=m.userData.h
    s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\n'+VAR).replace('#include <begin_vertex>','#include <begin_vertex>\n'+MUNDO)
    s.fragmentShader=s.fragmentShader.replace('#include <common>',`#include <common>\n${VAR}uniform float uPas,uD,uHo;uniform mat3 normalMatrix;${HASH}
      float h1(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
      float n3(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h1(i),h1(i+vec3(1,0,0)),f.x),mix(h1(i+vec3(0,1,0)),h1(i+vec3(1,1,0)),f.x),f.y),mix(mix(h1(i+vec3(0,0,1)),h1(i+vec3(1,0,1)),f.x),mix(h1(i+vec3(0,1,1)),h1(i+vec3(1,1,1)),f.x),f.y),f.z);}
      float gr(vec3 p){return ${costra?'n3(p*110.)*.0034+n3(p*330.)*.0013+n3(p*900.)*.0006':`(n3(p*${(5*esc).toFixed(1)})*.012+n3(p*${(60*esc).toFixed(1)})*.0003)`};}`)
      .replace('#include <clipping_planes_fragment>',`#include <clipping_planes_fragment>
      float dn=.55*n3(vWp*3.1)+.45*n3(vWp*11.),di=dn-uD*1.25+.12;if(uD>0.&&di<0.)discard;if(uHo>0.&&1.-.62*uHo<hs(vec3(gl_FragCoord.xy,uPas*5.1)))discard;`)
      .replace('#include <roughnessmap_fragment>',`#include <roughnessmap_fragment>
      float co=${costra?'smoothstep(.40,.56,n3(vLp*90.)*.42+n3(vLp*260.)*.24+n3(vLp*700.)*.14-vLp.y*9.+.10)':'0.'};roughnessFactor=mix(roughnessFactor+.10*n3(vWp*${(6*esc).toFixed(1)}),.95,co);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.17,.075,.03)*(.6+.8*n3(vLp*300.)),co);`)
      .replace('#include <metalnessmap_fragment>','#include <metalnessmap_fragment>\nmetalnessFactor*=1.-co;')
      .replace('#include <normal_fragment_maps>',`{float e=${costra?'.0006':'.004'};vec3 q=vWp;float a0=gr(q);vec3 g=vec3(gr(q+vec3(e,0,0))-a0,gr(q+vec3(0,e,0))-a0,gr(q+vec3(0,0,e))-a0)/e;g=(viewMatrix*vec4(g,0.)).xyz;g-=dot(g,normal)*normal;normal=normalize(normal-g);}`)
      .replace('#include <opaque_fragment>',`outgoingLight=mix(outgoingLight,dot(outgoingLight,vec3(.34))*vec3(.05,.75,.95)+vec3(.0,.10,.14),clamp(uHo*1.12,0.,1.));${costra?'outgoingLight.g=min(outgoingLight.g,outgoingLight.r*.74);outgoingLight.b=min(outgoingLight.b,outgoingLight.r*.42);':''}if(uD>0.)outgoingLight+=vec3(.1,1.5,1.8)*exp(-di*26.);
      #include <opaque_fragment>`)}
  m.customProgramCacheKey=()=>'oro'+costra+esc;return m}
// bloque digital: arista luminosa, transparencia y brillo por instancia
export function bloques(n,par,{r=.05,edge=[.10,.80,.95],som=true}={}){const g=new RoundedBoxGeometry(1,1,1,2,r),m=new THREE.MeshStandardMaterial({color:0xffffff,roughness:.34,metalness:.12,envMap:ENV,envMapIntensity:.55})
  const o=new THREE.InstancedMesh(g,m,n),al=new THREE.InstancedBufferAttribute(new Float32Array(n).fill(1),1),em=new THREE.InstancedBufferAttribute(new Float32Array(n),1);g.setAttribute('aAl',al);g.setAttribute('aEm',em);o.setColorAt(0,K)
  m.onBeforeCompile=s=>{s.uniforms.uPas=uPas;s.uniforms.uE={value:new THREE.Vector3(...edge)}
    s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute float aAl,aEm;varying float vAl,vEm;'+VAR).replace('#include <begin_vertex>','#include <begin_vertex>\nvAl=aAl;vEm=aEm;'+MUNDO)
    s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying float vAl,vEm;uniform float uPas;uniform vec3 uE;'+VAR+HASH)
      .replace('#include <clipping_planes_fragment>',`#include <clipping_planes_fragment>
      vec3 q=abs(vLp)*2.;float me=max(min(q.x,q.y),min(max(q.x,q.y),q.z)),ar=smoothstep(.86,.95,me);if(max(vAl,ar*min(1.,vAl*2.6))<hs(vec3(gl_FragCoord.xy,uPas*3.7+vAl*13.)))discard;`)
      .replace('#include <opaque_fragment>',`float cal=step(diffuseColor.b,diffuseColor.r);outgoingLight+=diffuseColor.rgb*vEm+ar*mix(mix(uE,diffuseColor.rgb*1.6,.45),diffuseColor.rgb*vec3(1.3,1.1,.8),cal)*(.16+.5*vEm);
      #include <opaque_fragment>`)}
  m.customProgramCacheKey=()=>'blq';o.frustumCulled=false;o.castShadow=som;o.receiveShadow=true;par.add(o);let c=0
  return{o,ini(){c=0},pon(x,y,z,sx,sy,sz,col,a=1,e=0,rx=0,ry=0,rz=0){if(a<=.004||sx<=.002)return;O.position.set(x,y,z);O.rotation.set(rx,ry,rz);O.scale.set(sx,sy,sz);O.updateMatrix();o.setMatrixAt(c,O.matrix);o.setColorAt(c,col);al.array[c]=a;em.array[c++]=e},
    fin(){o.count=c;o.visible=c>0;o.instanceMatrix.needsUpdate=al.needsUpdate=em.needsUpdate=true;o.instanceColor.needsUpdate=true}}}
export const luz=(c,i=1)=>new THREE.MeshBasicMaterial({color:new THREE.Color(c).multiplyScalar(i)})
// escala de ley: azul profundo → acero → turquesa → oro
const E=[[0,0x0d2f63],[.30,0x146287],[.55,0x16b3bf],[.72,0x4DC4D3],[.77,0xe8b040],[1,0xffa40f]].map(([a,b])=>[a,new THREE.Color(b)])
export const ley=(v,out=new THREE.Color())=>{v=cl(v);for(let i=1;i<E.length;i++)if(v<=E[i][0])return out.copy(E[i-1][1]).lerp(E[i][1],(v-E[i-1][0])/(E[i][0]-E[i-1][0]));return out.copy(E.at(-1)[1])}
export const ROJO=new THREE.Color(0xff2a1f)
// suelo técnico: rejilla y aros
export function piso(par,R=9,rj=1){const g=G(par);const m=new THREE.ShaderMaterial({transparent:false,uniforms:{uPas,uR:{value:R},uT:{value:0},uV:{value:1}},vertexShader:'varying vec2 p;void main(){p=position.xz;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
    fragmentShader:`varying vec2 p;uniform float uPas,uR,uT,uV;${HASH}void main(){float r=length(p)/uR;vec2 f=fwidth(p);vec2 g=1.-smoothstep(f*.6,f*1.6,.5-abs(fract(p*${rj.toFixed(1)})-.5));float a=max(g.x,g.y)*.30;float w=fwidth(r);for(int i=0;i<4;i++){float q=.34+.20*float(i);a=max(a,(1.-smoothstep(w,w*2.2,abs(r-q)))*(.9-.15*float(i)));}
    float on=exp(-pow((r-fract(uT*.35)*1.25)*9.,2.))*.35;a=(a+on*.4)*exp(-r*r*2.2)*uV;if(a<hs(vec3(gl_FragCoord.xy,uPas*2.9)))discard;gl_FragColor=vec4(vec3(.06,.72,.86)*(.75+on*2.),1.);}`})
  const o=new THREE.Mesh(new THREE.PlaneGeometry(R*4,R*4).rotateX(-Math.PI/2),m);o.position.y=.01;g.add(o);const s=new THREE.Mesh(new THREE.CircleGeometry(R*7,64).rotateX(-Math.PI/2),new THREE.MeshStandardMaterial({color:0x06152b,roughness:1,metalness:0}));s.receiveShadow=true;g.add(s);g.userData.t=m.uniforms.uT;g.userData.v=m.uniforms.uV;return g}
// partículas luminosas
export function polvo(par,n,R,sem=3,tam=.05){semilla(sem);const g=new THREE.InstancedMesh(new THREE.OctahedronGeometry(1,0),new THREE.MeshBasicMaterial({color:0xffffff}),n),P=[];for(let i=0;i<n;i++){P.push([(rnd()-.5)*2*R[0],(rnd()-.5)*2*R[1],(rnd()-.5)*2*R[2],tam*(.3+rnd()**3*1.3),rnd()*6.28,rnd()]);g.setColorAt(i,K.set(i%5?0x4DC4D3:0xffc24a).multiplyScalar(.7+rnd()*1.6))}
  g.frustumCulled=false;par.add(g);return t=>{P.forEach((p,i)=>{O.position.set(p[0]+.3*Math.sin(t*.5+p[4]),p[1]+((t*.22*(1+p[5]))%1)*.8+.3*Math.sin(t*.4+p[4]*2),p[2]+.3*Math.cos(t*.45+p[4]));O.rotation.set(t+p[4],t*.7,0);O.scale.setScalar(p[3]);O.updateMatrix();g.setMatrixAt(i,O.matrix)});g.instanceMatrix.needsUpdate=true}}
// 80 lingotes de 12,5 kg = 1 000 kg
export const LING=(()=>{const L=[];for(let c=0;c<8;c++)for(let i=0;i<5;i++)for(let j=0;j<2;j++){const a=(i-2)*.52,b=(j-.5)*1.32,g=c%2;L.push([g?b:a,.15+c*.285,g?a:b,g?Math.PI/2:0])}return L})()
export function lingotes(par){const s=new THREE.Shape();const w=.235,u=.175,h=.13;s.moveTo(-w,-h);s.lineTo(w,-h);s.lineTo(u,h);s.lineTo(-u,h);s.closePath();const g=new THREE.ExtrudeGeometry(s,{depth:1.13,bevelEnabled:true,bevelSize:.018,bevelThickness:.018,bevelSegments:3});g.translate(0,0,-.565);const m=metal({esc:.7}),o=new THREE.InstancedMesh(g,m,80);o.castShadow=o.receiveShadow=true;o.frustumCulled=false;par.add(o)
  return{m,o,set(u){LING.forEach(([x,y,z,r],i)=>{const v=back(cl((u-i/80*.72)/.28),1.2);O.position.set(x,y+(1-cl(v))*1.6,z);O.rotation.set(0,r+(1-v)*.8,0);O.scale.setScalar(Math.max(.0001,cl(v*1.02,0,1.1)));O.updateMatrix();o.setMatrixAt(i,O.matrix)});o.instanceMatrix.needsUpdate=true;o.visible=u>0&&m.userData.d.value<.99}}}
// placa con el logo entregado por el usuario
export function placa(par,tex){const g=G(par),c=M(new RoundedBoxGeometry(2.5,2.5,.34,8,.17),new THREE.MeshStandardMaterial({color:0xdfeaf2,roughness:.25,metalness:.1,envMap:ENV,envMapIntensity:.6}),0,0,0,g)
  const s=new THREE.Shape(),a=1.22,r=.54;s.moveTo(-a+r,-a);s.lineTo(a-r,-a);s.absarc(a-r,-a+r,r,-Math.PI/2,0);s.lineTo(a,a-r);s.absarc(a-r,a-r,r,0,Math.PI/2);s.lineTo(-a+r,a);s.absarc(-a+r,a-r,r,Math.PI/2,Math.PI);s.lineTo(-a,-a+r);s.absarc(-a+r,-a+r,r,Math.PI,Math.PI*1.5)
  const e=new THREE.ExtrudeGeometry(s,{depth:.22,bevelEnabled:true,bevelSize:.05,bevelThickness:.05,bevelSegments:4,curveSegments:20});e.translate(0,0,-.11);c.geometry=e
  const p=new THREE.Mesh(new THREE.PlaneGeometry(2.46,2.46),new THREE.MeshBasicMaterial({map:tex,alphaTest:.5,color:new THREE.Color(1.12,1.12,1.12),fog:false}));p.position.z=.165;g.add(p)
  const l=new THREE.Points(new THREE.BufferGeometry(),new THREE.PointsMaterial());const pts=s.getPoints(20).map(q=>V3(q.x*1.09,q.y*1.09,0));const cu=new THREE.CatmullRomCurve3(pts,true);const ha=new THREE.Mesh(new THREE.TubeGeometry(cu,160,.018,6,true),luz(0x4DC4D3,2.2));ha.position.z=-.02;g.add(ha);g.userData.ha=ha;return g}
