import{existsSync}from'node:fs';import{resolve,join}from'node:path';import{spawnSync}from'node:child_process';import{auditarRecursos}from'./recursos-proyecto.mjs';
const root=resolve(import.meta.dirname,'..'),folder='2026-11-07-cyber-wow',p=join(root,'videos',folder),audit=auditarRecursos(p);
if(audit.faltantes.length||audit.externos.length)throw Error(JSON.stringify(audit));
function run(cmd,args){const r=spawnSync(cmd,args,{cwd:root,stdio:'inherit'});if(r.error||r.status!==0)throw Error(r.error?.message??'Falló '+args.join(' '));}
if(!existsSync(join(p,'renders',folder+'.mp4')))run(process.execPath,['herramientas/producir.mjs','videos/'+folder]);
run(process.platform==='win32'?join(root,'.venv/Scripts/python.exe'):join(root,'.venv/bin/python'),['producciones/2026-11-07-cyber-wow/entregar.py']);
