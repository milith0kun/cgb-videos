// Mina a cielo abierto en miniatura, maquinaria y utilería. Todo es geometría modelada.
import {THREE,C,clay,mano,M,G,rnd,semilla,ruido,cl,lerp,ss,texto} from './engine.js'
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js'
import {mergeGeometries} from 'three/examples/jsm/utils/BufferGeometryUtils.js'
export const RB=(x,y,z,r=.06,s=5)=>new RoundedBoxGeometry(x,y,z,s,Math.min(r,x/2-.001,y/2-.001,z/2-.001))
export const caja=(x,y,z,m,par,px=0,py=0,pz=0,r=.06,a=.012)=>M(mano(RB(x,y,z,r),a,4,px*3+py),m,px,py,pz,par)
export const cil=(r0,r1,h,m,par,x=0,y=0,z=0,n=32,a=.01)=>M(mano(new THREE.CylinderGeometry(r0,r1,h,n,3),a,4,x),m,x,y,z,par)
export const CX=5,RX=17,RZ=8.5
export function mina(esc){
  // anillo de bancos: piso plano dentro de la elipse y seis bancos hacia afuera; el frente queda abierto
  const nb=7,NA=620,pr=[];const alto=1.55
  for(let i=0;i<=10;i++)pr.push([i/10*.985,0,0])
  let d=0;for(let b=0;b<nb;b++){const y=b*alto
    for(let i=0;i<=9;i++){const u=i/9;pr.push([1+(d+u*.62)/10,y+alto*(1-Math.pow(1-u,2.1)),1])} d+=.62
    const an=b==1?2.7:1.7;for(let i=1;i<=6;i++)pr.push([1+(d+i/6*an)/10,y+alto+(i==1?.03:0),0]);d+=an}
  const P=[],K=[],I=[],n=pr.length,c1=new THREE.Color(0x1c5a6a),c2=new THREE.Color(0x0d3a4a),c3=new THREE.Color(0x2f7884),c4=new THREE.Color(0x0a5558),k=new THREE.Color()
  for(let a=0;a<=NA;a++){const th=a/NA*Math.PI*2,cs=Math.cos(th),sn=Math.sin(th)
    const fr=ss(.30,.75,sn) // frente (z+) sin paredes
    const on=1+.045*Math.sin(th*3+1)+.03*Math.sin(th*7)
    for(let i=0;i<n;i++){const[r,y,f]=pr[i];const ro=r<1?r:1+(r-1)*1
      const R=ro*on,ext=r>1?(r-1)*10:0
      let x=CX+cs*(RX*Math.min(R,on)+ext),z=sn*(RZ*Math.min(R,on)+ext),Y=y*(1-fr)
      const q=f?.20:.06;x+=q*ruido(x*1.3,Y*1.6,z*1.3)+f*.05*ruido(x*3,Y*3,z*3.7);z+=q*ruido(x*1.3+40,Y*1.6,z*1.3)+f*.05*ruido(x*3+9,Y*4,z*3.7);Y+=(f?.12:.055)*ruido(x*.9,3,z*.9)*(r<.95?.6:1)
      P.push(x,Y,z);const e=.5+.5*ruido(x*.45,Y*.7,z*.45);k.copy(f?c2:c1).lerp(f?c4:c3,e*.75);if(r<1)k.lerp(c2,.25);K.push(k.r,k.g,k.b)}}
  for(let a=0;a<NA;a++)for(let i=0;i<n-1;i++){const p=a*n+i,q=p+n;I.push(p,p+1,q,p+1,q+1,q)}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('color',new THREE.Float32BufferAttribute(K,3));g.setIndex(I);g.computeVertexNormals()
  if(g.attributes.normal.getY(5)<0){for(let i=0;i<I.length;i+=3){const q=I[i];I[i]=I[i+1];I[i+1]=q}g.setIndex(I);g.computeVertexNormals()}
  M(g,clay(0xffffff,{vc:true,bump:1.1,rough:.85}),0,0,0,esc)
  // rocas al pie de los bancos
  semilla(11);const rg=mano(new THREE.IcosahedronGeometry(1,3),.20,1.2);rg.computeVertexNormals();const N=420,im=new THREE.InstancedMesh(rg,clay(0xffffff,{bump:1.4,rough:.85}),N),mt=new THREE.Matrix4(),qa=new THREE.Quaternion(),eu=new THREE.Euler()
  for(let i=0;i<N;i++){let x,z,y=0,s;const b=i<230?0:1+Math.floor(rnd()*5),th=Math.PI*(1+rnd()*1.0)+ (rnd()-.5)*.5
      const e=b?(b*.62+[0,0,1.7,4.4,6.1,7.8][b]+rnd()*1.2):-.2-rnd()*rnd()*1.6;const on=1+.045*Math.sin(th*3+1)+.03*Math.sin(th*7)
      x=CX+Math.cos(th)*(RX*on+e);z=Math.sin(th)*(RZ*on+e);y=b*alto*(1-ss(.30,.75,Math.sin(th)));s=(b?.09:.10)+rnd()**3*(b?.26:.42)
    eu.set(rnd()*6,rnd()*6,rnd()*6);mt.compose(new THREE.Vector3(x,y+s*.35,z),qa.setFromEuler(eu),new THREE.Vector3(s*1.2,s*.85,s));im.setMatrixAt(i,mt);k.copy(c1).lerp(rnd()<.5?c3:c4,rnd());im.setColorAt(i,k)}
  im.castShadow=im.receiveShadow=true;im.frustumCulled=false;esc.add(im)
  // piedritas en el piso
  const N2=260,i2=new THREE.InstancedMesh(rg,im.material,N2);for(let i=0;i<N2;i++){const x=-10+rnd()*30,z=-5.5+rnd()*13,s=.018+rnd()**4*.075;eu.set(rnd()*6,rnd()*6,0);mt.compose(new THREE.Vector3(x,s*.3,z),qa.setFromEuler(eu),new THREE.Vector3(s*1.3,s,s));i2.setMatrixAt(i,mt);k.copy(c3).lerp(c1,rnd());i2.setColorAt(i,k)}
  i2.castShadow=i2.receiveShadow=true;i2.frustumCulled=false;esc.add(i2)
  // torres de luz
  for(const[x,z,ry]of[[-6.5,-7.0,.5],[16.5,-7.2,-.5],[15.2,-9.0,0]]){const t=G(esc,x,z<-9?1.5:0,z);t.rotation.y=ry;const mg=clay(C.gris),am=clay(C.ocre);cil(.05,.07,3.4,mg,t,0,1.7,0,12);caja(.7,.35,.5,am,t,0,.25,0);const h=G(t,0,3.4,0);h.rotation.x=.35;caja(1.0,.34,.14,mg,h);for(const q of[-.3,0,.3])cil(.12,.12,.06,clay(0xdffff8,{emi:0xaefcf0,ei:3.2}),h,q,0,.09,20,0).rotation.x=Math.PI/2}
  // conos
  semilla(5);for(const[x,z]of[[-3.4,-1.6],[-4.3,1.2],[12.6,-3.1],[13.6,-1.4]]){const c=G(esc,x,0,z);cil(.035,.14,.36,clay(C.lima),c,0,.2,0,20);cil(.085,.105,.08,clay(C.blanco),c,0,.21,0,20,0).scale.set(1.09,1,1.09);caja(.34,.05,.34,clay(C.azul),c,0,.03,0)}}
