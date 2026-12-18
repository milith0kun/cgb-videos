#!/usr/bin/env node
import { existsSync, mkdirSync, writeFileSync, cpSync, readFileSync, appendFileSync } from 'node:fs';
import { resolve, join } from 'node:path';
import { spawnSync } from 'node:child_process';
import { resolverModo } from './modo.mjs';
import { detectarEntorno } from './entorno.mjs';

const root = resolve(import.meta.dirname, '..');
try {
  const args = process.argv.slice(2), opts = {}, words = [];
  for (let i = 0; i < args.length; i++) {
    if (!args[i].startsWith('--')) { words.push(args[i]); continue; }
    const key = args[i].slice(2);
    if (key === 'solo-modo') { opts[key] = true; continue; }
    if (!['nombre', 'marca', 'tipo', 'modo', 'plantilla'].includes(key)) throw Error(`Opción desconocida: ${key}`);
    if (!args[i + 1] || args[i + 1].startsWith('--')) throw Error(`Falta valor para --${key}`);
    opts[key] = args[++i];
  }
  const idea = words.join(' ').trim();
  if (!idea) throw Error('Falta la idea. Uso: npm run idea -- "Tu idea" --marca cgb');
  const plan = resolverModo(idea, opts);
  const entorno = detectarEntorno();
  const resumenEntorno = { agente: entorno.agente, recursos: entorno.recursos };
  if (opts['solo-modo']) {
    console.log(JSON.stringify({ ...plan, entorno: resumenEntorno }, null, 2));
    process.exit(0);
  }
  const { marca, tipo, plantilla } = plan;
  if (tipo === 'collage') throw Error(`Collage usa Remotion por separado. Sigue ${plan.guia} (skill ${plan.skill}). No se creó proyecto.`);
  const slug = (opts.nombre || idea.split(/\s+/).slice(0, 7).join(' ')).normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
  if (!slug) throw Error('Nombre inválido');
  const fecha = new Intl.DateTimeFormat('en-CA', { timeZone: 'America/Lima', year: 'numeric', month: '2-digit', day: '2-digit' }).format(new Date());
  const folder = join(root, 'videos', `${fecha}-${slug}`);
  if (existsSync(folder)) throw Error(`Ya existe: ${folder}. Usa --nombre para otra versión.`);
  if (tipo === 'promo' || tipo === 'grabacion') {
    const r = spawnSync(process.execPath, [join(root, 'herramientas/nuevo-video.mjs'), slug, '--marca', marca, '--plantilla', plantilla], { cwd: root, encoding: 'utf8' });
    if (r.status !== 0) throw Error(r.stderr || r.stdout);
  } else {
    mkdirSync(join(folder, 'voz'), { recursive: true });
    writeFileSync(join(folder, 'voz.txt'), '');
    cpSync(join(root, 'kits/explicativos/motor'), join(folder, 'motor'), { recursive: true });
    appendFileSync(join(folder, 'motor/explica.css'), readFileSync(join(root, 'marca/explicativo.css'), 'utf8'));
    cpSync(join(root, 'marca/fuentes/Montserrat-Variable.ttf'), join(folder, 'assets/fonts/Montserrat-Variable.ttf'));
    cpSync(join(root, 'marca/logos', marca), join(folder, 'assets/marca'), { recursive: true });
    writeFileSync(join(folder, 'meta.json'), JSON.stringify({ id: `${fecha}-${slug}`, marca, tipo }, null, 2));
  }
  const brief = { idea, ...plan, entorno: resumenEntorno, formato: '1080x1920', duracionObjetivo: tipo === 'explicativo' ? 40 : 25, publico: 'Profesionales de Latinoamérica', estado: tipo === 'grabacion' ? 'pendiente-grabacion' : 'pendiente-guion', hechosConfirmados: [], pendientes: plan.skillPrevia === 'campanas-meta' ? ['Antes del guion: npm run meta:activas, recuperar la campaña indicada con meta:recuperar -- <ID> --descargar y escribir ESTUDIO-CREATIVO.md (solo lectura)'] : [], createdAt: new Date().toISOString() };
  writeFileSync(join(folder, 'brief.json'), JSON.stringify(brief, null, 2) + '\n');
  writeFileSync(join(folder, 'PROMPT.md'), `# Idea original\n\n${idea}\n\nMarca: ${marca}. Tipo: ${tipo}.\n\nEl agente debe escribir el guion, adaptar las escenas y sincronizarlas con la voz siguiendo AGENTS.md de VideosCGB. La carpeta inicial todavía no representa esta idea.\n`);
  // El CLI prepara el trabajo; el agente interpreta la idea sin una API adicional de texto.
  const guias = [plan.skillPrevia, plan.skill].filter(Boolean).map(nombre => `.agents/skills/${nombre}/SKILL.md`);
  console.log(JSON.stringify({ proyecto: folder, ...plan, entorno: resumenEntorno, siguiente: `Aplicar AGENTS.md y ${guias.join(' y ')} antes de escribir el guion y las escenas. Revisar capturas antes de producir.` }));
} catch (error) { console.error(error.message); process.exitCode = 1; }
