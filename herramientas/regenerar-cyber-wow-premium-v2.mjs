import {existsSync} from 'node:fs';
import {resolve,join} from 'node:path';
import {spawnSync} from 'node:child_process';
import {auditarRecursos} from './recursos-proyecto.mjs';
const root=resolve(import.meta.dirname,'..'),folder='2026-11-07-cyber-wow-premium-v2',project=join(root,'videos',folder);
function run(cmd,args){const r=spawnSync(cmd,args,{cwd:root,stdio:'inherit'});if(r.error||r.status!==0)throw Error(r.error?.message??`Falló ${args.join(' ')}`)}
run(process.execPath,['producciones/2026-11-07-cyber-wow-premium-v2/montar.mjs']);
const audit=auditarRecursos(project);if(audit.faltantes.length||audit.externos.length)throw Error(JSON.stringify(audit));
if(!existsSync(join(project,'renders',folder+'.mp4')))run(process.execPath,['herramientas/producir.mjs','videos/'+folder]);
run(process.platform==='win32'?join(root,'.venv/Scripts/python.exe'):join(root,'.venv/bin/python'),['producciones/2026-11-07-cyber-wow-premium-v2/entregar.py']);
