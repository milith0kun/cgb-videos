// Ingeniero de plastilina: un único modelo para todo el corto; solo cambia la pose.
import {THREE,C,clay,mano,M,G,cl,lerp} from './engine.js'
const V=(x,y,z)=>new THREE.Vector3(x,y,z),S=(r,a=32,b=24)=>new THREE.SphereGeometry(r,a,b)
const torno=(p,n=36,a=0,l=Math.PI*2)=>new THREE.LatheGeometry(new THREE.SplineCurve(p.map(q=>new THREE.Vector2(...q))).getPoints(36),n,a,l)
export const REP={x:0,y:0,z:0,ry:0,sq:1,lean:0,tilt:0,tw:0,hy:0,hp:0,hr:0,ex:0,ey:0,lid:.12,bl:0,br:0,bt:0,mw:1,ms:.5,mo:0,hL:[-.5,.55,.16],hR:[.5,.55,.16],fL:[-.17,0,0],fR:[.17,0,0],pt:0,ab:0}
export class Ingeniero{
  constructor(esc,o={}){ // o: casco, tiras (false para quitarlos), piel, pelo, ropa, chaleco
    const m=this.m={piel:clay(o.piel??0xf0b28c,{bump:.5}),piel2:clay(0xb97a55,{bump:.9}),azul:clay(o.ropa??0x12435f),vest:clay(0x0fa79c),lima:clay(C.lima,{bump:.7}),blanco:clay(0xe9f0ef,{bump:.8}),bota:clay(0x0b2d3b),suela:clay(0x15181a),guante:clay(o.piel??0xf0b28c,{bump:.5}),ojo:clay(0xf6f8f6,{bump:.12,rough:.28}),iris:clay(0x3b2412,{bump:.1,rough:.25}),pup:clay(0x050505,{bump:0,rough:.15}),luz:new THREE.MeshBasicMaterial({color:0xffffff}),pelo:clay(o.pelo??0x3a2822,{bump:.8}),boca:clay(0x2a1210,{bump:.3}),lengua:clay(0x9a4a44,{bump:.5}),turq:clay(C.turq,{emi:C.turq,ei:.35})}
    const r=this.raiz=G(esc),b=this.cuerpo=G(r)
    // torso y chaleco
    const T=this.torso=G(b,0,.62,0)
    M(mano(torno([[0,-.08],[.27,-.06],[.345,.08],[.35,.28],[.31,.48],[.2,.60],[.0,.63]]),.02,4),m.azul,0,0,0,T)
    const vs=[[.300,-.06],[.385,.02],[.402,.16],[.395,.32],[.35,.49],[.235,.605]]
    M(mano(torno(vs,48,.26,Math.PI*2-.52),.018,4),clay(o.chaleco??0x0fa79c,{side:2}),0,0,0,T)
    const tira=(y,ra,h)=>{const g=new THREE.TorusGeometry(ra,h,10,60,Math.PI*2-.56);g.rotateZ(Math.PI/2+.28);g.rotateX(Math.PI/2);g.scale(1,1.5,1);M(mano(g,.008,6),m.lima,0,y,0,T)}
    if(o.tiras!==false){tira(.10,.395,.024);tira(.27,.402,.024)
    for(const s of[-1,1]){const c=new THREE.CatmullRomCurve3([V(s*.2,.30,.355),V(s*.215,.44,.315),V(s*.2,.585,.14),V(s*.2,.585,-.12),V(s*.215,.44,-.32),V(s*.2,.30,-.36)]);const g=new THREE.TubeGeometry(c,30,.03,8);M(g,m.lima,0,0,0,T)}}
    M(new THREE.CapsuleGeometry(.012,.5,4,8),m.blanco,0,.23,.375,T).rotation.x=-.1
    const cre=M(mano(new THREE.BoxGeometry(.13,.10,.03,6,6,2),.006,9),m.blanco,.2,.40,.36,T);cre.rotation.x=-.28;cre.rotation.y=.4
    M(mano(new THREE.CylinderGeometry(.12,.14,.16,20),.01,5),m.piel,0,.62,.0,T)
    for(const s of[-1,1])M(mano(S(.155),.006,6),m.azul,s*.285,.45,0,T)
    // cabeza grande y lisa, ojos ovalados pequeños (estilo de la referencia del usuario)
    const h=this.cab=G(T,0,.66,0),hg=S(.56,64,48);hg.scale(1.04,.90,.97)
    M(mano(hg,.008,2.4),m.piel,0,.46,0,h)
    for(const s of[-1,1]){const o=M(mano(S(.125),.006,6),m.piel,s*.575,.40,-.03,h);o.scale.set(.62,1,.8)}
    // pelo acolchado que asoma bajo el casco
    const pe=(x,y,z,r,a,b,c,rz=0)=>{const o=M(mano(S(r,32,24),.012,5,x*3),m.pelo,x,y,z,h);o.scale.set(a,b,c);o.rotation.z=rz}
    pe(0,.52,-.12,.54,1.03,.86,.96)
    for(const s of[-1,1]){pe(s*.485,.60,-.02,.19,.45,.85,1.15,0);if(o.casco!==false){pe(s*.44,.655,.20,.17,.62,.60,1.25,0);pe(s*.29,.655,.375,.15,1.35,.62,.72,s*.38)}}
    this.ojos=[-1,1].map(s=>{const g=G(h);M(S(.062,28,20),m.pup,0,0,0,g).scale.set(.78,1.18,.42);const l=M(S(.013,10,8),m.luz,.014,.034,.024,g);l.castShadow=false;return{g,s}})
    this.cejas=[-1,1].map(s=>M(mano(new THREE.CapsuleGeometry(.021,.10,6,14),.004,9),m.pelo,0,0,0,h))
    this.boca=G(h)
    if(o.casco===false){pe(0,.72,-.10,.50,1.06,.62,1.0);pe(0,.80,.26,.24,1.5,.55,.7)}
    // casco
    const k=this.casco=G(h,0,.70,-.05);k.visible=o.casco!==false;k.rotation.x=-.16;k.scale.set(1.17,1.08,1.17)
    M(mano(torno([[.50,-.035],[.515,-.02],[.482,.12],[.38,.30],[.2,.415],[0,.44]],56),.012,3),m.blanco,0,0,0,k)
    const al=torno([[.49,-.045],[.56,-.055],[.60,-.04],[.60,-.015],[.55,.005],[.49,.01]],56),ap=al.attributes.position
    for(let i=0;i<ap.count;i++){const z=ap.getZ(i),x=ap.getX(i);if(z>0){const q=Math.max(0,z/Math.hypot(x,z));ap.setZ(i,z*(1+.24*q*q));ap.setY(i,ap.getY(i)-.045*q*q)}}
    M(mano(al,.008,4),m.blanco,0,0,0,k)
    for(const s of[-1,0,1]){const c=new THREE.CatmullRomCurve3([-1.05,-.6,-.1,.4,.85].map(a=>V(s*.15,Math.cos(a)*.445-.005-Math.abs(s)*.03,Math.sin(-a)*.505)));M(new THREE.TubeGeometry(c,26,s?.026:.036,10),m.blanco,0,0,0,k)}
    const ci=new THREE.TorusGeometry(.505,.021,8,60);ci.rotateX(Math.PI/2);ci.scale(1,1.7,1);M(ci,m.turq2||(m.turq2=clay(C.esm)),0,.055,0,k)
    const la=G(k,0,.17,.475);la.rotation.x=-.30;M(mano(new THREE.CylinderGeometry(.095,.105,.09,24),.006,6),m.azul,0,0,0,la).rotation.x=Math.PI/2;const lf=M(new THREE.CylinderGeometry(.07,.07,.02,24),m.turq,0,0,.05,la);lf.rotation.x=Math.PI/2
    // extremidades
    this.lim=G(r);this.manos=[-1,1].map(s=>{const g=G(b);M(mano(S(.125),.006,6),m.guante,0,0,0,g);const pu=M(mano(new THREE.TorusGeometry(.095,.04,12,28).rotateX(Math.PI/2),.004,8),m.azul,0,.10,0,g)
      const D=[];for(let i=0;i<3;i++){const d=G(g,(i-1)*.062,-.075,.02);M(new THREE.CapsuleGeometry(.044,.05,6,14),m.guante,0,-.035,0,d);D.push(d)}
      const pg=G(g,-s*.10,-.02,.04);M(new THREE.CapsuleGeometry(.046,.045,6,14),m.guante,0,-.02,0,pg);pg.rotation.z=-s*.8
      return{g,D,pg,s}})
    this.pies=[-1,1].map(s=>{const g=G(r);const bo=S(.17,28,20),q=bo.attributes.position;for(let i=0;i<q.count;i++){const z=q.getZ(i);q.setXYZ(i,q.getX(i)*.86,Math.max(-.06,q.getY(i)*(z>0?.82:1)),z*1.35+.05)}
      M(mano(bo,.012,6),m.bota,0,.11,0,g);const su=M(mano(new THREE.CylinderGeometry(.17,.175,.055,28),.006,6),m.suela,0,.03,.05,g);su.scale.set(.92,1,1.36);M(mano(new THREE.CylinderGeometry(.115,.125,.13,20),.008,6),m.bota,0,.22,-.04,g);return g})
    this.tubos=[]}
  tubo(a,b,c,r0,r1,mat){const cu=new THREE.CatmullRomCurve3([a,a.clone().lerp(b,.55),b,b.clone().lerp(c,.45),c]),g=new THREE.TubeGeometry(cu,22,1,14),p=g.attributes.position,q=new THREE.Vector3()
    for(let i=0;i<=22;i++){cu.getPointAt(i/22,q);const r=lerp(r0,r1,i/22)*(1+.015*Math.sin(i*1.3));for(let j=0;j<=14;j++){const k=i*15+j;p.setXYZ(k,q.x+(p.getX(k)-q.x)*r,q.y+(p.getY(k)-q.y)*r,q.z+(p.getZ(k)-q.z)*r)}}
    g.computeVertexNormals();const o=M(g,mat,0,0,0,this.lim);this.tubos.push(o)}
  pose(o){
    const P={...REP,...o};this.P=P
    for(const t of this.tubos){t.geometry.dispose();this.lim.remove(t)}this.tubos=[]
    const r=this.raiz;r.position.set(P.x,P.y,P.z);r.rotation.y=P.ry
    const b=this.cuerpo,k=1/Math.sqrt(P.sq);b.scale.set(k,P.sq,k);b.position.set(0,0,0);b.position.y=P.ab
    this.torso.rotation.set(P.lean,P.tw,P.tilt);this.cab.rotation.set(P.hp,P.hy,P.hr,'YXZ')
    const sup=(x,y,o=0)=>{const q=Math.max(.02,1-(x/.5824)**2-((y-.46)/.504)**2);return V(x,y,Math.sqrt(q)*.543+o)}
    const pega=(o,x,y,d)=>{o.position.copy(sup(x,y,d));o.rotation.set(-(y-.46)*1.9,Math.asin(cl(x/.60,-1,1)),0)}
    const ab=1-cl((P.lid-.1)/.8),gr=P.lid<.05?1.22:1
    for(const e of this.ojos){pega(e.g,e.s*.205+cl(P.ex,-1,1)*.05,.415+cl(P.ey,-1,1)*.04,.004);e.g.scale.set(gr*(1+.25*(1-ab)),gr*Math.max(.16,ab),1)}
    this.cejas.forEach((c,i)=>{const s=i?1:-1,q=i?P.br:P.bl;pega(c,s*.205+cl(P.ex,-1,1)*.02,.545+q*.055,.008);c.rotation.z=Math.PI/2+s*(-.10-P.bt*.42)+(q>.5?s*.10:0)})
    // boca de reemplazo, pequeña
    for(const q of[...this.boca.children]){q.geometry.dispose();this.boca.remove(q)}
    const w=.085*P.mw,pt=(u,dy)=>sup(u*w+cl(P.ex,-1,1)*.015,.265+P.ms*.035*(u*u-.35)+dy*(1-u*u),.004)
    if(P.mo>.06){const h=.095*P.mo,g=new THREE.BufferGeometry(),pos=[],ix=[];for(let i=0;i<=16;i++)for(const f of[0,.33,.66,1]){const q=pt(i/8-1,lerp(.008,-h,f));pos.push(q.x,q.y,q.z+.004)}
      for(let i=0;i<16;i++)for(let j=0;j<3;j++){const a=i*4+j;ix.push(a,a+1,a+4,a+1,a+5,a+4)}g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setIndex(ix);g.computeVertexNormals();M(g,this.m.boca,0,0,0,this.boca).material.side=2
      const le=[];for(let i=0;i<=6;i++){const q=pt((i/3-1)*.5,-h*.84);le.push(q)}M(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(le),12,Math.min(.016,h*.3),8),this.m.lengua,0,0,0,this.boca)
    }else{const l=[];for(let i=0;i<=10;i++)l.push(pt(i/5-1,0));M(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(l),24,.0115,8),this.m.boca,0,0,0,this.boca)}
    // brazos y piernas (codos por cinemática inversa)
    r.updateMatrixWorld(true);const inv=r.matrixWorld.clone().invert(),dt=this.torso.matrixWorld
    this.manos.forEach((h,i)=>{const s=i?1:-1,H=V(...(i?P.hR:P.hL)),sh=V(s*.30,.46,0).applyMatrix4(dt).applyMatrix4(inv)
      H.y+=P.ab;const L=.43,d=H.clone().sub(sh);if(d.length()>L*1.97)H.copy(sh).addScaledVector(d,L*1.97/d.length());const D=H.distanceTo(sh),q=Math.sqrt(Math.max(.0004,L*L-D*D/4))
      const e=sh.clone().add(H).multiplyScalar(.5),n=H.clone().sub(sh).normalize(),po=V(s*.75,-.55,-.45);po.addScaledVector(n,-po.dot(n)).normalize();e.addScaledVector(po,q)
      this.tubo(sh,e,H,.145,.112,this.m.azul)
      h.g.position.copy(H).sub(V(0,b.position.y,0));h.g.position.y/=P.sq;h.g.position.x/=k;h.g.position.z/=k
      const dir=H.clone().sub(e).normalize();h.g.quaternion.setFromUnitVectors(V(0,-1,0),dir);h.g.scale.set(1/k,1/P.sq,1/k)
      const apu=i?P.pt:0;if(apu>.5)h.g.quaternion.setFromUnitVectors(V(0,-1,0),V(.12,1,.10).normalize());h.D.forEach((x,j)=>{x.rotation.x=apu>.5?(j==(1)?0:-1.9):-.35;x.position.z=apu>.5&&j!=1?.05:.02;apu>.5&&j==1?x.scale.set(1.15,2.1,1.15):x.scale.setScalar(1)})})
    this.pies.forEach((f,i)=>{const s=i?1:-1,a=i?P.fR:P.fL;f.position.set(...a);f.rotation.x=a[3]||0
      const ca=V(s*.17,.60*P.sq+P.ab,0),an=V(a[0],a[1]+.24,a[2]-.04),L=.235,D=Math.min(ca.distanceTo(an),.46),q=Math.sqrt(Math.max(.0002,L*L-D*D/4)),ro=ca.clone().add(an).multiplyScalar(.5).add(V(s*.02,0,q))
      this.tubo(ca,ro,an,.15,.118,this.m.azul)})
    r.updateMatrixWorld(true)}}