// ciclorama liso: sirve para cualquier tema
export function estudio(esc){const p=[[0,0],[7,0],[11,.05]];for(let i=1;i<=14;i++){const a=i/14*Math.PI/2;p.push([11+4*Math.sin(a),4-4*Math.cos(a)])}p.push([15,30]);const g=new THREE.LatheGeometry(p.map(q=>new THREE.Vector2(...q)),96,Math.PI*.5,Math.PI);const m=M(g,clay(C.azul,{side:2,bump:.5}),CX,0,0,esc);m.castShadow=false;M(new THREE.PlaneGeometry(80,40).rotateX(-Math.PI/2),m.material,CX,-.005,12,esc).castShadow=false}
export function camion(esc){
  const g=G(esc),am=clay(C.ocre),os=clay(0x2a221c),gr=clay(C.gris),b=G(g);g.userData.b=b
  caja(2.5,.24,.9,os,b,0,.62,0);caja(.62,.52,1.12,am,b,1.05,.92,0);caja(.52,.5,.62,am,b,.72,1.42,.22);caja(.06,.26,.46,clay(0x1f2a2e,{rough:.2,bump:.2}),b,.985,1.47,.22,.02,0)
  const s=new THREE.Shape([[-1.5,.18],[-.95,-.22],[.42,-.02],[.55,.5],[1.02,.62],[1.02,.72],[.45,.72],[-1.62,.56]].map(p=>new THREE.Vector2(...p)));const tv=new THREE.ExtrudeGeometry(s,{depth:1.22,bevelEnabled:true,bevelSize:.05,bevelThickness:.05,bevelSegments:3,steps:4});tv.translate(0,0,-.61);M(tv,am,-.02,1.12,0,b)
  semilla(4);for(let i=0;i<34;i++){const r=.12+rnd()*.17;const o=M(mano(new THREE.IcosahedronGeometry(r,2),.07,5,i),clay([0x8a5a34,0x6b4227,0xa8743f][i%3],{bump:1.4}),-1.35+rnd()*1.75,1.78+rnd()*.16,(rnd()-.5)*1.0,b);o.rotation.set(rnd()*5,rnd()*5,0)}
  for(const z of[-.38,.38])for(const y of[0])cil(.05,.05,.03,clay(0xeafffb,{emi:0xbffcf0,ei:3}),b,1.38,.86,z,16,0).rotation.z=Math.PI/2
  g.userData.r=[];for(const[x,z]of[[.95,.55],[.95,-.55],[-.72,.55],[-.72,-.55]]){const r=G(g,x,.44,z);const tg=new THREE.TorusGeometry(.29,.155,16,40);M(mano(tg,.015,5),os,0,0,0,r);cil(.2,.2,.24,am,r,0,0,0,20).rotation.x=Math.PI/2;for(let i=0;i<14;i++){const a=i/14*6.283;const t=caja(.075,.09,.30,os,r,Math.cos(a)*.43,Math.sin(a)*.43,0,.02,0);t.rotation.z=a}g.userData.r.push(r)}
  return g}
