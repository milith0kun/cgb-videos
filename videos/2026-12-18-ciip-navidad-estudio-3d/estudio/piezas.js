import * as T from 'three'
import {Font} from 'three/examples/jsm/loaders/FontLoader.js'
import {TTFLoader} from 'three/examples/jsm/loaders/TTFLoader.js'
import {TextGeometry} from 'three/examples/jsm/geometries/TextGeometry.js'
import {group,obj,silver,white,gold,blue,ice,ink,chrome,mat,flat,box,ball,cyl,tor,label,bauble,PI,tau,sin,cos,rand,clamp,smooth,ease,pop,present,art,sprite,glow,dot,ribbon,wire,txt,rect,star} from './taller.js'
export function copo(p){
 let a=group(p)
 for(let i=0;i<6;i++){
 let branch=group(a);branch.rotation.z=i*PI/3
 box(branch,.085,.97,.08,.03,silver,0,.647,0)
 box(branch,.024,.93,.02,.009,flat(0x97fbff),0,.64,.042)
 for(let j of [1,-1])for(let k of [0,1]){
 let q=group(branch,0,.54+.24*k,0);q.rotation.z=j*.88
 box(q,.076,.36,.068,.03,silver,0,.155,0)
 ball(q,.066,k?gold:ice,0,.33,0)
 }
 obj(branch,new T.OctahedronGeometry(.11),ice,0,1.12,0)
 }
 cyl(a,.517,.155,blue).rotation.x=PI/2;tor(a,.5,.035,gold,0,0,.071);tor(a,.542,.034,chrome)
 label(a,art(480,480,c=>{txt(c,'</>',240,249,180,'white',800,346)}),1.1,1.1,0,0,.082)
 sprite(a,glow,0x78e6ff,0,0,-.14,3.45,.67)
 return a
}
export function etiqueta(p){
 let a=group(p),s=new T.Shape
 s.moveTo(-1.79,0);s.lineTo(-1.31,.639);s.quadraticCurveTo(-1.26,.707,-1.16,.707);s.lineTo(1.529,.707);s.quadraticCurveTo(1.7,.707,1.7,.539);s.lineTo(1.7,-.539);s.quadraticCurveTo(1.7,-.707,1.529,-.707);s.lineTo(-1.16,-.707);s.quadraticCurveTo(-1.26,-.707,-1.31,-.639);s.closePath()
 let hole=new T.Path;hole.absarc(-1.378,0,.14,0,tau,false);s.holes.push(hole)
 obj(a,new T.ExtrudeGeometry(s,{depth:.116,bevelThickness:.045,bevelSize:.042,bevelSegments:5}),[mat(0xedf8ff,.12,.38),gold],0,0,-.07)
 tor(a,.139,.04,gold,-1.378,0,.078)
 wire(a,[[-1.38,0,-.18],[-1.38,0,.13],[-1.55,.12,.28],[-1.91,.66,.06],[-1.7,1.15,-.25],[-1.25,1.1,-.39],[-1.18,.79,-.3],[-1.38,0,-.18]],.027,gold)
 ribbon(a,[[-1.35,0,-.1],[-1.95,-.17,.07],[-2.06,-.62,.29],[-1.61,-.92,.46],[-1.28,-1.54,.7]],.174,blue,[0,0,1],5,true)
 let map=art(1300,600,(c,w,h)=>{
 txt(c,'PRECIO',w/2,177,194,'#092a60',900,1110)
 txt(c,'PREFERENCIAL',w/2,388,149,'#0f5980',900,1240)
 for(let x of [128,1172])star(c,x,167,46,'#c5944f')
 rect(c,280,521,740,8,4,'#c59a59')
 })
 label(a,map,2.75,1.27,.238,0,.097)
 for(let i=0;i<3;i++)bauble(a,[.23,.19,.14][i],[chrome,blue,ice][i],i===0?1.53:i===1?-1.61:1.25,i===0?.93:i===1?-.97:-.97,-.21)
 return a
}
export function diploma(p,logo,i=0){
 let a=group(p)
 let map=art(940,652,(c,w,h)=>{
 c.fillStyle='#fafbfa';c.fillRect(0,0,w,h)
 c.fillStyle='#08265b';c.beginPath();c.moveTo(0,0);c.lineTo(304,0);c.lineTo(0,286);c.fill()
 c.beginPath();c.moveTo(w,h);c.lineTo(w-362,h);c.lineTo(w,h-228);c.fill()
 for(let j=0;j<3;j++){c.strokeStyle=j===1?'#c2a267':'#efcf94';c.lineWidth=[4,9,2][j];c.strokeRect(25+j*12,25+j*12,w-50-j*24,h-50-j*24)}
 c.drawImage(logo,346,64,248,248*logo.height/logo.width)
 txt(c,i===0?'DIPLOMA':'CERTIFICADO',470,238,81,'#092a60',800)
 txt(c,['Alta especialización','Certificación intermedia','Certificación intermedia','Certificación intermedia','Curso corto'][i],470,328,35,'#15698b',700)
 txt(c,'Ingeniería de Software y',470,390,32,'#092a60',600)
 txt(c,'Automatización Inteligente con IA',470,432,32,'#092a60',600)
 rect(c,147,524,185,3,1,'#c69d5f');rect(c,590,524,185,3,1,'#c69d5f')
 star(c,470,531,68,'#b87e2c',24,.86);star(c,470,531,55,'#ffda85',24,.91);star(c,470,531,35,'#bd8633',5,.52)
 })
 box(a,1.894,1.319,.048,.022,gold)
 label(a,map,1.88,1.3,0,0,.026)
 return a
}
export async function numero(p){
 let a=group(p)
 const font=new Font(await new TTFLoader().loadAsync('./Numeros.ttf'))
 const geo=new TextGeometry('360',{font,size:.69,depth:.155,bevelSize:.009,bevelThickness:.018,bevelSegments:4,curveSegments:16})
 geo.center();geo.computeBoundingBox();a.scale.setScalar(2.08/(geo.boundingBox.max.x-geo.boundingBox.min.x))
 obj(a,geo,[mat(0xfafcff,.2,.23),mat(0x76d7f3,.68,.24)])
 let trim=obj(a,geo,gold,0,0,-.024);trim.scale.set(1.023,1.052,1)
 return a
}
export function agenda(p){
 let a=group(p);box(a,1.36,1.3,.185,.075,white)
 box(a,1.38,.37,.19,.077,blue,0,.48,.01)
 for(let x of [-.43,0,.43])tor(a,.12,.035,gold,x,.65,0).rotation.y=PI/2
 for(let y=0;y<3;y++)for(let x=0;x<4;x++)box(a,.167,.149,.046,.021,x+y===3?gold:ice,(x-1.5)*.285,.128-y*.26,.1)
 return a
}
export function libros(p){
 let a=group(p)
 for(let i=0;i<3;i++){
 let b=group(a,0,(i-1)*.365,0);b.rotation.y=-.31+i*.4
 box(b,1.26,.29,.89,.02,white)
 for(let s of [-1,1])box(b,1.37,.062,1,.025,[blue,ice,ink][i],0,s*.15,0)
 box(b,.117,.36,.985,.055,[blue,ice,ink][i],-.636,0,0)
 let g=group(b);g.rotation.y=PI
 box(g,1.36,.36,.085,.04,[blue,ice,ink][i],0,0,-.46)
 for(let x of [-.49,.49])box(b,.064,.35,.018,.005,gold,x,0,.51)
 }
 a.rotation.x=.27;return a
}
export function curso(p){
 let a=group(p)
 box(a,1.62,1.08,.15,.09,silver)
 box(a,1.516,.96,.1,.044,ink,0,0,.052)
 cyl(a,.317,.05,ice,0,.03,.115).rotation.x=PI/2
 let tr=obj(a,new T.CylinderGeometry(.18,.18,.07,3),white,0,.03,.167);tr.rotation.set(PI/2,PI/2,0)
 {box(a,1.27,.036,.03,.014,silver,0,-.355,.126);box(a,.725,.039,.035,.011,gold,-.27,-.355,.133)}
 return a
}
export function chip(p){
 let a=group(p)
 box(a,1.04,1.04,.19,.076,gold);box(a,.98,.98,.19,.054,ink,0,0,.032)
 for(let i=0;i<4;i++){let b=group(a);b.rotation.z=i*PI/2;for(let j=-2;j<=2;j++)box(b,.08,.24,.08,.02,silver,j*.16,.55,0)}
 label(a,art(300,300,c=>txt(c,'IA',150,160,172,'#f1fdff')),.91,.91,0,0,.135)
 return a
}

