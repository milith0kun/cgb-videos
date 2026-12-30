import * as T from 'three'
import {group,obj,silver,white,gold,blue,ice,ink,chrome,mat,flat,box,ball,cyl,tor,label,PI,tau,sin,cos,rand,clamp,smooth,ease,pop,art,sprite,glow,dot,wire,txt,rect,star} from './taller.js'
export function laptop(p,imgs){
 let a=group(p),base=group(a,0,-.766,.77),upper=group(a,0,-.71,0),dark=mat(0x101e3a,.44,.27)
 box(base,3.02,.096,1.82,.043,silver)
 box(base,2.92,.027,1.75,.012,dark,0,-.047,0)
 box(base,.926,.019,.513,.009,chrome,0,.045,.554)
 for(let y=0;y<5;y++)for(let x=0;x<14;x++){
 if(y===4&&x>3&&x<10)continue
 box(base,.164,.025,.146,.01,dark,(x-6.5)*.191,.054,-.65+y*.183)
 }
 box(base,1.111,.022,.145,.009,dark,0,.055,.083)
 box(upper,3.02,1.805,.079,.039,silver,0,.9,0)
 box(upper,2.99,1.778,.049,.024,dark,0,.9,.036)
 ball(upper,.014,chrome,0,1.75,.063)
 let map=art(1280,720,()=>{});label(upper,map,2.858,1.61,0,.91,.063)
 function draw(t){
 let c=map.image.getContext('2d')
 c.fillStyle='#081c3a';c.fillRect(0,0,1280,720)
 rect(c,0,0,1280,86,0,'#143667')
 for(let j=0;j<3;j++)rect(c,30+35*j,33,19,19,10,['#eac28b','#78d4f7','#5be4d2'][j])
 txt(c,'flujo.py',275,46,37,'white',700)
 txt(c,'Agente de IA',1040,46,37,'#7ff2e1',700)
 c.drawImage(imgs.python,45,128,122,122)
 let lines=['def procesar(datos):','    resumen = agente(datos)','    guardar(resumen)']
 lines.forEach((line,i)=>{
 txt(c,String(i+1),205,146+i*59,38,'#6b92c8',600)
 c.fillStyle=['#6ce4ed','#fff','#d6c1ff'][i];c.font='38px monospace';c.textAlign='left';c.fillText(line.slice(0,Math.max(0,Math.round(35*t)-i*18)),254,146+i*59)
 })
 for(let j=0;j<9;j++){let s=40+100*(.5+.5*sin(5*t+j*3.7));rect(c,921+j*32,207-s/2,18,s,9,'#4dc4d3')}
 rect(c,0,323,1280,397,0,'#e7f3ff')
 for(let j=0;j<2;j++){
 rect(c,235+j*420,476,384,12,6,'#95b2d2')
 rect(c,235+j*420,476,384*clamp((t-1.08-j*.53)*1.92),12,6,'#108e9c')
 rect(c,228+j*420+384*clamp((t-1.08-j*.53)*1.92),464,34,34,17,'#1c779d')
 }
 for(let j=0;j<3;j++){
 let x=220+j*420
 rect(c,x-105,380,210,201,38,t>1+j*.53?'#59c7c9':'#b9cde1');rect(c,x-96,389,192,183,31,'white')
 let im=[imgs.n8n,imgs.chatgpt,imgs.power][j],h=142*im.height/im.width
 c.drawImage(im,x-71,484-h*.5,142,h)
 txt(c,['Datos','Agente IA','Informe'][j],x,642,49,'#0a285a',750)
 }
 map.needsUpdate=true
 }
 return {a,update(t){upper.rotation.x=-1.535*(1-ease((t-.1)/.78))-.085;draw(t)}}
}
export function systems(p,imgs){
 const titles=['Python','n8n','ChatGPT','Claude','Cursor','UiPath','Next.js','Power Automate']
 let items=['python','n8n','chatgpt','claude','cursor','uipath','next','power'].map((key,i)=>{
 let m=group(p),im=imgs[key],map=art(360,306,(c,w,h)=>{
 rect(c,0,0,w,h,56,'#ffffff')
 let wi=key==='n8n'?218:156,hi=wi*im.height/im.width
 c.drawImage(im,180-wi/2,111-hi/2,wi,hi)
 txt(c,titles[i],180,247,54,'#092a60',750,332)
 })
 box(m,.821,.70,.142,.071,silver);box(m,.799,.68,.116,.055,white,0,0,.036)
 label(m,map,.79,.671,0,0,.097)
 let x=(i%4-1.5)* .973,y=(i<4?1:-1)*(1.392-.042*Math.abs(x))
 let trail=wire(p,[[x*.57,y*.4,-.3],[x*.57,y*.74,-.27],[x,y*.82,-.24],[x,y,-.2]],.009,flat(0x91edff))
 return {m,x,y,trail}
 })
 return (u,t)=>items.forEach(({m,x,y,trail},i)=>{
 let age=u-.68-i*.139,b=pop(age/.51);m.visible=age>0;trail.visible=age>0
 m.position.set(x*b+.028*sin(t*4+i),y*b+.042*sin(t*3+i),-.54*(1-b)+cos(t*3+i)*.09+.19)
 m.scale.setScalar(b);m.rotation.set(.086*sin(t*2+i),-.094*x*cos(t*1.65)-1.4*(1-b),.032*sin(t*3+i))
 })
}


