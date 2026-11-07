// V3: reconstruye las escenas corregidas de los seis videos a partir de la voz V3.
// - programa: la foto va en una ventana bajo el titular; la cara nunca queda tapada.
// - herramientas: tarjetas nuevas, cada una entra cuando la voz nombra la herramienta.
// - flujo: etapas con línea de progreso, ancladas a las palabras; brillo recortado a la silueta del modelo.
// - cierre: logos grandes, centrados y sincronizados con «<institución>… CGB Academy».
// - subtítulos: ningún grupo termina en conector («y», «de», «con»…).
// Azure y GEOMINA intercambian flujo/herramientas para coincidir con lo que dice la voz.
import { readFileSync, writeFileSync, copyFileSync, existsSync } from 'node:fs';
import { resolve, join } from 'node:path';
import { spawnSync } from 'node:child_process';

const root = resolve(import.meta.dirname, '../..');
const cs = JSON.parse(readFileSync(join(root, 'producciones/2026-11-07-meta-v2/produccion.json'), 'utf8'));
const esc = s => String(s).replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('"', '&quot;');
const r3 = n => Math.round(n * 1000) / 1000;
const norm = s => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9ñ]/g, '');

const HERO = { azure: [940, 1672, .37], bio: [1054, 1493, .26], datos: [941, 1672, .47], trading: [1052, 1495, .27], geo: [1051, 1496, .22], software: [992, 1586, .50] };
const V3 = {
  azure: {
    swap: true, stages: ['Ingesta', 'Transformación', 'Análisis'], stageWords: ['ingesta', 'transformacion', 'analisis'],
    flowTitle: ['De la ingesta', 'al análisis.'], toolTitle: ['Dos herramientas.', 'Un mismo flujo.'],
    tools: [{ name: 'Azure', logo: 'azure', role: 'Nube' }, { name: 'Databricks', logo: 'databricks', role: 'Procesamiento' }],
    toolWords: ['explora', 'como'], link: 'relacionan',
  },
  bio: {
    stages: ['Procesamiento', 'Análisis', 'Investigación'], stageWords: ['procesamiento', 'analisis', 'investigacion'],
    flowTitle: ['Explora la secuencia.', 'Interpreta los datos.'], toolTitle: ['Herramientas para', 'explorar la biología.'],
    tools: [{ name: 'Python', logo: 'python', role: 'Programación' }, { name: 'R', logo: 'r', role: 'Análisis estadístico' }],
    toolWords: ['python', 'r'],
  },
  datos: {
    stages: ['Ingesta', 'Transformación', 'Flujos de datos'], stageWords: ['ingesta', 'transformar', 'flujos'],
    flowTitle: ['Integra fuentes.', 'Transforma datos.'], toolTitle: ['Construye un', 'flujo de datos.'],
    tools: [{ name: 'Python', logo: 'python', role: 'Programación' }, { name: 'Databricks', logo: 'databricks', role: 'Procesamiento' }, { name: 'Spark', logo: 'spark', role: 'Datos a escala' }],
    toolWords: ['python', 'databricks', 'spark'],
  },
  trading: {
    stages: ['Reglas', 'Simulación', 'Evaluación'], stageWords: ['reglas', 'simulacion', 'evalua'],
    flowTitle: ['Define las reglas.', 'Evalúa en simulación.'], toolTitle: ['Analiza. Contrasta.', 'Pon a prueba.'],
    tools: [{ name: 'Python', logo: 'python', role: 'Modelos' }, { name: 'Power BI', logo: 'power-bi', role: 'Visualización' }, { name: 'TradingView', logo: 'tradingview', role: 'Análisis visual' }],
    toolWords: ['python', 'analisis', 'tradingview'],
  },
  geo: {
    swap: true, stages: ['Modelamiento', 'Diseño', 'Evaluación'], stageWords: ['modelamiento', 'diseno', 'evaluacion'],
    flowTitle: ['Del modelo', 'a la evaluación.'], toolTitle: ['Del terreno', 'al planeamiento.'],
    tools: [{ name: 'Leapfrog Geo', text: true, role: 'Modelamiento' }, { name: 'Deswik', logo: 'deswik', role: 'Planeamiento', lockup: true, dark: true }, { name: 'Python', logo: 'python', role: 'Programación' }],
    toolWords: ['leapfrog', 'deswik', 'python'],
  },
  software: {
    stages: ['Disparador', 'Proceso', 'Resultado'], stageWords: ['disparador', 'proceso', 'resultado'],
    flowTitle: ['Activa el flujo.', 'Conecta el resultado.'], toolTitle: ['Conecta tareas.', 'Diseña soluciones.'],
    tools: [{ name: 'n8n', logo: 'n8n', role: 'Flujos', lockup: true }, { name: 'Python', logo: 'python', role: 'Lógica' }],
    toolWords: ['n8n', 'python'],
  },
};
const NOTE = { azure: 'Flujo conceptual de datos', bio: 'Modelo molecular ilustrativo', datos: 'Arquitectura conceptual de datos', trading: 'Simulación conceptual · sin resultados reales', geo: 'Maqueta conceptual · no es un diseño validado', software: 'Flujo conceptual · no es una interfaz de software' };
const CONECTORES = new Set(['y', 'e', 'o', 'u', 'de', 'del', 'al', 'a', 'con', 'para', 'en', 'por', 'sin', 'la', 'el', 'los', 'las', 'un', 'una', 'como', 'que', 'su', 'sus', 'lo', 'se', 'desde', 'hasta']);

