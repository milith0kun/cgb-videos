// Aprendizaje compartido entre PCs: traer → recolectar → (el agente destila) → publicar → marcar.
// Los chats en bruto nunca salen de la PC: se leen a .aprendizaje/ (ignorado por git) con las claves tachadas.
import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { existsSync, mkdirSync, readFileSync, readdirSync, statSync, writeFileSync } from 'node:fs';
import { homedir, hostname } from 'node:os';
import { join, resolve } from 'node:path';

export const RUTAS = ['aprendizaje', 'marca', '.agents/skills', '.claude/skills', 'docs', 'herramientas', 'AGENTS.md', 'CLAUDE.md'];
const PESADOS = /\.(mp4|mov|webm|mp3|wav|png|jpe?g|webp|zip|pdf|db)$/i;

const SECRETOS = [
  /\bsk[-_][A-Za-z0-9_-]{20,}/g,
  /\bEAA?G[A-Za-z0-9]{30,}/g,
  /\bAIza[0-9A-Za-z_-]{20,}/g,
  /\bgh[pousr]_[A-Za-z0-9]{30,}/g,
  /\b[A-Z][A-Z0-9_]*(?:API_KEY|TOKEN|SECRET|PASSWORD)\s*[=:]\s*["']?[A-Za-z0-9._\-:]{16,}/g,
  /\b[a-f0-9]{40}\b(?=[^\n]{0,40}(?:deepgram|key))/gi,
];

export const tachar = texto => SECRETOS.reduce((t, r) => t.replace(r, '[CLAVE]'), texto);
export const tieneSecretos = texto => SECRETOS.some(r => (r.lastIndex = 0, r.test(texto)));

const RUIDO = /<(system-reminder|local-command-\w+|command-\w+|ide_\w+|task-notification|ci-monitor-event|side-sessions-event|environment_context|user_instructions|INSTRUCTIONS)\b[^>]*>[\s\S]*?<\/\1>/g;
// Avisos que el propio programa anota como si fueran del usuario.
const AUTOMATICO = /^(\[Request interrupted|\[Image: |Tool loaded\.|Base directory for this skill|This session is being continued)/;
const texto = c => typeof c === 'string' ? c
  : Array.isArray(c) ? c.filter(b => ['text', 'input_text', 'output_text'].includes(b?.type)).map(b => b.text).join('\n') : '';
const corto = (t, n) => tachar(t).replace(/\s+/g, ' ').trim().slice(0, n);
const normal = p => String(p ?? '').replaceAll('\\', '/').replace(/\/+$/, '').toLowerCase();
export const esDelRepo = (cwd, raiz) => normal(cwd) === normal(raiz) || normal(cwd).startsWith(normal(raiz) + '/');

/** Convierte las líneas de un chat de Claude Code o Codex en mensajes del usuario e informes del agente. */
export function extraer(lineas, raiz) {
  const salida = [];
  let informe = '', propio = false;
  const cerrar = () => { if (informe) salida.push('  > informe: ' + corto(informe, 900)); informe = ''; };
  for (const linea of lineas) {
    let o;
    try { o = JSON.parse(linea); } catch { continue; }
    const m = o.message ?? o.payload ?? {};
    const cwd = o.cwd ?? o.payload?.cwd;
    if (cwd && esDelRepo(cwd, raiz)) propio = true;
    if (o.isSidechain || o.isMeta || o.isCompactSummary) continue;
    const rol = m.role ?? o.type;
    if (rol === 'user') {
      const t = texto(m.content).replace(RUIDO, '').trim();
      if (!t || AUTOMATICO.test(t)) continue;
      cerrar();
      salida.push(`- [${(o.timestamp ?? '').slice(0, 10)}] USUARIO: ${corto(t, 1500)}`);
    } else if (rol === 'assistant') {
      informe = texto(m.content).trim() || informe;
    }
  }
  cerrar();
  return { propio, salida };
}

function jsonl(dir) {
  if (!existsSync(dir)) return [];
  return readdirSync(dir, { withFileTypes: true }).flatMap(e => e.isDirectory()
    ? (e.name === 'subagents' ? [] : jsonl(join(dir, e.name)))
    : e.name.endsWith('.jsonl') ? [join(dir, e.name)] : []);
}

const leerJson = (f, porDefecto) => existsSync(f) ? JSON.parse(readFileSync(f, 'utf8')) : porDefecto;

export function recolectar(raiz, { casa = homedir(), todo = false } = {}) {
  const dir = join(raiz, '.aprendizaje');
  const estado = todo ? {} : leerJson(join(dir, 'estado.json'), {});
  const nuevo = { ...estado };
  const bloques = [], vistos = new Set(); // un chat retomado copia el historial del anterior
  for (const archivo of [...jsonl(join(casa, '.claude', 'projects')), ...jsonl(join(casa, '.codex', 'sessions'))]) {
    const id = createHash('sha1').update(archivo).digest('hex').slice(0, 12);
    const lineas = readFileSync(archivo, 'utf8').split('\n').filter(Boolean);
    const desde = estado[id] ?? 0;
    if (lineas.length <= desde) continue;
    const { propio } = extraer(lineas, raiz);
    if (!propio) continue;
    nuevo[id] = lineas.length;
    const { salida } = extraer(lineas.slice(desde), raiz);
    let repetido = false;
    const unicas = salida.filter(l => {
      if (!l.startsWith('- ')) return !repetido;
      repetido = vistos.has(l);
      vistos.add(l);
      return !repetido;
    });
    if (unicas.some(l => l.startsWith('- '))) bloques.push(`\n## chat ${id}\n${unicas.join('\n')}`);
  }
  mkdirSync(dir, { recursive: true });
  writeFileSync(join(dir, 'pendiente.md'), bloques.join('\n') + '\n');
  writeFileSync(join(dir, 'por-marcar.json'), JSON.stringify(nuevo));
  return { chats: bloques.length, mensajes: bloques.join('\n').split('\n').filter(l => l.startsWith('- ')).length };
}

export function marcar(raiz) {
  const dir = join(raiz, '.aprendizaje');
  const pendiente = leerJson(join(dir, 'por-marcar.json'), null);
  if (!pendiente) throw new Error('No hay recolección que marcar: ejecuta antes "recolectar".');
  writeFileSync(join(dir, 'estado.json'), JSON.stringify(pendiente));
}

export const idPc = () => process.env.APRENDIZAJE_PC
  || 'pc-' + createHash('sha1').update(hostname()).digest('hex').slice(0, 6);

const git = (raiz, ...args) => execFileSync('git', args, { cwd: raiz, encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] });
const lista = salida => salida.split('\0').filter(Boolean);

export function traer(raiz) {
  try {
    return git(raiz, 'pull', '--rebase', '--autostash');
  } catch (e) {
    try { git(raiz, 'rebase', '--abort'); } catch { /* no había rebase en curso */ }
    throw new Error('No se pudo traer sin conflicto; no se cambió nada local. Resuélvelo a mano:\n' + (e.stderr || e.message));
  }
}

export function publicar(raiz, mensaje) {
  const ajenos = lista(git(raiz, 'diff', '--cached', '--name-only', '-z'))
    .filter(f => !RUTAS.some(r => f === r || f.startsWith(r + '/')));
  if (ajenos.length) throw new Error('Hay archivos preparados fuera de las rutas de aprendizaje: ' + ajenos.join(', '));
  const cambios = [...new Set([
    ...lista(git(raiz, 'diff', '--name-only', '-z', 'HEAD', '--', ...RUTAS)),
    ...lista(git(raiz, 'ls-files', '--others', '--exclude-standard', '-z', '--', ...RUTAS)),
  ])];
  for (const f of cambios) {
    const ruta = join(raiz, f);
    if (!existsSync(ruta)) continue;
    if (PESADOS.test(f) || statSync(ruta).size > 1024 * 1024) throw new Error('Contenido generado o pesado, no se sube: ' + f);
    if (tieneSecretos(readFileSync(ruta, 'utf8'))) throw new Error('Posible clave en ' + f + ': quítala antes de publicar.');
  }
  if (cambios.length) {
    git(raiz, 'add', '-A', '--', ...cambios);
    git(raiz, 'commit', '-m', mensaje || `aprendizaje(${idPc()}): aportes de esta PC`);
  }
  traer(raiz);
  git(raiz, 'push');
  return cambios;
}

if (process.argv[1] && resolve(process.argv[1]) === import.meta.filename) {
  const raiz = resolve(import.meta.dirname, '..');
  const [orden, ...resto] = process.argv.slice(2);
  try {
    if (orden === 'traer') console.log(traer(raiz).trim());
    else if (orden === 'recolectar') {
      const r = recolectar(raiz, { todo: resto.includes('--todo') });
      console.log(`${r.chats} chats y ${r.mensajes} mensajes nuevos en .aprendizaje/pendiente.md (PC: ${idPc()})`);
    } else if (orden === 'marcar') { marcar(raiz); console.log('Chats marcados como aprendidos.'); }
    else if (orden === 'publicar') {
      const c = publicar(raiz, resto.join(' '));
      console.log(c.length ? `Subidos ${c.length} archivos:\n${c.join('\n')}` : 'Sin cambios propios; repo sincronizado.');
    } else {
      console.log('Uso: node herramientas/aprendizaje.mjs traer|recolectar [--todo]|publicar [mensaje]|marcar');
      process.exitCode = 1;
    }
  } catch (e) {
    console.error(e.message);
    process.exitCode = 1;
  }
}
