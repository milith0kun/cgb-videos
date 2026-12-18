import fs from 'node:fs';
import ts from 'typescript';
import assert from 'node:assert/strict';
const input=fs.readFileSync(new URL('../src/layout.ts',import.meta.url),'utf8');
const js=ts.transpileModule(input,{compilerOptions:{module:ts.ModuleKind.ESNext,target:ts.ScriptTarget.ES2020}}).outputText;
const {FPS,DURATION,PERSPECTIVE,STARTS,PHOTO_NAMES,sceneAt,worldAt,cameraFor,planeRect,sourcePoint,projected,transitionAt}=await import(`data:text/javascript;base64,${Buffer.from(js).toString('base64')}`);
let maxScale=0,irisFrames=0,minDepth=Infinity,checked=0;
const irisPositions=[];
for(let frame=0;frame<FPS*DURATION;frame++){
 const t=frame/FPS,world=worldAt(t),transition=transitionAt(t);
 assert.ok(sceneAt(t)>=0&&sceneAt(t)<=6,`scene frame${frame}`);
 const worlds=transition?[transition.previous,transition.next]:[world];
 for(const w of worlds){
  const cam=cameraFor(w,t);
  assert.ok(Object.values(cam).every(Number.isFinite),`camera finite frame${frame} world${w}`);
  assert.ok(cam.z>=-180&&cam.z<=100,`camera bounds frame${frame} world${w}`);
  assert.ok(Math.abs(cam.x)<=65&&Math.abs(cam.giro)<=.35,`camera lateral bounds frame${frame}`);
  for(const z of [160,500,600,650,750,1050,2200,2400,2700]){
   const denominator=PERSPECTIVE+z-cam.z;
   assert.ok(denominator>0,`layer crosses camera frame${frame}`);
   minDepth=Math.min(minDepth,denominator);
  }
  const r=planeRect(600),s=PERSPECTIVE/(PERSPECTIVE+600-cam.z);
  const scale=r.w*s/1080;
  maxScale=Math.max(maxScale,scale);
  assert.ok(scale<=1.4,`group nominal scale>${scale} frame${frame}`);
  checked++;
 }
 if(transition){
  const cam=cameraFor(transition.previous,t),q=projected(sourcePoint(transition.previous),cam);
  assert.ok(Object.values(q).every(Number.isFinite),`iris finite frame${frame}`);
  assert.ok(q.x>=0&&q.x<=1080&&q.y>=0&&q.y<=1920,`iris outside frame${frame}: ${JSON.stringify(q)}`);
  irisFrames++;
 }
}
for(let i=0;i<3;i++){
 const t=[9.6,12.8,15.835][i];const point=projected(sourcePoint(i),cameraFor(i,t));
 irisPositions.push(`${PHOTO_NAMES[i]} (${point.x.toFixed(1)},${point.y.toFixed(1)})`);
}
// El taller comparte cámara y geometría a través de sus tres rótulos: no hay saltos en3.44/7.04.
for(const t of [STARTS[1],STARTS[2]])assert.equal(worldAt(t-.001),worldAt(t+.001));
// Cierre conserva el mismo mundo y cámara de la actividad conjunta.
assert.deepEqual(cameraFor(3,20.955),cameraFor(3,25.99));
console.log(`PASS ${FPS*DURATION} fotogramas; ${checked} cámaras finitas; escala máxima grupo ${maxScale.toFixed(3)}× encuadre nominal; ${irisFrames} fotogramas de iris con origen en pantalla; profundidad mínima ${minDepth.toFixed(0)}px.`);
console.log(`Orígenes: ${irisPositions.join('; ')}.`);
console.log('Apoyos, herramientas y personas comparten cada asset/transformation; la apariencia requiere revisar capturas. No se certifican visualmente bordes, sombras ni oclusiones con este cálculo.');
