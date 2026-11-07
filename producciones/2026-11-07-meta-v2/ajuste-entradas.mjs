import{readFileSync,writeFileSync}from'node:fs';import{join,resolve}from'node:path';
const base=import.meta.dirname,root=resolve(base,'../..');
for(const k of ['azure','trading','software']){const p=join(root,'videos',`2026-11-07-meta-${k}-v2/compositions/herramientas.html`);writeFileSync(p,readFileSync(p,'utf8').replaceAll('{y:75,opacity:0}','{y:-25,opacity:0}'));}
const p=join(base,'montar.mjs');writeFileSync(p,readFileSync(p,'utf8').replace('{y:75,opacity:0}','{y:${[\'azure\',\'trading\',\'software\'].includes(c.key)?-25:75},opacity:0}'));
