import { test } from 'node:test';
import assert from 'node:assert/strict';
import { existsSync, readFileSync, readdirSync, rmSync } from 'node:fs';
import { randomUUID } from 'node:crypto';
import { spawnSync } from 'node:child_process';
import { dirname, resolve } from 'node:path';
import { resolverModo } from './modo.mjs';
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
  for (const [texto, plantilla] of [['Promo CGB Academy', 'vertical-promo'], ['Promo del ecosistema CGB', 'promo-premium']]) {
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
  assert.equal(resolverModo('Video educativo', { marca: 'CIIP LATAM' }).marca, 'ciip');
  assert.equal(resolverModo('Presentación de CIIP, GEOMINA y BIOMEDIC').plantilla, 'promo-premium');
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
test('producir no renderiza una idea que todavía no fue adaptada', () => {
  const result = spawnSync(process.execPath, ['herramientas/producir.mjs', 'plantillas/vertical-promo'], { cwd: root, encoding: 'utf8' });
  assert.notEqual(result.status, 0);
  assert.match(result.stderr, /brief|listo/i);
});
