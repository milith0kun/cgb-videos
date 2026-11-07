// Montaje editable de esta campaña. No llama a modelos ni cambia las fuentes de investigación.
import { readFileSync, writeFileSync, cpSync, mkdirSync, existsSync } from 'node:fs';
import { resolve, join } from 'node:path';
import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
const root = resolve(import.meta.dirname, '../..');
const campaigns = JSON.parse(readFileSync(join(import.meta.dirname, 'produccion.json'), 'utf8'));
const esc = s => String(s).replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;').replaceAll('"', '&quot;');
const norm = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]/g, '');
const r = n => Math.round(n * 1000) / 1000;
const css = `
#root{position:absolute;inset:0;overflow:hidden;font-family:Montserrat,sans-serif;color:#fff;background:#092a60}
*{box-sizing:border-box} h1,h2,h3,p{margin:0} .photo{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.accent{color:#4dc4d3}.label{font-size:30px;font-weight:750;letter-spacing:3px;line-height:1.35}
.headline{position:absolute;left:96px;right:96px;top:230px;font-size:104px;line-height:1.04;letter-spacing:-4px;font-weight:850}
.headline span{display:block}.short-rule{position:absolute;left:98px;top:540px;width:140px;height:8px;background:#4dc4d3;transform-origin:left}
.navy-panel{position:absolute;left:0;top:0;width:100%;height:940px;background:#092a60}
.logo{position:absolute;left:96px;top:232px;width:390px;height:150px;object-fit:contain;object-position:left center}
.subline{position:absolute;left:98px;top:393px;color:#4dc4d3;font-size:30px;font-weight:700;letter-spacing:2px;max-width:880px}
.reveal-title{position:absolute;left:96px;right:90px;top:480px;font-size:106px;line-height:1.02;letter-spacing:-4px;font-weight:850}
.reveal-title span{display:block}.image-band{position:absolute;left:0;top:950px;bottom:0;width:100%;overflow:hidden}
.image-band img{width:100%;height:100%;object-fit:cover;object-position:50% 64%}
.angle{position:absolute;left:0;top:905px;width:1080px;height:54px;background:#4dc4d3;clip-path:polygon(0 0,100% 80%,100% 100%,0 20%)}
.tool-label{position:absolute;left:96px;top:225px;color:#146287}.tool-word{position:absolute;left:96px;right:96px;font-size:98px;font-weight:850;letter-spacing:-3px;line-height:1.05;color:#092a60}
.tool-line{position:absolute;left:96px;top:900px;width:884px;height:5px;background:#146287;transform-origin:left}
.process-title{position:absolute;left:96px;right:96px;top:235px;font-size:92px;font-weight:850;letter-spacing:-3px;line-height:1.04}
.node-text{position:absolute;left:280px;right:70px;font-size:65px;font-weight:750;line-height:1.05;letter-spacing:-2px}
.proof-label{position:absolute;left:96px;top:220px;color:#4dc4d3}.proof-title{position:absolute;left:96px;right:96px;top:310px;font-size:91px;font-weight:850;letter-spacing:-3px;line-height:1.03}
.proof-row{position:absolute;left:96px;right:96px;font-size:55px;line-height:1.12;font-weight:750;letter-spacing:-1.5px;padding-left:60px}
.proof-row::before{content:'↗';position:absolute;left:0;top:0;color:#4dc4d3;font-weight:600}
.proof-bottom{position:absolute;left:0;top:1120px;width:1080px;height:800px;overflow:hidden}.proof-bottom img{width:100%;height:100%;object-fit:cover;object-position:center 38%;opacity:.75}
.cta-logo{position:absolute;left:96px;top:230px;width:520px;height:180px;object-fit:contain;object-position:left center}
.cta-title{position:absolute;left:96px;right:96px;top:480px;font-size:112px;line-height:1.02;font-weight:850;letter-spacing:-4px}
.cta-course{position:absolute;left:98px;right:96px;top:780px;font-size:46px;line-height:1.2;font-weight:650;max-width:820px}
.cta-url{position:absolute;left:98px;top:1030px;font-size:65px;font-weight:800;letter-spacing:-2px}
.cta-note{position:absolute;left:100px;top:1140px;font-size:34px;font-weight:650;line-height:1.3}
.cta-arrow{position:absolute;left:880px;top:1020px;font-size:90px;font-weight:500;color:#4dc4d3}
`;

