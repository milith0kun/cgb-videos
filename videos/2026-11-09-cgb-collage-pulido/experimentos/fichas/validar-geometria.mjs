import fs from 'node:fs';
import ts from 'typescript';
import assert from 'node:assert/strict';
const input=fs.readFileSync(new URL('../src/layout.ts',import.meta.url),'utf8');
const js=ts.transpileModule(input,{compilerOptions:{module:ts.ModuleKind.ESNext,target:ts.ScriptTarget.ES2020}}).outputText;
const {FPS,DURATION,PHOTO_RATIO,PHOTO_NAMES,STARTS,layoutAt,cameraAt,sceneAt,transitionAt,contentBounds,actionBounds}=await import(`data:text/javascript;base64,${Buffer.from(js).toString('base64')}`);
const P=1500;
function projectPoint(x,y,z,cam){const s=P/(P+z-cam.z),a=-cam.giro*Math.PI/180;const px=(x-cam.x)*s,py=(y-cam.y)*s;return [540+px*Math.cos(a)-py*Math.sin(a),960+px*Math.sin(a)+py*Math.cos(a)];}
function projectedBox(photo,box,cam){
 const height=photo.w*PHOTO_RATIO,angle=photo.rotation*Math.PI/180;
 const points=[[box.x,box.y],[box.x+box.w,box.y],[box.x,box.y+box.h],[box.x+box.w,box.y+box.h]].map(([u,v])=>{
  const x=(u-.5)*photo.w,y=(v-.5)*height;
  return projectPoint(photo.x+x*Math.cos(angle)-y*Math.sin(angle),photo.y+x*Math.sin(angle)+y*Math.cos(angle),photo.z,cam);
 });
 return [Math.min(...points.map(p=>p[0])),Math.min(...points.map(p=>p[1])),Math.max(...points.map(p=>p[0])),Math.max(...points.map(p=>p[1]))];
}
let maxPixelScale=0,checkedActions=0;
for(let frame=0;frame<FPS*DURATION;frame++){
 const t=frame/FPS,cam=cameraAt(t),photos=layoutAt(t),scene=sceneAt(t);
 assert.ok(Object.values(cam).every(Number.isFinite),`camera non-finite frame${frame}`);
 assert.ok(cam.z<=70&&cam.z>=-70,`camera too near frame${frame}`);
 for(const [i,photo]of photos.entries()){
  assert.ok(Object.values(photo).every(Number.isFinite),`photo non-finite frame${frame}`);
  const s=P/(P+photo.z-cam.z),pixelScale=photo.w*s/941;
  maxPixelScale=Math.max(maxPixelScale,pixelScale);
  assert.ok(pixelScale<=1.25,`enlargement>${pixelScale} frame${frame}`);
  assert.ok(photo.opacity>=0&&photo.opacity<=1,`opacity frame${frame}`);
  if(!transitionAt(t)&&photo.opacity>.99){
   for(const box of [contentBounds[i],actionBounds[i]]){
    const [l,top,r,bottom]=projectedBox(photo,box,cam);
    assert.ok(l>=0&&r<=1080&&top>=0&&bottom<=1920,`content outside frame${frame} ${PHOTO_NAMES[i]}: ${[l,top,r,bottom]}`);
   }
   checkedActions++;
  }
 }
 if(!transitionAt(t)&&scene>=2&&scene<=4){
  const expected=scene-2;
  assert.equal(photos.filter(p=>p.opacity>.99).length,1,`extra discipline frame${frame}`);
  assert.ok(photos[expected].opacity>.99,`wrong institution photo frame${frame}`);
 }
}
console.log(`PASS ${FPS*DURATION} fotogramas; cámara finita/acotada; acciones y contactos dentro de pantalla en régimen; ampliación máxima ${maxPixelScale.toFixed(3)}× resolución fuente; ${checkedActions} placas verificadas.`);
