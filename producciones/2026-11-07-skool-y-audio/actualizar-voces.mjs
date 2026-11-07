import{readFileSync,writeFileSync}from'node:fs';import{join}from'node:path';
const p=join(import.meta.dirname,'produccion.json'),cs=JSON.parse(readFileSync(p));
for(const c of cs){c.pronunciacion.Academy='Académi';c.segments.forEach((s,i)=>{s.voice=i%2?'aura-2-javier-es':'aura-2-gloria-es';s.rate=1.10;s.pronunciacion=i%2?{Academy:'Academy'}:{};});}
const s=cs.find(c=>c.key==='skool').segments;s[1].text='Únete a CGB Academy. Nos encuentras en Skool.';s[4].text='Únete a la comunidad en Skool.';s[5].text='CGB Academy. Nos vemos en Skool.';
writeFileSync(p,JSON.stringify(cs,null,2));
