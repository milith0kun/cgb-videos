import React from 'react';
import {AbsoluteFill,Audio,Img,Sequence,staticFile,useCurrentFrame} from 'remotion';
import {Mundo,L,Foto,Particulas,Textura,Iris,proyecta,lin,useFuentes} from './motor/collage';
import {FPS,DURATION,STARTS,PHOTO_NAMES,PHOTO_RATIO,cameraFor,sceneAt,worldAt,transitionAt,planeRect,sourcePoint} from './layout';
import tl from './timeline.json';
export {FPS};
export const DURACION=DURATION*FPS;
const NAVY='#092A60',CYAN='#4DC4D3';
const titles=[['EL CONOCIMIENTO EN ACCIÓN','Lo que sabes.','Lo que puedes hacer.'],['CGB ACADEMY','Distintas miradas.','Un mismo impulso.'],['CIIP LATAM','Tecnología','e ingeniería.'],['GEOMINA LATAM','Geociencias','y minería.'],['BIOMEDIC LEARNING','Ciencias','biomédicas.'],['TRES INSTITUCIONES','Seguir aprendiendo.','Afrontar desafíos.']];
const Logo:React.FC<{name:string;w:number}>=({name,w})=><Img src={staticFile(`marca/${name}.png`)} style={{display:'block',width:w,height:'auto'}}/>;
const GroundedGroup:React.FC<{name:string;z?:number;w?:number;x?:number;y?:number}>=({name,z=600,w=1080,x=540,y=960})=>{
 const r=planeRect(z,w,x,y);
 // Persona, herramientas, mesa/terreno/taburete, sombras y parche de suelo comparten la MISMA transformación.
 return <L p={[r.x,r.y,r.z]}><Foto src={`img/capas/${name}-grupo.png`} w={r.w} h={r.h} style={{objectFit:'contain'}}/></L>;
};
const PhotoBackdrop:React.FC<{name:string;z?:number;w?:number;mask?:string}>=({name,z=2400,w=1080,mask})=>{
 const r=planeRect(z,w);
 return <L p={[r.x,r.y,r.z]}><Foto src={`img/capas/${name}-fondo.png`} w={r.w} h={r.h} style={{objectFit:'cover',maskImage:mask}}/></L>;
};
const Dust:React.FC<{t:number}>=({t})=><>{[2200,1050,160].map((z,j)=><Particulas key={z} t={t} n={j===2?8:12} semilla={`cgb-capa-${j}`} caja={[1800,1500,100]} centro={[0,0,z]} caida={-7-j*4} viento={4+j*3} color="rgba(204,231,237,A)" tam={2+j*1.5} luz={.10}/>)}</>;
const ContextEdge:React.FC<{name:string}>=({name})=>name==='mineria'?<L p={[-950,1000,180]}><div style={{width:2000,height:240,overflow:'hidden',clipPath:'polygon(0% 22%,15% 15%,24% 30%,39% 4%,57% 18%,74% 2%,100% 16%,100% 100%,0 100%)'}}><Img src={staticFile('img/capas/mineria-fondo.png')} style={{position:'absolute',width:2000,height:2000*PHOTO_RATIO,objectFit:'cover',left:0,bottom:0}}/></div></L>:<L p={[-650,-1500,180]}><div style={{width:155,height:3100,overflow:'hidden',maskImage:'linear-gradient(90deg,#000 0%,#000 65%,transparent 100%)'}}><Img src={staticFile(`img/capas/${name}-fondo.png`)} style={{position:'absolute',width:1700,height:1700*PHOTO_RATIO,maxWidth:'none',left:-32,top:0}}/></div></L>;
const ActivityWorld:React.FC<{world:number;t:number}>=({world,t})=>{
 const name=PHOTO_NAMES[Math.min(2,world)],cam=cameraFor(world,t);
 return <Mundo cam={cam}>
  {world<3?<>
   {/* La placa extendida cubre los bordes durante el dolly; la placa principal y el grupo coinciden en z=0. */}
   <PhotoBackdrop name={name} z={2700} w={1450}/>
   <PhotoBackdrop name={name} mask="radial-gradient(ellipse 75% 85% at 50% 50%,#000 65%,transparent 100%)"/>
   <GroundedGroup name={name}/>
   <Dust t={t}/>
   <ContextEdge name={name}/>
  </>:<>
   {/* Tres actividades recortadas, sin cuadros ni marcos: fondos fusionados con bordes de papel y apoyos completos. */}
   <PhotoBackdrop name="mineria" z={2700} w={1450}/>
   <L p={[-2050,-2650,2200]}><Foto src="img/capas/ingenieria-fondo.png" w={2700} h={4800} style={{objectFit:'cover',clipPath:'polygon(0 0,64% 0,60% 11%,65% 21%,59% 35%,64% 48%,58% 61%,64% 78%,61% 100%,0 100%)'}}/></L>
   <L p={[180,-2650,2300]}><Foto src="img/capas/laboratorio-fondo.png" w={2500} h={4450} style={{objectFit:'cover',clipPath:'polygon(8% 0,100% 0,100% 100%,0% 100%,6% 84%,1% 69%,7% 48%,0% 27%,5% 14%)'}}/></L>
   <GroundedGroup name="ingenieria" z={650} w={620} x={260} y={500+620*PHOTO_RATIO/2}/>
   <GroundedGroup name="laboratorio" z={750} w={680} x={840} y={550+680*PHOTO_RATIO/2}/>
   <GroundedGroup name="mineria" z={500} w={710} x={530} y={410+710*PHOTO_RATIO/2}/>
   <Dust t={t}/>
  </>}
 </Mundo>;
};
const Captions:React.FC<{t:number;id:number}>=({t,id})=>{
 const words=tl.palabras.filter(w=>w.s>=STARTS[id]&&w.s<STARTS[id+1]),active=words.findIndex(w=>t>=w.s&&t<w.e);
 if(active<0)return null;
 const first=Math.floor(active/3)*3,chunk=words.slice(first,first+3);
 return <div style={{position:'absolute',left:76,top:425,width:928,display:'flex',gap:0}}>{chunk.map((w,i)=><span key={i} style={{visibility:t>=w.s?'visible':'hidden',background:'#092a60ed',padding:'10px 10px',fontSize:37,fontWeight:750,color:active===first+i?CYAN:'#fff',borderRadius:i===0?'8px 0 0 8px':i===chunk.length-1?'0 8px 8px 0':0}}>{w.w}</span>)}</div>;
};
export const Collage:React.FC=()=>{
 useFuentes();const t=useCurrentFrame()/FPS,id=sceneAt(t),closing=id===6,world=worldAt(t),transition=transitionAt(t);
 let visual:React.ReactNode=<ActivityWorld world={world} t={t}/>;
 if(transition){const c=proyecta(sourcePoint(transition.previous),cameraFor(transition.previous,t));visual=<><ActivityWorld world={transition.previous} t={t}/><Iris t={t} desde={transition.boundary-.14} hasta={transition.boundary+.50} centro={c}><ActivityWorld world={transition.next} t={t}/></Iris></>;}
 const textOpacity=transition?lin(Math.abs(t-transition.boundary),0,.27,0,1):1;
 return <AbsoluteFill style={{background:NAVY,color:'#fff',fontFamily:'MontserratCGB',overflow:'hidden'}}>
  <Audio src={staticFile('voz/voz.wav')}/><Audio src={staticFile('voz/musica.wav')} volume={f=>.10*lin(f/FPS,24,26,1,0)}/>
  {[9.6,12.8,15.835].map(at=><Sequence key={at} from={Math.round((at-.14)*FPS)} durationInFrames={FPS}><Audio src={staticFile('voz/transicion.wav')} volume={.08}/></Sequence>)}
  {visual}
  {/* Contraste, textura y texto fuera del mundo: no aplanan la perspectiva de sus capas. */}
  <AbsoluteFill style={{background:closing?'linear-gradient(180deg,#092a60ec,#092a60e8 75%,#092a60f2)':'linear-gradient(180deg,#092a60d9 0%,#092a6080 20%,#092a6000 31%,#092a6000 86%,#092a6080 100%)'}}/>
  <Textura t={t} grano={.04}/>
  {!closing&&<>
   <div style={{position:'absolute',left:76,top:168,width:928,opacity:textOpacity}}>
    <div style={{fontSize:22,fontWeight:700,letterSpacing:4,color:CYAN,marginBottom:26}}>{titles[id][0]}</div>
    <div style={{fontSize:id===0?73:77,fontWeight:850,lineHeight:1.04,letterSpacing:-2.6}}>{titles[id][1]}<br/><span style={{color:CYAN}}>{titles[id][2]}</span></div>
   </div>
   {textOpacity>.55&&<Captions t={t} id={id}/>}
   <div style={{position:'absolute',left:76,top:id===5?580:1450,opacity:textOpacity,background:'#092a60c9',padding:'14px 18px',borderRadius:8}}><Logo name={id===2?'ciip':id===3?'geomina':id===4?'biomedic':'cgb'} w={id===5?330:id===4?385:id===3?340:360}/></div>
  </>}
  {closing&&<div style={{position:'absolute',inset:0,opacity:lin(t,20.955,21.48,0,1)}}>
   <div style={{position:'absolute',top:250,left:76}}><Logo name="cgb" w={450}/></div>
   <div style={{position:'absolute',top:570,left:76,width:928,fontSize:88,lineHeight:1.06,fontWeight:850,letterSpacing:-3}}>El conocimiento<br/><span style={{color:CYAN}}>toma forma.</span></div>
   <div style={{position:'absolute',top:920,left:76,fontSize:23,fontWeight:650,letterSpacing:3,color:CYAN}}>NUESTRAS INSTITUCIONES</div>
   <div style={{position:'absolute',top:1020,left:76,width:928,display:'flex',alignItems:'center',gap:34}}><Logo name="ciip" w={250}/><Logo name="geomina" w={290}/><Logo name="biomedic" w={320}/></div>
  </div>}
  <div style={{position:'absolute',left:76,bottom:65,fontSize:18,fontWeight:500,letterSpacing:1.5,color:'#e8f3fa',opacity:.85}}>CGB ACADEMY · IMÁGENES ILUSTRATIVAS</div>
 </AbsoluteFill>;
};
