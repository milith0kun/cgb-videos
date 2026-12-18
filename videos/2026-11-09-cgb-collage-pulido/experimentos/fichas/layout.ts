export const FPS = 60;
export const DURATION = 26;
export const STARTS = [0, 3.44, 7.04, 9.6, 12.8, 15.835, 20.955, 26];
export const PHOTO_NAMES = ['ingenieria', 'mineria', 'laboratorio'] as const;
export const PHOTO_RATIO = 1672 / 941;
export const PERSPECTIVE = 1500;
export type PhotoState = {x:number;y:number;z:number;w:number;rotation:number;opacity:number};
export type CameraState = {x:number;y:number;z:number;giro:number;fd:number;ap:number};
export const clamp01 = (v:number) => Math.max(0, Math.min(1, v));
const smooth = (v:number) => {const p=clamp01(v);return p*p*(3-2*p);};
export const sceneAt = (t:number) => Math.max(0, Math.min(6, STARTS.findIndex((s,i)=>i<7&&t>=s&&t<STARTS[i+1])));
const state = (screenX:number,screenY:number,screenWidth:number,z:number,rotation=0,opacity=1):PhotoState => {
 const s=PERSPECTIVE/(PERSPECTIVE+z);
 return {x:(screenX-540)/s,y:(screenY-960)/s,z,w:screenWidth/s,rotation,opacity};
};
const gallery = (closing=false):PhotoState[] => [0,1,2].map(i=>state([205,540,875][i],closing?1090:1020,closing?290:300,[1050,900,1150][i],[-2.2,0,2.2][i]));
export const targetLayout = (scene:number):PhotoState[] => {
 if(scene===1||scene===5||scene===6)return gallery(scene===6);
 const active=scene===3?1:scene===4?2:0;
 return [0,1,2].map(i=>i===active?state(540,960,1000,900,0):state(i<active?-850-(active-i-1)*800:1850+(i-active-1)*800,960,950,1100,0,0));
};
const mixState = (a:PhotoState,b:PhotoState,p:number):PhotoState=>({x:a.x+(b.x-a.x)*p,y:a.y+(b.y-a.y)*p,z:a.z+(b.z-a.z)*p,w:a.w+(b.w-a.w)*p,rotation:a.rotation+(b.rotation-a.rotation)*p,opacity:a.opacity+(b.opacity-a.opacity)*p});
export const transitionAt = (t:number) => {
 for(let next=1;next<7;next++){
  const boundary=STARTS[next];
  if(t>=boundary-.22&&t<boundary+.30)return {previous:next-1,next,p:smooth((t-(boundary-.22))/.52)};
 }
 return null;
};
export const layoutAt = (t:number):PhotoState[] => {
 const transition=transitionAt(t);
 if(!transition)return targetLayout(sceneAt(t));
 const a=targetLayout(transition.previous),b=targetLayout(transition.next);
 return a.map((item,i)=>mixState(item,b[i],transition.p));
};
// El movimiento se aplica a la fotografía completa: personas, herramienta, apoyo y sombras comparten transformación.
export const cameraAt = (t:number):CameraState => ({x:18*Math.sin(t*.21),y:5*Math.sin(t*.25),z:-22+48*Math.sin(t*.10),giro:.10*Math.sin(t*.17),fd:900-(-22+48*Math.sin(t*.10)),ap:0});
export const contentBounds = [
 {x:.20,y:.32,w:.77,h:.65},
 {x:.08,y:.33,w:.84,h:.64},
 {x:.27,y:.35,w:.58,h:.61},
];
export const actionBounds = [
 {x:.22,y:.60,w:.74,h:.10},
 {x:.48,y:.61,w:.17,h:.10},
 {x:.49,y:.46,w:.26,h:.20},
];
