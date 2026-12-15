import { test } from 'node:test';
import assert from 'node:assert/strict';
import { existsSync, readdirSync, readFileSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { resolverModo } from './modo.mjs';

const root = resolve(import.meta.dirname, '..');
const ruta = (agente, nombre) => join(root, agente, 'skills', nombre, 'SKILL.md');
const leer = archivo => readFileSync(archivo, 'utf8').replaceAll('\r\n', '\n');
const listar = agente => readdirSync(join(root, agente, 'skills'), { withFileTypes: true })
  .filter(item => item.isDirectory()).map(item => item.name).sort();
const nombres = listar('.agents');

function enlaces(archivo) {
  return [...leer(archivo).matchAll(/\]\(([^)#]+)(?:#[^)]*)?\)/g)]
    .map(([, enlace]) => enlace)
    .filter(enlace => !enlace.includes('://'))
    .map(enlace => resolve(dirname(archivo), decodeURIComponent(enlace)));
}

test('Codex y Claude comparten nombres, descripciones y una guía por skill', () => {
  assert.deepEqual(listar('.claude'), nombres);
  const base = enlaces(join(root, 'AGENTS.md'));
  for (const nombre of nombres) {
    const guia = ruta('.agents', nombre);
    const comando = ruta('.claude', nombre);
    const cabecera = archivo => leer(archivo).split('\n---\n')[0];
    const campos = cabecera(guia).split('\n');
    assert.equal(campos[0], '---', nombre);
    assert.ok(campos.includes('name: ' + nombre), nombre);
    assert.ok(campos.some(c => c.startsWith('description: ') && c.slice(13).trim().length > 2), nombre);
    assert.equal(cabecera(comando), cabecera(guia), nombre);
    assert.ok(enlaces(comando).includes(guia), nombre);
    assert.ok(base.includes(guia), nombre);
  }
});

test('cada motor y la revisión previa de Meta tienen una skill disponible', () => {
  const planes = ['Reel', 'Explicar un proceso', 'Collage', 'Anuncio de Meta'].map(idea => resolverModo(idea));
  const necesarias = ['videos-cgb', 'aprendizaje-videos', 'hyperframes-cli', 'media-use',
    ...planes.map(plan => plan.skill), planes.at(-1).skillPrevia];
  for (const nombre of necesarias) assert.ok(nombres.includes(nombre), nombre);
});

test('las referencias del proyecto, de las plantillas y de los kits existen tras npm ci', () => {
  const guias = ['AGENTS.md', 'CLAUDE.md', 'plantillas/HYPERFRAMES.md'];
  for (const agente of ['.agents', '.claude']) {
    for (const nombre of nombres) guias.push(ruta(agente, nombre));
  }
  for (const plantilla of ['vertical-promo', 'promo-premium']) {
    for (const archivo of ['AGENTS.md', 'CLAUDE.md']) guias.push(join('plantillas', plantilla, archivo));
  }
  for (const guia of guias) {
    for (const destino of enlaces(resolve(root, guia))) {
      assert.ok(existsSync(destino), `En ${guia} falta ${destino}`);
    }
  }
});
