import{readFileSync,existsSync,mkdirSync,writeFileSync}from'node:fs';import{resolve,join}from'node:path';import{spawnSync}from'node:child_process';import{auditarRecursos}from'./recursos-proyecto.mjs';
const root=resolve(import.meta.dirname,'..'),base=join(root,'producciones/2026-11-07-meta-v2'),cs=JSON.parse(readFileSync(join(base,'produccion.json'),'utf8')),checkOnly=process.argv.includes('--comprobar');
if(process.argv.slice(2).some(x=>x!=='--comprobar'))throw Error('Opción desconocida');
function run(cmd,args,cwd=root){const r=spawnSync(cmd,args,{cwd,stdio:'inherit'});if(r.error||r.status!==0)throw Error(r.error?.message??`Falló ${args.join(' ')}`);}
for(const c of cs){const a=auditarRecursos(join(root,'videos',c.folder));if(a.faltantes.length||a.externos.length)throw Error(c.key+': '+JSON.stringify(a));console.log(c.key+': recursos completos, sin rutas externas.');}
if(!checkOnly){
 mkdirSync(join(base,'logs'),{recursive:true});
 for(const c of cs){const p=join(root,'videos',c.folder),normal=join(p,'renders',c.folder+'-final.mp4'),corrected=join(p,'renders',c.folder+'-corregido-final.mp4');if(!existsSync(normal)&&!existsSync(corrected))run(process.execPath,['herramientas/producir.mjs','videos/'+c.folder]);else console.log(c.key+': conserva exportación existente.');}
 const python=process.platform==='win32'?join(root,'.venv/Scripts/python.exe'):join(root,'.venv/bin/python');
 run(python,[join(base,'entregar.py')]);
 for(const name of ['portadas.mjs','revision-final.mjs','galeria.mjs'])run(process.execPath,[join(base,name)]);
 console.log('Entrega: '+join(root,'entregas/2026-11-07-meta-v2/index.html'));
}
