import{readFileSync,existsSync}from'node:fs';import{resolve,relative,isAbsolute}from'node:path';
export function auditarRecursos(project){
 const root=resolve(project),pending=['index.html'],seen=new Set(),faltantes=[],externos=[];
 while(pending.length){const file=pending.pop();if(seen.has(file))continue;seen.add(file);const path=resolve(root,file);if(!existsSync(path)){faltantes.push({archivo:file,recurso:file});continue;}
  const text=readFileSync(path,'utf8');const refs=[...text.matchAll(/(?:\bsrc|data-composition-src)\s*=\s*["']([^"']+)["']|url\(\s*["']?([^)'"\s]+)["']?\s*\)/g)].map(m=>m[1]??m[2]);
  for(const ref of refs){if(/^(data:|#)/.test(ref))continue;const clean=ref.split(/[?#]/)[0],target=resolve(root,clean),rel=relative(root,target);
   if(/^[a-z]+:/i.test(clean)||isAbsolute(clean)||rel==='..'||rel.startsWith('..\\')||rel.startsWith('../')){externos.push({archivo:file,recurso:ref});continue;}
   if(!existsSync(target))faltantes.push({archivo:file,recurso:ref});else if(/\.html$/i.test(clean))pending.push(clean);
  }
 }
 return{archivos:[...seen],faltantes,externos};
}
