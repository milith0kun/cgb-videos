#!/usr/bin/env node
// Genera IMÁGENES en Google Flow (no gastan créditos) con la cuenta del usuario, una por chat nuevo.
//   npm run flow:imagenes -- <proyecto-flow-id> a.txt b.txt[:espera] ...
// Cada .txt empieza por el formato: «Genera una imagen cuadrada 1:1: …» o «Genera una imagen vertical 9:16: …».
// Nunca aprueba gastos: si Flow pidiera créditos (lo interpretó como video), se detiene y avisa (código 4).
// Espera a que termine cada generación antes de enviar la siguiente: si se envía mientras otra corre, Flow la ignora.
import { readFileSync } from 'node:fs';
import { conectar, urlProyecto } from './comun.mjs';

const [proyecto, ...items] = process.argv.slice(2);
if (!proyecto || !items.length) { console.error('Uso: npm run flow:imagenes -- <proyecto-flow-id> prompt.txt[:espera-max-s] ...'); process.exit(1); }
const { browser, page } = await conectar();
const texto = () => page.evaluate(() => document.body.innerText.replace(/\s+/g, ' '));

for (const it of items) {
  const [archivo, espera = '120'] = it.split(':');
  const prompt = readFileSync(archivo, 'utf8').trim();
  await page.goto(urlProyecto(proyecto), { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(6000);
  const caja = page.locator('[contenteditable="true"]:visible, [role="textbox"]:visible, textarea:visible').last();
  await caja.click({ force: true, timeout: 15000 });
  await page.keyboard.type(prompt, { delay: 2 }); await page.keyboard.press('Enter');
  let estado = 'sin confirmar (revisa la biblioteca)';
  for (let t = 0; t < Number(espera); t += 5) {
    await page.waitForTimeout(5000);
    const txt = await texto();
    if (/captcha|unusual traffic/i.test(txt)) { console.log('⚠ Flow pide verificación: resuélvela en el Chrome y repite.'); process.exit(3); }
    if (/costing \d+ credits\?/.test(txt)) { console.log(archivo, '→ Flow pide créditos: NO se aprobó. Reescribe el prompt como imagen.'); process.exit(4); }
    if (t >= 15 && !/Generating|Working|Designing/i.test(txt)) { estado = 'terminada'; break; }
  }
  console.log(archivo, '→', estado);
}
console.log('Descarga con: npm run flow:bajar-imagenes -- ' + proyecto + ' <carpeta> [cantidad]');
await browser.close();
