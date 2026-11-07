import{readFileSync,writeFileSync}from'node:fs';import{join}from'node:path';
const p=join(import.meta.dirname,'montar.mjs');let s=readFileSync(p,'utf8');
s=s.replace('g.length===3','g.length===2');
s=s.replace('<g id="model"><path d="M410','<g id="model"><g transform="translate(140 100) scale(.7)"><path d="M410');
s=s.replace('fill="#c58c59"/></g>','fill="#c58c59"/></g></g>');
s=s.replace('<h2 id="head" class="title">${c.key===\'azure\'?','<h2 id="head" class="title" data-hold="CTA e identificación institucional durante la narración de cierre">${c.key===\'azure\'?');
writeFileSync(p,s);
