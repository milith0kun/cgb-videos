export const FPS=60;
export const DURATION=26;
export const STARTS=[0,3.44,7.04,9.6,12.8,15.835,20.955,26];
export const PHOTO_NAMES=['ingenieria','mineria','laboratorio'] as const;
export const PHOTO_RATIO=1672/941;
export const PERSPECTIVE=1500;
export type CameraState={x:number;y:number;z:number;giro:number;fd:number;ap:number};
export type PlaneRect={x:number;y:number;z:number;w:number;h:number};
export const clamp01=(v:number)=>Math.max(0,Math.min(1,v));
export const smooth=(v:number)=>{const p=clamp01(v);return p*p*(3-2*p);};
const mix=(a:number,b:number,p:number)=>a+(b-a)*p;
export const sceneAt=(t:number)=>Math.max(0,Math.min(6,STARTS.findIndex((s,i)=>i<7&&t>=s&&t<STARTS[i+1])));
export const worldAt=(t:number)=>t<9.6?0:t<12.8?1:t<15.835?2:3;
export const cameraFor=(world:number,t:number):CameraState=>{
 const ranges=[[0,9.6],[9.6,12.8],[12.8,15.835],[15.835,20.955]];
 const [a,b]=ranges[world],p=smooth((Math.min(t,20.955)-a)/(b-a));
 const z=mix(world===3?-100:-180,world===3?80:100,p);
 const x=mix(world%2===0?-65:55,world%2===0?55:-65,p);
 return {x,y:.56*z,z,giro:mix(world%2===0?-.35:.35,world%2===0?.35:-.35,p),fd:600-z,ap:.16};
};
export const cameraAt=(t:number)=>cameraFor(worldAt(t),t);
// Ambos planos comparten encuadre nominal: la foto reconstruye su composición a cámara z=0.
export const planeRect=(z:number,screenW=1080,screenX=540,screenY=960):PlaneRect=>{
 const k=(PERSPECTIVE+z)/PERSPECTIVE,w=screenW*k,h=screenW*PHOTO_RATIO*k;
 return {x:(screenX-540)*k-w/2,y:(screenY-960)*k-h/2,z,w,h};
};
export const originUV=[[.17,.62],[.56,.665],[.53,.48]];
export const sourcePoint=(world:number):[number,number,number]=>{
 const [u,v]=originUV[world],r=planeRect(600);
 return [r.x+r.w*u,r.y+r.h*v,600];
};
export const projected=(p:[number,number,number],c:CameraState)=>{
 const s=PERSPECTIVE/(PERSPECTIVE+p[2]-c.z),a=-c.giro*Math.PI/180;
 const x=(p[0]-c.x)*s,y=(p[1]-c.y)*s;
 return {x:540+x*Math.cos(a)-y*Math.sin(a),y:960+x*Math.sin(a)+y*Math.cos(a),s};
};
export const transitionAt=(t:number)=>{
 for(const [previous,boundary] of [[0,9.6],[1,12.8],[2,15.835]]){
  if(t>=boundary-.14&&t<boundary+.50)return {previous,next:previous+1,boundary,p:clamp01((t-boundary+.14)/.64)};
 }
 return null;
};
