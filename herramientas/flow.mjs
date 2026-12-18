#!/usr/bin/env node
// Gestiona los recursos generados declarados en <proyecto>/flow.json:
// - Clips de video (.mp4): se generan en Google Flow (herramientas/flow-navegador/) y van en assets/flow/.
// - Imágenes (.png/.jpg/.webp): en Antigravity se generan con el subagente nativo image-generator
//   (en assets/imagenes/); en Codex/Claude Code se generan en Google Flow.
// Detecta cuáles ya están presentes y escribe en index.html las capas y animaciones correspondientes.
//
//   npm run flow -- videos/<id>
//
// flow.json: { "tomas": [{ "id", "tipo"?: "video"|"imagen", "generador"?: "antigravity"|"flow", "desde", "hasta", "palabra", "prompt", "obligatoria", "restaurarLogo"? }] }
//   desde/hasta: segundos del montaje en que la toma cubre al presentador.
import { existsSync, readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { detectarEntorno } from './entorno.mjs';

const ESPECIFICACION = [
  'Clips de video: formato vertical 9:16 (o 16:9 si es pantalla de herramienta), la mayor resolución disponible, 4–8 s en Google Flow (se usa solo el tramo necesario). Audio silenciado en el montaje.',
  'Imágenes: en Antigravity usa el subagente nativo image-generator y guárdalas en assets/imagenes/<id>.png (gratis y sin abrir Chrome). En Codex o Claude Code usa Google Flow.',
  'Sin texto, letras, números legibles, logotipos ni marcas de agua: deforman las letras y rompen la marca.',
  'Sin rostros de personas reconocibles ni resultados de inversión inventados (precios, ganancias).',
  'Estética sobria: tonos azul marino y cian, luz suave. En video, cámara con movimiento lento.',
];

const EXTENSIONES_IMAGEN = ['png', 'jpg', 'jpeg', 'webp'];

function resolverImagen(proyecto, id, generador) {
  const carpetas = generador === 'antigravity' ? ['assets/imagenes', 'assets/flow'] : ['assets/flow', 'assets/imagenes'];
  for (const carpeta of carpetas) {
    for (const ext of EXTENSIONES_IMAGEN) {
      const rel = `${carpeta}/${id}.${ext}`;
      if (existsSync(join(proyecto, rel))) return { archivo: rel, presente: true };
    }
  }
  const destino = generador === 'antigravity' ? `assets/imagenes/${id}.png` : `assets/flow/${id}.png`;
  return { archivo: destino, presente: false };
}

export function leerTomas(proyecto, opciones = {}) {
  const ruta = join(proyecto, 'flow.json');
  if (!existsSync(ruta)) return null;
  const entorno = opciones.entorno ?? detectarEntorno();
  const { tomas } = JSON.parse(readFileSync(ruta, 'utf8').replace(/^\uFEFF/, ''));
  return tomas.map(t => {
    const tipo = t.tipo === 'imagen' ? 'imagen' : 'video';
    const generador = t.generador || (tipo === 'imagen' && entorno.capacidades.imagenesNativas ? 'antigravity' : 'flow');
    if (tipo === 'imagen') {
      const { archivo, presente } = resolverImagen(proyecto, t.id, generador);
      return { ...t, tipo, generador, archivo, presente };
    }
    const archivo = `assets/flow/${t.id}.mp4`;
    return { ...t, tipo, generador, archivo, presente: existsSync(join(proyecto, archivo)) };
  });
}

export function bloqueHtml(tomas) {
  const presentes = tomas.filter(t => t.presente);
  const elementos = presentes.map(t => (t.tipo === 'imagen'
    ? `      <img id="flow-${t.id}" class="clip" src="${t.archivo}" alt="" style="position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;z-index:1;opacity:0">`
    : `      <video id="flow-${t.id}" class="clip" src="${t.archivo}" data-start="${t.desde}" data-duration="${(t.hasta - t.desde).toFixed(2)}" data-track-index="1" muted playsinline style="position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;z-index:1;opacity:0"></video>`)).join('\n');
  // El logo cede su sitio mientras dura el corte (sobre imágenes oscuras no se lee). `restaurarLogo: false` si otra animación lo apaga justo después.
  const tweens = presentes.map(t => `      window.__timelines["main"].fromTo("#flow-${t.id}", { opacity: 0 }, { opacity: 1, duration: 0.12, ease: "none" }, ${t.desde});\n      window.__timelines["main"].to("#flow-${t.id}", { opacity: 0, duration: 0.12, ease: "none" }, ${(t.hasta - 0.12).toFixed(2)});\n      window.__timelines["main"].to("#logo", { opacity: 0, duration: 0.1, ease: "none" }, ${t.desde});${t.restaurarLogo === false ? '' : `\n      window.__timelines["main"].to("#logo", { opacity: 1, duration: 0.12, ease: "none" }, ${t.hasta});`}`).join('\n');
  return { videos: elementos, tweens };
}

function reemplazar(html, ini, fin, contenido) {
  const a = html.indexOf(ini), b = html.indexOf(fin);
  if (a < 0 || b < 0) throw Error(`index.html no tiene los marcadores ${ini} … ${fin}`);
  return html.slice(0, a + ini.length) + '\n' + contenido + (contenido ? '\n' : '') + '      ' + html.slice(b);
}

export function aplicar(proyecto, opciones = {}) {
  const entorno = opciones.entorno ?? detectarEntorno();
  const tomas = leerTomas(proyecto, { entorno });
  if (!tomas) throw Error('Falta flow.json en el proyecto.');
  const { videos, tweens } = bloqueHtml(tomas);
  const indice = join(proyecto, 'index.html');
  let html = readFileSync(indice, 'utf8');
  html = reemplazar(html, '<!-- FLOW:INICIO -->', '<!-- FLOW:FIN -->', videos);
  html = reemplazar(html, '/* FLOW:INICIO */', '/* FLOW:FIN */', tweens);
  writeFileSync(indice, html);
  mkdirSync(join(proyecto, 'assets/flow'), { recursive: true });
  if (tomas.some(t => t.tipo === 'imagen')) mkdirSync(join(proyecto, 'assets/imagenes'), { recursive: true });
  const etiquetaGenerador = g => (g === 'antigravity' ? 'Antigravity (`image-generator`)' : 'Google Flow (`npm run flow:generar`)');
  const md = [
    '# Recursos generados (imágenes y Google Flow)',
    '',
    `Entorno detectado: **${entorno.agente}** — ${entorno.nota}`,
    '',
    'Genera cada recurso con el proveedor indicado, guárdalo en su ruta y ejecuta `npm run flow -- <proyecto>` otra vez.',
    '',
    '## Especificación común',
    '',
    ...ESPECIFICACION.map(l => `- ${l}`),
    '',
  ].concat(tomas.flatMap(t => [
    `## ${t.id} ${t.presente ? '✅ lista' : (t.obligatoria ? '❌ falta (obligatoria)' : '⬜ falta (opcional)')}`,
    '',
    `- Tipo: \`${t.tipo}\` · Generador: ${etiquetaGenerador(t.generador)}`,
    `- Archivo: \`${t.archivo}\``,
    `- Cubre al presentador de ${t.desde} s a ${t.hasta} s (${(t.hasta - t.desde).toFixed(1)} s), en la palabra «${t.palabra}».`,
    '- Prompt:',
    '',
    `> ${t.prompt}`,
    '',
  ]));
  writeFileSync(join(proyecto, 'FLOW-PROMPTS.md'), md.join('\n'));
  return tomas;
}

export function faltantesObligatorias(proyecto, opciones = {}) {
  return (leerTomas(proyecto, opciones) ?? []).filter(t => t.obligatoria && !t.presente).map(t => t.id);
}

if (import.meta.url === `file://${process.argv[1].replace(/\\/g, '/')}` || process.argv[1]?.endsWith('flow.mjs')) {
  try {
    const proyecto = resolve(process.argv[2] ?? '');
    if (!process.argv[2]) throw Error('Uso: npm run flow -- videos/<id>');
    const tomas = aplicar(proyecto);
    for (const t of tomas) console.log(`${t.presente ? '✅' : t.obligatoria ? '❌' : '⬜'} ${t.id}  [${t.tipo}/${t.generador}]  ${t.desde}–${t.hasta} s  ${t.archivo}`);
    console.log(`Instrucciones de recursos: ${join(proyecto, 'FLOW-PROMPTS.md')}`);
  } catch (e) { console.error(e.message); process.exitCode = 1; }
}
