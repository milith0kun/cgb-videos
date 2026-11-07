import{readFileSync,writeFileSync}from'node:fs';import{join}from'node:path';
const old=join(import.meta.dirname,'../2026-11-07-cyber-wow/montar.mjs');let s=readFileSync(old,'utf8');
s=s.replace("config=JSON.parse(readFileSync(join(import.meta.dirname,'produccion.json')))","config=JSON.parse(readFileSync(join(import.meta.dirname,'produccion.json'))).find(c=>c.key==='cyber')");
s=s.replaceAll('Object.entries(config.images)','Object.entries(config.images??{})');
s=s.replace(/execFileSync\(join\(root,'\.venv\/Scripts\/python\.exe'\)[^\n]+\n/,'');
s=s.replace('src="assets/musica.wav"','src="assets/musica-duck.wav"').replace('data-volume=".065"','data-volume="1"').replace('data-fade-out="1.4"','data-fade-out=".7"');
s=s.replace('Aprende más.<span class="cyan">Da el siguiente<br>paso.</span>','Aprende más.<span class="cyan">Avanza.</span>');
s=s.replace("voces:['aura-2-celeste-es','aura-2-luciano-es']","voces:['aura-2-gloria-es','aura-2-javier-es']");
// La identidad real de Skool complementa la condición de membresía, sin alterar sus colores.
s=s.replace('<p id="eligibility" class="qualifier"', '<div style="position:absolute;left:710px;top:890px;width:260px;height:100px;background:#fff;padding:20px" data-layout-ignore><img src="assets/marca/skool.png" alt="Skool" style="width:100%;height:100%;object-fit:contain"/></div><p id="eligibility" class="qualifier"');
writeFileSync(join(import.meta.dirname,'montar-cyber.mjs'),s);
