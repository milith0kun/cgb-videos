import{readFileSync}from'node:fs';import{resolve,join}from'node:path';import{execFileSync}from'node:child_process';
const root=resolve(import.meta.dirname,'../..'),out=join(root,'entregas/2026-11-07-meta-v2'),cs=JSON.parse(readFileSync(join(import.meta.dirname,'produccion.json')));
for(const [i,c]of cs.entries()){const t=JSON.parse(readFileSync(join(root,'videos',c.folder,'timeline.json')));const stem=String(i+1).padStart(2,'0')+'-'+c.key;execFileSync('ffmpeg',['-v','error','-y','-ss',String(t.scenes[2].start+1.25),'-i',join(out,stem+'.mp4'),'-frames:v','1','-q:v','2',join(out,stem+'-portada.jpg')]);}
console.log('Portadas de las secciones renovadas.');