function ffdur(p) {
  const r = spawnSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], { encoding: 'utf8' });
  return Math.floor(Number(r.stdout.trim()) * 1000) / 1000;
}

// Momento (relativo a la escena) en que la voz dice una palabra
function wordAt(tr, scene, target, fallback) {
  const t = norm(target), end = scene.start + scene.duration;
  const w = tr.find(w => w.start >= scene.start - .25 && w.start < end && (t.length <= 3 ? norm(w.text) === t : norm(w.text).startsWith(t)));
  return w ? r3(Math.max(.2, w.start - scene.start - .1)) : fallback;
}

const SHEEN = `.sheen{position:absolute;inset:0;-webkit-mask-repeat:no-repeat;mask-repeat:no-repeat;-webkit-mask-position:center;mask-position:center;-webkit-mask-size:contain;mask-size:contain;mix-blend-mode:screen;overflow:hidden}.band{position:absolute;top:0;left:-420px;width:380px;height:100%;background:linear-gradient(100deg,rgba(77,196,211,0) 0%,rgba(150,230,240,.0) 30%,rgba(200,245,250,.62) 50%,rgba(150,230,240,0) 70%,rgba(77,196,211,0) 100%)}`;
const BASE = `*{box-sizing:border-box;margin:0}#root{position:absolute;inset:0;overflow:hidden;background:#061a3f;color:#fff;font-family:Montserrat,sans-serif}.back{position:absolute;inset:0;background:radial-gradient(ellipse at 54% 36%,#146287 0%,#092a60 38%,#061a3f 78%)}.mesh{position:absolute;inset:0;background-image:linear-gradient(rgba(77,196,211,.04) 1px,transparent 1px),linear-gradient(90deg,rgba(77,196,211,.04) 1px,transparent 1px);background-size:72px 72px}.label{position:absolute;left:96px;right:96px;top:205px;font-size:29px;letter-spacing:2px;font-weight:750;color:#4dc4d3}.title{position:absolute;left:96px;right:96px;top:262px;font-size:76px;font-weight:850;letter-spacing:-3px;line-height:1.05}.title span{display:block}.title span:last-child{color:#4dc4d3}.floor{position:absolute;left:150px;width:780px;height:120px;border-radius:50%;background:radial-gradient(ellipse at center,rgba(77,196,211,.30) 0%,rgba(20,98,135,.18) 38%,rgba(6,26,63,0) 70%)}.wrap{position:absolute}.wrap>img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain}.note{position:absolute;left:96px;right:96px;top:1168px;font-size:28px;font-weight:650;color:rgba(77,196,211,.9);letter-spacing:.3px}${SHEEN}`;
const scene = (dir, id, html, anim, css = '') => writeFileSync(join(dir, 'compositions', id + '.html'),
  `<template><style>${BASE}${css}</style><div id="root" data-composition-id="${id}" data-width="1080" data-height="1920">${html}</div><script>const tl=gsap.timeline({paused:true});${anim}window.__timelines[${JSON.stringify(id)}]=tl;</script></template>`);
const model = (top, h, alt) => `<div class="floor" id="floor" style="top:${top + h - 85}px" data-layout-ignore></div><div class="wrap" id="model-wrap" style="left:40px;top:${top}px;width:1000px;height:${h}px" data-layout-ignore><img src="assets/fotos/modelo-v2.png" alt="${esc(alt)}"/><div class="sheen" data-layout-allow-overflow style="-webkit-mask-image:url(assets/fotos/modelo-v2.png);mask-image:url(assets/fotos/modelo-v2.png)"><div class="band" id="model-band"></div></div></div>`;

