import * as T from 'three'
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js'
export const PI=Math.PI,tau=2*PI,sin=Math.sin,cos=Math.cos,V=(x,y,z)=>new T.Vector3(x,y,z)
let seed=20261218
export function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
export const clamp=x=>Math.min(1,Math.max(0,x)),ease=x=>1-(1-clamp(x))**3,smooth=x=>clamp(x)**2*(3-2*clamp(x)),pop=x=>1+2.2*(clamp(x)-1)**3+1.2*(clamp(x)-1)**2
export function group(p,x=0,y=0,z=0){let a=new T.Group;p.add(a);a.position.set(x,y,z);return a}
export const mat=(color,metalness=.18,roughness=.32,opt={})=>new T.MeshStandardMaterial({color,metalness,roughness,...opt})
export const flat=(color,opt={})=>new T.MeshBasicMaterial({color,...opt})
export function obj(p,g,m,x=0,y=0,z=0){let a=new T.Mesh(g,m);a.position.set(x,y,z);a.castShadow=a.receiveShadow=true;p.add(a);return a}
export const box=(p,w,h,d,r,m,...pos)=>obj(p,new RoundedBoxGeometry(w,h,d,3,r),m,...pos)
export const ball=(p,r,m,...pos)=>obj(p,new T.SphereGeometry(r,42,30),m,...pos)
export const cyl=(p,r,h,m,...pos)=>obj(p,new T.CylinderGeometry(r,r,h,96),m,...pos)
export const tor=(p,r,d,m,...pos)=>obj(p,new T.TorusGeometry(r,d,10,96),m,...pos)
export const wire=(p,pts,r,m)=>obj(p,new T.TubeGeometry(new T.CatmullRomCurve3(pts.map(a=>V(...a))),64,r,7,false),m)
export const silver=mat(0xe5f3ff,.86,.195),white=mat(0xf9fcff,.13,.27),gold=mat(0xffc36c,.83,.25),blue=mat(0x0d49a0,.56,.23),ink=mat(0x082658,.39,.28),ice=mat(0x41c3d8,.55,.19),chrome=mat(0xcad8f3,.96,.105)
export function imgTex(im){let map=new T.Texture(im);map.colorSpace=T.SRGBColorSpace;map.anisotropy=8;map.needsUpdate=true;return map}
export function art(w,h,draw){let c=document.createElement('canvas');c.width=w;c.height=h;draw(c.getContext('2d'),w,h);return imgTex(c)}
export function label(p,map,w,h,...pos){let a=obj(p,new T.PlaneGeometry(w,h),flat(0xffffff,{map,transparent:true,depthWrite:false}),...pos);a.castShadow=false;a.receiveShadow=false;return a}
export function txt(c,str,x,y,sz,col,wt=800,max=1900,align='center'){c.font=wt+' '+sz+'px Mont';c.textAlign=align;c.textBaseline='middle';c.fillStyle=col;c.fillText(str,x,y,max)}
export function rect(c,x,y,w,h,r,col){c.fillStyle=col;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()}
export function star(c,x,y,r,col,n=4,f=.26){c.fillStyle=col;c.beginPath();for(let i=0;i<n*2;i++){let a=i*PI/n,s=i%2?r*f:r;c.lineTo(x+s*sin(a),y-s*cos(a))}c.closePath();c.fill()}
export function halo(a=1,hard=0){return art(128,128,c=>{let g=c.createRadialGradient(64,64,0,64,64,64);g.addColorStop(0,'rgba(255,255,255,'+a+')');g.addColorStop(hard||.21,'rgba(255,255,255,'+(hard?.85:.42)*a+')');g.addColorStop(1,'rgba(255,255,255,0)');c.fillStyle=g;c.fillRect(0,0,128,128)})}
export const glow=halo(),dot=halo(1,.64)
export function sprite(p,map,color,x,y,z,s,alpha=1,blend=T.AdditiveBlending){let a=new T.Sprite(new T.SpriteMaterial({map,color,transparent:true,opacity:alpha,blending:blend,depthWrite:false}));a.position.set(x,y,z);a.scale.setScalar(s);p.add(a);return a}
export function studio(r,s){
 const w=1024,h=512,arr=new Float32Array(w*h*4)
 for(let j=0;j<h;j++)for(let i=0;i<w;i++){
 let u=i/w,v=j/h,o=(j*w+i)*4
 const strip=(x,y,b,d)=>Math.exp(-(Math.abs((u-x)/b)**4)-Math.abs((v-y)/d)**4)
 let l=.055+v*.26+strip(.23,.67,.038,.16)*6+strip(.333,.72,.085,.08)*3+strip(.69,.68,.055,.14)*4.6+strip(.05,.52,.016,.21)*5+strip(.46,.56,.042,.17)*2+strip(.48,.94,.6,.05)*2+strip(.82,.41,.08,.02)*3+strip(.45,.3,.6,.04)*.75
 let t=strip(.93,.62,.035,.08)*4,b=strip(.625,.45,.15,.025)*1.6
 arr[o]=l*.8+t;arr[o+1]=l*.94+t*.65+b*.6;arr[o+2]=l*1.12+t*.34+b;arr[o+3]=1
 }
 let env=new T.DataTexture(arr,w,h,T.RGBAFormat,T.FloatType);env.mapping=T.EquirectangularReflectionMapping;env.needsUpdate=true
 let pm=new T.PMREMGenerator(r);s.environment=pm.fromEquirectangular(env).texture;s.environmentIntensity=.84;pm.dispose();env.dispose()
 let key=new T.DirectionalLight(0xfff2dd,1.6);key.position.set(-4,7,4);key.castShadow=true
 Object.assign(key.shadow.camera,{left:-4,right:4,bottom:-4,top:5,near:.5,far:20});key.shadow.mapSize.set(2048,2048);key.shadow.bias=-.00025;key.shadow.normalBias=.007;key.shadow.radius=4;s.add(key)
 let fill=new T.DirectionalLight(0x83ccff,1.65);fill.position.set(5,4,-4);s.add(fill)
 s.add(new T.HemisphereLight(0xe4f4ff,0xbbcdee,.5))
}
export function ribbon(p,pts,w,m,axis=[0,0,1],twist=0,thin=false){
 let path=new T.CatmullRomCurve3(pts.map(a=>V(...a))),vers=[],uv=[],ids=[],N=74,M=6
 for(let i=0;i<=N;i++){
 let t=i/N,q=path.getPoint(t),tan=path.getTangent(t),ac=V(...axis)
 ac.addScaledVector(tan,-tan.dot(ac)).normalize().applyAxisAngle(tan,twist*(t-.45));let normal=tan.clone().cross(ac)
 for(let j=0;j<=M;j++){
 let v=j/M-.5,ww=w*(thin?.12+.88*sin(PI*t)**.48:.65+.35*sin(PI*t))
 let a=q.clone().addScaledVector(ac,v*ww).addScaledVector(normal,ww*.09*(1-4*v*v))
 vers.push(...a.toArray());uv.push(t,j/M)
 if(i&&j){let k=i*(M+1)+j;ids.push(k-M-2,k-1,k,k,k-M-1,k-M-2)}
 }}
 let g=new T.BufferGeometry;g.setIndex(ids);g.setAttribute('position',new T.Float32BufferAttribute(vers,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.computeVertexNormals()
 m.side=T.DoubleSide;return obj(p,g,m)
}
const satin=art(256,256,c=>{c.fillStyle='#eef4ff';c.fillRect(0,0,256,256);for(let y=0;y<256;y+=2){c.fillStyle='rgba(45,63,94,'+(.05+rand()*.1)+')';c.fillRect(0,y,256,1)}for(let y of [8,244]){c.fillStyle='#96a6bd';c.fillRect(0,y,256,3);c.fillStyle='#fff';c.fillRect(0,y+4,256,2)}})
const foil=mat(0xffffff,.74,.235,{map:satin})
const wrap=art(768,768,c=>{c.fillStyle='#ffffff';c.fillRect(0,0,768,768);for(let i=0;i<36000;i++){c.fillStyle='rgba(0,0,0,'+rand()*.14+')';c.fillRect(rand()*768,rand()*768,2,2)}for(let j=0;j<8;j++)for(let i=0;i<8;i++)star(c,i*96+(j%2)*48,j*96+48,12,'#c4dae9',4,.32)})
export function present(p,color=0x093575,belt=foil){
 let g=group(p),base=group(g),lid=group(g,0,1.45,0),paper=mat(color,.32,.32,{map:wrap}),edge=mat(color,.48,.225)
 box(base,2,.15,2,.03,paper,0,.08,0)
 for(let i=0;i<4;i++){
 let a=group(base);a.rotation.y=PI*i/2
 box(a,2,1.42,.075,.021,paper,0,.72,.961)
 box(a,.35,1.44,.014,.005,belt,0,.72,1.003)
 for(let x of [-1,1])box(a,.009,1.42,.005,.001,silver,x*.15,.72,1.011)
 for(let y of [.072,.10,1.387])box(a,1.97,.009,.006,.002,gold,0,y,1.002)
 let b=group(lid);b.rotation.y=a.rotation.y;box(b,.356,.34,.018,.006,belt,0,.08,1.065)
 box(b,2.08,.018,.01,.003,silver,0,-.052,1.064)
 }
 box(lid,2.13,.33,2.13,.043,edge,0,.08,0)
 for(let i=0;i<2;i++){let a=group(lid);a.rotation.y=i*PI/2;box(a,.356,.023,2.13,.009,belt,0,.245+i*.009,0)}
 let bow=group(lid,0,.275,0);bow.rotation.y=-.24
 for(let d of [-1,1]){
 for(let k=0;k<2;k++){
 let b=group(bow);b.rotation.y=(k?.99:-.12)*d+.19
 let a=k?.76:1
 ribbon(b,[[0,.12,0],[.29*d*a,.43*a,0],[.62*d*a,.59*a,0],[.86*d*a,.51*a,0],[.87*d*a,.27*a,0],[.61*d*a,.093,.02],[.24*d*a,.078,.03],[0,.10,0]],.34,belt,[0,0,1],d*1.31)
 }
 ribbon(bow,[[0,.12,.04],[d*.28,.15,.3],[d*.49,.045,.61],[d*.68,.108,.85],[d*.81,-.025,1.15],[d*.86,-.3,1.24]],.32,belt,[1,0,0],-.68*d)
 }
 box(bow,.33,.31,.42,.105,belt,0,.175,.035).rotation.z=.12
 return {g,lid,base}
}
export function bauble(p,r,m,x,y,z){
 let a=group(p,x,y,z);ball(a,r,m)
 let cap=cyl(a,r*.23,r*.21,gold,0,r,0);tor(a,r*.126,r*.025,gold,0,r*1.21,0)
 for(let j of [-1,1])tor(a,r*.229,r*.018,silver,0,r*(1+.08*j),0).rotation.x=PI/2
 a.rotation.z=rand()*2-1;return a
}
