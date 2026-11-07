import { test } from 'node:test';
import assert from 'node:assert/strict';
import { existsSync, readFileSync, rmSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import { resolve } from 'node:path';
const root = resolve(import.meta.dirname, '..');
test('idea prepara prompt independiente, marca correcta y sin guion heredado', () => {
  const result = spawnSync(process.execPath, ['herramientas/idea.mjs', 'Explicar ventilación minera', '--nombre', 'prueba-flujo-automatizada', '--marca', 'geomina'], { cwd: root, encoding: 'utf8' });
  assert.equal(result.status, 0, result.stderr);
  const folder = JSON.parse(result.stdout.trim()).proyecto;
  assert.ok(folder.startsWith(resolve(root, 'videos') + '/'.replace('/', process.platform === 'win32' ? '\\' : '/')));
  try {
    const brief = JSON.parse(readFileSync(resolve(folder, 'brief.json')));
    assert.equal(brief.idea, 'Explicar ventilación minera');
    assert.equal(brief.marca, 'geomina');
    assert.equal(brief.estado, 'pendiente-guion');
    assert.equal(readFileSync(resolve(folder, 'guion/voz.txt'), 'utf8').trim(), '');
    assert.ok(existsSync(resolve(folder, 'assets/marca/logo-horizontal-blanco.png')));
    assert.equal(JSON.parse(readFileSync(resolve(folder, 'meta.json'))).plantilla, 'vertical-promo');
  } finally { rmSync(folder, { recursive: true }); }
});
test('idea rechaza opciones incompletas y marcas desconocidas', () => {
  for (const args of [['Idea', '--marca'], ['Idea', '--marca', 'otra'], ['Idea', '--tipo', 'otro']]) {
    const result = spawnSync(process.execPath, ['herramientas/idea.mjs', ...args], { cwd: root, encoding: 'utf8' });
    assert.notEqual(result.status, 0);
    assert.match(result.stderr, /Falta|desconocid|inválid/i);
  }
});
test('producir no renderiza una idea que todavía no fue adaptada', () => {
  const result = spawnSync(process.execPath, ['herramientas/producir.mjs', 'plantillas/vertical-promo'], { cwd: root, encoding: 'utf8' });
  assert.notEqual(result.status, 0);
  assert.match(result.stderr, /brief|listo/i);
});
