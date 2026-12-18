#!/usr/bin/env node
// Descarga a tamaño original las imágenes más recientes de un proyecto de Flow y arma una hoja para elegir.
//   npm run flow:bajar-imagenes -- <proyecto-flow-id> <carpeta> [cantidad=28]
// Lee la cuadrícula «All media» (de la más nueva a la más antigua) y pide cada archivo con «=s0» (original,
// 2048 px en 1:1). Guarda img-00…, y hoja.jpg con el número de cada una. Las imágenes no gastan créditos.
import { mkdirSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { execFileSync } from 'node:child_process';
import { conectar, urlProyecto, RAIZ } from './comun.mjs';

const [proyecto, salida, cantidad = '28'] = process.argv.slice(2);
if (!proyecto || !salida) { console.error('Uso: npm run flow:bajar-imagenes -- <proyecto-flow-id> <carpeta> [cantidad]'); process.exit(1); }
mkdirSync(salida, { recursive: true });
const { browser, page } = await conectar();
await page.goto(urlProyecto(proyecto), { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(8000);

// La cuadrícula es virtual: se recorre con la rueda y se recogen las miniaturas en orden de aparición.
const vistas = new Map();
for (let paso = 0; paso < 20 && vistas.size < Number(cantidad); paso++) {
  const lote = await page.evaluate(() => [...document.querySelectorAll('img')]
    .filter(i => i.getBoundingClientRect().width > 150 && i.alt.includes("user's image"))
    .map(i => ({ s: i.currentSrc || i.src, y: i.getBoundingClientRect().top + window.scrollY, x: i.getBoundingClientRect().left })));
  for (const o of lote.sort((a, b) => a.y - b.y || a.x - b.x)) { const k = o.s.split('=')[0]; if (!vistas.has(k)) vistas.set(k, o); }
  await page.mouse.move(1000, 500); await page.mouse.wheel(0, 500); await page.waitForTimeout(1500);
}
const lista = [...vistas.values()].sort((a, b) => a.y - b.y || a.x - b.x).slice(0, Number(cantidad));
for (const [k, o] of lista.entries()) {
  const r = await page.context().request.get(o.s.split('=')[0] + '=s0', { timeout: 60000 });
  const t = r.headers()['content-type'] || '';
  if (!r.ok() || !t.startsWith('image/')) { console.log(k, `→ falló (HTTP ${r.status()})`); continue; }
  writeFileSync(join(salida, `img-${String(k).padStart(2, '0')}.${t.includes('png') ? 'png' : t.includes('webp') ? 'webp' : 'jpg'}`), await r.body());
}
await browser.close();
console.log(`${lista.length} imágenes en ${salida}`);
const py = join(RAIZ, '.venv', 'Scripts', 'python');
execFileSync(py, ['-I', '-c', `
import glob, sys
from PIL import Image, ImageDraw
fs = sorted(glob.glob(sys.argv[1] + '/img-*'))
W, C = 220, 7
s = Image.new('RGB', (W * C, W * ((len(fs) + C - 1) // C)), 'gray')
for k, f in enumerate(fs):
    im = Image.open(f).convert('RGB'); im.thumbnail((W, W)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 30, 18), fill='black'); d.text((4, 3), str(k), fill='yellow')
    s.paste(im, ((k % C) * W, (k // C) * W))
s.save(sys.argv[1] + '/hoja.jpg', quality=88)
print('Hoja para elegir:', sys.argv[1] + '/hoja.jpg')
`, salida], { stdio: 'inherit' });
