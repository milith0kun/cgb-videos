import React from 'react';
import {AbsoluteFill,Audio,Img,staticFile,useCurrentFrame,interpolate,Sequence} from 'remotion';
import tl from './timeline.json';
export const FPS=30; export const DURACION=26*FPS;
const navy='#092A60',cyan='#4DC4D3';
const scenes=[{s:0,e:3.44,title:'Lo que sabes.\nLo que puedes hacer.',tag:'EL CONOCIMIENTO EN ACCIÓN',i:-1},{s:3.44,e:7.04,title:'Distintas miradas.\nUn mismo impulso.',tag:'CGB ACADEMY',i:-1},{s:7.04,e:9.6,title:'Tecnología\ne ingeniería.',tag:'CIIP LATAM',i:0},{s:9.6,e:12.8,title:'Geociencias\ny minería.',tag:'GEOMINA LATAM',i:1},{s:12.8,e:15.835,title:'Ciencias\nbiomédicas.',tag:'BIOMEDIC LEARNING',i:2},{s:15.835,e:20.955,title:'Seguir aprendiendo.\nAfrontar desafíos.',tag:'TRES INSTITUCIONES',i:-1},{s:20.955,e:26,title:'El conocimiento\ntoma forma.',tag:'CGB ACADEMY',i:-2}];
const Person:React.FC<{i:number,w:number,x:number,y:number,t:number}>=({i,w,x,y,t})=><div style={{position:'absolute',left:x,top:y,width:w,height:w*1.5,overflow:'hidden',transform:`translateY(${Math.sin(t*.8+i)*7}px) rotate(${Math.sin(t*.4+i)*.6}deg)`,filter:'drop-shadow(0 20px 28px #061a3f99)'}}><Img src={staticFile('img/personas.png')} style={{position:'absolute',width:w*3,height:w*1.5,maxWidth:'none',left:-i*w,top:0}}/></div>;
const Logo:React.FC<{name:string,w:number}>=({name,w})=><Img src={staticFile(`marca/${name}.png`)} style={{width:w,height:125,objectFit:'contain'}}/>;
export const Collage:React.FC=()=>{
const f=useCurrentFrame(),t=f/FPS; const scene=scenes.find(s=>t>=s.s&&t<s.e)||scenes[6]; const local=t-scene.s;
const arrival=interpolate(local,[0,.42],[0,1],{extrapolateRight:'clamp'}); const individual=scene.i>=0,closing=scene.i===-2;
const sw=tl.palabras.filter(w=>w.s>=scene.s&&w.s<scene.e); const group=Math.max(0,Math.floor(sw.findIndex(w=>t>=w.s&&t<w.e)/3)); const words=sw.slice(group*3,group*3+3); const show=words.length&&t>=words[0].s&&t<words[words.length-1].e;
return <AbsoluteFill style={{background:navy,color:'white',fontFamily:'Montserrat',overflow:'hidden'}}>
<style>{`@font-face{font-family:Montserrat;src:url('${staticFile('fonts/Montserrat.ttf')}') format('truetype');font-weight:100 900}`}</style>
<Audio src={staticFile('voz/voz.wav')}/>{scenes.slice(1).map((s,i)=><Sequence key={i} from={Math.round(s.s*FPS)} durationInFrames={30}><Audio src={staticFile('voz/transicion.wav')} volume={.13}/></Sequence>)}<Audio src={staticFile('voz/musica.wav')} volume={x=>.10*interpolate(x/FPS,[0,.3,24,26],[0,1,1,0],{extrapolateRight:'clamp'})}/>
<div style={{position:'absolute',inset:-60,overflow:'hidden',transform:`scale(${1.03+local*.009}) translateX(${Math.sin(t*.3)*12}px)`}}>
<Img src={staticFile('img/entornos.png')} style={{position:'absolute',height:'100%',width:individual?'300%':'100%',maxWidth:'none',left:individual?`${-scene.i*100}%`:0,objectFit:'fill',opacity:closing?.18:.72}}/>
</div>
<div style={{position:'absolute',inset:0,background:'linear-gradient(180deg,#092a60f2 0%,#092a60d9 26%,#092a6020 60%,#092a60ee 88%)'}}/>
{!closing&&<>
<div style={{position:'absolute',left:76,top:180,fontWeight:700,fontSize:24,letterSpacing:5,color:cyan}}>{scene.tag}</div>
<div style={{position:'absolute',left:72,top:260,width:935,fontSize:individual?82:78,lineHeight:1.06,fontWeight:850,letterSpacing:-3,whiteSpace:'pre-line',transform:`translateY(${(1-arrival)*30}px)`,opacity:scene.s===0?1:arrival}}>{scene.title}</div>
<div style={{position:'absolute',left:76,top:individual?505:500,width:interpolate(local,[0,1],[50,360],{extrapolateRight:'clamp'}),height:6,background:cyan}}/>
{individual?<Person i={scene.i} w={790} x={170+(1-arrival)*120-local*10} y={560} t={t}/>:<>{[0,1,2].map((i)=><Person key={i} i={i} w={410} x={-40+i*365+(1-arrival)*40} y={720+(i===1?-20:35)} t={t}/>)}</>}
<div style={{position:'absolute',left:76,top:1080,background:'#092a60dd',padding:'20px 30px',borderLeft:`5px solid ${cyan}`,fontSize:24,fontWeight:650}}>{individual?['DISEÑAR · APLICAR','EXPLORAR · COMPRENDER','INVESTIGAR · ANALIZAR'][scene.i]:'FORMACIÓN QUE CONECTA MIRADAS'}</div>
</>}
{closing&&<>
<div style={{position:'absolute',top:290,left:120,width:840,display:'flex',justifyContent:'center'}}><Logo name="cgb" w={700}/></div>
<div style={{position:'absolute',top:590,left:76,width:928,fontSize:90,lineHeight:1.06,letterSpacing:-3,fontWeight:850}}>El conocimiento<br/><span style={{color:cyan}}>toma forma.</span></div>
<div style={{position:'absolute',top:990,left:60,width:960,display:'flex',justifyContent:'space-between',alignItems:'center'}}>{['ciip','geomina','biomedic'].map(b=><Logo key={b} name={b} w={285}/>)}</div>
<div style={{position:'absolute',top:930,left:76,fontSize:22,letterSpacing:3,color:cyan}}>NUESTRAS INSTITUCIONES</div>
</>}
{show&&<div style={{position:'absolute',top:1230,left:70,width:940,display:'flex',justifyContent:'center',gap:13}}>{words.map((w,i)=><span key={i} style={{padding:'12px 8px',background:navy,fontSize:41,fontWeight:750,color:t>=w.s&&t<w.e?cyan:'white'}}>{w.w}</span>)}</div>}
{!closing&&<div style={{position:'absolute',top:1480,left:76}}><Logo name={individual?['ciip','geomina','biomedic'][scene.i]:'cgb'} w={individual?390:430}/></div>}
<div style={{position:'absolute',bottom:70,left:76,fontSize:18,letterSpacing:2,opacity:.7}}>CGB ACADEMY · IMÁGENES ILUSTRATIVAS</div>
<div style={{position:'absolute',top:0,left:0,height:7,width:`${t/26*100}%`,background:cyan}}/>
{local<.24&&scene.s>0&&<div style={{position:'absolute',top:0,bottom:0,width:200,background:cyan,transform:`translateX(${interpolate(local,[0,.24],[-300,1300])}px) skewX(-15deg)`}}/>}
</AbsoluteFill>};
