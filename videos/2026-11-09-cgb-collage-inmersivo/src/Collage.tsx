import React from 'react';
import {AbsoluteFill,Audio,Img,Sequence,staticFile,useCurrentFrame,Easing} from 'remotion';
import {Mundo,L,Particulas,Textura,Iris,proyecta,lin,useFuentes,Cam} from './motor/collage';
import tl from './timeline.json';

export const FPS=60;
export const DURACION=26*FPS;
const NAVY='#092A60', CYAN='#4DC4D3';
const GROUND=1560, PERSON_Z=900, OBJECT_Z=300, OBJECT_W=1100;
const STARTS=[0,3.44,7.04,9.6,12.8,15.835,20.955,26];
const bg=['ingenieria','ingenieria','ingenieria','mineria','laboratorio','laboratorio','laboratorio'];
// Los objetos son ventanas cuadradas de la lámina de 2172×724. Las figuras conservan su proporción 1774/3×887.
const objectByScene=[0,0,1,2,2,0,0];
const objectCenter=(i:number):[number,number]=>i===0?[420,850]:i===1?[-410,820]:[610,840];
const target=(i:number):[number,number,number]=>{
 const c=objectCenter(i);
 // La lente del ocular está en (0.30,0.065) del tercio del microscopio.
 return i===2?[c[0]-.20*OBJECT_W,c[1]-.435*OBJECT_W,OBJECT_Z]:[c[0]-.04*OBJECT_W,c[1]-.02*OBJECT_W,OBJECT_Z];
};
const transFor=(id:number)=>id===3?'rock':id===4||id===5?'lens':'paper';
const normalCamera=(id:number,t:number):Cam=>{
 const dur=STARTS[id+1]-STARTS[id],u=Math.max(0,t-STARTS[id]);
 const z=lin(u,0,dur,id===6?260:-140,id===6?-800:260,Easing.inOut(Easing.quad));
 const x=lin(u,0,dur,id===6?-95:id%2===0?-110:110,id%2===0?95:-95,Easing.inOut(Easing.quad));
 return {x,y:.4*z,z,giro:lin(u,0,dur,id%2===0?-.8:.7,id%2===0?.7:-.8),fd:PERSON_Z-z,ap:.35};
};
const cameraFor=(id:number,t:number):Cam=>{
 let cam=normalCamera(id,t);
 if(id===5||id===6)return cam;
 const end=STARTS[id+1],kind=transFor(id+1);
 const p=lin(t,end-.64,end-.08,0,1,Easing.inOut(Easing.cubic));
 if(p>0){const q=target(objectByScene[id]);cam={x:cam.x+(q[0]-cam.x)*p,y:cam.y+(q[1]-cam.y)*p,z:cam.z+(1500-cam.z)*p,giro:cam.giro*(1-p),fd:(PERSON_Z-cam.z)*(1-p)+(OBJECT_Z-1500)*p,ap:.35};}
 // En los cambios por oclusión, la cámara continúa desde el mismo objeto y retrocede.
 if(id>0&&transFor(id)!=='lens'){
  const q=target(objectByScene[id-1]);const r=lin(t,STARTS[id],STARTS[id]+.60,1,0,Easing.out(Easing.cubic));
  if(r>0)cam={x:cam.x+(q[0]-cam.x)*r,y:cam.y+(q[1]-cam.y)*r,z:cam.z+(1500-cam.z)*r,giro:cam.giro*(1-r),fd:(PERSON_Z-cam.z)*(1-r)+(OBJECT_Z-1500)*r,ap:.35};
 }
 return cam;
};
const Sheet:React.FC<{i:number,w:number,kind:'person'|'object'}>=({i,w,kind})=><div style={{position:'relative',width:w,height:kind==='person'?w*1.5:w,overflow:'hidden'}}><Img src={staticFile(kind==='person'?'img/personas.png':'img/nuevas/objetos.png')} style={{position:'absolute',width:w*3,height:'auto',maxWidth:'none',left:-i*w,top:0}}/></div>;
const ObjectLayer:React.FC<{i:number,opacity?:number,w?:number,contextual?:boolean}>=({i,opacity=1,w=OBJECT_W,contextual=false})=>{const c=contextual?(i===1?[-500,1050]:[560,1000]):objectCenter(i);return <L p={[c[0]-w/2,c[1]-w/2,OBJECT_Z]}><div style={{opacity}}><Sheet i={i} w={w} kind="object"/></div></L>};
const Person:React.FC<{i:number,x:number,z?:number,w?:number}>=({i,x,z=PERSON_Z,w=1000})=>{
 const floor=(GROUND-960)*(1500+z)/1500;
 const feet=[[[.296,.14],[.603,.22]],[[.286,.14],[.597,.22]],[[.297,.13],[.573,.20]]][i];
 return <>{feet.map(([cx,sw],j)=><L key={j} p={[x-w/2+w*(cx-sw/2),floor-w*.023,z]}><div style={{width:w*sw,height:w*.026,borderRadius:'50%',background:'#092a60b8',filter:'blur(6px)'}}/></L>)}<L p={[x-w/2,floor-w*1.5,z]}><Sheet i={i} w={w} kind="person"/></L></>;
};
const Background:React.FC<{name:string,z?:number}>=({name,z=2600})=><L p={[-2100,-3700,z]}><Img src={staticFile(`img/nuevas/${name}.png`)} style={{position:'absolute',width:4200,height:7467,objectFit:'cover'}}/></L>;
const Dust:React.FC<{t:number}>=({t})=><>{[2300,1300,120].map((z,j)=><Particulas key={z} t={t} n={j===2?9:17} semilla={`cgb-${j}`} caja={[2200,1800,130]} centro={[0,0,z]} caida={-9-j*5} viento={4+j*2} color="rgba(198,230,240,A)" tam={3+j*2} luz={.17}/>)}</>;
const World:React.FC<{id:number,t:number}>=({id,t})=>{
 const cam=cameraFor(id,t),gallery=id===1||id===5||id===6;
 const previous=id>0&&id<6&&transFor(id)!=='lens'&&t<STARTS[id]+.68;
 const previousObject=id>0?objectByScene[id-1]:0;
 const bridgeOpacity=id===0?1:id<5?lin(t,STARTS[id+1]-.86,STARTS[id+1]-.65,0,1):0;
 const contextObject=id===2?0:id===3?1:id===4?2:-1;
 const contextOpacity=lin(t,STARTS[id]+.60,STARTS[id]+.85,0,1)*(1-bridgeOpacity);
 return <Mundo cam={cam}>
 <Background name={bg[id]}/>
 {gallery?<>
  {['ingenieria','mineria','laboratorio'].map((name,i)=><L key={name} p={[-1275+i*850,-730,1800+i*90]}><div style={{width:750,height:1900,border:'18px solid #f3f7fa',boxShadow:'0 25px 90px #092a6088'}}><Img src={staticFile(`img/nuevas/${name}.png`)} style={{width:'100%',height:'100%',objectFit:'cover'}}/></div></L>)}
  {[0,1,2].map((i)=><Person key={i} i={i} x={-550+i*550} z={850+i*90} w={680}/>)}
 </>:<Person i={id===3?1:id===4?2:0} x={id===3?80:-30}/>}
 <Dust t={t}/>
 {contextObject>=0&&contextOpacity>0&&<ObjectLayer i={contextObject} w={680} contextual opacity={contextOpacity}/>}
 {bridgeOpacity>0&&<ObjectLayer i={objectByScene[id]} opacity={bridgeOpacity}/>}
 {previous&&<ObjectLayer i={previousObject} opacity={lin(t,STARTS[id]+.42,STARTS[id]+.68,1,0)}/>}
 </Mundo>;
};
const Logo:React.FC<{name:string,w:number}>=({name,w})=><Img src={staticFile(`marca/${name}.png`)} style={{display:'block',width:w,height:'auto'}}/>;
const headers=[['EL CONOCIMIENTO EN ACCIÓN','Lo que sabes.','Lo que puedes hacer.'],['CGB ACADEMY','Distintas miradas.','Un mismo impulso.'],['CIIP LATAM','Tecnología','e ingeniería.'],['GEOMINA LATAM','Geociencias','y minería.'],['BIOMEDIC LEARNING','Ciencias','biomédicas.'],['TRES INSTITUCIONES','Seguir aprendiendo.','Afrontar desafíos.']];
const Captions:React.FC<{t:number,id:number}>=({t,id})=>{
 const words=tl.palabras.filter(w=>w.s>=STARTS[id]&&w.s<STARTS[id+1]);
 const active=words.findIndex(w=>t>=w.s&&t<w.e);
 if(active<0)return null;
 const first=Math.floor(active/3)*3,chunk=words.slice(first,first+3);
 return <div style={{position:'absolute',left:70,top:1230,width:940,display:'flex',justifyContent:'center',gap:0}}>{chunk.map((w,i)=>{
 const appeared=t>=w.s;
 return <span key={i} style={{background:'#092a60f2',padding:'13px 10px',fontSize:42,fontWeight:750,color:active===first+i?CYAN:'white',visibility:appeared?'visible':'hidden',borderRadius:i===0?'10px 0 0 10px':i===chunk.length-1?'0 10px 10px 0':0}}>{w.w}</span>;
 })}</div>;
};
export const Collage:React.FC=()=>{
 useFuentes(); const t=useCurrentFrame()/FPS;
 const id=Math.min(6,Math.max(0,STARTS.findIndex((s,i)=>i<7&&t>=s&&t<STARTS[i+1])));
 // El microscopio conserva la cámara saliente y revela el nuevo entorno desde su ocular real.
 const lensBoundary=[12.8,15.835].find(at=>t>=at-.11&&t<at+.40);
 let visual:React.ReactNode=<World id={id} t={t}/>;
 if(lensBoundary!==undefined){
  const next=STARTS.indexOf(lensBoundary),prev=next-1,cam=cameraFor(prev,t),q=target(2),c=proyecta(q,cam);
  visual=<><World id={prev} t={t}/><Iris t={t} desde={lensBoundary-.11} hasta={lensBoundary+.40} centro={c}><World id={next} t={t}/></Iris></>;
 }
 const end=STARTS[id+1],out=id<6?lin(t,end-.65,end-.36,1,0):1;
 const textOpacity=id===0?out:Math.min(out,lin(t,STARTS[id]+.22,STARTS[id]+.65,0,1));
 const closing=id===6;
 return <AbsoluteFill style={{background:NAVY,color:'#fff',fontFamily:'MontserratCGB',overflow:'hidden'}}>
 <Audio src={staticFile('voz/voz.wav')}/><Audio src={staticFile('voz/musica.wav')} volume={f=>.10*lin(f/FPS,24,26,1,0)}/>
 {STARTS.slice(1,7).map((s,i)=><Sequence key={s} from={Math.max(0,Math.round((s-.18)*FPS))} durationInFrames={FPS}><Audio src={staticFile('voz/transicion.wav')} volume={i===2?.13:.09}/></Sequence>)}
 {visual}
 {/* Las capas de contraste y texto están fuera del mundo: preservan el espacio 3D. */}
 <AbsoluteFill style={{background:closing?'linear-gradient(180deg,#092a60e8 0%,#092a60db 55%,#092a60e8 100%)':'linear-gradient(180deg,#092a60f0 0%,#092a60d8 25%,#092a6020 44%,#092a6000 70%,#092a60bd 100%)'}}/>
 <Textura t={t} grano={.07}/>
 {!closing&&<div style={{position:'absolute',left:76,top:180,width:928,opacity:textOpacity}}>
 <div style={{fontSize:23,fontWeight:700,letterSpacing:4,color:CYAN,marginBottom:32}}>{headers[id][0]}</div>
 <div style={{fontSize:id===0?78:82,fontWeight:850,lineHeight:1.05,letterSpacing:-3}}>{headers[id][1]}<br/><span style={{color:CYAN}}>{headers[id][2]}</span></div>
 </div>}
 {!closing&&<div style={{position:'absolute',top:1430,left:76,opacity:textOpacity}}><Logo name={id===2?'ciip':id===3?'geomina':id===4?'biomedic':'cgb'} w={id===4?405:id===3?350:380}/></div>}
 {!closing&&textOpacity>.35&&<Captions t={t} id={id}/>}
 {closing&&<div style={{position:'absolute',inset:0,opacity:lin(t,20.955,21.48,0,1)}}>
 <div style={{position:'absolute',top:250,left:76}}><Logo name="cgb" w={450}/></div>
 <div style={{position:'absolute',top:570,left:76,width:928,fontWeight:850,fontSize:88,lineHeight:1.06,letterSpacing:-3}}>El conocimiento<br/><span style={{color:CYAN}}>toma forma.</span></div>
 <div style={{position:'absolute',top:920,left:76,fontSize:23,fontWeight:650,letterSpacing:3,color:CYAN}}>NUESTRAS INSTITUCIONES</div>
 <div style={{position:'absolute',top:1020,left:76,width:928,display:'flex',alignItems:'center',gap:34}}><Logo name="ciip" w={250}/><Logo name="geomina" w={290}/><Logo name="biomedic" w={320}/></div>
 </div>}
 <div style={{position:'absolute',left:76,bottom:80,fontSize:18,fontWeight:500,letterSpacing:1.5,color:'#e8f3fa',opacity:.8}}>CGB ACADEMY · IMÁGENES ILUSTRATIVAS</div>
 </AbsoluteFill>;
};

