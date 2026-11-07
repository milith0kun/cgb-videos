import { test } from 'node:test';
import assert from 'node:assert/strict';
import { mkdtempSync, writeFileSync, existsSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';
import { spawnSync } from 'node:child_process';

test('el kit crea realmente una hoja de capturas en Windows', () => {
  const folder = mkdtempSync(join(tmpdir(), 'cgb-kit-test-'));
  try {
    writeFileSync(join(folder, 'escena.html'), '<html><body style="background:#092a60;color:white">Diagnóstico<script>window.__dur=1;window.__listo=true;window.seek=()=>{};</script></body></html>');
    const r = spawnSync(process.execPath, ['kits/explicativos/scripts/render.mjs', folder, 'hoja', '2'], { cwd: resolve(import.meta.dirname, '..'), encoding: 'utf8' });
    assert.equal(r.status, 0, r.stderr);
    assert.ok(existsSync(join(folder, 'resultados/hoja.jpg')), 'El render declara éxito pero no guardó hoja.jpg');
  } finally { rmSync(folder, { recursive: true }); }
});