export function excavadora(esc,e=1){
  const g=G(esc),am=clay(C.ocre),os=clay(0x2a221c);g.scale.setScalar(e)
  for(const z of[-.45,.45]){caja(1.7,.4,.34,os,g,0,.22,z,.19);for(let i=0;i<9;i++)caja(.09,.45,.38,clay(0x3a3029),g,-.72+i*.18,.22,z,.03,0)}
  const t=G(g,0,.45,0);g.userData.t=t;cil(.42,.46,.12,os,t,0,.04,0);caja(1.25,.42,1.0,am,t,-.18,.32,0,.1);caja(.55,.62,.48,am,t,.28,.62,.26,.07);caja(.04,.36,.36,clay(0x1f2a2e,{rough:.2,bump:.2}),t,.56,.70,.26,.02,0);caja(.35,.4,.9,am,t,-.72,.52,0,.1)
  const br=G(t,.35,.42,-.18);br.rotation.z=.75;caja(1.7,.22,.2,am,br,.8,0,0,.07);const a2=G(br,1.6,0,0);a2.rotation.z=-1.75;g.userData.a=a2;caja(1.15,.17,.17,am,a2,.5,0,0,.06);const cu=G(a2,1.05,0,0);cu.rotation.z=-1.2;const cg=new THREE.CylinderGeometry(.3,.3,.52,22,3,false,0,Math.PI*1.15);const cc=M(mano(cg,.012,5),clay(C.gris,{side:2}),.12,0,0,cu);cc.rotation.x=Math.PI/2;for(let i=0;i<4;i++)caja(.15,.05,.05,os,cu,.12,-.3,-.19+i*.125,.01,0)
  cil(.035,.05,.75,clay(C.gris),br,.55,.17,0,12).rotation.z=Math.PI/2
  return g}
export function perforadora(esc,e=1){
  const g=G(esc),ve=clay(C.esm),os=clay(0x2a221c),gr=clay(C.gris);g.scale.setScalar(e)
  for(const z of[-.36,.36])caja(1.4,.34,.28,os,g,0,.18,z,.16);caja(1.3,.5,.8,ve,g,-.1,.62,0,.1);caja(.42,.5,.42,clay(C.blanco),g,-.45,1.05,.14,.07)
  const m=G(g,.62,.35,0);for(const z of[-.13,.13])caja(.07,2.7,.07,gr,m,0,1.35,z,.02,.004);for(let i=0;i<8;i++){const o=caja(.05,.05,.32,gr,m,0,.2+i*.34,0,.02,0);o.rotation.x=i%2?.6:-.6}g.userData.b=cil(.035,.035,2.0,clay(C.lima),m,.05,1.1,0,12,0);return g}
