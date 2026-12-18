#!/usr/bin/env node
// Termina proyectos ya escritos y sincronizados. Nunca interpreta prompts ni genera otra voz.
import { existsSync, readFileSync, mkdirSync, statSync, writeFileSync } from 'node:fs';
import { resolve, join, basename, delimiter } from 'node:path';
import { spawnSync } from 'node:child_process';
import { comprobarAdaptado, comprobarCorte, comprobarFlow, verificarFinal, leerJson } from './control.mjs';
const root = resolve(import.meta.dirname, '..');
const python = join(root, '.venv', 'Scripts', 'python.exe');
const cli = join(root, 'node_modules/hyperframes/dist/cli.js');
const render = join(root, 'kits/explicativos/scripts/render.mjs');
const capturas = 18;
function run(cmd, args, cwd) {
  const r = spawnSync(cmd, args, { cwd, stdio: 'inherit', env: { ...process.env, PATH: `${join(root, '.venv/Scripts')}${delimiter}${process.env.PATH}` } });
  if (r.error || r.status !== 0) throw Error(r.error?.message || `Falló ${basename(cmd)} (código ${r.status})`);
}
function generarHoja(project, modo, ...opciones) {
  const archivo = join(project, 'resultados', `${modo}.jpg`);
  // El kit puede salir con código cero aunque FFmpeg no haya actualizado el JPG.
  const estado = () => statSync(archivo, { bigint: true, throwIfNoEntry: false });
  const antes = estado();
  run(process.execPath, [render, project, modo, ...opciones], root);
  const despues = estado();
  if (!despues?.isFile() || !despues.size || (antes && antes.ino === despues.ino && antes.mtimeNs === despues.mtimeNs)) {
    throw Error(`El kit no generó una nueva imagen en resultados/${modo}.jpg. Revisa FFmpeg antes de continuar.`);
  }
}
try {
  const args = process.argv.slice(2);
  if (!args[0]) throw Error('Falta proyecto: npm run producir -- videos/<id> [--revisar]');
  if (args.slice(1).some(a => a !== '--revisar')) throw Error('Opción desconocida');
  const project = resolve(args[0]), briefPath = join(project, 'brief.json');
  if (!existsSync(briefPath)) throw Error('Falta brief.json con estado listo: primero adapta el proyecto a la idea.');
  const brief = leerJson(briefPath);
  if (brief.estado !== 'listo') throw Error('El brief todavía no está listo. Completa guion, voz y escenas antes de producir.');
  if (!['promo', 'grabacion', 'explicativo'].includes(brief.tipo)) throw Error('Tipo inválido en brief');
  const revisar = args.includes('--revisar');
  const out = join(project, 'renders'); mkdirSync(out, { recursive: true });
  const target = join(out, `${basename(project)}.mp4`);
  if (!revisar && (existsSync(target) || existsSync(target.replace(/\.mp4$/, '-final.mp4')))) throw Error('Ya existe esta exportación. Crea una versión nueva para conservarla.');
  const hyper = brief.tipo === 'promo' || brief.tipo === 'grabacion';
  let duracionEsperada = null;
  if (hyper) {
    const fuente = brief.tipo === 'grabacion' ? 'assets/presentador.mp4' : 'assets/voz.mp3';
    for (const f of ['index.html', fuente, 'assets/transcript.json']) if (!existsSync(join(project, f))) throw Error(`Falta ${f}`);
    comprobarAdaptado(root, project, brief);
    comprobarCorte(root, project, brief);
    comprobarFlow(project);
    run(process.execPath, [cli, 'check'], project);
    const html = readFileSync(join(project, 'index.html'), 'utf8');
    const duration = Number(html.match(/id="root"[\s\S]*?data-duration="([\d.]+)"/)?.[1]);
    if (!duration) throw Error('No se pudo leer la duración del root');
    duracionEsperada = duration;
    const times = Array.from({ length: capturas }, (_, i) => (Math.max(0, duration - 0.1) * i / (capturas - 1)).toFixed(2));
    run(process.execPath, [cli, 'snapshot', '--at', times.join(',')], project);
    if (!revisar) run(process.execPath, [cli, 'render', '-o', target, '--quality', 'delivery'], project);
  } else {
    for (const f of ['escena.html', 'voz/voz.wav', 'voz/timeline.json']) if (!existsSync(join(project, f))) throw Error(`Falta ${f}`);
    run(process.execPath, [render, project, 'comprobar'], root);
    generarHoja(project, 'hoja', String(capturas));
    generarHoja(project, 'gancho');
    if (!revisar) {
      run(process.execPath, [render, project, 'video', '--calidad', 'final'], root);
      // El kit escribe en resultados/video-final.mp4.
      const kitVideo = join(project, 'resultados/video-final.mp4');
      if (!existsSync(kitVideo)) throw Error('No se encontró resultados/video-final.mp4 del kit');
      run(python, [join(root, 'herramientas/master.py'), kitVideo, target.replace(/\.mp4$/, '-final.mp4')], root);
    }
  }
  if (!revisar && hyper) run(python, [join(root, 'herramientas/master.py'), target], root);
  if (!revisar) verificarFinal(target.replace(/\.mp4$/, '-final.mp4'), duracionEsperada);
  writeFileSync(join(out, 'produccion.json'), JSON.stringify({ fecha: new Date().toISOString(), tipo: brief.tipo, etapa: revisar ? 'capturas-para-revisar' : 'exportado', archivo: revisar ? null : target.replace(/\.mp4$/, '-final.mp4') }, null, 2));
  console.log(revisar ? 'Capturas generadas. Revísalas visualmente antes de exportar.' : `Video: ${target.replace(/\.mp4$/, '-final.mp4')}`);
} catch (error) { console.error(error.message); process.exitCode = 1; }
