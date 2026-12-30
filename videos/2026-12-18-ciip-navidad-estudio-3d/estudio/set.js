import * as T from 'three'
import {group,obj,silver,white,gold,blue,ice,ink,chrome,mat,flat,box,ball,cyl,tor,label,bauble,PI,tau,sin,cos,rand,clamp,smooth,ease,pop,present,art,sprite,glow,dot,ribbon,studio,imgTex,star} from './taller.js'
import {beneficios} from './objetos.js'
await document.fonts.load('850 64px Mont')
const imgs={}
await Promise.all(['flow/escenario.jpg','marca/ciip-horizontal-color.png',...['python','n8n','chatgpt','claude','cursor','uipath','next','power'].map(x=>'logos/'+x+'.png')].map(async name=>{
 let i=new Image;i.src='../assets/'+name;await i.decode();imgs[name.split('/')[1].split('.')[0]]=i
}))
let w=innerWidth,h=innerHeight
let r=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true,powerPreference:'high-performance'})
r.setSize(w,h);r.shadowMap.enabled=true;r.shadowMap.type=T.PCFSoftShadowMap;document.body.appendChild(r.domElement)
const sc=new T.Scene,cam=new T.PerspectiveCamera(43,9/16,.1,60);studio(r,sc)
const bg=imgTex(imgs.escenario);sc.background=bg
const soft=art(1152,2048,c=>{c.filter='blur(10px)';c.drawImage(imgs.escenario,-10,-10,1172,2068)})
const close=art(1152,2048,c=>{c.filter='blur(4px)';c.drawImage(imgs.escenario,-10,-10,1172,2068)})
const board=group(sc)
cyl(board,2.36,.49,ink,0,-.27,0);cyl(board,2.38,.045,silver,0,-.015,0)
cyl(board,2.36,.08,mat(0xc1d7ef,.38,.4),0,.031,0)
for(let y of [-.13,-.43]){tor(board,2.353,.027,silver,0,y,0).rotation.x=PI/2;tor(board,2.355,.008,flat(0x65ecff),0,y-.055,0).rotation.x=PI/2}
let shadow=label(board,glow,8.43,8.42,0,-.56,0);shadow.rotation.x=-PI/2;shadow.material.color.set(0x112d56);shadow.material.opacity=.97
const table=group(sc,0,.077,0)
let decor=group(table);for(let [x,z,s,m] of [[-1.76,.82,.38,blue],[-1.28,1.39,.18,chrome],[-1.98,.07,.27,white],[1.65,1.13,.25,blue],[1.78,.35,.414,chrome],[1.303,1.44,.147,gold],[1.13,1.66,.088,white],[-1.56,1.44,.098,ice]]){
 bauble(decor,s,m,x,s,z);let sd=label(decor,glow,3.8*s,3.6*s,x,.003,z+.015);sd.rotation.x=-PI/2;sd.material.color.set(0x143268);sd.material.opacity=.69
}
let baseGlow=label(table,glow,3.45,3.48,0,.002,0);baseGlow.rotation.x=-PI/2;baseGlow.material.color.set(0x17316a);baseGlow.material.opacity=.8
let fir=group(sc),gifts=[0x072f76,0x1061aa,0xf3faff,0x0e3676,0x0754a1].map((m,i)=>present(table,m,i===2?blue:undefined))
for(let [x,z,s,m,b] of [[-1.25,.35,.59,0x0b3575,silver],[-1.018,1.125,.287,0x127caa,gold],[1.18,.42,.48,0xf4fcff,blue],[1.57,-.84,.33,0x0c509e,silver]]){
 let a=present(fir,m,b);a.g.position.set(x,.074,z);a.g.scale.setScalar(s);a.g.rotation.y=x*.48
}
let haloBurst=sprite(sc,glow,0x75e2ff,0,1.5,0,3),flare=sprite(sc,glow,0xb1eaff,0,1.5,1,4)
let lamp=new T.PointLight(0x5ceaff,0,4);sc.add(lamp)
let burst=group(sc),shower=[]
const spark=art(128,128,c=>{star(c,64,64,64,'#fff',4,.18);star(c,64,64,26,'#fff',4,.5)})
for(let i=0;i<99;i++){
 let a=i<58?obj(burst,new T.PlaneGeometry(.072,.165),[silver,ice,gold,blue,silver][i%5]):sprite(burst,i%3?dot:spark,0xc7ffff,0,0,0,.13)
 a.material.side=T.DoubleSide;a.castShadow=false;shower.push([a,rand(),rand(),rand(),rand()])
}
let streamers=[]
for(let i=0;i<5;i++){
 let d=i%2?-1:1,ps=[]
 for(let j=0;j<=24;j++){let u=j/24;ps.push([d*(u*(1.2+.8*randSeed(i))+.19*sin(11*u)),u*(1.6+randSeed(i+2)*1.7),.5*cos(u*10)+.6*u])}
 let a=ribbon(sc,ps,.125,i===1||i===4?ice:silver,[0,0,1],8,true);a.geometry.computeBoundingSphere();streamers.push(a)
}
function randSeed(j){return .5+.5*sin(j*31)}
let snow=[],snowGroup=group(sc)
for(let j=0;j<134;j++){
 let b=j%3===0,z=rand()*8-4
 let a=sprite(snowGroup,b?glow:dot,b?0xffd9a2:0xefFBff,0,0,z,b?.23+rand()*.4:.012+rand()*.041,b?.23+rand()*.29:.35+rand()*.6)
 snow.push([a,rand(),rand(),rand(),rand(),b])
}
let glints=[]
for(let j=0;j<18;j++){let a=sprite(sc,spark,j%2?0xffe5b4:0xebffff,0,0,1.4,.18);glints.push([a,rand(),rand()])}
const pendants=group(sc)
const hangers=[[-2.32,5.36,.257,chrome],[-1.90,5.976,.15,blue],[2.18,5.44,.285,blue],[1.808,6.2,.175,gold]].map(([x,y,rad,m],i)=>{
 const a=group(pendants,x,8,-.55),ball=bauble(a,rad,m,0,y-8,0)
 ball.rotation.z=0;cyl(a,.0055,8-y,gold,0,(y-8)*.5,0)
 sprite(a,glow,0xffdb89,.12,y-8+.05,.3,.352,.6)
 return a
})
const place=group(sc)
let play=await beneficios(place,imgs)
let cuts=[0,4,8,13,18,23,30],at=[1.35,.25,.3,.22,.3,4.65]
window.drawSet=t=>{
 let k=cuts.findLastIndex(x=>x<=t),u=t-cuts[k],v=cuts[k+1]-t,d=u-at[k],a=ease(d/.63),big=k===0,end=k===5
 let prep=smooth((d+.22)/.2)*(1-ease(d/.125)),push=smooth((.43-v)/.43),over=smooth((.46-u)/.46)
 let yaw=[-.34+.158*u,.48-.2*u,-.38+.14*u,.21-.09*u,-.31+.12*u,.29-.06*u][k]
 let dist=[12.5-2.6*ease(u/1.5)+1.42*smooth(d/.61)+.21*sin(d*2),10.95+.53*cos(u*1.34),11.62-.71*smooth((u-1)/2.7),11.6-.58*ease(u/2),11.25+.4*cos(u*1.2),11.7-.8*ease(u/5)][k]
 let yy=[1.8+.63*a,2.11,2.16,2.12,2.17,2.82][k],pitch=[.228-.12*a,.146,.165,.13,.16,.143][k]
 dist-=end?0:push*1.62;dist-=big?0:over*.96
 yaw+=.185*(push*(end?0:1)-over*(big?0:1))
 cam.position.set(dist*sin(yaw)*cos(pitch),yy+dist*sin(pitch),dist*cos(yaw)*cos(pitch));cam.lookAt(0,yy,0);cam.rotateZ(.027*sin(1.3*u)*(big||k===1?1:.28)+(end?0:.053*push));cam.updateMatrixWorld()
 sc.background=end?bg:(big?close:soft);let m=sc.background
 let f=(end?.953:big?.9:.838)+.016*cos(t*.89)-.035*push
 let flipped=k===1||k===3
 m.repeat.set(flipped?-f:f,f);m.offset.set((1-f)*(.47+.36*sin(yaw*3))+(flipped?f:0),end?.017:(1-f)*.54+.012*sin(t))
 sc.environmentRotation.y=.34*sin(t*1.34)
 fir.visible=end;decor.scale.y=1;decor.position.y=0;decor.children.forEach((o,i)=>{if(!(i%2)){let b=k===3?.52:end?.78:1;o.scale.setScalar(b);o.position.y=o.children[0].geometry.parameters.radius*b}})
 gifts.forEach((item,i)=>{
 item.g.visible=i===k;if(i!==k)return
 let size=(big?1.05-.225*smooth(d/.8):.84-(k===4||k===3?.476:.31)*smooth((d+.08)/.6))
 item.g.scale.set(size*(1+prep*.05),size*(1-prep*.095),size*(1+prep*.05))
 item.g.rotation.y=(i%2?-.35:.33)+.1*sin(t*1.65)+.05*prep*sin(46*t)
 let l=item.lid,e=clamp(d/.89)
 l.visible=e<1;l.position.set((i%2?-1:1)*(e**1.62)*12,1.45+6.8*e-3.95*e*e,-4*e);l.rotation.set(-e*2,e*1.6,-e*2.26)
 })
 baseGlow.scale.setScalar(end?1.34:big?.95:.65)
 let y0=big?1.51:1.04,glimmer=d<0||end?0:Math.exp(-d*3.25)
 haloBurst.position.y=y0+.5*a;haloBurst.scale.setScalar(3+a*2);haloBurst.material.opacity=glimmer*.98+(!end&&a?.18:0)
 flare.position.y=y0+.1;flare.scale.set(5+2*a,1.85,1);flare.material.opacity=glimmer*1.35
 lamp.position.set(0,y0+.6,.16);lamp.intensity=glimmer*12+(!end&&a?1.45:0)
 streamers.forEach((b,i)=>{
 let t=d-.045*i;b.visible=!end&&t>0&&t<1.65&&!(k===1&&t>.72)
 if(!b.visible)return
 let z=clamp(t/1.65);b.position.set((i%2?-1:1)*z*z*3,y0+2.8*z-2*z*z,(big?-.48:-2.45)+i*.105)
 b.rotation.set(.18*sin(t*4),yaw+.22*sin(6*t+i),.15*sin(t*3+i))
 b.scale.setScalar(ease(t/.4)*(k===1?1-smooth((t-.47)/.25):1));b.geometry.setDrawRange(Math.floor(74*smooth((t-.44)/1.02))*36,Math.floor(74*ease(t/.59))*36)
 })
 shower.forEach(([b,f,g,h,j],i)=>{
 let time=d-h*.28
 if(end){time=d+.049+f*.48;b.visible=time>0;b.position.set((j-.5)*5.8+(sin(4*time+f)*.25),7-time*(1.6+g*1.7),h*3-1)}
 else{b.visible=time>0&&time<2.4;if(!b.visible)return
 let rad=(.3+.7*g)*(.36+3.9*ease(time/1.54))
 b.position.set(rad*sin(f*tau),y0+(3.6+5.35*j)*time-5.58*time*time,rad*cos(f*tau)*.58-(big?0:1.55*a))
 }
 if(b.isSprite)b.scale.setScalar(.065+.095*h);else{b.scale.setScalar(.45+.48*g);b.rotation.set(time*6+f*8,h+time*4,j*7+time*2)}
 })
 snow.forEach(([b,f,g,h,j,light])=>{
 let x=(f-.5)*8,y=((g-t*(.025+.055*j)+15)%1)*12-3.5
 if(light){x=Math.sign(x)*(1.74+Math.abs(x)*.49);y=g*8-1;b.material.opacity=.33+.28*sin(2.91*t+j*77)}
 b.position.x=x+.14*sin(j*15+t*1.5);b.position.y=y})
 glints.forEach(([b,f,g],i)=>{b.position.set((i%2?1:-1)*(1.17+f),.49+g*3,1.29);b.scale.setScalar(.035+.255*Math.max(0,cos(3*t+f*33))**10);b.material.rotation=.8*t})
 pendants.rotation.y=yaw;pendants.position.y=yy-2.04;pendants.visible=k===0||k===1||k===4||k===5
 hangers.forEach((g,i)=>{g.rotation.z=.077*sin(t*1.72+i);g.rotation.x=.045*cos(t*1.82+i);g.visible=k!==5||i<2})
 place.rotation.y=yaw;play(k,u,d,t,pitch)
 r.render(sc,cam)
 return r.domElement.toDataURL('image/jpeg',.974).split(',')[1]
}