// maqueta sobre la mesa
export function maqueta(esc){
  const g=G(esc),ma=clay(0x1f7f86);cil(.92,.98,.14,ma,g,0,.86,0,48);cil(.16,.24,.82,clay(C.azul),g,0,.42,0,24);cil(.5,.58,.1,clay(C.azul),g,0,.05,0,36)
  const t=G(g,0,.93,0);for(let i=0;i<5;i++){const R=.8-i*.0,r0=.78-i*.13;const an=new THREE.TorusGeometry(r0-.02,.082,10,56);an.rotateX(Math.PI/2);an.scale(1,1.15,1);M(mano(an,.022,5,i),clay([0x2f6b70,0x6b4227,0xa8743f,0x17707a,0x0e4a55][i]),0,.40-i*.082,0,t)}
  cil(.80,.86,.36,clay(0x6b4227),t,0,.17,0,48).visible=true
  return g}
export function interrogacion(){const g=G();const q=texto('?',{t:2.3,mat:clay(C.turq,{rough:.5}),fondo:.26,b:1.6});g.add(q);return g}
export function engranaje(r=.4,m,n=9){const g=G(),s=new THREE.Shape();for(let i=0;i<n*4;i++){const a=i/(n*4)*6.2832,k=(i%4<2?r:r*.76);s[i?'lineTo':'moveTo'](Math.cos(a)*k,Math.sin(a)*k)}const h=new THREE.Path();h.absarc(0,0,r*.3,0,6.3,true);s.holes.push(h);const e=new THREE.ExtrudeGeometry(s,{depth:r*.35,bevelEnabled:true,bevelSize:r*.06,bevelThickness:r*.07,bevelSegments:3,curveSegments:16});e.translate(0,0,-r*.17);M(e,m,0,0,0,g);return g}
export function moneda(r=.26,m,m2){const g=G();const h=r*.28;M(mano(new THREE.CylinderGeometry(r,r,h,44,2),.008,7),m,0,0,0,g);for(const s of[1,-1]){const t=new THREE.TorusGeometry(r*.84,r*.07,8,44);t.rotateX(Math.PI/2);M(t,m2||m,0,s*h*.52,0,g);const l=texto('$',{t:r*1.05,mat:m2||m,fondo:.18});l.rotation.x=-s*Math.PI/2;l.position.set(0,s*h*.55,s*r*.38);g.add(l)}return g}
export function balanza(esc){
  const g=G(esc),A=clay(0x0c5a63),B=clay(C.esm),L=clay(C.lima),T=clay(C.turq)
  cil(.74,.86,.18,A,g,0,.09,0,48);cil(.52,.62,.14,B,g,0,.24,0,40);const co=M(mano(new THREE.LatheGeometry(new THREE.SplineCurve([[.24,.3],[.13,.6],[.17,1.2],[.10,2.2],[.15,3.0],[.09,3.12]].map(p=>new THREE.Vector2(...p))).getPoints(40),28),.015,3),A,0,0,0,g)
  cil(.2,.2,.08,L,g,0,.62,0,28)
  const v=G(g,0,3.2,0);g.userData.v=v;M(mano(new THREE.SphereGeometry(.19,28,20),.012,5),L,0,0,0,v)
  const cu=new THREE.CatmullRomCurve3([[-1.32,0,0],[-.8,.10,0],[0,.05,0],[.8,.10,0],[1.32,0,0]].map(p=>new THREE.Vector3(...p)));M(mano(new THREE.TubeGeometry(cu,48,.082,14),.012,5),B,0,0,0,v)
  g.userData.p=[-1,1].map(s=>{const p=G(g);M(new THREE.SphereGeometry(.12,20,16),T,0,0,0,p);for(let i=0;i<3;i++){const a=i/3*6.283+.5,c=new THREE.LineCurve3(new THREE.Vector3(0,0,0),new THREE.Vector3(Math.cos(a)*.60,-1.45,Math.sin(a)*.60));M(new THREE.TubeGeometry(c,2,.018,8),T,0,0,0,p)}
    const pl=new THREE.LatheGeometry([[0,-.10],[.4,-.08],[.62,.02],[.70,.12],[.65,.13],[.55,.05],[.3,.0],[0,-.01]].map(q=>new THREE.Vector2(...q)),48);M(mano(pl,.012,4),B,0,-1.5,0,p);const c=G(p,0,-1.48,0);p.userData.c=c;return p})
  g.userData.inc=a=>{v.rotation.z=a;g.userData.p.forEach((p,i)=>{const s=i?1:-1;p.position.set(s*1.32*Math.cos(a),3.2+s*1.32*Math.sin(a),0);p.rotation.z=-a*.18})};g.userData.inc(0);return g}
