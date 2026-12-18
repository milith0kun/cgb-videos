import { test } from 'node:test';
import assert from 'node:assert/strict';
import { existsSync, readFileSync, readdirSync, rmSync, mkdirSync, writeFileSync } from 'node:fs';
import { randomUUID } from 'node:crypto';
import { spawnSync } from 'node:child_process';
import { dirname, join, resolve } from 'node:path';
import { resolverModo } from './modo.mjs';
import { detectarEntorno } from './entorno.mjs';
import { comprobarAdaptado, comprobarFlow } from './control.mjs';
import { aplicar, faltantesObligatorias } from './flow.mjs';
import { mkdtempSync } from 'node:fs';
import { cpSync } from 'node:fs';
import { tmpdir } from 'node:os';
const root = resolve(import.meta.dirname, '..');
function idea(...args) {
  return spawnSync(process.execPath, ['herramientas/idea.mjs', ...args], { cwd: root, encoding: 'utf8' });
}
function preparar(t, ...args) {
  const nombre = 'prueba-flujo-' + randomUUID();
  const result = idea(...args, '--nombre', nombre);
  assert.equal(result.status, 0, result.stderr);
  const folder = JSON.parse(result.stdout.trim()).proyecto;
  assert.equal(dirname(folder), resolve(root, 'videos'));
  assert.ok(folder.endsWith('-' + nombre));
  t.after(() => rmSync(folder, { recursive: true }));
  return { folder, brief: JSON.parse(readFileSync(resolve(folder, 'brief.json'))) };
}
test('idea prepara una promo explícita sin guion heredado y respeta marca y tipo', t => {
  const { folder, brief } = preparar(t, 'Explicar ventilación minera', '--marca', 'geomina', '--tipo', 'promo');
  assert.equal(brief.idea, 'Explicar ventilación minera');
  assert.equal(brief.marca, 'geomina');
  assert.equal(brief.estado, 'pendiente-guion');
  assert.equal(readFileSync(resolve(folder, 'guion/voz.txt'), 'utf8').trim(), '');
  assert.ok(existsSync(resolve(folder, 'assets/marca/logo-horizontal-blanco.png')));
  assert.equal(JSON.parse(readFileSync(resolve(folder, 'meta.json'))).plantilla, 'vertical-promo');
});
test('al omitir --tipo, explicar prepara los recursos del kit y no una promo', t => {
  const { folder, brief } = preparar(t, 'Explicar ventilación minera', '--marca', 'geomina');
  assert.equal(brief.tipo, 'explicativo');
  assert.equal(brief.skill, 'videos-explicativos-claude');
  assert.equal(readFileSync(resolve(folder, 'voz.txt'), 'utf8'), '');
  assert.ok(existsSync(resolve(folder, 'motor/explica.js')));
  assert.ok(existsSync(resolve(folder, 'assets/fonts/Montserrat-Variable.ttf')));
  assert.equal(existsSync(resolve(folder, 'index.html')), false);
});
test('la plantilla de CGB individual es distinta de la del ecosistema', t => {
  for (const [texto, plantilla] of [['Promo CGB Academy', 'vertical-promo'], ['Promo del ecosistema CGB', 'vertical-promo']]) {
    const { folder, brief } = preparar(t, texto);
    assert.equal(brief.plantilla, plantilla);
    assert.equal(JSON.parse(readFileSync(resolve(folder, 'meta.json'))).plantilla, plantilla);
  }
});
test('el modo automático reconoce intención, marca y encargo de Meta. Las opciones explícitas mandan', () => {
  assert.equal(resolverModo('¿Cómo funciona el motor?').tipo, 'explicativo');
  assert.equal(resolverModo('Reel de por qué se empañan los cristales').tipo, 'explicativo');
  assert.equal(resolverModo('Una historia con fotos por capas').tipo, 'collage');
  assert.equal(resolverModo('Anuncio de por qué elegir CIIP LATAM').tipo, 'promo');
  assert.equal(resolverModo('Presentar BIOMEDIC LEARNING con CGB Academy').marca, 'biomedic');
  assert.equal(resolverModo('Anuncio de Meta para CIIP').skillPrevia, 'campanas-meta');
  for (const idea of ['Video para la campaña de trading', 'Mejora el video de la campaña de business intelligence',
    'Edita estas grabaciones para la campaña de trading', 'Reel para la pauta de ciberseguridad', 'Anuncio para Instagram']) {
    assert.equal(resolverModo(idea).skillPrevia, 'campanas-meta', idea);
  }
  assert.equal(resolverModo('Edita estas grabaciones para la campaña de trading').skill, 'edicion-presentador');
  assert.equal(resolverModo('¿Cómo funciona el motor?').skillPrevia, undefined);
  assert.equal(resolverModo('Video educativo', { marca: 'CIIP LATAM' }).marca, 'ciip');
  assert.equal(resolverModo('Presentación de CIIP, GEOMINA y BIOMEDIC').plantilla, 'vertical-promo');
  const elegido = resolverModo('Promoción de GEOMINA', { modo: 'Explicativo', marca: 'CGB' });
  assert.equal(elegido.marca, 'cgb');
  assert.equal(elegido.tipo, 'explicativo');
});
test('nuevo avisa si recibe una opción de modo en vez de crear una promo', () => {
  const r = spawnSync(process.execPath, ['herramientas/nuevo-video.mjs', '--tipo', 'explicativo'], { cwd: root, encoding: 'utf8' });
  assert.notEqual(r.status, 0);
  assert.match(r.stderr, /npm run idea/);
});
test('la consulta de modo es de lectura y collage nunca crea una promo accidental', () => {
  const nombre = 'prueba-modo-' + randomUUID();
  const consulta = idea('Explica cómo funciona un reloj', '--solo-modo', '--modo', 'automático', '--nombre', nombre);
  assert.equal(consulta.status, 0, consulta.stderr);
  assert.equal(JSON.parse(consulta.stdout).tipo, 'explicativo');
  const collage = idea('Collage con cámara', '--nombre', nombre);
  assert.notEqual(collage.status, 0);
  assert.match(collage.stderr, /kits\/collage\/INTEGRACION.md/);
  assert.equal(readdirSync(resolve(root, 'videos')).some(d => d.endsWith(nombre)), false);
});
test('idea rechaza opciones incompletas y marcas desconocidas', () => {
  for (const args of [['Idea', '--marca'], ['Idea', '--marca', 'otra'], ['Idea', '--tipo', 'otro'], ['Idea', '--plantilla', 'otra']]) {
    const result = idea(...args);
    assert.notEqual(result.status, 0);
    assert.match(result.stderr, /Falta|desconocid|inválid/i);
  }
  assert.throws(() => resolverModo('Idea', { modo: 'auto', tipo: 'promo' }), /solo/);
  assert.throws(() => resolverModo('Promo CIIP', { plantilla: 'promo-premium' }), /ecosistema/);
  assert.throws(() => resolverModo('Explicar', { plantilla: 'vertical-promo' }), /plantilla/);
});
test('una grabación se reconoce como edición, no como promo con voz generada', () => {
  for (const texto of ['Edita estos 4 videos de una persona hablando', 'Anuncio con la grabación del presentador']) {
    assert.equal(resolverModo(texto).tipo, 'grabacion', texto);
  }
});

