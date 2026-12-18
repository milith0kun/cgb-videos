// Controles que producir aplica solo: que el proyecto esté adaptado y que el MP4 cumpla.
import { existsSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { spawnSync } from 'node:child_process';
import { faltantesObligatorias } from './flow.mjs';

// El cierre y los subtítulos pueden quedar como están; el resto son textos de ejemplo.
const EJEMPLOS = ['gancho', 'marca', 'beneficios', 'biomedic', 'certifica', 'ciip', 'geomina'];
const limpio = texto => texto.replace(/\r\n/g, '\n').replace(/ alt="[^"]*"/g, '').trim();
// Los editores de Windows (y Set-Content de PowerShell 5.1) guardan JSON con BOM; JSON.parse no lo acepta.
export const leerJson = ruta => JSON.parse(readFileSync(ruta, 'utf8').replace(/^\uFEFF/, ''));

export function comprobarAdaptado(root, project, brief) {
  const index = readFileSync(join(project, 'index.html'), 'utf8').replace(/<!--[\s\S]*?-->/g, '');
  const usadas = [...index.matchAll(/data-composition-src="compositions\/([\w-]+)\.html"/g)].map(m => m[1]);
  const sinAdaptar = usadas.filter(nombre => {
    const propia = join(project, 'compositions', `${nombre}.html`);
    const base = join(root, 'plantillas', brief.plantilla ?? '', 'compositions', `${nombre}.html`);
    return EJEMPLOS.includes(nombre) && existsSync(propia) && existsSync(base)
      && limpio(readFileSync(propia, 'utf8')) === limpio(readFileSync(base, 'utf8'));
  });
  if (sinAdaptar.length) throw Error(`Escenas con el texto de ejemplo de la plantilla: ${sinAdaptar.join(', ')}. Adáptalas al guion.`);
  // Una grabación montada sobre la plantilla sin diseñar (persona con su pared, sin contenido) es el estilo básico rechazado.
  const baseIndex = join(root, 'plantillas', brief.plantilla ?? '', 'index.html');
  if (brief.tipo === 'grabacion' && existsSync(baseIndex)) {
    const esqueleto = t => limpio(t).replace(/<!--[\s\S]*?-->/g, '').replace(/\/\* FLOW:INICIO \*\/[\s\S]*?\/\* FLOW:FIN \*\//g, '')
      .replace(/data-(start|duration)="[\d.]+"/g, '').replace(/\s+/g, ' ');
    if (esqueleto(index) === esqueleto(readFileSync(baseIndex, 'utf8'))) {
      throw Error('La grabación solo tiene la plantilla montada. Diseña la edición con .agents/skills/edicion-presentador/SKILL.md (persona recortada, contenido anclado a la voz, fondos y transiciones) antes de producir.');
    }
  }
  const subs = join(project, 'compositions/subtitulos.html');
  if (usadas.includes('subtitulos') && existsSync(subs) && /PALABRAS:INICIO \*\/\s*\/\* PALABRAS:FIN/.test(readFileSync(subs, 'utf8'))) {
    throw Error('Los subtítulos están vacíos. Genera la voz (o monta la grabación) antes de producir.');
  }
}

// Con repos/video-use instalado, el corte de una grabación pasa por él; el montaje básico es solo el respaldo.
export function comprobarCorte(root, project, brief) {
  if (brief.tipo !== 'grabacion' || !existsSync(join(root, 'repos/video-use/SKILL.md'))) return;
  const corte = join(project, 'corte.json');
  const herramienta = existsSync(corte) ? leerJson(corte).herramienta : null;
  if (herramienta !== 'video-use') throw Error('El corte de esta grabación no pasó por repos/video-use. Sigue «Edición de grabaciones» de AGENTS.md y termina con: npm run grabacion -- video-use <proyecto> <edit>/edl.json');
}

// Las tomas obligatorias de flow.json (clips en assets/flow/ o imágenes en assets/imagenes/) deben existir antes de exportar.
export function comprobarFlow(project) {
  const faltan = faltantesObligatorias(project);
  if (faltan.length) throw Error(`Faltan recursos obligatorios (Google Flow / imágenes): ${faltan.join(', ')}. Genéralos según FLOW-PROMPTS.md y ejecuta npm run flow.`);
}

export function verificarFinal(archivo, duracionEsperada) {
  if (!existsSync(archivo)) throw Error(`No se generó ${archivo}`);
  const r = spawnSync('ffprobe', ['-v', 'error', '-show_streams', '-show_format', '-of', 'json', archivo], { encoding: 'utf8' });
  if (r.status !== 0) throw Error('FFprobe no pudo leer el MP4 final');
  const { streams, format } = JSON.parse(r.stdout);
  const video = streams.find(s => s.codec_type === 'video');
  const fallos = [];
  if (video?.width !== 1080 || video?.height !== 1920) fallos.push(`resolución ${video?.width}×${video?.height}`);
  if (video?.pix_fmt !== 'yuv420p') fallos.push(`pix_fmt ${video?.pix_fmt}`);
  if (!streams.some(s => s.codec_type === 'audio')) fallos.push('sin audio');
  const duracion = Number(format.duration);
  if (duracionEsperada && Math.abs(duracion - duracionEsperada) > 0.5) fallos.push(`dura ${duracion.toFixed(1)} s, se esperaban ${duracionEsperada} s`);
  if (fallos.length) throw Error(`El MP4 final no cumple: ${fallos.join(', ')}`);
  // Hoja de fotogramas del MP4 exportado, para la revisión visual obligatoria.
  const hoja = archivo.replace(/\.mp4$/, '-fotogramas.jpg');
  const h = spawnSync('ffmpeg', ['-v', 'error', '-y', '-i', archivo, '-vf', `fps=12/${duracion},scale=360:640,tile=4x3`, '-frames:v', '1', hoja]);
  if (h.status !== 0) throw Error('No se pudo generar la hoja del MP4 final');
  console.log(`Verificado 1080×1920 yuv420p · ${duracion.toFixed(1)} s · revisa ${hoja}`);
}
