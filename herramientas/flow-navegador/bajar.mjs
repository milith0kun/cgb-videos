#!/usr/bin/env node
// Descarga clips de un proyecto de Flow abriendo el chat de cada uno (la descarga por menú falla a menudo).
//   npm run flow:bajar -- <proyecto-flow-id> <carpeta-salida> "Código Python" "Gráfico bursátil#1" ...
// Cada título es el comienzo del nombre del chat en la barra lateral; «#n» elige la n-ésima coincidencia (0 por defecto).
import { mkdirSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { conectar, urlProyecto } from './comun.mjs';

const [proyecto, salida, ...titulos] = process.argv.slice(2);
if (!proyecto || !salida || !titulos.length) { console.error('Uso: npm run flow:bajar -- <proyecto> <carpeta> "título" ...'); process.exit(1); }
mkdirSync(salida, { recursive: true });
const { browser, page } = await conectar();
for (const t of titulos) {
  const [titulo, n] = t.split('#');
  await page.goto(urlProyecto(proyecto), { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(5000);
  await page.locator('text=' + titulo).nth(Number(n || 0)).click({ timeout: 10000 }).catch(() => console.log(titulo, '→ chat no encontrado'));
  await page.waitForTimeout(5000);
  // El reproductor solo aparece al pulsar la miniatura del clip.
  const caja = await page.evaluate(() => { const ims = [...document.querySelectorAll('img')].filter(i => { const r = i.getBoundingClientRect(); return r.width > 200 && r.height > 200 && r.left > 600; /* 16:9 (≈448×252) y 9:16 (≈252×448) */ }); const r = ims.length ? ims[ims.length - 1].getBoundingClientRect() : null; return r && { x: r.left + r.width / 2, y: r.top + r.height / 2 }; });
  if (caja) { await page.mouse.click(caja.x, caja.y); await page.waitForTimeout(4000); }
  const srcs = await page.evaluate(() => [...document.querySelectorAll('video')].map(v => v.currentSrc || v.src).filter(Boolean));
  if (!srcs.length) { console.log(titulo, '→ sin video (¿aún generándose?)'); continue; }
  const r = await page.context().request.get(srcs[srcs.length - 1], { timeout: 120000 });
  const cuerpo = await r.body();
  if (!r.ok() || !/video|octet-stream/.test(r.headers()['content-type'] ?? '') || cuerpo.length < 10000) {
    console.log(titulo, `→ la descarga falló (HTTP ${r.status()}, ${r.headers()['content-type']}); no se guarda`); process.exitCode = 1; continue;
  }
  const base = titulo.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/\W+/g, '-').replace(/^-|-$/g, '').toLowerCase();
  const f = join(salida, base + (n ? `-${n}` : '') + '.mp4');
  writeFileSync(f, cuerpo);
  console.log(titulo, '→', f);
}
await browser.close();