export function lupa(){const g=G();M(mano(new THREE.TorusGeometry(.24,.05,14,40),.008,6),clay(C.turq),0,0,0,g);M(new THREE.CylinderGeometry(.21,.21,.03,36),clay(0x9fe9ea,{rough:.12,bump:.15}),0,0,0,g).rotation.x=Math.PI/2;const m=M(mano(new THREE.CapsuleGeometry(.055,.3,6,14),.008,6),clay(C.azul),.32,-.32,0,g);m.rotation.z=Math.PI/4;return g}
export function plano(){const g=G();const s=caja(.95,.035,.62,clay(0x0f6b86),g,0,0,0,.015,.012);for(const z of[-.31,.31]){const r=cil(.06,.06,.95,clay(0x12809c),g,0,.04,z,16);r.rotation.z=Math.PI/2}const b=clay(C.blanco);for(let i=0;i<3;i++)caja(.62-i*.12,.02,.028,b,g,-.05,.035,-.15+i*.14,.008,0);return g}
export function laptop(esc,logo){
  const g=G(esc),ca=clay(0x4f7680,{rough:.5}),os=clay(0x0b2d3b);caja(2.3,.14,1.5,ca,g,0,.09,0,.07);const kb=G(g,0,.165,-.18);caja(2.02,.02,.82,os,kb,0,0,0,.01,0)
  const km=clay(0x14566a);const ks=[];for(let j=0;j<5;j++)for(let i=0;i<12;i++){const q=RB(j==4&&i==5?.13:.135,.05,.125,.02,2);q.translate(-.90+i*.1637,.025,-.32+j*.16);ks.push(q)}M(mergeGeometries(ks),km,0,0,0,kb);caja(.62,.02,.38,os,g,0,.165,.50,.01,0)
  const t=G(g,0,.17,-.72);g.userData.t=t;const p=G(t,0,0,0);caja(2.3,1.52,.10,ca,p,0,.78,0,.05);caja(2.16,1.38,.02,os,p,0,.79,.052,.01,0)
  const sc=new THREE.Mesh(new THREE.PlaneGeometry(2.04,1.26),new THREE.MeshBasicMaterial({map:logo,fog:false}));sc.position.set(0,.79,.066);p.add(sc);sc.userData.noMorph=1;g.userData.sc=sc
  g.userData.abre=a=>{t.rotation.x=lerp(Math.PI/2+.0,-.20,a)};g.userData.abre(1);return g}
export function maquetaBanco(esc){ // representación conceptual de una malla en un banco (sin parámetros)
  const g=G(esc),a=clay(0x2f6b70,{bump:1.3}),b=clay(0x6b4227,{bump:1.3});caja(1.5,.30,1.15,b,g,0,.15,0,.06,.05);caja(1.32,.32,.8,a,g,0,.43,-.14,.06,.04);g.userData.k=[];for(let j=0;j<3;j++)for(let i=0;i<5;i++){const q=G(g,-.5+i*.25+(j%2?.06:-.06),.59,-.40+j*.25);cil(.062,.062,.02,clay(0x0b2d3b),q,0,0,0,18,0);cil(.022,.022,.20,clay(C.lima),q,0,.1,0,10,0);M(new THREE.SphereGeometry(.05,16,12),clay(C.lima),0,.22,0,q);g.userData.k.push([q,i+j])}return g}
