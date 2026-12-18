import { test } from 'node:test';
import assert from 'node:assert/strict';
import { copyFileSync, existsSync, mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';
import { spawnSync } from 'node:child_process';

const root = resolve(import.meta.dirname, '..');
const producir = join(root, 'herramientas/producir.mjs');

function proyecto(t, tipo = 'explicativo') {
  const folder = mkdtempSync(join(tmpdir(), 'cgb-kit-test-'));
  t.after(() => rmSync(folder, { recursive: true }));
  writeFileSync(join(folder, 'brief.json'), JSON.stringify({ tipo, estado: 'listo' }));
  if (tipo === 'explicativo') {
    mkdirSync(join(folder, 'voz'));
    writeFileSync(join(folder, 'voz/voz.wav'), '');
    writeFileSync(join(folder, 'voz/timeline.json'), '[]');
    writeFileSync(join(folder, 'escena.html'), '<html><body style="background:#092a60;color:white">Diagnóstico<script>window.__dur=4;window.__listo=true;window.seek=t=>document.body.textContent=t;</script></body></html>');
  } else {
    mkdirSync(join(folder, 'assets'));
    writeFileSync(join(folder, 'assets/voz.mp3'), '');
    writeFileSync(join(folder, 'assets/transcript.json'), '[]');
    writeFileSync(join(folder, 'index.html'), '<div id="root" data-duration="25"></div>');
  }
  return folder;
}

function revisar(folder, script = producir) {
  return spawnSync(process.execPath, [script, folder, '--revisar'], { cwd: root, encoding: 'utf8' });
}

test('la revisión del explicativo genera una hoja de 18 capturas y las cinco del gancho', t => {
  const folder = proyecto(t);
  const r = revisar(folder);
  assert.equal(r.status, 0, r.stderr);
  for (const [archivo, medidas] of [['hoja.jpg', '1620x1440'], ['gancho.jpg', '2160x768']]) {
    const probe = spawnSync('ffprobe', ['-v', 'error', '-show_entries', 'stream=width,height', '-of', 'csv=p=0:s=x', join(folder, 'resultados', archivo)], { encoding: 'utf8' });
    assert.equal(probe.status, 0, probe.stderr);
    assert.equal(probe.stdout.trim(), medidas, archivo);
  }
  const informe = JSON.parse(readFileSync(join(folder, 'renders/produccion.json'), 'utf8'));
  assert.equal(informe.etapa, 'capturas-para-revisar');
  assert.equal(informe.archivo, null);
});

// Probar el contrato de los comandos sin modificar la instalación ni los kits.
function simularMotor(folder, ruta, codigo) {
  const script = join(folder, 'herramientas/producir.mjs');
  mkdirSync(join(folder, 'herramientas'));
  copyFileSync(producir, script);
  copyFileSync(join(root, 'herramientas/control.mjs'), join(folder, 'herramientas/control.mjs'));
  copyFileSync(join(root, 'herramientas/flow.mjs'), join(folder, 'herramientas/flow.mjs'));
  copyFileSync(join(root, 'herramientas/entorno.mjs'), join(folder, 'herramientas/entorno.mjs'));
  mkdirSync(resolve(folder, ruta, '..'), { recursive: true });
  writeFileSync(join(folder, ruta), codigo);
  return revisar(folder, script);
}

test('la revisión de una promo pide a HyperFrames 18 tiempos desde el inicio hasta el cierre', t => {
  const folder = proyecto(t, 'promo');
  const r = simularMotor(folder, 'node_modules/hyperframes/dist/cli.js', `
    if (process.argv[2] === 'snapshot' && process.argv[3] === '--at') console.log(process.argv[4]);
  `);
  assert.equal(r.status, 0, r.stderr);
  const tiempos = r.stdout.split(/\r?\n/)[0].split(',').map(Number);
  assert.equal(tiempos.length, 18);
  assert.equal(tiempos[0], 0);
  assert.equal(tiempos.at(-1), 24.9);
  assert.ok(tiempos.every((t, i) => i === 0 || t > tiempos[i - 1]));
});

for (const modo of ['hoja', 'gancho']) {
  test(`si el kit falla en silencio, no acepta ni borra ${modo}.jpg de una revisión anterior`, t => {
    const folder = proyecto(t);
    mkdirSync(join(folder, 'resultados'));
    const anterior = join(folder, 'resultados', `${modo}.jpg`);
    writeFileSync(anterior, 'anterior');
    const r = simularMotor(folder, 'kits/explicativos/scripts/render.mjs', `
      import { writeFileSync } from 'node:fs';
      import { join } from 'node:path';
      if (process.argv[3] === 'hoja' && '${modo}' === 'gancho') writeFileSync(join(process.argv[2], 'resultados/hoja.jpg'), 'nueva');
    `);
    assert.notEqual(r.status, 0);
    assert.ok(r.stderr.includes(`resultados/${modo}.jpg`), r.stderr);
    assert.equal(readFileSync(anterior, 'utf8'), 'anterior');
    assert.equal(existsSync(join(folder, 'renders/produccion.json')), false);
  });
}
