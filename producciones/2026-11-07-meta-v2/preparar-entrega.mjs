import{readFileSync,writeFileSync}from'node:fs';import{join}from'node:path';
const a=join(import.meta.dirname,'../2026-11-07-meta-originales');
let s=readFileSync(join(a,'entregar.py'),'utf8').replaceAll('2026-11-07-meta-seis-originales','2026-11-07-meta-v2');
s=s.replace("if c['key'] in ['azure','bio','software']:",'if True:').replace("flow=t['scenes'][3];start=flow['start']+.15;length=min(3,flow['duration']-.2)","flow=t['scenes'][2];start=flow['start'];length=t['scenes'][4]['start']-start");
s=s.replace('crop=960:880:60:300,fps=12,scale=540:-1:flags=lanczos','fps=10,scale=360:640:flags=lanczos').replace('palettegen=max_colors=64','palettegen=max_colors=96');
s=s.replace('La maqueta minera se redujo para no tocar el primer rótulo.','Se revisaron las nuevas imágenes de modelos, las placas de herramientas con función y el recorrido animado.').replace('Se incluyen tres GIF de esquemas animados','Se incluyen seis GIF de las secciones renovadas');
writeFileSync(join(import.meta.dirname,'entregar.py'),s);
let g=readFileSync(join(a,'galeria.mjs'),'utf8').replaceAll('2026-11-07-meta-seis-originales','2026-11-07-meta-v2').replace("['azure','bio','software'].includes(c.key)",'true').replace('Seis campañas. Seis videos nuevos.','Seis campañas. Versión visual 2.').replace('Fotografías originales, herramientas reconocibles y esquemas animados.','Nuevos modelos detallados, herramientas en contexto y procesos animados.');
writeFileSync(join(import.meta.dirname,'galeria.mjs'),g);