function scene(dir, id, content, animation, extra = '') {
  writeFileSync(join(dir, 'compositions', `${id}.html`), `<template><style>${css}${extra}</style>
<div id="root" data-composition-id="${id}" data-width="1080" data-height="1920">${content}</div>
<script>const tl=gsap.timeline({paused:true});${animation}\nwindow.__timelines[${JSON.stringify(id)}]=tl;</script></template>\n`);
}
function lineMarkup(lines, prefix) { return lines.map((x, i) => `<span id="${prefix}-${i}"${i === lines.length - 1 ? ' class="accent"' : ''}>${esc(x)}</span>`).join(''); }

for (const c of campaigns) {
  const dir = join(root, 'videos', c.folder), assets = join(dir, 'assets');
  const transcript = JSON.parse(readFileSync(join(assets, 'transcript.json'), 'utf8'));
  const words = transcript.map(w => norm(w.text));
  const anchor = phrase => {
    const terms = phrase.split(/\s+/).map(norm);
    const i = words.findIndex((_, k) => terms.every((w, n) => words[k + n] === w));
    if (i < 0) throw Error(`Falta ancla ${phrase} en ${c.key}`);
    return r(Math.max(0, transcript[i].start - 0.06));
  };
  const starts = c.anchors.map(anchor); starts[0] = 0;
  const audio = Number(execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', join(assets, 'voz.mp3')], { encoding: 'utf8' }).trim());
  const duration = r(audio + 1.45), ids = ['gancho', 'programa', 'herramientas', 'flujo', 'aplicacion', 'resultado', 'cierre'];
  const lengths = starts.map((t, i) => r((starts[i + 1] ?? duration) - t));
  const local = (phrase, shot) => r(Math.max(0, Math.min(lengths[shot] - .5, anchor(phrase) - starts[shot])));
  const toolTimes = (c.key === 'ciip' ? ['Python','SQL','Databricks'] : c.key === 'geomina' ? ['producción','flota','mantenimiento'] : ['Python','R','información biológica']).map(x => local(x, 2));
  const resultTimes = (c.key === 'ciip' ? ['pipeline funcional','dashboard ejecutivo','calidad y'] : c.key === 'geomina' ? ['Conecta información','predicción','simulación'] : ['análisis reproducibles','pipelines','investigación biomédica']).map(x => local(x, 5));
  if (lengths.some(t => t < 1.4)) throw Error(`Una escena de ${c.key} dura menos de 1.4s: ${lengths}`);
  cpSync(join(root, 'node_modules/hyperframes/dist/vendor/npm/gsap@3.15.0/dist/gsap.min.js'), join(assets, 'gsap.min.js'));
  cpSync(join(root, 'plantillas/promo-premium/assets/fotos/grano.png'), join(assets, 'fotos/grano.png'));
  const navyLogo = c.key === 'ciip' ? 'ciip-horizontal-navy.png' : `${c.key}-horizontal-navy.png`;
  cpSync(join(root, 'marca/logos', c.key, navyLogo), join(assets, 'marca/logo-navy.png'));
  const sfxDir = join(assets, 'sfx'); mkdirSync(sfxDir, { recursive: true });
  const sfx = ['whoosh-medio-1.wav', 'whoosh-medio-2.wav', 'whoosh-corto-2.wav', 'swoosh-texto-2.wav', 'pop-2.wav', 'check-suave.wav', 'impact-bass-1.mp3'];
  const sfxSources = ['whoosh', 'whoosh', 'whoosh', 'swoosh', 'pop', 'feedback', 'impact'];
  for (let i = 0; i < sfx.length; i++) {
    const source = join(root, 'plantillas/promo-premium/assets/sfx', sfx[i]);
    cpSync(source, join(sfxDir, sfx[i]));
  }
  const musicPath = join(assets, 'musica.wav');
  const oldMusicDuration = existsSync(musicPath) ? Number(execFileSync('ffprobe', ['-v','error','-show_entries','format=duration','-of','csv=p=0',musicPath], {encoding:'utf8'}).trim()) : 0;
  if (Math.abs(oldMusicDuration - duration) > .1) execFileSync(join(root, '.venv/Scripts/python.exe'), [join(root, 'kits/explicativos/musica/biblioteca.py'), 'pista', c.music, String(duration), musicPath], { stdio: 'pipe' });

  // 1: una situación humana; la primera imagen ya es una miniatura legible.
  const hooks = c.key === 'ciip' ? ['Tus datos.', 'Más valor.'] : c.hook;
  scene(dir, 'gancho', `<img id="g-photo" class="photo" src="assets/fotos/hero.png" alt="Escena ilustrativa de ${esc(c.school)}" data-layout-ignore />
<h1 id="g-title" class="headline">${lineMarkup(hooks, 'g-line')}</h1><div id="g-rule" class="short-rule" data-layout-ignore></div>`,
    `tl.fromTo('#g-photo',{scale:1.045,x:0},{scale:1.1,x:-10,duration:1.6,ease:'power2.out'},0);
tl.fromTo('#g-line-1',{x:-16},{x:0,duration:.55,ease:'expo.out'},.45);
tl.fromTo('#g-rule',{scaleX:0},{scaleX:1,duration:.5,ease:'power3.out'},.65);
tl.to('#g-title',{x:80,opacity:0,duration:.23,ease:'power3.in'},${r(lengths[0] - .23)});`,
    `.headline{font-size:${c.key === 'biomedic' ? 89 : 104}px}.short-rule{top:${c.key === 'biomedic' ? 480 : 510}px}`);

  // 2: el nombre del programa y su institución, seguido de fotografía a escala.
  scene(dir, 'programa', `<div id="p-picture" class="image-band"><img src="assets/fotos/detalle.png" alt="Imagen editorial de la especialidad" /></div>
<div id="p-panel" class="navy-panel"></div><img id="p-logo" class="logo" src="assets/marca/logo-horizontal-blanco.png" alt="${esc(c.school)}" />
<p id="p-type" class="subline">${esc(c.type)}</p><h2 id="p-title" class="reveal-title">${lineMarkup(c.reveal, 'p-line')}</h2>
<div id="p-angle" class="angle" data-layout-ignore></div>`,
    `tl.fromTo('#p-panel',{clipPath:'inset(0 100% 0 0)'},{clipPath:'inset(0 0% 0 0)',duration:.38,ease:'power3.inOut'},0);
tl.fromTo('#p-logo',{opacity:0},{opacity:1,duration:.18},.1);
tl.fromTo('#p-title span',{x:48,opacity:0},{x:0,opacity:1,stagger:.08,duration:.42,ease:'expo.out'},.16);
tl.fromTo('#p-picture',{y:80},{y:0,duration:.7,ease:'power4.out'},0);
tl.fromTo('#p-angle',{scaleX:0},{scaleX:1,duration:.6,ease:'power3.inOut'},.5);`,
    `.reveal-title{font-size:${c.key === 'biomedic' ? 86 : 106}px}.angle{transform-origin:left}`);

  // 3: cambio a lienzo claro; jerarquía tipográfica con el vocabulario real del curso.
  scene(dir, 'herramientas', `<p id="h-label" class="label tool-label">${c.key === 'geomina' ? 'LOS DATOS DE TU OPERACIÓN' : 'CONOCIMIENTO QUE SE APLICA'}</p>
${c.tools.map((w, i) => `<h2 id="h-word-${i}" class="tool-word" style="top:${350 + i * 170}px">${esc(w)}</h2>`).join('')}
${c.key === 'ciip' ? '<p id="h-ai" style="position:absolute;left:98px;top:852px;font-size:43px;font-weight:700;color:#146287">Con asistencia de IA.</p>' : ''}
<div id="h-line" class="tool-line" data-layout-ignore></div><div id="h-image" class="image-band"><img src="assets/fotos/${c.key === 'geomina' ? 'hero' : 'detalle'}.png" alt="Contexto visual de la formación" /></div>`,
    `tl.fromTo('#h-word-0',{x:-70,opacity:0},{x:0,opacity:1,duration:.38,ease:'power4.out'},${toolTimes[0]});
tl.fromTo('#h-word-1',{clipPath:'inset(0 100% 0 0)'},{clipPath:'inset(0 0% 0 0)',duration:.4,ease:'power3.out'},${toolTimes[1]});
tl.fromTo('#h-word-2',{y:38,opacity:0},{y:0,opacity:1,duration:.48,ease:'power4.out'},${toolTimes[2]});
${c.key === 'ciip' ? `tl.fromTo('#h-ai',{opacity:0},{opacity:1,duration:.25},${local('inteligencia artificial',2)});` : ''}
tl.fromTo('#h-line',{scaleX:0},{scaleX:1,duration:.6,ease:'power3.out'},.25);
tl.fromTo('#h-image',{y:90},{y:0,duration:.8,ease:'power4.out'},0);`,
    `#root{background:#f9fafb}.tool-word{font-size:${c.key === 'geomina' ? 89 : 98}px}`);

  // 4: esquema de aprendizaje, no una pantalla ficticia del campus ni métricas inventadas.
  const diagramTitle = c.key === 'ciip' ? 'Un flujo.<br><span class="accent">De principio a fin.</span>' : c.key === 'geomina' ? 'Herramientas para<br><span class="accent">ver más allá.</span>' : 'Comprende datos.<br><span class="accent">Explora la biología.</span>';
  scene(dir, 'flujo', `<h2 id="f-title" class="process-title">${diagramTitle}</h2>
<svg id="f-diagram" viewBox="0 0 1080 1920" style="position:absolute;inset:0;width:100%;height:100%" data-layout-ignore aria-hidden="true">
<path id="f-track" d="M176 620 L176 1040" fill="none" stroke="#146287" stroke-width="7" />
<path id="f-path" d="M176 620 L176 1040" fill="none" stroke="#4dc4d3" stroke-width="7" stroke-dasharray="420" />
${c.process.map((_, i) => `<circle id="f-node-${i}" cx="176" cy="${650 + i * 185}" r="22" fill="#092a60" stroke="#4dc4d3" stroke-width="6" />`).join('')}</svg>
${c.process.map((w, i) => `<p id="f-text-${i}" class="node-text" style="top:${617 + i * 185}px">${esc(w)}</p>`).join('')}`,
    `tl.fromTo('#f-title',{opacity:0},{opacity:1,duration:.2},0);
tl.fromTo('#f-path',{strokeDashoffset:420},{strokeDashoffset:0,duration:${Math.min(1.2, lengths[3] - .2)},ease:'power2.inOut'},.12);
${c.process.map((_, i) => `tl.fromTo('#f-node-${i}',{scale:0,transformOrigin:'50% 50%'},{scale:1,duration:.3,ease:'power3.out'},${i * .24});tl.fromTo('#f-text-${i}',{x:40,opacity:0},{x:0,opacity:1,duration:.38,ease:'expo.out'},${.08 + i * .24});`).join('\n')}`,
    `.process-title{font-size:${c.key === 'ciip' ? 84 : 78}px}`);

  // 5: plano de detalle y una idea que cambia el sentido de la fotografía.
  scene(dir, 'aplicacion', `<img id="a-photo" class="photo" src="assets/fotos/detalle.png" alt="Recreación visual de la especialidad" data-layout-ignore />
<h2 id="a-title" class="headline">${lineMarkup(c.payoff, 'a-line')}</h2><div id="a-rule" class="short-rule" data-layout-ignore></div>`,
    `tl.fromTo('#a-photo',{scale:1.14,x:-20},{scale:1.035,x:0,duration:1.3,ease:'power3.out'},0);
tl.fromTo('#a-title span',{clipPath:'inset(100% 0 0 0)'},{clipPath:'inset(0% 0 0 0)',duration:.42,stagger:.15,ease:'power4.out'},.04);
tl.fromTo('#a-rule',{scaleX:0},{scaleX:1,duration:.65,ease:'power3.out'},.45);`,
    `.headline{font-size:${c.key === 'biomedic' ? 92 : 108}px}.short-rule{top:${c.payoff.length === 3 ? 610 : 510}px}`);

  // 6: objetivos publicados. Sin testimonios ficticios ni resultados garantizados.
  scene(dir, 'resultado', `<p id="r-label" class="label proof-label">${c.key === 'ciip' ? 'OBJETIVOS DEL CURSO' : 'ENFOQUE DEL PROGRAMA'}</p>
<h2 id="r-title" class="proof-title">${c.key === 'ciip' ? 'Construye algo<br><span class="accent">que funcione.</span>' : c.key === 'geomina' ? 'Conecta datos.<br><span class="accent">Apoya decisiones.</span>' : 'De la pregunta<br><span class="accent">al proyecto.</span>'}</h2>
${c.proof.map((w, i) => `<p id="r-row-${i}" class="proof-row" style="top:${650 + i * 140}px">${esc(w)}</p>`).join('')}
<div id="r-picture" class="proof-bottom"><img src="assets/fotos/hero.png" alt="Escena ilustrativa de un profesional" /></div>`,
    `tl.fromTo('#r-title',{x:-35,opacity:0},{x:0,opacity:1,duration:.5,ease:'expo.out'},0);
${resultTimes.map((t,i)=>`tl.fromTo('#r-row-${i}',{x:35,opacity:0},{x:0,opacity:1,duration:.4,ease:'power3.out'},${t});`).join('\n')}
tl.fromTo('#r-picture',{y:65},{y:0,duration:.8,ease:'power4.out'},0);`,
    `.proof-row{font-size:${c.key === 'biomedic' ? 47 : 51}px}`);

  // 7: cierre legible; consulta de ediciones futuras, sin una oferta vencida.
  scene(dir, 'cierre', `<img id="z-background" class="photo" src="assets/fotos/hero.png" alt="" style="opacity:.13" data-layout-ignore />
<img id="z-logo" class="cta-logo" src="assets/marca/logo-horizontal-blanco.png" alt="${esc(c.school)}" />
<h2 id="z-title" class="cta-title">${c.key === 'ciip' ? 'Tu próximo<br><span class="accent">pipeline.</span>' : c.key === 'geomina' ? 'Decisiones<br><span class="accent">con criterio.</span>' : 'Tu próxima<br><span class="accent">investigación.</span>'}</h2>
<p id="z-course" class="cta-course">${esc(c.name)}</p><p id="z-url" class="cta-url">cgbacademy.com</p>
<span id="z-arrow" class="cta-arrow" data-layout-ignore>↗</span><p id="z-note" class="cta-note">Conoce el programa.<br>Consulta próximas ediciones.</p>`,
    `tl.fromTo('#z-logo',{opacity:0},{opacity:1,duration:.25},.03);
tl.fromTo('#z-title',{clipPath:'inset(0 100% 0 0)'},{clipPath:'inset(0 0% 0 0)',duration:.55,ease:'expo.out'},0);
tl.fromTo('#z-course',{opacity:0},{opacity:1,duration:.25},.25);
tl.fromTo('#z-url',{y:36,opacity:0},{y:0,opacity:1,duration:.45,ease:'power4.out'},.35);
tl.fromTo('#z-arrow',{x:-30,opacity:0},{x:0,opacity:1,duration:.4,ease:'power3.out'},.65);
tl.fromTo('#z-note',{opacity:0},{opacity:1,duration:.3},.55);`);

  // Subtítulos escritos en HTML: agrupación por pausas y ancho, hasta tres palabras.
  const groups = []; let current = [];
  transcript.filter(w => w.start < starts[6] - .1).forEach(w => {
    const prev = current.at(-1);
    if (current.length && (current.length >= 3 || (current.map(x => x.text).join(' ').length + 1 + w.text.length > 21) || (prev && (w.start - prev.end > .18 || /[.!?]$/.test(prev.text))))) { groups.push(current); current = []; }
    current.push(w);
  });
  if (current.length) groups.push(current);
  const capHtml = groups.map((g, i) => `<p id="cap-${i}" class="cap">${g.map(w => `<span>${esc(w.text.replace(/[.,;:]$/, ''))}</span>`).join(' ')}</p>`).join('\n');
  const capAnim = groups.map((g, i) => {
    const st = Math.max(.1, g[0].start - .035), end = Math.min(starts[6], g.at(-1).end + .18, groups[i + 1]?.[0].start - .035 || duration);
    return `tl.set('#cap-${i}',{visibility:'visible'},${r(st)});tl.fromTo('#cap-${i}',{opacity:0},{opacity:1,duration:.07},${r(st)});tl.set('#cap-${i}',{visibility:'hidden',opacity:0},${r(end)});`;
  }).join('\n');
  scene(dir, 'subtitulos', capHtml, capAnim,
    `#root{background:transparent;pointer-events:none}.cap{position:absolute;top:1218px;left:92px;right:92px;min-height:98px;padding:12px 16px;text-align:center;font-size:62px;white-space:nowrap;font-weight:800;line-height:1.1;color:#fff;background:#092a60;visibility:hidden;opacity:0;letter-spacing:-1px;border-left:6px solid #4dc4d3}.cap span{display:inline-block}`);

  const hosts = ids.map((id, i) => `<div id="${id}" class="clip" data-composition-id="${id}" data-composition-src="compositions/${id}.html" data-start="${starts[i]}" data-duration="${lengths[i]}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:2"></div>`).join('\n');
  const cuts = starts.slice(1).map((t, i) => `<audio id="cut-${i}" class="clip" src="assets/sfx/${sfx[i % 3]}" data-start="${r(Math.max(0, t - .12))}" data-duration=".36" data-track-index="5" data-volume=".19"></audio>`).join('\n');
  writeFileSync(join(dir, 'index.html'), `<!doctype html><html lang="es" data-resolution="portrait"><head><meta charset="utf-8"><meta name="viewport" content="width=1080,height=1920"><title>${esc(c.name)}</title>
<script src="assets/gsap.min.js"></script><style>
@font-face{font-family:Montserrat;src:url('assets/fonts/Montserrat-Variable.ttf');font-weight:100 900}
*{margin:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:#092a60}#root{width:100%;height:100%;font-family:Montserrat,sans-serif}
.clip{position:absolute;inset:0;width:1080px;height:1920px}.grain{position:absolute;inset:0;background:url('assets/fotos/grano.png');background-size:540px 960px;opacity:.025;pointer-events:none;z-index:25}
.vignette{position:absolute;inset:0;box-shadow:inset 0 -210px 240px -180px #092a60;z-index:24;pointer-events:none}
.bokeh{position:absolute;width:280px;height:280px;border-radius:50%;background:radial-gradient(circle,rgba(77,196,211,.06),rgba(77,196,211,0) 70%);left:820px;top:300px;z-index:23;pointer-events:none}
.progress{position:absolute;left:0;top:0;width:1080px;height:7px;background:#4dc4d3;transform-origin:left;z-index:40}
</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="${duration}" data-width="1080" data-height="1920">
${hosts}
<div class="vignette" data-layout-ignore></div><div id="atmosphere" class="bokeh" data-layout-ignore></div><div class="grain" data-layout-ignore></div>
<div id="subtitulos" class="clip" data-composition-id="subtitulos" data-composition-src="compositions/subtitulos.html" data-start="0" data-duration="${duration}" data-track-index="2" data-track-kind="captions" data-width="1080" data-height="1920" style="z-index:30"></div>
<div id="progress" class="progress" data-layout-ignore></div>
<audio id="voice" class="clip" src="assets/voz.mp3" data-start="0" data-duration="${r(audio)}" data-track-index="3" data-volume="1"></audio>
<audio id="music" class="clip" src="assets/musica.wav" data-start="0" data-duration="${duration}" data-track-index="4" data-volume=".085" data-fade-in=".2" data-fade-out="1.2"></audio>
${cuts}<audio id="entry" class="clip" src="assets/sfx/swoosh-texto-2.wav" data-start=".45" data-duration=".26" data-track-index="6" data-volume=".16"></audio>
<audio id="end-hit" class="clip" src="assets/sfx/check-suave.wav" data-start="${r(starts[6] + .6)}" data-duration=".49" data-track-index="6" data-volume=".2"></audio>
</div><script>const tl=gsap.timeline({paused:true});tl.fromTo('#progress',{scaleX:0},{scaleX:1,duration:${duration},ease:'none'},0);tl.fromTo('#atmosphere',{x:0,y:0},{x:-60,y:100,duration:${duration},ease:'none'},0);window.__timelines=window.__timelines||{};window.__timelines.main=tl;</script></body></html>`);
  const brief = JSON.parse(readFileSync(join(dir, 'brief.json'), 'utf8'));
  Object.assign(brief, { estado: 'listo', duracion: duration, hechosConfirmados: c.proof, fuente: `https://cgbacademy.com/catalogo/cursos/${c.slug}`, pendientes: ['Reconfirmar próximas ediciones antes de pautar una promoción con fechas o precios'] });
  writeFileSync(join(dir, 'brief.json'), JSON.stringify(brief, null, 2));
  writeFileSync(join(dir, 'timeline.json'), JSON.stringify({ duration, audio, scenes: ids.map((id, i) => ({ id, anchor: c.anchors[i], start: starts[i], duration: lengths[i] })) }, null, 2));
  writeFileSync(join(dir, 'FUENTES.md'), `# Fuentes y alcance\n\nConsulta: 7 de noviembre de 2026.\n\nFuente principal: [Ficha oficial](https://cgbacademy.com/catalogo/cursos/${c.slug}). Catálogo: [CGB Academy](https://cgbacademy.com/catalogo).\n\nNombre editorial: ${c.name}. Los contenidos ${[...c.tools, ...c.process, ...c.proof].join(', ')} corresponden a la descripción y objetivos de la ficha.\n\nEl guion no anuncia disponibilidad, fechas, precios, acreditaciones externas ni resultados garantizados. Se invita a consultar próximas ediciones porque el inicio publicado es anterior a esta producción.\n\nFotografías generadas con ImageGen: personajes y espacios ficticios, recursos editoriales, no docentes ni alumnos reales. Los diagramas representan contenidos del programa, no capturas de software ni mediciones reales. Logos: marca/logos/${c.key}. Música: ${c.music}, biblioteca propia del kit Viegas; efectos del mismo kit. Voz: Deepgram Aura-2 Celeste y tiempos Nova-3.\n\nInvestigación completa en ../../investigacion/2026-11-07-catalogo/README.md.\n`);
  writeFileSync(join(dir, 'STORYLINES.md'), `# Direcciones consideradas\n\n1. **Elegida: de una situación real a una habilidad.** Foto editorial humana, vocabulario técnico que se organiza y cierre sobre el programa verificado.\n2. Recorrido de catálogo: pantallas de la web y navegación; descartado porque las fichas largas se leen peor en un teléfono.\n3. Explicación técnica larga: desarrollar un caso completo; reservada para una pieza educativa, no para esta promo.\n`);
  writeFileSync(join(dir, 'SPEC.md'), `# ${c.name}\n\nUna idea: ${c.key === 'ciip' ? 'construir un pipeline que convierta datos en información útil' : c.key === 'geomina' ? 'conectar datos, predicción y simulación en minería' : 'conectar biología y análisis computacional reproducible'}.\n\n1080×1920, 30 fps, ${duration}s. Montserrat 800/850; titulares 78–112px, subtítulos 65px. Márgenes 96px. Texto entre y=220 e y=1320. Navy #092A60 y cian #4DC4D3; lienzo claro #F9FAFB en herramientas. Dos fotografías nuevas por video, logos oficiales. Voz como reloj; tabla exacta en timeline.json.\n\nProhibido: interfaz ficticia, métricas inventadas, testimonios, fotos generadas presentadas como profesores reales, precios o fechas sin reconfirmar, sombras de texto excesivas, títulos en movimiento constante. Se conserva atmósfera muy tenue por el sistema visual de CGB.\n\nPlanos:\n${ids.map((id, i) => `- ${starts[i]}–${r(starts[i] + lengths[i])}s: ${id}, ancla «${c.anchors[i]}».`).join('\n')}\n\nSonido: voz ${audio.toFixed(2)}s, cama ${c.music} a .085, whoosh discreto en cortes, acento al cierre. Master para redes alrededor de −14 LUFS.\n`);
  const ledger = ['hero.png','detalle.png'].map((name, i) => ({ file: `assets/fotos/${name}`, source: 'OpenAI ImageGen, herramienta integrada', original: i ? c.detail : c.hero, role: i ? 'contexto y detalle' : 'gancho humano', fictional: true, sha256: createHash('sha256').update(readFileSync(join(assets,'fotos',name))).digest('hex') }));
  writeFileSync(join(assets, 'media-ledger.json'), JSON.stringify(ledger, null, 2));
  console.log(c.key, duration, 's', JSON.stringify(lengths));
}
