#!/usr/bin/env node
// Genera clips o imágenes en Google Flow con la cuenta del usuario, aprobando cada gasto UNA vez (nunca «Always approve»).
//   npm run flow:generar -- <proyecto-flow-id | nuevo> prompt1.txt[:espera] prompt2.txt[:espera] ...
// «nuevo» crea el proyecto desde la portada (Quick Flows → Create Video) con el primer prompt e imprime su id.
// Cada prompt es un .txt; empieza con el formato, p. ej. «Genera un video horizontal 16:9 de 4 segundos: ...».
// Cobro observado: video 4 s = 12 créditos, 8 s = 24; imágenes gratis. Si Flow pide captcha, se detiene: lo resuelve el usuario.
import { readFileSync } from 'node:fs';
import { conectar, urlProyecto } from './comun.mjs';

const [proyectoArg, ...items] = process.argv.slice(2);
if (!proyectoArg || !items.length) { console.error('Uso: npm run flow:generar -- <proyecto|nuevo> prompt.txt[:espera] ...'); process.exit(1); }
const { browser, page } = await conectar();
let proyecto = proyectoArg;

async function aprobar(nombre) {
  for (let i = 0; i < 10; i++) {
    await page.waitForTimeout(7000);
    const txt = await page.evaluate(() => document.body.innerText.replace(/\s+/g, ' '));
    if (/captcha|unusual traffic/i.test(txt)) { console.log('⚠ Flow pide verificación: resuélvela en el Chrome y repite.'); process.exit(3); }
    const m = txt.match(/Generate \d+ (?:videos?|images?), costing \d+ credits\?/);
    if (m) { await page.getByRole('button', { name: /^check\s*Approve$|^Approve$/ }).first().click({ timeout: 10000 }); console.log(nombre, '→', m[0], '(aprobado)'); return; }
  }
  console.log(nombre, '→ no pidió aprobación (imagen gratuita o en curso). Revisa el chat del proyecto.');
}
async function escribir(texto) {
  const caja = page.locator('[contenteditable="true"]:visible, [role="textbox"]:visible, textarea:visible').last();
  await caja.click({ force: true, timeout: 15000 });
  await page.keyboard.type(texto, { delay: 2 });
}

for (const [i, it] of items.entries()) {
  const [archivo, espera = '20'] = it.split(':');
  const texto = readFileSync(archivo, 'utf8');
  if (i === 0 && proyecto === 'nuevo') {
    await page.goto('https://flow.google.com/', { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(4000);
    await page.getByText('Quick Flows', { exact: true }).first().click().catch(() => {});
    await page.getByText('Create Video').first().click({ timeout: 15000 }); await page.waitForTimeout(3000);
    await escribir(texto);
    await page.locator('button[aria-label="Start generation"]').click({ timeout: 10000 });
    await page.waitForTimeout(12000);
    proyecto = page.url().match(/project\/([\w-]+)/)?.[1];
    console.log('Proyecto de Flow creado:', proyecto);
  } else {
    await page.goto(urlProyecto(proyecto), { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(6000);
    await escribir(texto); await page.keyboard.press('Enter');
  }
  await aprobar(archivo);
  await page.waitForTimeout(Number(espera) * 1000);
}
console.log('Proyecto:', proyecto, '· descarga con: npm run flow:bajar -- ' + proyecto + ' <carpeta> "<título del chat>" ...');
await browser.close();
