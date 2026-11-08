#!/usr/bin/env node
// Termina proyectos ya escritos y sincronizados. Nunca interpreta prompts ni genera otra voz.
import { existsSync, readFileSync, mkdirSync, writeFileSync } from 'node:fs';
import { resolve, join, basename, delimiter } from 'node:path';
import { spawnSync } from 'node:child_process';
const root = resolve(import.meta.dirname, '..');
const python = join(root, '.venv', 'Scripts', 'python.exe');
const cli = join(root, 'node_modules/hyperframes/dist/cli.js');
function run(cmd, args, cwd) {
  const r = spawnSync(cmd, args, { cwd, stdio: 'inherit', env: { ...process.env, PATH: `${join(root, '.venv/Scripts')}${delimiter}${process.env.PATH}` } });
  if (r.error || r.status !== 0) throw Error(r.error?.message || `Falló ${basename(cmd)} (código ${r.status})`);
}
try {
  const args = process.argv.slice(2);
  if (!args[0]) throw Error('Falta proyecto: npm run producir -- videos/<id> [--revisar]');
  if (args.slice(1).some(a => a !== '--revisar')) throw Error('Opción desconocida');
  const project = resolve(args[0]), briefPath = join(project, 'brief.json');
  if (!existsSync(briefPath)) throw Error('Falta brief.json con estado listo: primero adapta el proyecto a la idea.');
  const brief = JSON.parse(readFileSync(briefPath, 'utf8'));
  if (brief.estado !== 'listo') throw Error('El brief todavía no está listo. Completa guion, voz y escenas antes de producir.');
  if (!['promo', 'explicativo'].includes(brief.tipo)) throw Error('Tipo inválido en brief');
  const revisar = args.includes('--revisar');
  const out = join(project, 'renders'); mkdirSync(out, { recursive: true });
  const target = join(out, `${basename(project)}.mp4`);
  if (!revisar && (existsSync(target) || existsSync(target.replace(/\.mp4$/, '-final.mp4')))) throw Error('Ya existe esta exportación. Crea una versión nueva para conservarla.');
  if (brief.tipo === 'promo') {
    for (const f of ['index.html', 'assets/voz.mp3', 'assets/transcript.json']) if (!existsSync(join(project, f))) throw Error(`Falta ${f}`);
    run(process.execPath, [cli, 'check'], project);
    const html = readFileSync(join(project, 'index.html'), 'utf8');
    const duration = Number(html.match(/id="root"[\s\S]*?data-duration="([\d.]+)"/)?.[1]);
    if (!duration) throw Error('No se pudo leer la duración del root');
    const times = Array.from({ length: 12 }, (_, i) => (Math.min(duration - 0.1, i * duration / 11)).toFixed(2));
    run(process.execPath, [cli, 'snapshot', '--at', times.join(',')], project);
    if (!revisar) run(process.execPath, [cli, 'render', '-o', target, '--quality', 'delivery'], project);
  } else {
    for (const f of ['escena.html', 'voz/voz.wav', 'voz/timeline.json']) if (!existsSync(join(project, f))) throw Error(`Falta ${f}`);
    const render = join(root, 'kits/explicativos/scripts/render.mjs');
    run(process.execPath, [render, project, 'comprobar'], root);
    run(process.execPath, [render, project, 'hoja', '12'], root);
    if (!existsSync(join(project, 'resultados/hoja.jpg'))) throw Error('El kit no guardó la hoja de capturas. Revisa FFmpeg antes de continuar.');
    if (!revisar) {
      run(process.execPath, [render, project, 'video', '--calidad', 'final'], root);
      // El kit escribe en resultados/video-final.mp4.
      const kitVideo = join(project, 'resultados/video-final.mp4');
      if (!existsSync(kitVideo)) throw Error('No se encontró resultados/video-final.mp4 del kit');
      run(python, [join(root, 'herramientas/master.py'), kitVideo, target.replace(/\.mp4$/, '-final.mp4')], root);
    }
  }
  if (!revisar && brief.tipo === 'promo') run(python, [join(root, 'herramientas/master.py'), target], root);
  writeFileSync(join(out, 'produccion.json'), JSON.stringify({ fecha: new Date().toISOString(), tipo: brief.tipo, etapa: revisar ? 'capturas-para-revisar' : 'exportado', archivo: revisar ? null : target.replace(/\.mp4$/, '-final.mp4') }, null, 2));
  console.log(revisar ? 'Capturas generadas. Revísalas visualmente antes de exportar.' : `Video: ${target.replace(/\.mp4$/, '-final.mp4')}`);
} catch (error) { console.error(error.message); process.exitCode = 1; }