export function calculadora(esc){const g=G(esc);caja(.78,1.05,.2,clay(C.esm),g,0,.53,0,.08);caja(.60,.24,.04,clay(0x9fe9ea,{rough:.3}),g,0,.84,.10,.02,.004);for(let j=0;j<3;j++)for(let i=0;i<3;i++)caja(.15,.13,.08,clay(i==2?C.lima:C.blanco),g,-.2+i*.2,.58-j*.18,.11,.03,.004);return g}
export function calendario(esc){
  const g=G(esc),az=clay(0x0a3a52),te=clay(C.esm),bl=clay(0xdfeceb);caja(2.3,2.5,.26,az,g,0,1.32,0,.09,.02);caja(2.3,.56,.30,te,g,0,2.36,.01,.08,.02)
  for(const s of[-.62,.62]){const a=M(new THREE.TorusGeometry(.13,.042,10,26),clay(C.blanco),s,2.66,.02,g);a.rotation.y=Math.PI/2}
  const m=texto('ENERO 2027',{t:.27,mat:clay(C.blanco),fondo:.25});m.position.set(0,2.26,.18);g.add(m);caja(2.06,1.80,.05,bl,g,0,1.13,.145,.02,.006)
  // cuadrícula real de enero de 2027: el 1 cae en viernes
  const cu=G(g,0,0,.185);g.userData.dia=null;const mq=clay(0x0c5a63),ro=clay(C.lima);for(let d=1;d<=31;d++){const k=d+3,c=k%7,f=Math.floor(k/7);const q=caja(.225,.225,.05,d==8?ro:mq,cu,-.84+c*.28,1.80-f*.285,0,.035,.003);if(d==8){g.userData.dia=q}const n=texto(String(d),{t:.115,mat:clay(d==8?C.azul:C.blanco),fondo:.2,b:.6});n.position.set(-.84+c*.28,1.76-f*.285,.035);cu.add(n)}
  g.userData.hojas=[];const nm=['OCTUBRE','NOVIEMBRE','DICIEMBRE'];for(let i=0;i<3;i++){const h=G(g,0,2.08,.20+.022*(3-i));const H=RB(2.08,1.84,.02,.008,2);H.translate(0,-.93,0);const p=H.attributes.position;h.userData.p0=p.array.slice();const o=M(H,clay([0xcfe3e2,0xe6f1f0,0xbfd9d8][i],{side:2}),0,0,0,h);const tx=texto(nm[i],{t:.25,mat:mq,fondo:.12,b:.6});tx.position.set(0,-.98,.03);h.add(tx);h.userData.g=H;g.userData.hojas.push(h)}
  g.userData.pasa=(i,u)=>{const h=g.userData.hojas[i];h.visible=u<1;h.rotation.x=-u*2.9;const p=h.userData.g.attributes.position,a=h.userData.p0;for(let k=0;k<p.count;k++){const y=a[k*3+1];p.setZ(k,a[k*3+2]+Math.sin(u*Math.PI)*.35*(y/1.84)**2)}p.needsUpdate=true}
  return g}
export function boton(esc){const g=G(esc);const a=caja(3.5,.34,2.1,clay(0x0a3a52),g,0,.17,0,.16,.02);const b=G(g,0,.32,0);caja(3.0,.60,1.66,clay(C.turq,{rough:.5}),b,0,.30,0,.26,.022);g.userData.b=b;return g}

export function detonador(esc){const g=G(esc),am=clay(C.ocre),os=clay(0x2a221c);caja(.62,.52,.44,am,g,0,.26,0,.06,.004);caja(.66,.09,.48,os,g,0,.06,0,.03,.002);caja(.30,.16,.03,clay(C.blanco),g,0,.30,.225,.02,0);const v=G(g,0,.52,0);g.userData.v=v;cil(.035,.035,.52,clay(C.gris),v,0,.20,0,16,0);const m=cil(.05,.05,.56,clay(0xd8452e),v,0,.46,0,18,0);m.rotation.z=Math.PI/2;g.userData.baja=u=>{v.position.y=.52-.30*u};return g}
export const roca=r=>{const g=mano(new THREE.IcosahedronGeometry(r,4),r*.42,2.6/r*.42,5);g.scale(1.25,.9,1.05);g.computeVertexNormals();return g}
