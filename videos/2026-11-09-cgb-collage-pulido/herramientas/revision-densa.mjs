import {bundle} from '@remotion/bundler';
import {openBrowser,selectComposition,renderStill} from '@remotion/renderer';
import fs from 'node:fs/promises';
import path from 'node:path';
import {spawnSync} from 'node:child_process';
const root=process.cwd();
const out=path.join(root,'salida','revision-densa');
await fs.mkdir(out,{recursive:true});
const times=new Set();
for(let i=0;i<130;i++) times.add(i*12);
for(const s of [3.44,7.04,9.6,12.8,15.835,20.955]) for(let k=-6;k<=6;k++) times.add(Math.round((s+k*.05)*60));
times.add(1559);
const frames=[...times].filter(n=>n>=0&&n<1560).sort((a,b)=>a-b);
const serveUrl=await bundle({entryPoint:path.join(root,'src/index.ts')});
const browser=await openBrowser('chrome');
try{
 const composition=await selectComposition({serveUrl,id:'Collage',puppeteerInstance:browser});
 let cursor=0,done=0;
 await Promise.all(Array.from({length:4},async()=>{while(cursor<frames.length){const frame=frames[cursor++];await renderStill({serveUrl,composition,frame,puppeteerInstance:browser,scale:.25,output:path.join(out,`f_${String(frame).padStart(4,'0')}.png`)});if(++done%40===0)process.stdout.write(`Revisión: ${done}/${frames.length}\n`);}}));
 const pages=[];
 for(let i=0;i<frames.length;i+=20){
  const chunk=frames.slice(i,i+20);const page=Math.floor(i/20)+1;
  const list=path.join(out,`pagina-${page}.txt`);await fs.writeFile(list,chunk.map(f=>`file 'f_${String(f).padStart(4,'0')}.png'`).join('\n')+'\n');
  const target=path.join(out,`pagina-${page}.jpg`);
  const r=spawnSync('ffmpeg',['-v','error','-f','concat','-safe','0','-i',list,'-vf',`scale=216:384,tile=5x4:padding=4:color=0x092a60`,'-frames:v','1','-y',target],{encoding:'utf8'});
  if(r.status!==0)throw new Error(r.stderr);
  pages.push({page,file:target,frames:chunk,seconds:chunk.map(f=>+(f/60).toFixed(3))});
 }
 await fs.writeFile(path.join(out,'indice.json'),JSON.stringify({count:frames.length,pages},null,2));
 console.log(`Listo: ${frames.length} fotogramas en ${pages.length} mosaicos`);
}finally{await browser.close({silent:true});}
