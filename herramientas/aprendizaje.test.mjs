import { test } from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { appendFileSync, mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { marcar, publicar, recolectar, tachar, tieneSecretos } from './aprendizaje.mjs';

const clave = 'sk_' + 'a1b2c3d4'.repeat(5);
const linea = (role, content, cwd) => JSON.stringify({ type: role, cwd, timestamp: '2026-01-02T00:00:00Z', message: { role, content } }) + '\n';
const temporal = t => {
  const d = mkdtempSync(join(tmpdir(), 'apr-'));
  t.after(() => rmSync(d, { recursive: true, force: true }));
  return d;
};

test('las claves se tachan', () => {
  assert.equal(tieneSecretos(tachar(`ELEVENLABS_API_KEY=${clave}`)), false);
  assert.equal(tieneSecretos('texto normal sobre voz y música'), false);
});

test('recolecta solo chats de este repo y solo lo nuevo', t => {
  const d = temporal(t), casa = join(d, 'casa'), raiz = join(d, 'repo');
  const chats = join(casa, '.claude', 'projects', 'x');
  mkdirSync(chats, { recursive: true });
  writeFileSync(join(chats, 'a.jsonl'), linea('user', `baja la música ${clave}`, raiz) + linea('assistant', 'Hecho', raiz) + linea('user', 'Tool loaded.', raiz));
  writeFileSync(join(chats, 'b.jsonl'), linea('user', 'chat de otro proyecto', join(d, 'otro')));
  assert.deepEqual(recolectar(raiz, { casa }), { chats: 1, mensajes: 1 });
  const pendiente = readFileSync(join(raiz, '.aprendizaje', 'pendiente.md'), 'utf8');
  assert.ok(pendiente.includes('baja la música [CLAVE]') && pendiente.includes('informe: Hecho'));
  assert.ok(!pendiente.includes('otro proyecto'));
  marcar(raiz);
  assert.equal(recolectar(raiz, { casa }).chats, 0);
  appendFileSync(join(chats, 'a.jsonl'), linea('user', 'ahora sube el logo', raiz));
  assert.deepEqual(recolectar(raiz, { casa }), { chats: 1, mensajes: 1 });
});

test('dos PCs aportan y ninguna pisa a la otra; las claves no se suben', t => {
  const d = temporal(t), origen = join(d, 'origen.git');
  const git = (cwd, ...a) => execFileSync('git', a, { cwd, stdio: 'pipe' }).toString();
  git(d, 'init', '--bare', '-b', 'main', origen);
  const clonar = nombre => {
    const c = join(d, nombre);
    git(d, 'clone', origen, c);
    git(c, 'config', 'user.name', nombre);
    git(c, 'config', 'user.email', nombre + '@example.invalid');
    git(c, 'config', 'core.autocrlf', 'false');
    return c;
  };
  const a = clonar('a');
  mkdirSync(join(a, 'marca'));
  writeFileSync(join(a, 'marca', 'aprendizajes.md'), '# Memoria\n- base\n');
  writeFileSync(join(a, '.gitattributes'), 'marca/aprendizajes.md merge=union\n');
  git(a, 'add', '.');
  git(a, 'commit', '-m', 'base');
  git(a, 'push', '-u', 'origin', 'main');
  const b = clonar('b');
  appendFileSync(join(a, 'marca', 'aprendizajes.md'), '- de A\n');
  publicar(a, 'a');
  appendFileSync(join(b, 'marca', 'aprendizajes.md'), '- de B\n');
  publicar(b, 'b');
  publicar(a, 'a otra vez');
  const final = readFileSync(join(a, 'marca', 'aprendizajes.md'), 'utf8');
  assert.ok(final.includes('- de A') && final.includes('- de B'));
  writeFileSync(join(b, 'marca', 'nota.md'), `token ${clave}\n`);
  assert.throws(() => publicar(b, 'x'), /clave/);
});