test('producir bloquea escenas que conservan el texto de ejemplo', t => {
  const folder = mkdtempSync(join(tmpdir(), 'cgb-adaptado-'));
  t.after(() => rmSync(folder, { recursive: true, force: true }));
  cpSync(join(root, 'plantillas/vertical-promo'), folder, { recursive: true });
  assert.throws(() => comprobarAdaptado(root, folder, { plantilla: 'vertical-promo' }), /gancho, marca, beneficios/);
});

test('una grabación con solo la plantilla montada no se exporta; con diseño propio sí', t => {
  const folder = mkdtempSync(join(tmpdir(), 'cgb-grabacion-'));
  t.after(() => rmSync(folder, { recursive: true, force: true }));
  cpSync(join(root, 'plantillas/grabacion'), folder, { recursive: true });
  const brief = { tipo: 'grabacion', plantilla: 'grabacion' };
  const ruta = join(folder, 'index.html');
  // Cambiar solo las duraciones (lo que hace npm run grabacion) no cuenta como diseño.
  writeFileSync(ruta, readFileSync(ruta, 'utf8').replaceAll('data-duration="7.5"', 'data-duration="18.9"'));
  assert.throws(() => comprobarAdaptado(root, folder, brief), /edicion-presentador/);
  writeFileSync(ruta, readFileSync(ruta, 'utf8').replace('</body>', '<div id="persona"></div></body>'));
  // Con diseño pasa este control y llega al siguiente (los subtítulos de la plantilla están vacíos).
  assert.throws(() => comprobarAdaptado(root, folder, brief), /subtítulos están vacíos/);
});

