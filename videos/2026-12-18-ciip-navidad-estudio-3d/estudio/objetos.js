import * as T from 'three'
import {group,obj,silver,white,gold,blue,ice,ink,chrome,mat,flat,box,ball,cyl,tor,label,PI,tau,sin,cos,rand,clamp,smooth,ease,pop,art,sprite,glow,dot,wire,txt,rect,star} from './taller.js'
import {copo,etiqueta,diploma,numero,agenda,libros,curso,chip} from './piezas.js'
import {laptop,systems} from './portatil.js'
export async function beneficios(p,imgs){
 let groups=Array.from({length:6},()=>group(p)),logo=imgs['ciip-horizontal-color']
 let crystal=copo(groups[0]),tag=etiqueta(groups[1]),copies=[1,2,0,3,4].map(i=>diploma(groups[2],logo,i))
 let lap=laptop(groups[3],imgs),orbit=group(groups[3]),logos=systems(orbit,imgs),a=groups[4],num=await numero(a),scl=num.scale.x
 let arr=[agenda(a),libros(a),curso(a),chip(a),diploma(a,logo)]
 let ring=tor(a,1.486,.014,silver,0,0,-.84),ring2=tor(a,1.395,.008,flat(0x97f9ff),0,0,-.80)
 let last=groups[5],screen=laptop(last,imgs),award=diploma(last,logo)
 return (k,u,d,t,pitch)=>{
 groups.forEach((q,i)=>q.visible=k===i)
 let z=d-.155,b=pop(z/.79),v=ease(z/.81)
 if(k===0){
 crystal.position.set(0,1.5+b*1.27+.064*sin(t*4),.14)
 crystal.rotation.set(-pitch+.148*sin(t*4),-2.5*(1-v)+.35*sin(d*3.25),d*.065+.195*sin(d*3))
 crystal.scale.setScalar(.99*b)
 }
 if(k===1){
 tag.position.set(0,1.04+1.49*b+.065*sin(t*3),.14)
 tag.rotation.set(-pitch+.065*sin(t*4),3.4*(1-v)+.33*sin(d*2.7),.115+.069*cos(t*3))
 tag.scale.setScalar(b*(1+.051*sin(d*3.75)))
 }
 if(k===2){
 copies.forEach((card,i)=>{
 let dt=d-.091-Math.abs(i-2)*.134,amt=pop(dt/.683),progress=ease(dt/.86),s=i-2
 let boost=smooth((u-1.59)/.87)
 let angle=s*.229+.08*sin(u*1.9)
 let x=1.42*sin(angle*2.1),y=2.00+Math.abs(s)*.447+.08*cos(t*2+i)
 card.scale.setScalar(amt*(s? .65-.028*Math.abs(s):.836+.11*boost))
 card.position.set(x*progress,1+(y-1)*amt,(2-Math.abs(s))*.237)
 card.rotation.set(-pitch+.063*sin(t*2+i),-s*.086+sin(t*2)*.21+(i%2?2:-2)*(1-progress),-angle)
 })
 }
 if(k===3){
 let lift=ease(z/.5)
 lap.a.position.set(0,.975+1.451*b+.022*sin(t*3),.15);lap.a.rotation.set(.035*sin(2*t),-.29*sin(u*1.9)+1.24*(1-lift),.022*sin(t*2))
 lap.a.scale.setScalar(b*(.738+.033*cos(u*3)));lap.update(d)
 orbit.position.y=2.393;orbit.rotation.x=-pitch;logos(u,t)
 }
 if(k===4){
 a.position.y=1+1.39*b;a.rotation.x=-pitch+.096*sin(t*1.8)
 a.scale.setScalar(b);let hit=pop((d-.42)/.9)
 num.scale.setScalar(scl*(hit+.063*sin(t*3)*hit));num.rotation.set(-.12*sin(t*2),2.6*(1-hit)+.26*cos(t*2.3),.033*sin(t*3))
 ring.rotation.set(.18*sin(t*2),.23*cos(t*2),0);ring2.rotation.set(-.23*sin(t*2),-.12*cos(t*2),0)
 arr.forEach((item,i)=>{
 let ang=i*tau/5+.35+tau*(.74*ease(z/4.30)+.26*(z/4.30))
 let f=pop((z-i*.076)/.53)
 item.position.set(1.625*cos(ang)*f,1.347*sin(ang)*f,.158*sin(ang*2))
 item.scale.setScalar([.516,.536,.522,.495,.447][i]*f)
 item.rotation.set(.196+.17*sin(2*t+i),.265*sin(t*3+i)+2*(1-f),.143*cos(ang*2))
 })
 }
 if(k===5){
 screen.update(t-22);screen.a.position.set(.19,.714+.037*sin(t*2),.11)
 screen.a.scale.setScalar(.541);screen.a.rotation.set(.045,-.249+.16*cos(t*1.72),0)
 award.position.set(-.42,.81,1.13);award.rotation.set(-.23,.22+.13*cos(t*2),.125)
 award.scale.setScalar(.494)
 }
 }
}


