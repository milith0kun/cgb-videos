import React from 'react';
import {AbsoluteFill,Audio,Img,Sequence,staticFile,useCurrentFrame} from 'remotion';
import {Mundo,L,Textura,lin,useFuentes} from './motor/collage';
import {FPS,DURATION,STARTS,PHOTO_NAMES,PHOTO_RATIO,layoutAt,cameraAt,sceneAt,transitionAt} from './layout';
import tl from './timeline.json';
export {FPS};
export const DURACION=DURATION*FPS;
const NAVY='#092A60',CYAN='#4DC4D3';
const brands=['ciip','geomina','biomedic'];
const names=['CIIP LATAM','GEOMINA LATAM','BIOMEDIC LEARNING'];
const actions=['Del plano al modelo','Examinar la muestra','Observar para investigar'];
const titles=[['EL CONOCIMIENTO EN ACCIÓN','Lo que sabes.','Lo que puedes hacer.'],['CGB ACADEMY','Distintas miradas.','Un mismo impulso.'],['CIIP LATAM','Tecnología','e ingeniería.'],['GEOMINA LATAM','Geociencias','y minería.'],['BIOMEDIC LEARNING','Ciencias','biomédicas.'],['TRES INSTITUCIONES','Seguir aprendiendo.','Afrontar desafíos.']];
const Logo:React.FC<{name:string;w:number}>=({name,w})=><Img src={staticFile(`marca/${name}.png`)} style={{display:'block',width:w,height:'auto'}}/>;
const PhotoWorld:React.FC<{t:number;id:number}>=({t,id})=>{
 const cam=cameraAt(t),photos=layoutAt(t);
 const group=id===1||id===5||id===6;
 return <Mundo cam={cam}>
  {/* Fondo fotográfico distante. La placa media conserva completos los contactos reales. */}
  <L p={[-2100,-3728,2600]}><Img src={staticFile(group?'img/nuevas/ingenieria.png':`img/realismo/${PHOTO_NAMES[id===3?1:id===4?2:0]}.png`)} style={{width:4200,height:7456,objectFit:'cover',opacity:.20,filter:'blur(9px)'}}/></L>
  {photos.map((photo,i)=>photo.opacity>.001&&<L key={i} p={[photo.x-photo.w/2,photo.y-photo.w*PHOTO_RATIO/2,photo.z]}>
   <div style={{position:'relative',width:photo.w,height:photo.w*PHOTO_RATIO,transform:`rotate(${photo.rotation}deg)`,transformOrigin:'50% 50%',opacity:photo.opacity,border:'8px solid #edf3f7',boxSizing:'border-box',boxShadow:'0 22px 60px #061a3f66',background:'#edf3f7'}}>
    <Img src={staticFile(`img/realismo/${PHOTO_NAMES[i]}.png`)} style={{display:'block',width:'100%',height:'100%',objectFit:'contain'}}/>
    {group&&<div style={{position:'absolute',left:0,right:0,top:'100%',paddingTop:20,textAlign:'center',color:'#eaf3f8',fontWeight:750,fontSize:36,letterSpacing:1.2}}>{names[i]}</div>}
   </div>
  </L>)}
 </Mundo>;
};
const Captions:React.FC<{t:number;id:number}>=({t,id})=>{
 const words=tl.palabras.filter(w=>w.s>=STARTS[id]&&w.s<STARTS[id+1]);
 const active=words.findIndex(w=>t>=w.s&&t<w.e);
 if(active<0)return null;
 const first=Math.floor(active/3)*3,chunk=words.slice(first,first+3);
 return <div style={{position:'absolute',left:76,top:483,width:928,display:'flex',gap:0}}>{chunk.map((w,i)=><span key={i} style={{visibility:t>=w.s?'visible':'hidden',background:'#092a60ef',padding:'10px 11px',fontSize:39,fontWeight:750,color:active===first+i?CYAN:'#fff',borderRadius:i===0?'8px 0 0 8px':i===chunk.length-1?'0 8px 8px 0':0}}>{w.w}</span>)}</div>;
};
export const Collage:React.FC=()=>{
 useFuentes();const t=useCurrentFrame()/FPS,id=sceneAt(t),closing=id===6,group=id===1||id===5;
 const transition=transitionAt(t);
 const textOpacity=transition?Math.abs(transition.p-.5)*2:1;
 const action=id===3?1:id===4?2:0;
 return <AbsoluteFill style={{background:NAVY,color:'#fff',fontFamily:'MontserratCGB',overflow:'hidden'}}>
  <Audio src={staticFile('voz/voz.wav')}/><Audio src={staticFile('voz/musica.wav')} volume={f=>.10*lin(f/FPS,24,26,1,0)}/>
  {STARTS.slice(1,7).map((at,i)=><Sequence key={at} from={Math.round((at-.18)*FPS)} durationInFrames={FPS}><Audio src={staticFile('voz/transicion.wav')} volume={i===2?.10:.07}/></Sequence>)}
  <PhotoWorld t={t} id={id}/>
  <AbsoluteFill style={{background:closing?'linear-gradient(180deg,#092a60e8,#092a60df 75%,#092a60f0)':'linear-gradient(180deg,#092a60d9 0%,#092a60b0 25%,#092a6020 35%,#092a6000 45%,#092a6000 91%,#092a60b0 100%)'}}/>
  <Textura t={t} grano={.04}/>
  {!closing&&<>
   <div style={{position:'absolute',left:76,top:180,width:928,opacity:textOpacity}}>
    <div style={{fontSize:23,fontWeight:700,letterSpacing:4,color:CYAN,marginBottom:30}}>{titles[id][0]}</div>
    <div style={{fontSize:id===0?78:82,fontWeight:850,lineHeight:1.05,letterSpacing:-3}}>{titles[id][1]}<br/><span style={{color:CYAN}}>{titles[id][2]}</span></div>
   </div>
   {textOpacity>.7&&<Captions t={t} id={id}/>}
   {!group&&<div style={{position:'absolute',left:76,top:584,display:'flex',alignItems:'center',gap:14,opacity:textOpacity}}><div style={{width:30,height:3,background:CYAN}}/><span style={{fontSize:30,fontWeight:650,letterSpacing:.2,textShadow:'0 2px 10px #092a60'}}>{actions[action]}</span></div>}
   <div style={{position:'absolute',left:76,top:1430,opacity:textOpacity}}><Logo name={id===2?brands[0]:id===3?brands[1]:id===4?brands[2]:'cgb'} w={id===4?405:id===3?350:380}/></div>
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
