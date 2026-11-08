import{readFileSync,writeFileSync,mkdirSync,copyFileSync}from'node:fs';import{resolve,join}from'node:path';
const root=resolve(import.meta.dirname,'../..'),out=join(root,'entregas/2026-11-08-intros-cierres'),records=JSON.parse(readFileSync(join(out,'revision.json'),'utf8')),cfg=JSON.parse(readFileSync(join(import.meta.dirname,'config.json'),'utf8'));
writeFileSync(join(out,'index.html'),readFileSync(join(import.meta.dirname,'galeria-template.html'),'utf8').replace('DATA',JSON.stringify(records)));
copyFileSync(join(import.meta.dirname,'README.md'),join(out,'DOCUMENTACION.md'));mkdirSync(join(out,'originales'),{recursive:true});for(const c of cfg)copyFileSync(join(import.meta.dirname,'originales',c.src),join(out,'originales',c.id+'.mp4'));
