// Renderiza los íconos 3D a hojas de 48 cuadros (assets/i3d/<nombre>.webp) con Three.js local.
import {createServer} from 'node:http';
import {readFileSync, writeFileSync, mkdirSync} from 'node:fs';
import {chromium} from 'playwright';

const THREE = '../../2026-12-22-ciip-bots-trading-taller-v2/3d/node_modules/three';
const aqui = new URL('.', import.meta.url);
const srv = createServer((q, res) => {
  const u = decodeURIComponent(q.url.split('?')[0]);
  const f = u.startsWith('/three/') ? new URL(THREE + u.slice(6), aqui) : new URL('..' + u, aqui);
  let datos;
  try { datos = readFileSync(f); } catch { res.writeHead(404); return res.end(); }
  res.writeHead(200, {'content-type': u.endsWith('.js') ? 'text/javascript' : u.endsWith('.html') ? 'text/html' : u.endsWith('.svg') ? 'image/svg+xml' : 'image/png'});
  res.end(datos);
}).listen(0);
const base = `http://127.0.0.1:${srv.address().port}`;
const nav = await chromium.launch({channel: 'chrome', args: ['--use-angle=d3d11', '--ignore-gpu-blocklist']});
const pag = await nav.newPage();
pag.on('pageerror', e => console.log('ERROR', e.message));
await pag.goto(`${base}/icons3d/escena.html`);
await pag.waitForFunction('window.listo', null, {timeout: 60000});
mkdirSync(new URL('../assets/i3d/', aqui), {recursive: true});
const logos = {jk: {src: '/assets/logos/jksimblast.png'}, de: {src: '/assets/logos/deswik.png'}, sh: {src: '/assets/logos/shotplus.png'},
  pb: {src: '/assets/logos/powerbi.png'}, py: {src: '/assets/logos/python.svg', texto: 'Python'}};
const lista = [...(await pag.evaluate('window.NOMBRES')).map(n => [n, null]), ...Object.entries(logos)];
for (const [n, f] of lista) {
  const url = await pag.evaluate(([a, b]) => window.atlas(a, b), [n, f]);
  writeFileSync(new URL(`../assets/i3d/${n}.webp`, aqui), Buffer.from(url.split(',')[1], 'base64'));
  console.log(n);
}
await nav.close(); srv.close();
