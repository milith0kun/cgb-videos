import {THREE,C,W as AN,H as AL,Motor,clay,mano,M,G,rnd,semilla,ruido,cl,lerp,ss,lin,eo,ei,back,curva,uBoil,uPas,HASH,SC} from './engine.js'
C.ocre=0xe39a1c;C.gris=0x6f6358;C.esm=0xb8651c;C.blanco=0xe9dcc4;C.lima=0xe0a53a
import {DUR,PAL} from './tiempos.js'
import {terreno,maquinas,macro,altura,PO} from './tierra.js'
import {entorno,bloques,ley,ROJO,piso,polvo,lingotes,LING,placa,luz,metal,ENV} from './digital.js'
import {W,linea,raya,velo,subtitulo,CIAN,ORO,BL,imprimeGrupos} from './texto.js'
const V3=(...a)=>new THREE.Vector3(...a),img=u=>new Promise((r,j)=>{const i=new Image();i.onload=()=>r(i);i.onerror=()=>j(Error(u));i.src=u})
await Promise.all([600,700,800,900].map(w=>document.fonts.load(`${w} 40px Montserrat`,'ÁÉñ¿0')))
const mo=new Motor(),{s,cam}=mo;entorno(mo.r)
const NOM=['leapfrog','datamine','vulcan','qgis','dips','python'],TX=await Promise.all(NOM.map(async n=>{const t=new THREE.Texture(await img(`../assets/software/${n}.png`));t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;t.needsUpdate=true;return t})),LOGO=await img('../assets/marca/logo.png')
// ---------- tiempos anclados a la voz
const T={mina:W('Imagina')-.10,ley:W('0.1'),diez:W('10')-.12,scan:W('sobreestimas')-.12,eq:W('ley')-.05,mil:W('1000')-.05,pila:W('oro',1)+.02,dis:W('ahí')-.05,val:W('Por',1)+.10,prog:W('Apréndelo'),mod:W('Modelamiento'),geo:W('GEOMINA'),sw:W('Con')-.05,gr:W('Python.')+.35,cie:W('350')+.18,cta:W('¡Solicita')}
const TS=['Leapfrog','Datamine,','Vulcan,','QGIS,','Dips','Python.'].map(p=>W(p)),FS=-46,XV=44,XS=130
// ---------- mundo de tierra
const tie=G(s),te=terreno(tie),maq=maquinas(tie),mac=macro(tie),pol=polvo(tie,1,[16,3,18],9,.001);tie.children.at(-1).material.color.set(0xffd9a0).multiplyScalar(.5)
// ---------- yacimiento en bloques (bajo el tajo)
const dig=G(s),CEL=[];semilla(5)
for(let x=-6;x<=6;x++)for(let y=-5;y<=5;y++)for(let z=-7;z<=7;z++){const a=x*.86+y*.5,b=-x*.42+y*.9,q=(a/5.6)**2+(b/2.6)**2+((z+1.4*Math.sin(x*.5))/6.2)**2,v=cl(1.12-q*.92+.34*ruido(x*.42,y*.42,z*.42));if(v>.16)CEL.push({x,y,z,v,r:rnd(),r2:rnd()})}
const YB=-15,by=bloques(CEL.length,dig),ORB=CEL.filter(c=>c.v>.74)
const cel=new THREE.Color(),c2=new THREE.Color()
// ---------- pila de lingotes
const pil=G(s,0,FS,0),fl=piso(pil,9),li=lingotes(pil),bits=bloques(1500,s,{r:.12,som:false,edge:[1.2,.6,.1]}),frag=bloques(900,s,{r:.1,som:false})
semilla(17);const BT=[...Array(720)].map((_,i)=>{const c=ORB[i%ORB.length],l=LING[Math.floor(i/720*80)];return{a:[c.x+rnd()-.5,YB+c.y+rnd()-.5,c.z+rnd()-.5],b:[l[0]+(rnd()-.5)*.4,FS+l[1],l[2]+(rnd()-.5)*.4],d:i/720*.62+rnd()*.06,g:rnd()*6.28,s:.07+rnd()*.10}})
const FR=[...Array(820)].map(()=>{const l=LING[Math.floor(rnd()*80)];return{a:[l[0]+(rnd()-.5)*.9,l[1]+(rnd()-.5)*.25,l[2]+(rnd()-.5)*.9],v:[(rnd()-.5)*3+1.5,1.6+rnd()*4.6,(rnd()-.5)*3],d:rnd()*.6,s:.025+rnd()**2*.09,g:rnd()*6}})
// ---------- validación: sondajes y bloques
const val=G(s,XV,FS,0),fv=piso(val,13),bv=bloques(1500,val),sd=bloques(700,val,{r:.02}),VC=[];semilla(77)
const sup=(x,z)=>9.4+.75*ruido(x*.22,1,z*.22)+.35*ruido(x*.6,4,z*.6)+.10*x*.3
const lv=(x,y,z)=>{const a=x*.9+(y-5)*.45,b=-(x*.40)+(y-5)*.92+.5*Math.sin(z*.6);return cl(1.10-((a/5.4)**2+(b/2.0)**2+(z/3.9)**2)*.9+.22*ruido(x*.5,y*.5,z*.5))}
for(let x=-6;x<=6;x++)for(let y=1;y<=8;y++)for(let z=-4;z<=4;z++){const v=lv(x,y,z);if(v>.24)VC.push({x:x*.96,y:y+.2,z,v,mal:rnd()<.30,o:[(rnd()-.5)*2.6,(rnd()-.5)*2.2,(rnd()-.5)*2.6],ve:rnd(),g:rnd()*6.28})}
const PZ=[];for(let i=0;i<5;i++)for(let j=0;j<3;j++){const x=-5.2+i*2.6+(j%2)*.7,z=-3.4+j*3.4;PZ.push({x,z,mal:[1,4,6,9,11,13].includes(i*3+j),up:1.6+rnd()*1.6,in:[(rnd()-.5)*1.5,(rnd()-.5)*1.3],dx:(rnd()-.5)*2.6,L:8.2+rnd()*.9,g:rnd()*6})}
const supG=new THREE.PlaneGeometry(14.4,10.4,120,90).rotateX(-Math.PI/2);{const p=supG.attributes.position;for(let i=0;i<p.count;i++)p.setY(i,sup(p.getX(i),p.getZ(i)));supG.computeVertexNormals()}
const malla=new THREE.ShaderMaterial({side:2,uniforms:{uPas,uA:{value:1},uB:{value:99}},vertexShader:'varying vec3 p;void main(){p=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`varying vec3 p;uniform float uPas,uA,uB;${HASH}void main(){float q=p.y*4.5,f=fwidth(q);float l=1.-smoothstep(f*.7,f*1.8,.5-abs(fract(q)-.5));vec2 b=smoothstep(vec2(7.2,5.2),vec2(7.12,5.12),abs(p.xz));float bo=1.-min(b.x,b.y);float a=max(max(l*.85,.10),bo)*uA*step(p.y,uB);if(a<hs(vec3(gl_FragCoord.xy,uPas*4.3)))discard;gl_FragColor=vec4(mix(vec3(.02,.10,.16),vec3(.08,.85,.98),max(l,bo)),1.);}`})
val.add(new THREE.Mesh(supG,malla))
const plano=new THREE.ShaderMaterial({side:2,uniforms:{uPas,uA:{value:1}},vertexShader:'varying vec2 p;void main(){p=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`varying vec2 p;uniform float uPas,uA;${HASH}void main(){vec2 e=min(p,1.-p)*vec2(11.6,12.);float b=1.-smoothstep(.03,.10,min(e.x,e.y));vec2 g=1.-smoothstep(vec2(.02),vec2(.05),.5-abs(fract(p*vec2(11.6,12.))-.5));float a=max(b,max(.10,.30*max(g.x,g.y)))*uA;if(a<hs(vec3(gl_FragCoord.xy,uPas*6.1)))discard;gl_FragColor=vec4(vec3(.12,1.1,1.25)*(.8+1.6*b),1.);}`}),pl=new THREE.Mesh(new THREE.PlaneGeometry(11.6,12).rotateY(Math.PI/2),plano);pl.position.y=5.9;val.add(pl)
// ---------- modelo geológico: estratos plegados con corte en cuarto y cuerpo mineral
const geo=G(s,XV,FS,0),gm=G(geo,0,1.3,0),uY={value:-9}
const pleg=(x,z)=>.85*Math.sin(x*.55+z*.16+.5)+.28*ruido(x*.5,3,z*.5),TOP=(x,z)=>6.3+.8*ruido(x*.33,8,z*.33)+.42*ruido(x*.8,2,z*.8)-.16*Math.max(0,x)
const NIV=[0,1.25,2.35,3.35,4.45],CLs=[0x0c2a52,0x146287,0x2a8f9d,0x9a6a3f,0xc79a66].map(c=>c)
const capaY=(k,x,z)=>k==0?0:k==5?TOP(x,z):Math.min(TOP(x,z)-.12,NIV[k]+pleg(x,z)*(.4+.6*k/4))
function estrato(k){const R=4.3,n=64,P=[],I=[];const dentro=(x,z)=>!(x>0&&z>0)||k==0,add=(a,b,c,d)=>{const i=P.length/3;P.push(...a,...b,...c,...d);I.push(i,i+1,i+2,i,i+2,i+3)}
  const h=R*2/n,yy=(q,x,z)=>capaY(q,x,z);for(let i=0;i<n;i++)for(let j=0;j<n;j++){const x=-R+i*h,z=-R+j*h,x2=x+h,z2=z+h;if(!dentro(x+h/2,z+h/2))continue
    const v=(q,a,b)=>[a,yy(q,a,b),b];add(v(k+1,x,z),v(k+1,x,z2),v(k+1,x2,z2),v(k+1,x2,z))
    for(const[dx,dz,A,B]of[[1,0,[x2,z2],[x2,z]],[-1,0,[x,z],[x,z2]],[0,1,[x,z2],[x2,z2]],[0,-1,[x2,z],[x,z]]]){const nx=x+h/2+dx*h,nz=z+h/2+dz*h;if(Math.abs(nx)<R&&Math.abs(nz)<R&&dentro(nx,nz))continue;add(v(k,...A),v(k,...B),v(k+1,...B),v(k+1,...A))}}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setIndex(I);g.computeVertexNormals();const m=clay(CLs[k],{bump:k>2?1.1:.35,rough:k>2?.85:.5,side:2});const o0=m.onBeforeCompile;m.onBeforeCompile=q=>{o0(q);q.uniforms.uY=uY;q.uniforms.uSr={value:-1};q.fragmentShader=q.fragmentShader.replace('#include <common>','#include <common>\nuniform float uY;').replace('#include <clipping_planes_fragment>','#include <clipping_planes_fragment>\nif(vWp.y>uY)discard;').replace('#include <opaque_fragment>','outgoingLight+=vec3(.1,1.4,1.7)*exp(-(uY-vWp.y)*9.);\n#include <opaque_fragment>')};m.customProgramCacheKey=()=>'estr'
  return M(g,m,0,0,0,gm)}
for(let k=0;k<5;k++)estrato(k)
const bg=bloques(900,gm,{edge:[.9,.55,.12]}),GC=[];for(let x=-5;x<=9;x++)for(let y=0;y<=11;y++)for(let z=-5;z<=9;z++){const X=x*.44+.22,Y=1.1+y*.44,Z=z*.44+.22;if(X<.05||Z<.05)continue;const d=((X-1.5)*.8+(Y-3.3)*.35)**2/3.6+((Y-3.3)*.9-(X-1.5)*.42)**2/2.3+((Z-1.5)**2)/3.4;const v=cl(1.12-d*.8+.22*ruido(X,Y,Z));if(v>.34&&Y<TOP(X,Z)-.4)GC.push({X,Y,Z,v,g:rnd()})}
const pt=bloques(160,gm,{r:.02}),plat=G(geo);{const m=new THREE.MeshStandardMaterial({color:0x102f52,roughness:.3,metalness:.6,envMap:ENV,envMapIntensity:.7});for(const[r,h,y]of[[7.4,.26,.13],[6.9,.24,.40]])M(new THREE.CylinderGeometry(r,r+.12,h,128),m,0,y,0,plat);const l=luz(0x4DC4D3,2.4);for(const[r,y,g]of[[7.44,.27,.03],[6.6,.54,.022]])M(new THREE.TorusGeometry(r,g,8,180).rotateX(Math.PI/2),l,0,y,0,plat)}
const ani=[];for(const[r,y,n,v]of[[8.3,1.0,40,.25],[8.9,3.6,24,-.16]]){const g=G(geo,0,y,0),m=luz(0x4DC4D3,1.5);for(let i=0;i<n;i++){if(i%6==5)continue;const a=i/n*6.283,o=M(new THREE.BoxGeometry(.03,n==40?.03:.02,r*6.283/n*.62),m,Math.cos(a)*r,0,Math.sin(a)*r,g);o.rotation.y=-a;o.castShadow=o.receiveShadow=false}g.userData.v=v;ani.push(g)}
const pv=polvo(s,220,[15,11,13],41,.045);const polV=s.children.at(-1);polV.position.set(XV,FS+7,0)
// ---------- software: placas en espiral alrededor de un testigo de perforación
const sw=G(s,XS,FS,0),PL=TX.map(t=>placa(sw,t)),DA=1.22,PI=2.75,tst=bloques(340,sw,{r:.12}),ps=polvo(sw,260,[13,14,13],55,.05);sw.children.at(-1).position.y=-6;const he=(i)=>({a:i*DA,y:-i*PI})
const aro=[];for(let i=0;i<6;i++){const o=M(new THREE.TorusGeometry(4.1,.016,6,150).rotateX(Math.PI/2),luz(0x4DC4D3,1.3),0,-i*2.75-1.45,0,sw);o.castShadow=o.receiveShadow=false;const o2=M(new THREE.TorusGeometry(1.15,.022,6,90).rotateX(Math.PI/2),luz(0xffc24a,1.2),0,-i*2.75-1.45,0,sw);o2.castShadow=o2.receiveShadow=false}
const cor=[];semilla(9);for(let i=0;i<200;i++){cor.push([6-i*.17,ruido(i*.12,3,1)*.5+.5,rnd()])}
// ---------- cámara: objetivo + esfera (distancia en escala logarítmica para que el alejamiento se sienta natural)
const k=(t,tg,az,el,d)=>({t,p:[...tg,az,el,Math.log(d)]}),O0=mac.centro.toArray()
const S1=[k(0,[O0[0],O0[1]-.012,O0[2]],1.02,.30,.74),k(2.55,[O0[0],O0[1]-.002,O0[2]],.52,.46,.40),k(T.mina,O0,.42,.50,.43),k(T.mina+.55,[O0[0]+.3,O0[1],O0[2]-.1],.36,.62,3.6),k(T.mina+1.45,[-1.5,-1.5,1.5],.62,.86,50),k(T.scan-.1,[0,-1.5,.5],-.30,.64,36),k(T.scan+.75,[0,-5,0],-.46,.50,33),
  k(T.eq+.35,[0,YB+2.4,0],-.60,.30,37),k(T.ley+.7,[0,YB+2.2,0],-.84,.17,31),k(T.pila-.45,[0,YB+1.9,0],-1.05,.20,33),k(T.pila+.25,[0,FS+2.05,0],-1.25,.30,13.2),k(T.dis,[0,FS+1.75,0],-1.52,.26,11.2),k(T.val-.50,[.3,FS+1.9,0],-1.80,.25,11.6),k(T.val+.15,[XV,FS+7.2,0],-.62,.24,37),k(T.prog-.45,[XV,FS+7.0,0],.10,.33,34.5),k(T.prog+.5,[XV,FS+8.3,0],.30,.46,35),k(T.sw-.35,[XV,FS+8.3,0],1.0,.25,30.5),k(T.sw+.06,[XV+.5,FS+4.6,.5],1.0,.24,3.2)]
const S2=[k(T.sw+.06,[XS,FS+3.5,0],-1.5,.50,34),...TS.flatMap((t,i)=>{const h=he(i),q=[XS,FS+h.y-.52,0];return[k(i?t+.02:t-.35,q,h.a-.10,.06,14.2),k((TS[i+1]??T.gr+.07)-.25,q,h.a+.13,.03,13.2)]}),k(T.gr+.23,[XS,FS-15.9,0],5*DA+.03,.05,28.5),k(T.cie-.14,[XS,FS-15.9,0],5*DA+.05,.05,27.5),k(T.cie+.02,[XS,FS-6,0],5*DA+.1,-.3,30)]
const S3=[k(T.cie+.02,[0,-14,0],.95,.25,40),k(T.cie+.75,[0,4.2,0],.95,.60,54),k(T.cta-.2,[0,4.6,0],.15,.46,46),k(DUR,[0,5.8,0],-.28,.42,41.5)]
function camara(t){const S=t<T.sw+.06?S1:t<T.cie+.02?S2:S3,p=curva(t,S,'p'),d=Math.exp(p[5]),tb=t*.9,w=d*.0035;cam.position.set(p[0]+d*Math.cos(p[4])*Math.sin(p[3])+w*ruido(tb,1,1)*2,p[1]+d*Math.sin(p[4])+w*ruido(tb,5,2)*2,p[2]+d*Math.cos(p[4])*Math.cos(p[3]));cam.up.set(.006*ruido(tb,8,3),1,0);cam.lookAt(p[0],p[1],p[2]);return{d,p}}
const co=(a,b,u)=>new THREE.Color(a).lerp(new THREE.Color(b),u)
// ---------- escena en el tiempo t
function monta(t){
  const tp=Math.floor(t*12+1e-4)/12,{d,p}=camara(t);uBoil.value=Math.floor(tp*6)
  const A=t<T.sw+.06,B=!A&&t<T.cie+.02,Z=!A&&!B
  // tierra ↔ digital
  const dg=A?ss(T.scan+.1,T.scan+.95,t):B?1:lerp(1,.30,ss(T.cie,T.cie+1.0,t))
  SC.c.value.set(0,0,0);SC.r.value=A?(t<T.scan?-1:lerp(0,70,Math.pow(lin(T.scan,T.scan+1.35,t),1.7))):Z?lerp(64,8.2,eo(lin(T.cie,T.cie+1.35,t)))+.25*Math.sin(t*1.6):70
  SC.a.value=A?.13:.30;SC.g.value=A?lerp(1,.55,ss(T.scan+1,T.scan+2,t)):.85
  tie.visible=A&&t<T.pila+.2||Z;if(tie.visible){maq.set(tp);pol(t);mac.g.visible=d<9;te.t.castShadow=te.im.castShadow=!(A&&t>T.scan+.45)}
  // yacimiento
  const vis=A&&t>T.scan&&t<T.pila+.3||Z;dig.visible=vis;by.ini();if(vis){const zS=Z?ss(T.cie+.45,T.cie+1.7,t):0,ro=Z?t*.10:0,cr=Math.cos(ro),sr=Math.sin(ro),es=Z?.74:1
    for(const c of CEL){const n=(5-c.y)/10,u=Z?back(lin(0,1,zS*1.6-n*.6-c.r*.1),1.1):back(lin(T.scan+.35+n*.55+c.r*.25,T.scan+.85+n*.55+c.r*.25,t),1.3);if(u<=0)continue
      const ov=A?ss(0,.7,t-T.ley-(c.x+6)*.05-c.r*.25):0,fz=A?Math.exp(-(((t-T.ley-.3-(c.x+6)*.05-c.r*.25)/.22)**2)):0,alto=c.v>.74,fu=A?ss(T.pila-.55,T.pila-.05,t+c.r*.3-.15):0,s0=(alto?.94:lerp(.30,.58,c.v))*u*(1-fu)*es,x=c.x*cr+c.z*sr,z=-c.x*sr+c.z*cr;const pu=.5+.5*Math.sin(t*2.2-c.y*.6+c.r2*2)
      by.pon(x*es,Z?lerp(-9,3.6,zS)+c.y*es:YB+c.y,z*es,s0,s0,s0,ley(cl(c.v+.04+.20*ov),cel),alto?1:.22+.25*c.v+.22*ov,(alto?.10:.16)+.16*pu*c.v+.9*fz,0,-ro,0)}}by.fin()
  // pila de oro
  const vp=A&&t>T.pila-.9&&t<T.val+.35;pil.visible=vp;li.m.userData.d.value=ss(T.dis,T.val+.05,t);li.m.userData.h.value=ss(T.dis-.25,T.dis+.12,t)*(.86+.14*Math.sin(t*46));li.set(vp?lin(T.pila-.32,T.pila+.42,t):0);fl.userData.t.value=t
  bits.ini();if(A&&t>T.pila-1.1&&t<T.pila+.6)for(const b of BT){const u=lin(0,1,(t-(T.pila-1.05)-b.d*.8)/.78);if(u<=0||u>=1)continue;const e=u*u*(3-2*u),w=Math.sin(e*Math.PI)*2.6,g=b.g+e*7;bits.pon(lerp(b.a[0],b.b[0],e)+Math.cos(g)*w*.5,lerp(b.a[1],b.b[1],Math.pow(e,1.25)),lerp(b.a[2],b.b[2],e)+Math.sin(g)*w*.5,b.s,b.s*1.8,b.s,cel.set(0xffb52e),1,1.7,g,g*2,0)}bits.fin()
  frag.ini();if(A&&t>T.dis&&t<T.val+.7)for(const f of FR){const u=t-T.dis-f.d;if(u<0||u>1)continue;const l=1-u;cel.set(0xffc24a).lerp(c2.set(0x4DC4D3),ss(0,.35,u));frag.pon(f.a[0]+f.v[0]*u,FS+f.a[1]+f.v[1]*u,f.a[2]+f.v[2]*u,f.s*l,f.s*l,f.s*l,cel,1,2.0,f.g*u*3,f.g,0)}frag.fin()
  // validación
  const vv=A&&t>T.dis+.2&&t<T.prog+.75;val.visible=vv;if(vv){const ba=lin(T.val+.62,T.prog-.62,t),xs=lerp(-7.6,7.8,ba*ba*(3-2*ba)),lim=lerp(-1,14,ss(T.prog-.25,T.prog+.6,t)),aq=t<T.prog-.25;fv.userData.t.value=t;const en=lin(T.dis+.35,T.val+.3,t)
    pl.position.x=xs;pl.visible=ba>0&&ba<1;plano.uniforms.uA.value=ss(0,.08,ba)*(1-ss(.92,1,ba));malla.uniforms.uA.value=ss(0,1,en);malla.uniforms.uB.value=99;malla.uniforms.uA.value*=1-ss(T.prog,T.prog+.45,t)
    bv.ini();for(const c of VC){if(!aq&&c.y<lim)continue;const ok=ss(-.2,1.5,xs-c.x-c.g*.08),e=back(cl(en*1.5-c.g*.08),1.1),al=c.v>.55,m=1-ok,ti=.5+.5*Math.sin(t*13+c.g);ley(lerp(c.ve,c.v+.05,ok),cel);let a=lerp(.62,al?1:.26,ok),em=lerp(.12,al?.22:.4,ok);if(c.mal){cel.lerp(ROJO,m);em=lerp(em,.45+1.3*ti,m);a=lerp(a,1,m)}
      const z=(al?.92:.50)*e*lerp(.86,1,ok),de=m*(c.mal?1:.42),fl0=.5*Math.exp(-(((xs-c.x-.4)/.5)**2));bv.pon(c.x+c.o[0]*de,Math.max(.6,c.y+c.o[1]*de),c.z+c.o[2]*de,z,z,z,cel,a,em+fl0*1.6,m*c.o[0]*.35,m*c.o[1]*.35,m*c.o[2]*.3)}bv.fin()
    sd.ini();for(const q of PZ){const ok=q.mal?back(lin(-.1,1.5,xs-q.x),1.4):1,m=1-ok,X=q.x+q.dx*m,Z0=q.z,Y=sup(q.x,q.z)+q.up*m,dx=q.in[0]*(.22+m*2.0)/8,dz=q.in[1]*(.22+m*2.0)/8;const nn=30;for(let i=0;i<nn;i++){const w=i/nn*q.L,x=X+dx*w,z=Z0+dz*w,y=Y-w*Math.sqrt(Math.max(.2,1-dx*dx-dz*dz));if(!aq&&y<lim)continue;if(en*1.4<i/nn)continue;const v=lv(x,y,z);ley(cl(v),cel).lerp(c2.set(0xffffff),.18);if(q.mal)cel.lerp(ROJO,cl(m)*.9);const r=.09+.10*v;sd.pon(x,y,z,r,q.L/nn*.9,r,cel,1,.55+(q.mal?cl(m)*(.6+.9*(.5+.5*Math.sin(t*13+q.g))):0),-dz,0,dx)}
      if(aq)sd.pon(X,Y+.16,Z0,.42,.16,.42,q.mal?cel.set(0xffffff).lerp(ROJO,cl(m)):cel.set(0xffffff),1,.8)}sd.fin()}
  // modelo geológico del programa
  const vg=A&&t>T.prog-.3;geo.visible=vg;if(vg){const u=ss(T.prog-.25,T.prog+.65,t);uY.value=FS+lerp(.2,10,u);gm.rotation.y=-.45+(t-T.prog)*.12;plat.scale.setScalar(Math.max(.001,eo(lin(T.prog-.3,T.prog+.3,t))));for(const g of ani){g.rotation.y=t*g.userData.v*1.6;g.scale.setScalar(Math.max(.001,back(lin(T.prog,T.prog+.7,t),1.2)))}
    bg.ini();for(const c of GC){const q=back(lin(T.mod-.5+c.Y*.13+c.g*.5,T.mod+.0+c.Y*.13+c.g*.5,t),1.3);if(q<=0)continue;const al=c.v>.66,tm=(al?.42:.25)*q;bg.pon(c.X,c.Y,c.Z,tm,tm,tm,ley(c.v+(al?.12:0),cel),al?1:.55,(al?.20:.1)+.9*Math.exp(-(((t-T.mod-.1-c.Y*.13-c.g*.5)/.18)**2)))}bg.fin()
    pt.ini();const xx=[[-2.7,2.4],[-2.6,-1.5],[.9,-2.6],[3.2,-1.3],[-1.0,.9]];xx.forEach(([x,z],j)=>{const w=eo(lin(T.prog+.7+j*.12,T.prog+1.5+j*.12,t)),y0=TOP(x,z);for(let i=0;i<8;i++){const y=y0+1.7-i*.22;if((i/8)<w)pt.pon(x,y,z,.11,.20,.11,ley(.3+.6*rnd0(j*9+i),cel),1,.8)}pt.pon(x,y0+1.95,z,.3*w,.12*w,.3*w,cel.set(0xffffff),1,.9)});pt.fin()}
  polV.visible=A&&t>T.dis;if(polV.visible)pv(t)
  // software
  sw.visible=B;if(B){ps(t);const fin=eo(lin(T.gr,T.gr+.32,t)),ca=5*DA+.04;PL.forEach((g,i)=>{const h=he(i),R=2.75,ll=back(lin(TS[i]-.42,TS[i]+.12,t),1.25),ac=t>=TS[i]-.1&&t<(TS[i+1]??99)-.15;const gi=(1-cl(ll))*2.6;let x=Math.sin(h.a)*(R+(1-ll)*4),y=h.y+(1-ll)*-1.6,z=Math.cos(h.a)*(R+(1-ll)*4),ry=h.a+gi;const e=.5+.5*cl(ll)+(ac?.03*Math.sin((t-TS[i])*3):0)
      // cierre: las seis de frente en 2×3
      const gx=(i%2?1:-1)*1.62,gy=-10.75-Math.floor(i/2)*3.15,X=Math.cos(ca)*gx+Math.sin(ca)*3.2,Zz=-Math.sin(ca)*gx+Math.cos(ca)*3.2;let da=((ca-ry+Math.PI)%(2*Math.PI)+2*Math.PI)%(2*Math.PI)-Math.PI;g.position.set(lerp(x,X,fin),lerp(y,gy,fin),lerp(z,Zz,fin));g.rotation.set(0,ry+da*fin+(ac?.10*Math.sin((t-TS[i])*2.2+.6):0)*(1-fin),0);g.scale.setScalar(Math.max(.001,e*cl((t-TS[i]+.45)*8)));g.userData.ha.scale.setScalar(1+.02*Math.sin(t*5+i))})
    tst.ini();cor.forEach(([y,v,r],i)=>{const a=i*.35+t*.35;tst.pon(0,y,0,.62,.15,.62,ley(.15+v*.85,cel),1-fin*.6,.32,0,a,0);if(i%2==0)tst.pon(Math.cos(a*1.3)*(1.35+r*.5),y,Math.sin(a*1.3)*(1.35+r*.5),.08,.08,.08,ley(v,cel),1,1.4,a,a,0)});tst.fin()}
  // luz, lente y atmósfera
  const mz=dg;mo.key.color.copy(co(0xffe6cc,0xdcecff,mz));mo.rim.color.copy(co(0xffc99a,0x38dfe8,mz));mo.dom.color.copy(co(0xe9ecf2,0xa6cdf5,mz));mo.hemi.color.copy(co(0xe6e4e6,0x8fc4e8,mz));mo.hemi.groundColor.copy(co(0x4a2c18,0x16365c,mz))
  mo.key.intensity=lerp(4.3,2.5,mz);mo.rim.intensity=lerp(.9,1.9,mz);mo.dom.intensity=lerp(1.15,1.7,mz);mo.hemi.intensity=lerp(.20,.62,mz);mo.fr.intensity=lerp(.25,.5,mz)
  mo.key.dir.set(lerp(-.95,-.62,mz),lerp(.50,.8,mz),lerp(-.05,.72,mz))
  const f=co(0x2a1f17,0x07182E,mz);s.fog.color.copy(f);s.background.copy(f);s.fog.density=d<9&&A?.012:lerp(.0095,.0085,mz);mo.lift.set(lerp(.012,.004,mz),lerp(.007,.010,mz),lerp(.003,.020,mz));mo.tv.set(lerp(.34,.06,mz),lerp(.27,.42,mz),lerp(.19,.52,mz))
  mo.vk=(d<9&&A)||B?0:.0021;if(B)mo.lift.multiplyScalar(.3);mo.foco.set(p[0],p[1],p[2]);mo.cen.set(p[0],p[1],p[2]);mo.exs=cl(d*.60,.42,30);mo.sd=mo.exs*4.5;cam.near=Math.max(.01,d*.04);cam.far=Math.max(60,d*6);cam.updateProjectionMatrix()
  mo.ap=d<9&&A?d*.006:d*lerp(.0135,.0065,mz);if(B)mo.ap=.05;mo.ex=lerp(1.12,1.12,mz);mo.sat=lerp(.90,1.06,mz);mo.vig=lerp(.72,.55,mz);mo.bl=d<9&&A?.16:lerp(.40,.55,mz)
  if(B)mo.bl=.28;if(d<2&&A)mo.foco.add(cam.position.clone().sub(mo.foco).normalize().multiplyScalar(.028));if(B){const p2=cam.position.clone().sub(V3(p[0],p[1],p[2])).normalize().multiplyScalar(2.9);mo.foco.add(p2)}
  return{A,B,Z,d}}
const _r=n=>{const x=Math.sin(n*91.7)*43758.5;return x-Math.floor(x)};function rnd0(n){return _r(n)}
// ---------- textos
const cv=document.createElement('canvas');cv.width=AN;cv.height=AL;const c=cv.getContext('2d',{alpha:false});
const TIERRA='rgb(28,15,7)'
function textos(t){
  velo(c,1290,1920,.50,1,t<T.scan+.4?'20,11,5':'7,24,46')
  const q=(o)=>({t,...o});let v=(1-ss(2.7,2.95,t));velo(c,0,760,.55*v,0,'20,11,5')
  linea(c,'¿ORO QUE',540,330,132,q({a:-.55,b:2.95,w:900,halo:TIERRA,sp:-2}));linea(c,[['NO',ORO],['EXISTE?',ORO]],540,462,132,q({a:-.40,b:2.95,w:900,halo:TIERRA,sp:-2}))
  v=ss(T.diez-.1,T.diez+.2,t)*(1-ss(T.scan+.55,T.scan+.8,t));velo(c,0,800,.62*v,0,'20,11,5')
  linea(c,'10 MILLONES',540,340,126,q({a:T.diez,b:T.eq-.22,w:900,halo:TIERRA,sp:-3}));linea(c,'DE TONELADAS',540,452,100,q({a:T.diez+.2,b:T.eq-.22,w:900,halo:TIERRA,col:ORO,sp:-2}))
  // operación
  const eb=T.pila-.22;velo(c,0,820,.55*ss(T.eq,T.eq+.3,t)*(1-ss(eb-.2,eb,t)));linea(c,'10 000 000 t',540,300,92,q({a:T.eq,b:eb,w:800,sp:-1}));linea(c,[['×',CIAN],['0.1',ORO],['g/t']],540,408,92,q({a:T.ley,b:eb,w:800,sp:-1}));linea(c,'de error en la ley',540,474,46,q({a:T.ley+.45,b:T.mil-.02,w:700}));raya(c,540,446,620,5,q({a:T.mil-.1,b:eb}));linea(c,[['=',CIAN],['1 000 kg',ORO]],540,564,118,q({a:T.mil,b:eb,w:900,sp:-2}));linea(c,'de oro contenido',540,630,46,q({a:T.mil+.2,b:eb,w:700}))
  velo(c,0,800,.5*ss(T.pila-.1,T.pila+.2,t)*(1-ss(T.val-.15,T.val,t)));linea(c,'1 TONELADA',540,350,144,q({a:T.pila+.02,b:T.val-.22,w:900,sp:-4,d:.3}));linea(c,'DE ORO',540,496,144,q({a:T.pila+.14,b:T.val-.22,w:900,col:ORO,sp:-3,d:.3}));linea(c,'sobreestimada: solo existe en el cálculo',540,572,40,q({a:T.pila+.55,b:T.val-.22,w:700}))
  v=ss(T.val,T.val+.3,t)*(1-ss(T.prog-.35,T.prog-.1,t));velo(c,0,760,.6*v);linea(c,[['VALIDA',CIAN]],540,330,140,q({a:W('valida')-.05,b:T.prog-.12,w:900,sp:-3}));linea(c,'ANTES DE ESTIMAR',540,436,84,q({a:W('antes')-.08,b:T.prog-.12,w:900,sp:-1}))
  // programa
  const pb=T.sw-.10,pa=W('Programa');v=ss(pa-.2,pa+.2,t)*(1-ss(pb-.2,pb,t));velo(c,0,900,.72*v);logo(t,T.geo-.05,pb,540,196,400);linea(c,'PROGRAMA DE ALTA ESPECIALIZACIÓN',540,336,40,q({a:pa,b:pb,w:700,col:CIAN,sp:1}))
  linea(c,'MODELAMIENTO',540,436,98,q({a:T.mod,b:pb,w:900,sp:-2}));linea(c,'GEOLÓGICO 3D',540,536,98,q({a:W('Geológico'),b:pb,w:900,sp:-2}));linea(c,'Y GEOESTADÍSTICA',540,626,80,q({a:W('Geoestadística')-.12,b:pb,w:900,sp:-1}));linea(c,'Integración de Machine Learning',540,692,40,q({a:T.geo-.1,b:pb,w:700}));linea(c,'para Recursos Mineros',540,742,40,q({a:T.geo+.05,b:pb,w:700}))
  // cierre
  if(t>T.cie){const e=ss(T.cta-.35,T.cta+.10,t),dy=e*165,x1=300,x2=780,y1=300+dy,y2=560+dy;velo(c,0,1150,(.70+.12*e)*ss(T.cie+.1,T.cie+.6,t));const dato=(x,y,a,g,p,px=130)=>{linea(c,g,x,y,px,q({a,w:900,sp:-4}));linea(c,p,x,y+58,40,q({a:a+.12,w:700,col:CIAN,sp:0}))}
    dato(x1,y1+30,T.cie+.12,[['350',BL]],'HORAS ACADÉMICAS');dato(x2,y1+30,W('9'),[['9',BL]],'CERTIFICADOS');dato(x1,y2+30,W('100'),[['100 %',BL]],'VIRTUAL');linea(c,'CLASES',x2,y2-2,84,q({a:W('clases')-.1,w:900,sp:-2}));linea(c,[['EN VIVO',CIAN]],x2,y2+84,84,q({a:W('clases')+.12,w:900,sp:-2}))
    logo(t,T.cta-.15,99,540,205,560)
    velo(c,1080,1920,.62*ss(T.cta-.1,T.cta+.3,t),1);const pu=1+.012*Math.sin((t-T.cta)*5);c.save();c.translate(540,1390);c.scale(pu,pu);c.translate(-540,-1390);linea(c,'SOLICITA MÁS',540,1370,112,q({a:T.cta,w:900,sp:-2}));linea(c,[['INFORMACIÓN',CIAN]],540,1484,112,q({a:T.cta+.45,w:900,sp:-2}));c.restore();raya(c,540,1522,760,7,q({a:T.cta+.85,col:BL}))}
  subtitulo(c,t)}
function logo(t,a,b,x,y,w){if(t<a||t>b)return;const u=eo((t-a)/.5),f=1-ei((t-(b-.25))/.25),h=w*LOGO.height/LOGO.width;c.save();c.globalAlpha=cl(u)*cl(f);const k=.94+.06*u;c.drawImage(LOGO,x-w*k/2,y-h*k/2+(1-u)*14,w*k,h*k);c.restore()}
window.DUR=DUR;window.GRUPOS=imprimeGrupos()
window.dibuja=async(t,m,q)=>{const e=monta(t);const di=Math.abs(0);const mv=u=>{camara(t+(u-.5)*.5/24)};mo.render(m,Math.round(t*24),mv);const r=mo.r.getContext();r.finish();c.drawImage(mo.r.domElement,0,0);textos(t);const b=await new Promise(z=>cv.toBlob(z,'image/jpeg',q)),a=new Uint8Array(await b.arrayBuffer());let o='';for(let i=0;i<a.length;i+=32768)o+=String.fromCharCode.apply(null,a.subarray(i,i+32768));return btoa(o)}
window.LISTO=1
