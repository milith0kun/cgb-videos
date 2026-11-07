import{readFileSync,writeFileSync,mkdirSync}from'node:fs';import{resolve,join}from'node:path';import{spawnSync}from'node:child_process';
const root=resolve(import.meta.dirname,'../..'),cs=JSON.parse(readFileSync(join(import.meta.dirname,'produccion.json')));
mkdirSync(join(import.meta.dirname,'logs'),{recursive:true});
for(const c of cs){const r=spawnSync(process.execPath,['herramientas/producir.mjs','videos/'+c.folder],{cwd:root,encoding:'utf8'});writeFileSync(join(import.meta.dirname,'logs',c.key+'-render.log'),r.stdout+r.stderr);console.log(c.key,'exportación',r.status);if(r.status)throw Error(c.key+' falló; revisar log');}