test('producir lee un brief.json guardado con BOM por un editor de Windows', () => {
  const folder = mkdtempSync(join(tmpdir(), 'cgb-bom-'));
  try {
    writeFileSync(join(folder, 'brief.json'), '\uFEFF' + JSON.stringify({ tipo: 'promo', estado: 'pendiente-guion' }));
    const r = spawnSync(process.execPath, ['herramientas/producir.mjs', folder], { cwd: root, encoding: 'utf8' });
    assert.match(r.stderr, /no está listo/);
  } finally { rmSync(folder, { recursive: true, force: true }); }
});

test('producir no renderiza una idea que todavía no fue adaptada', () => {
  const result = spawnSync(process.execPath, ['herramientas/producir.mjs', 'plantillas/vertical-promo'], { cwd: root, encoding: 'utf8' });
  assert.notEqual(result.status, 0);
  assert.match(result.stderr, /brief|listo/i);
});

test('flow convierte las tomas presentes en cortes y bloquea las obligatorias ausentes', t => {
  const folder = mkdtempSync(join(tmpdir(), 'cgb-flow-'));
  t.after(() => rmSync(folder, { recursive: true, force: true }));
  cpSync(join(root, 'plantillas/grabacion'), folder, { recursive: true });
  mkdirSync(join(folder, 'assets/flow'), { recursive: true });
  writeFileSync(join(folder, 'assets/flow/a.mp4'), '');
  writeFileSync(join(folder, 'flow.json'), JSON.stringify({ tomas: [
    { id: 'a', desde: 1, hasta: 2.5, palabra: 'uno', prompt: 'p', obligatoria: false },
    { id: 'b', desde: 4, hasta: 5, palabra: 'dos', prompt: 'p', obligatoria: true }] }));
  const tomas = aplicar(folder);
  assert.deepEqual(tomas.map(x => x.presente), [true, false]);
  const html = readFileSync(join(folder, 'index.html'), 'utf8');
  assert.ok(html.includes('id="flow-a"') && !html.includes('id="flow-b"'));
  assert.deepEqual(faltantesObligatorias(folder), ['b']);
  assert.throws(() => comprobarFlow(folder), /b/);
  assert.ok(readFileSync(join(folder, 'FLOW-PROMPTS.md'), 'utf8').includes('falta (obligatoria)'));
});

test('flow soporta imágenes generadas en Antigravity (assets/imagenes + <img>) y en otros agentes (Flow)', t => {
  const folder = mkdtempSync(join(tmpdir(), 'cgb-flow-img-'));
  t.after(() => rmSync(folder, { recursive: true, force: true }));
  cpSync(join(root, 'plantillas/grabacion'), folder, { recursive: true });
  mkdirSync(join(folder, 'assets/imagenes'), { recursive: true });
  writeFileSync(join(folder, 'assets/imagenes/fondo.png'), '');
  writeFileSync(join(folder, 'flow.json'), JSON.stringify({ tomas: [
    { id: 'fondo', tipo: 'imagen', desde: 0, hasta: 3, palabra: 'inicio', prompt: 'oficina oscura', obligatoria: true },
    { id: 'objeto', tipo: 'imagen', desde: 3, hasta: 5, palabra: 'detalle', prompt: 'laptop', obligatoria: false }] }));

  const envAgy = detectarEntorno({ env: { ANTIGRAVITY_AGENT: '1' } });
  const tomasAgy = aplicar(folder, { entorno: envAgy });
  assert.equal(tomasAgy[0].presente, true);
  assert.equal(tomasAgy[0].generador, 'antigravity');
  assert.equal(tomasAgy[0].archivo, 'assets/imagenes/fondo.png');
  assert.equal(tomasAgy[1].archivo, 'assets/imagenes/objeto.png');
  const html = readFileSync(join(folder, 'index.html'), 'utf8');
  assert.ok(html.includes('<img id="flow-fondo"'));
  assert.ok(readFileSync(join(folder, 'FLOW-PROMPTS.md'), 'utf8').includes('image-generator'));

  const envClaude = detectarEntorno({ env: { CLAUDECODE: '1' } });
  const tomasClaude = aplicar(folder, { entorno: envClaude });
  assert.equal(tomasClaude[1].generador, 'flow');
  assert.equal(tomasClaude[1].archivo, 'assets/flow/objeto.png');
});