for (const c of cs) {
  const k = c.key, v = V3[k];
  const dir = join(root, 'videos', `2026-11-07-meta-${k}-v3`);
  const t = JSON.parse(readFileSync(join(dir, 'timeline.json'), 'utf8'));
  const tr = JSON.parse(readFileSync(join(dir, 'assets/transcript.json'), 'utf8'));
  // Orden de escenas según lo que dice la voz
  if (v.swap && t.scenes[2].id === 'herramientas') { t.scenes[2].id = 'flujo'; t.scenes[3].id = 'herramientas'; }
  const S = Object.fromEntries(t.scenes.map(s => [s.id, s]));
  const sfx = [];
  for (const f of ['pop/pop-2.wav', 'click/tick-1.wav', 'swoosh/swoosh-texto-2.wav', 'whoosh/whoosh-medio-1.wav', 'whoosh/whoosh-medio-2.wav', 'whoosh/whoosh-corto-2.wav'])
    copyFileSync(join(root, 'kits/explicativos/musica/sfx', f), join(dir, 'assets/sfx', f.split('/')[1]));
  copyFileSync(join(root, 'plantillas/promo-premium/assets/sfx/impact-bass-1.mp3'), join(dir, 'assets/sfx/impact-bass-1.mp3'));

  // ---------- programa: foto en ventana, cara siempre visible
  {
    const [w, h, face] = HERO[k], top = 560, win = 1920 - top, H = Math.round(1080 * h / w);
    const crop = Math.round(Math.max(0, Math.min(H - win, face * H - 300)));
    const d = S.programa.duration;
    scene(dir, 'programa',
      `<div style="position:absolute;inset:0;background:radial-gradient(circle at 88% 6%,rgba(20,98,135,.65),rgba(9,42,96,0) 52%),#092a60" data-layout-ignore></div><div id="win" style="position:absolute;left:0;top:${top}px;width:1080px;height:${win}px;overflow:hidden" data-layout-ignore><img id="context" src="assets/fotos/hero.png" alt="Escena generada, no docente real" style="position:absolute;left:0;top:-${crop}px;width:1080px;height:${H}px;transform-origin:50% ${Math.round((crop + 400) / H * 100)}%"/><div style="position:absolute;inset:0;background:linear-gradient(#092a60 0px,#092a60 70px,rgba(9,42,96,.55) 190px,rgba(9,42,96,0) 300px)"></div></div><img id="brand" src="assets/marca/logo-horizontal-blanco.png" alt="Institución del programa" style="position:absolute;left:96px;top:190px;width:400px;height:115px;object-fit:contain;object-position:left center"/><h2 id="head" class="title" style="top:350px;font-size:86px;letter-spacing:-3.5px"><span style="color:#fff">${esc(c.title[0])}</span><span>${esc(c.title[1])}</span></h2><div id="rule" style="position:absolute;left:98px;top:548px;width:150px;height:8px;background:#4dc4d3;transform-origin:left" data-layout-ignore></div><p id="sub" style="position:absolute;left:98px;right:96px;top:578px;font-size:38px;line-height:1.3;font-weight:650">${esc(c.subtitle)}</p>`,
      `tl.fromTo('#win',{y:70,opacity:0},{y:0,opacity:1,duration:.6,ease:'power3.out'},0);tl.fromTo('#context',{scale:1.07},{scale:1,duration:${d},ease:'none'},0);tl.fromTo('#brand',{opacity:0,y:-12},{opacity:1,y:0,duration:.35,ease:'power2.out'},.08);tl.fromTo('#head span',{x:50,opacity:0},{x:0,opacity:1,duration:.45,stagger:.12,ease:'expo.out'},.15);tl.fromTo('#rule',{scaleX:0},{scaleX:1,duration:.4,ease:'power3.out'},.45);tl.fromTo('#sub',{opacity:0,y:18},{opacity:1,y:0,duration:.4,ease:'power2.out'},.6);`, '.back,.mesh{display:none}');
  }

  // ---------- herramientas: tarjetas ancladas a la voz
  {
    const s = S.herramientas, d = s.duration, n = v.tools.length, gap = 28, w = (888 - gap * (n - 1)) / n;
    const at = v.tools.map((_, i) => wordAt(tr, s, v.toolWords[i], r3(.35 + i * .35)));
    for (let i = 1; i < n; i++) if (at[i] < at[i - 1] + .22) at[i] = r3(at[i - 1] + .22);
    const fs = n === 3 ? 33 : 40;
    const cards = v.tools.map((x, i) => {
      const tile = x.text ? `<div class="word">${x.name.split(' ').map(esc).join('<br>')}</div>` : `<img src="assets/software/${x.logo}.svg" alt="Logo ${esc(x.name)}"/>`;
      return `<div class="card" id="card-${i}" style="left:${96 + i * (w + gap)}px;width:${w}px"><div class="glow" id="glow-${i}"></div><div class="tile${x.dark ? ' dark' : ''}">${tile}</div>${x.lockup || x.text ? '' : `<strong style="font-size:${fs}px">${esc(x.name)}</strong>`}<p${x.lockup || x.text ? ' class="solo"' : ''}>${esc(x.role)}</p></div>`;
    }).join('');
    const slots = v.tools.map((_, i) => `<div class="slot" style="left:${96 + i * (w + gap)}px;width:${w}px" data-layout-ignore></div>`).join('');
    const linkAt = v.link ? r3(Math.max(at.at(-1) + .4, wordAt(tr, s, v.link, 0))) : null;
    const link = v.link ? `<div id="link" class="link" style="left:${96 + w + gap / 2 - 38}px"><svg viewBox="0 0 76 76" width="76" height="76" aria-hidden="true"><circle cx="38" cy="38" r="35" fill="#4dc4d3"/><path d="M22 38h32M46 29l9 9-9 9M30 29l-9 9 9 9" stroke="#061a3f" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div>` : '';
    const toolsCss = `.card{position:absolute;top:880px;height:272px;border-radius:26px;background:linear-gradient(180deg,rgba(20,98,135,.62),rgba(9,42,96,.92));border:2px solid rgba(77,196,211,.32);padding:14px;display:flex;flex-direction:column;align-items:center;box-shadow:0 18px 40px rgba(3,12,32,.45)}.glow{position:absolute;inset:-3px;border-radius:28px;border:3px solid #4dc4d3;box-shadow:0 0 34px rgba(77,196,211,.55);opacity:0}.tile{width:100%;height:124px;border-radius:18px;background:#fff;display:flex;align-items:center;justify-content:center;padding:14px 18px}.tile.dark{background:#061a3f;border:1.5px solid rgba(255,255,255,.18)}.tile img{max-width:100%;max-height:92px;object-fit:contain}.word{font-size:${n === 3 ? 38 : 44}px;font-weight:850;color:#092a60;letter-spacing:-1px;text-align:center;line-height:1}.card strong{margin-top:16px;font-weight:800;letter-spacing:-.5px;line-height:1;white-space:nowrap}.card p{margin-top:10px;font-size:28px;font-weight:750;letter-spacing:1px;text-transform:uppercase;color:#4dc4d3;text-align:center;line-height:1.1}.card p.solo{margin-top:30px;font-size:30px}.slot{position:absolute;top:880px;height:272px;border-radius:26px;border:2px dashed rgba(77,196,211,.3);background:rgba(9,42,96,.3)}.link{position:absolute;top:978px;width:76px;height:76px;z-index:3}`;
    let anim = `tl.fromTo('#title span',{clipPath:'inset(0 100% 0 0)'},{clipPath:'inset(0 0% 0 0)',duration:.42,stagger:.1,ease:'power3.out'},0);tl.fromTo('#model-wrap',{y:40,scale:.9,opacity:0},{y:0,scale:1,opacity:1,duration:.8,ease:'power4.out'},0);tl.to('#model-wrap',{scale:1.05,x:-12,duration:${r3(Math.max(.3, d - .85))},ease:'sine.inOut'},.82);tl.fromTo('#floor',{opacity:0,scaleX:.6},{opacity:1,scaleX:1,duration:.8,ease:'power2.out'},.1);tl.fromTo('#model-band',{x:0},{x:1820,duration:1.3,ease:'power2.inOut'},.45);tl.fromTo('#note',{opacity:0},{opacity:1,duration:.3},.5);tl.fromTo('.slot',{opacity:0,y:20},{opacity:1,y:0,duration:.35,stagger:.07,ease:'power2.out'},.2);`;
    v.tools.forEach((_, i) => {
      anim += `tl.fromTo('#card-${i}',{y:46,scale:.94,opacity:0},{y:0,scale:1,opacity:1,duration:.5,ease:'back.out(1.5)'},${at[i]});tl.fromTo('#glow-${i}',{opacity:0},{opacity:1,duration:.18},${at[i] + .12});tl.to('#glow-${i}',{opacity:.3,duration:.5,ease:'power2.out'},${r3(at[i] + .55)});`;
      sfx.push({ f: 'pop-2.wav', t: s.start + at[i], v: .1 });
    });
    if (v.link) { anim += `tl.fromTo('#link',{scale:0,opacity:0},{scale:1,opacity:1,duration:.4,ease:'back.out(2)'},${linkAt});`; sfx.push({ f: 'tick-1.wav', t: s.start + linkAt, v: .12 }); }
    scene(dir, 'herramientas', `<div class="back" data-layout-ignore></div><div class="mesh" data-layout-ignore></div><p class="label">HERRAMIENTAS EN CONTEXTO</p><h2 id="title" class="title">${v.toolTitle.map(x => `<span>${esc(x)}</span>`).join('')}</h2>${model(430, 425, NOTE[k])}${slots}${cards}${link}<p id="note" class="note">${esc(NOTE[k])}</p>`, anim, toolsCss);
  }

  // ---------- flujo: etapas ancladas a la voz
  {
    const s = S.flujo, d = s.duration, xs = [200, 540, 880];
    const at = v.stages.map((_, i) => wordAt(tr, s, v.stageWords[i], r3(.45 + i * (d - 1.2) / 2)));
    at[0] = Math.max(at[0], .7);
    for (let i = 1; i < 3; i++) if (at[i] < at[i - 1] + .3) at[i] = r3(at[i - 1] + .3);
    const nodes = v.stages.map((x, i) => `<div class="node" id="node-${i}" data-layout-allow-overlap style="left:${xs[i] - 40}px"><div class="pulse" id="pulse-${i}"></div><b class="n0" id="n0-${i}">0${i + 1}</b><b class="n1" id="num-${i}">0${i + 1}</b></div><p class="stage" id="stage-${i}" style="left:${xs[i] - 160}px">${esc(x)}</p>`).join('');
    const flowCss = `.track{position:absolute;left:200px;width:680px;top:1007px;height:6px;border-radius:3px;background:rgba(255,255,255,.16)}.prog{position:absolute;left:200px;width:680px;top:1007px;height:6px;border-radius:3px;background:linear-gradient(90deg,#4dc4d3,#a8eef5);transform-origin:left}.node{position:absolute;top:970px;width:80px;height:80px}.node>*{position:absolute}.pulse{inset:0;border-radius:50%;border:3px solid #4dc4d3;opacity:0}.n0,.n1{inset:0;display:flex;align-items:center;justify-content:center;font-size:31px;font-weight:850;letter-spacing:1px}.n0{border-radius:50%;background:#092a60;border:3px solid rgba(77,196,211,.55);color:#4dc4d3}.n1{border-radius:50%;background:#4dc4d3;color:#061a3f;box-shadow:0 0 28px rgba(77,196,211,.6)}.stage{position:absolute;top:1072px;width:320px;text-align:center;font-size:36px;font-weight:800;letter-spacing:-.5px;line-height:1.08}.dot{position:absolute;top:1001px;left:194px;width:18px;height:18px;border-radius:50%;background:#fff;box-shadow:0 0 16px #4dc4d3;opacity:0}`;
    let anim = `tl.fromTo('#title span',{clipPath:'inset(100% 0 0 0)'},{clipPath:'inset(0% 0 0 0)',duration:.45,stagger:.12,ease:'power4.out'},0);tl.fromTo('#model-wrap',{scale:1.12,y:30,opacity:0},{scale:1.02,y:0,opacity:1,duration:.75,ease:'power3.out'},0);tl.to('#model-wrap',{scale:1.1,x:-24,duration:${r3(Math.max(.3, d - .78))},ease:'sine.inOut'},.76);tl.fromTo('#floor',{opacity:0},{opacity:1,duration:.6},.1);tl.fromTo('#model-band',{x:0},{x:1820,duration:1.4,ease:'power2.inOut'},.3);tl.fromTo(['#track','#note'],{opacity:0},{opacity:1,duration:.3},.2);tl.fromTo('.node',{scale:.6,opacity:0},{scale:1,opacity:1,duration:.35,stagger:.08,ease:'back.out(2)'},.22);tl.fromTo('.stage',{y:16,opacity:0},{y:0,opacity:.42,duration:.35,stagger:.08,ease:'power2.out'},.3);`;
    anim += `tl.set('.n1',{opacity:0,scale:.4},0);tl.set('.pulse',{opacity:0},0);tl.set('#prog',{scaleX:0},0);`;
    v.stages.forEach((_, i) => {
      anim += `tl.to('#num-${i}',{opacity:1,scale:1,duration:.3,ease:'back.out(2)'},${at[i]});tl.set('#n0-${i}',{opacity:0},${r3(at[i] + .3)});tl.fromTo('#pulse-${i}',{scale:1,opacity:.8},{scale:1.9,opacity:0,duration:.7,ease:'power2.out',immediateRender:false},${at[i]});tl.to('#stage-${i}',{opacity:1,duration:.25},${at[i]});`;
      if (i > 0) anim += `tl.to('#prog',{scaleX:${i / 2},duration:${r3(Math.min(.45, at[i] - at[i - 1]))},ease:'power2.inOut'},${r3(at[i] - Math.min(.45, at[i] - at[i - 1]))});`;
      sfx.push({ f: 'tick-1.wav', t: s.start + at[i], v: .12 });
    });
    const restan = d - at[2] - .5;
    if (restan > .8) anim += `tl.fromTo('#dot',{x:0,opacity:0},{x:680,opacity:1,duration:${r3(Math.min(1.1, restan - .2))},ease:'power1.inOut'},${r3(at[2] + .4)});`;
    scene(dir, 'flujo', `<div class="back" data-layout-ignore></div><div class="mesh" data-layout-ignore></div><p class="label">DEL CONCEPTO A LA APLICACIÓN</p><h2 id="title" class="title">${v.flowTitle.map(x => `<span>${esc(x)}</span>`).join('')}</h2>${model(450, 470, NOTE[k])}<div class="track" id="track" data-layout-ignore></div><div class="prog" id="prog" data-layout-ignore></div><div class="dot" id="dot" data-layout-ignore></div>${nodes}<p id="note" class="note">${esc(NOTE[k])}</p>`, anim, flowCss);
  }

  // ---------- aplicación: degradado más corto para que la cara no quede velada
  {
    const p = join(dir, 'compositions/aplicacion.html');
    writeFileSync(p, readFileSync(p, 'utf8').replace('linear-gradient(#092a60 0%,rgba(9,42,96,.9) 28%,rgba(9,42,96,.12) 65%)', 'linear-gradient(#092a60 0%,rgba(9,42,96,.88) 21%,rgba(9,42,96,.3) 36%,rgba(9,42,96,0) 52%)'));
  }

  // ---------- cierre: logos grandes y sincronizados con la voz
  {
    const s = S.cierre, d = s.duration;
    const last = tr.findLastIndex(w => /[.!?]$/.test(w.text) && tr.indexOf(w) < tr.length - 1) + 1;
    const tInst = r3(Math.max(.55, tr[last].start - s.start - .12));
    const iCgb = tr.findLastIndex(w => w.text.startsWith('CGB'));
    const tUna = r3(Math.max(tInst + .4, tr[iCgb - 3].start - s.start - .1));
    const tCgb = r3(Math.max(tUna + .4, tr[iCgb].start - s.start - .1));
    const cta = c.cta.split(' '), head = [cta[0], cta.slice(1).join(' ') + '.'];
    const label = k === 'azure' ? '10 DE NOVIEMBRE · TALLER GRATUITO' : 'CONOCE EL PROGRAMA';
    const mask = src => `-webkit-mask-image:url(${src});mask-image:url(${src})`;
    const css = `.photo{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.13}.shade{position:absolute;inset:0;background:linear-gradient(#092a60 0%,rgba(9,42,96,.55) 45%,rgba(6,26,63,.92) 100%)}.c{position:absolute;left:80px;right:80px;text-align:center}.lbl{top:205px;font-size:28px;letter-spacing:4px;font-weight:750;color:#4dc4d3}.head{top:262px;font-size:92px;font-weight:850;letter-spacing:-3.5px;line-height:1.02}.head span{display:block}.head span:last-child{color:#4dc4d3}.course{top:478px;font-size:36px;font-weight:650;color:rgba(255,255,255,.88);line-height:1.25}.logo{position:absolute}.logo>img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain}.halo{position:absolute;left:240px;top:880px;width:600px;height:420px;border-radius:50%;background:radial-gradient(ellipse at center,rgba(77,196,211,.26) 0%,rgba(20,98,135,.14) 40%,rgba(6,26,63,0) 70%)}.ring{position:absolute;left:390px;top:940px;width:300px;height:300px;border-radius:50%;border:3px solid #4dc4d3;opacity:0}.una{top:926px;font-size:28px;letter-spacing:5px;font-weight:750;color:#4dc4d3}.ln{position:absolute;top:942px;width:110px;height:3px;background:#4dc4d3}`;
    const html = `<img class="photo" src="assets/fotos/hero.png" alt="" data-layout-ignore/><div class="shade" data-layout-ignore></div><p class="c lbl" id="lbl">${esc(label)}</p><h2 class="c head" id="head" data-hold="CTA e identificación institucional durante la narración de cierre">${head.map(x => `<span>${esc(x)}</span>`).join('')}</h2><p class="c course" id="course">${esc(c.name)}</p><div class="logo" id="school" style="left:150px;top:620px;width:780px;height:230px"><img src="assets/marca/logo-horizontal-blanco.png" alt="${esc({ ciip: 'CIIP LATAM', geomina: 'GEOMINA LATAM', biomedic: 'BIOMEDIC LEARNING' }[c.brand])}"/><div class="sheen" data-layout-allow-overflow style="${mask('assets/marca/logo-horizontal-blanco.png')}"><div class="band" id="band-school"></div></div></div><div class="ln" id="ln-a" style="left:96px;transform-origin:right" data-layout-ignore></div><div class="ln" id="ln-b" style="right:96px;transform-origin:left" data-layout-ignore></div><p class="c una" id="una">UNA INSTITUCIÓN DE</p><div class="halo" id="halo" data-layout-ignore></div><div class="ring" id="ring" data-layout-ignore></div><div class="logo" id="cgb" style="left:230px;top:1000px;width:620px;height:190px"><img src="assets/marca/cgb.png" alt="CGB Academy"/><div class="sheen" data-layout-allow-overflow style="${mask('assets/marca/cgb.png')}"><div class="band" id="band-cgb"></div></div></div>`;
    const anim = `tl.set('#ring',{opacity:0},0);tl.fromTo('#lbl',{opacity:0,y:-10},{opacity:1,y:0,duration:.3},0);tl.fromTo('#head span',{clipPath:'inset(0 100% 0 0)'},{clipPath:'inset(0 0% 0 0)',duration:.5,stagger:.12,ease:'expo.out'},.05);tl.fromTo('#course',{y:22,opacity:0},{y:0,opacity:1,duration:.4},.3);`
      + `tl.fromTo('#school',{y:30,scale:.9,opacity:0},{y:0,scale:1,opacity:1,duration:.65,ease:'expo.out'},${tInst});tl.fromTo('#band-school',{x:0},{x:1400,duration:1.1,ease:'power2.inOut'},${r3(tInst + .3)});`
      + `tl.fromTo(['#ln-a','#ln-b'],{scaleX:0},{scaleX:1,duration:.45,ease:'power3.out'},${tUna});tl.fromTo('#una',{opacity:0,y:10},{opacity:1,y:0,duration:.35},${tUna});`
      + `tl.fromTo('#cgb',{scale:1.22,opacity:0},{scale:1,opacity:1,duration:.55,ease:'back.out(1.6)'},${tCgb});tl.fromTo('#halo',{opacity:0,scale:.7},{opacity:1,scale:1,duration:.7,ease:'power2.out'},${tCgb});tl.fromTo('#ring',{scale:.5,opacity:.85},{scale:2.2,opacity:0,duration:.9,ease:'power2.out',immediateRender:false},${r3(tCgb + .12)});tl.fromTo('#band-cgb',{x:0},{x:1100,duration:1,ease:'power2.inOut'},${r3(tCgb + .45)});`
      + `tl.to(['#school','#cgb'],{scale:1.03,duration:${r3(Math.max(.4, d - tCgb - .6))},ease:'sine.inOut'},${r3(tCgb + .6)});`;
    scene(dir, 'cierre', html, anim, css);
    sfx.push({ f: 'swoosh-texto-2.wav', t: s.start + tInst, v: .13 }, { f: 'impact-bass-1.mp3', t: s.start + tCgb + .02, v: .2 });
  }

  // ---------- subtítulos: grupos sin conector al final
  {
    const cierre = S.cierre.start, words = tr.filter(w => w.start < cierre - .05), groups = [];
    let g = [];
    const clean = w => w.text.replace(/[.,;:]$/, '');
    const chars = arr => arr.map(clean).join(' ').length;
    for (const w of words) {
      const p = g.at(-1);
      if (g.length && (w.start - p.end > .18 || /[.!?,;:]$/.test(p.text))) { groups.push(g); g = []; }
      else if (g.length) {
        const largo = chars([...g, w]);
        if (CONECTORES.has(norm(p.text))) {
          // el conector se queda con la palabra que sigue
          if ((g.length >= 3 || largo > 24) && g.length > 1) { groups.push(g.slice(0, -1)); g = [p]; }
        } else if (g.length >= 2 || largo > 22) { groups.push(g); g = []; }
      }
      g.push(w);
    }
    if (g.length) groups.push(g);
    // grupos que no alcanzan 0,45 s en pantalla se unen a un vecino si el texto cabe
    const ventana = i => (groups[i + 1]?.[0].start ?? groups[i].at(-1).end + .16) - groups[i][0].start;
    for (let i = 0; i < groups.length; i++) {
      if (ventana(i) >= .45) continue;
      const fin = gr => /[.!?]$/.test(gr.at(-1).text);
      const n = groups[i + 1], pr = groups[i - 1];
      if (n && !fin(groups[i]) && groups[i].length + n.length <= 3 && chars([...groups[i], ...n]) <= 24) { groups.splice(i, 2, [...groups[i], ...n]); i--; }
      else if (pr && !fin(pr) && pr.length + groups[i].length <= 3 && chars([...pr, ...groups[i]]) <= 24) { groups.splice(i - 1, 2, [...pr, ...groups[i]]); i -= 2; }
    }
    const caps = groups.map((g, i) => `<p class="cap" id="cap-${i}">${esc(g.map(clean).join(' '))}</p>`).join('');
    const sets = groups.map((g, i) => { const st = Math.max(.08, g[0].start - .03), en = Math.min(cierre, g.at(-1).end + .16, groups[i + 1]?.[0].start - .03 || t.duration); return `tl.set('#cap-${i}',{visibility:'visible',opacity:1},${r3(st)});tl.set('#cap-${i}',{visibility:'hidden',opacity:0},${r3(Math.max(en, Math.min(st + .3, (groups[i + 1]?.[0].start ?? t.duration) - .03)))});`; }).join('');
    writeFileSync(join(dir, 'compositions/subtitulos.html'), `<template><style>*{box-sizing:border-box;margin:0}#root{position:absolute;inset:0;background:transparent;overflow:hidden;font-family:Montserrat,sans-serif}.cap{position:absolute;left:92px;right:92px;top:1218px;min-height:98px;padding:12px 16px;font-size:62px;font-weight:800;letter-spacing:-1px;line-height:1.1;white-space:nowrap;text-align:center;border-left:6px solid #4dc4d3;background:#092a60;color:#fff;visibility:hidden;opacity:0}</style><div id="root" data-composition-id="subtitulos" data-width="1080" data-height="1920">${caps}</div><script>const tl=gsap.timeline({paused:true});${sets}window.__timelines["subtitulos"]=tl;</script></template>`);
  }

  // ---------- index: escenas, capas, voz, música y efectos
  {
    const D = t.duration, html = readFileSync(join(dir, 'index.html'), 'utf8');
    const headPart = html.slice(0, html.indexOf('<div id="root"'));
    const hosts = t.scenes.map(s => `<div id="${s.id}" class="clip" data-composition-id="${s.id}" data-composition-src="compositions/${s.id}.html" data-start="${r3(s.start)}" data-duration="${r3(s.duration)}" data-track-index="1" data-width="1080" data-height="1920"></div>`).join('');
    const whoosh = ['whoosh-medio-1.wav', 'whoosh-medio-2.wav', 'whoosh-corto-2.wav'];
    t.scenes.slice(1).forEach((s, i) => sfx.push({ f: whoosh[i % 3], t: s.start - .1, v: .15 }));
    const dur = {}, ends = {};
    const audios = sfx.sort((a, b) => a.t - b.t).map((x, i) => {
      dur[x.f] ??= ffdur(join(dir, 'assets/sfx', x.f));
      let track = 5; while ((ends[track] ?? -1) > x.t - .01) track++;
      ends[track] = x.t + dur[x.f];
      return `<audio id="fx-${i}" class="clip" src="assets/sfx/${x.f}" data-start="${r3(x.t)}" data-duration="${dur[x.f]}" data-track-index="${track}" data-volume="${x.v}"></audio>`;
    }).join('');
    const vozDur = Math.min(ffdur(join(dir, 'assets/voz.mp3')), D);
    const musDur = Math.min(ffdur(join(dir, 'assets/musica.wav')), D);
    const body = `<div id="root" data-composition-id="main" data-start="0" data-duration="${D}" data-width="1080" data-height="1920">${hosts}<div class="grain" data-layout-ignore></div><div class="vignette" data-layout-ignore></div><div id="bokeh" class="bokeh" data-layout-ignore></div><div id="progress" class="progress" data-layout-ignore></div><div id="subtitulos" class="clip" data-composition-id="subtitulos" data-composition-src="compositions/subtitulos.html" data-start="0" data-duration="${D}" data-track-index="2" data-width="1080" data-height="1920" style="z-index:30"></div><audio id="voice" class="clip" src="assets/voz.mp3" data-start="0" data-duration="${vozDur}" data-track-index="3" data-volume="1"></audio><audio id="music" class="clip" src="assets/musica.wav" data-start="0" data-duration="${musDur}" data-track-index="4" data-volume=".075" data-fade-in=".2" data-fade-out="1.2"></audio>${audios}</div><script>const tl=gsap.timeline({paused:true});tl.fromTo('#progress',{scaleX:0},{scaleX:1,duration:${D},ease:'none'},0);tl.fromTo('#bokeh',{x:0,y:0},{x:-50,y:100,duration:${D},ease:'none'},0);window.__timelines=window.__timelines||{};window.__timelines.main=tl;</script></body></html>`;
    writeFileSync(join(dir, 'index.html'), headPart + body);
    writeFileSync(join(dir, 'timeline.json'), JSON.stringify(t, null, 2));
  }
  console.log(k, 'v3 montada', t.duration, t.scenes.map(s => `${s.id}@${r3(s.start)}`).join(' '));
}
