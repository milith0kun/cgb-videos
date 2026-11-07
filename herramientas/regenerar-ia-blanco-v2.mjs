import{existsSync}from'node:fs';import{resolve,join}from'node:path';import{spawnSync}from'node:child_process';import{auditarRecursos}from'./recursos-proyecto.mjs';
const root=resolve(import.meta.dirname,'..'),folder='2026-11-07-ia-voz-real-blanco-v2',p=join(root,'videos',folder);
function run(cmd,args){const r=spawnSync(cmd,args,{cwd:root,stdio:'inherit'});if(r.error||r.status!==0)throw Error(r.error?.message??`Falló ${args.join(' ')}`)}
run(process.execPath,['producciones/2026-11-07-ia-voz-real-blanco-v2/montar.mjs']);
const a=auditarRecursos(p);if(a.faltantes.length||a.externos.length)throw Error(JSON.stringify(a));
if(!existsSync(join(p,'renders',folder+'-final.mp4')))run(process.execPath,['herramientas/producir.mjs','videos/'+folder]);
run(process.platform==='win32'?join(root,'.venv/Scripts/python.exe'):join(root,'.venv/bin/python'),['producciones/2026-11-07-ia-voz-real-blanco-v2/unir.py']);
