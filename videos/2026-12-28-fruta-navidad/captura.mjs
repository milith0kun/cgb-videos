// Chrome dibuja cada fotograma. Uso: node captura.mjs [t1 t2 ...]  (sin tiempos: emite JPEG por stdout)
import {chromium} from 'playwright';
import {readFileSync, writeFileSync, existsSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import path from 'node:path';
const P = path.dirname(fileURLToPath(import.meta.url)), RAIZ = path.resolve(P, '../..');
const env = JSON.parse(readFileSync(path.join(P, 'assets/boca.json')));
const nav = await chromium.launch({channel: 'chrome', args: ['--use-angle=d3d11', '--ignore-gpu-blocklist']});
const pag = await nav.newPage({viewport: {width: 1080, height: 1920}});
pag.on('pageerror', e => console.error('ERROR', e.message));
await pag.route('http://local.test/**', r => {
  const u = r.request().url().split('local.test')[1];
  let f = path.join(P, u);
  if (u.startsWith('/node/')) f = [path.join(RAIZ, 'node_modules', u.slice(6)), path.join(RAIZ, 'videos/2026-12-22-ciip-bots-trading-taller-v2/3d/node_modules', u.slice(6))].find(existsSync);
  else if (u.startsWith('/fonts/')) f = path.join(RAIZ, 'videos/2026-12-28-ciip-1228-color-v2/assets/fonts', u.slice(7));
  else if (u === '/logo.png') f = path.join(RAIZ, 'marca/logos/ciip/ciip-horizontal-color.png');
  const tipo = {'.js': 'text/javascript', '.html': 'text/html', '.png': 'image/png', '.ttf': 'font/ttf'}[path.extname(f)];
  r.fulfill({path: f, contentType: tipo});
});
await pag.goto('http://local.test/escena.html');
await pag.waitForFunction('window.listo', null, {timeout: 60000});
const cdp = await pag.context().newCDPSession(pag);
const cuadro = async t => {
  await pag.evaluate(([t, b]) => window.dibuja(t, b), [t, env[Math.min(env.length - 1, Math.round(t * 30))]]);
  return Buffer.from((await cdp.send('Page.captureScreenshot', {format: 'jpeg', quality: 95})).data, 'base64');
};
const pruebas = process.argv.slice(2).map(Number);
if (pruebas.length) for (const [i, t] of pruebas.entries()) writeFileSync(path.join(P, `assets/prueba${i}.jpg`), await cuadro(t));
else for (let n = 0; n < env.length; n++) if (!process.stdout.write(await cuadro(n / 30))) await new Promise(ok => process.stdout.once('drain', ok));
await nav.close();
