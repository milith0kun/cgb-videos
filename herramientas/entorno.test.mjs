import { test } from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { resolve } from 'node:path';
import { detectarEntorno } from './entorno.mjs';

const root = resolve(import.meta.dirname, '..');

test('detecta Antigravity por variables de entorno y habilita generación nativa de imágenes', () => {
  const res = detectarEntorno({ env: { ANTIGRAVITY_AGENT: '1' } });
  assert.equal(res.agente, 'antigravity');
  assert.equal(res.origen, 'auto');
  assert.equal(res.capacidades.imagenesNativas, true);
  assert.equal(res.recursos.imagenes, 'antigravity-image-generator');
  assert.equal(res.recursos.edicionImagenes, 'antigravity-image-generator');
  assert.equal(res.recursos.video, 'google-flow');
});

test('detecta Claude Code y Codex sin generación nativa de imágenes (usa Google Flow)', () => {
  const claude = detectarEntorno({ env: { CLAUDECODE: '1' } });
  assert.equal(claude.agente, 'claude');
  assert.equal(claude.capacidades.imagenesNativas, false);
  assert.equal(claude.recursos.imagenes, 'google-flow');

  const codex = detectarEntorno({ env: { CODEX_THREAD_ID: 'abc' } });
  assert.equal(codex.agente, 'codex');
  assert.equal(codex.capacidades.imagenesNativas, false);
  assert.equal(codex.recursos.imagenes, 'google-flow');
});

test('cuando no hay señales conocidas devuelve desconocido y permite override por env o flag', () => {
  const vacio = detectarEntorno({ env: {} });
  assert.equal(vacio.agente, 'desconocido');
  assert.equal(vacio.recursos.imagenes, 'google-flow');

  const porEnv = detectarEntorno({ env: { VIDEOSCGB_AGENTE: 'agy', CLAUDECODE: '1' } });
  assert.equal(porEnv.agente, 'antigravity');
  assert.equal(porEnv.origen, 'env');

  const porFlag = detectarEntorno({ env: { VIDEOSCGB_AGENTE: 'claude' }, agente: 'antigravity' });
  assert.equal(porFlag.agente, 'antigravity');
  assert.equal(porFlag.origen, 'flag');
});

test('la CLI entorno.mjs acepta --agente y rechaza valores inválidos', () => {
  const ok = spawnSync(process.execPath, ['herramientas/entorno.mjs', '--agente', 'antigravity'], { cwd: root, encoding: 'utf8' });
  assert.equal(ok.status, 0, ok.stderr);
  const data = JSON.parse(ok.stdout);
  assert.equal(data.agente, 'antigravity');
  assert.equal(data.recursos.imagenes, 'antigravity-image-generator');

  const bad = spawnSync(process.execPath, ['herramientas/entorno.mjs', '--agente', 'otro'], { cwd: root, encoding: 'utf8' });
  assert.notEqual(bad.status, 0);
  assert.match(bad.stderr, /desconocido/i);
});
