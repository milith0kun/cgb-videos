import { chromium } from 'playwright';
import { writeFileSync } from 'node:fs';
import { join } from 'node:path';
const browser = await chromium.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: true });
try {
  for (const [key, slug] of [
    ['ciip', 'ingenieria-de-datos-con-claude-ai-lb6e'],
    ['geomina', 'mineria-predictiva-40-machine-learning-automatizacion-y-digital-twins-2yfj'],
    ['biomedic', 'bioinformatica-inteligencia-artificial-ciencia-de-datos-y-analisis-de-datos-omicos-bolc']
  ]) {
    const page = await browser.newPage({ viewport: { width: 1440, height: 1100 }, deviceScaleFactor: 1 });
    const url = `https://cgbacademy.com/catalogo/cursos/${slug}`;
    await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
    await page.locator('h1').waitFor({ state: 'visible', timeout: 30000 });
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: join(import.meta.dirname, `web-${key}.png`) });
    const text = await page.locator('body').innerText();
    writeFileSync(join(import.meta.dirname, `web-${key}.txt`), `Fuente: ${url}\nConsulta: 2026-11-07\n\n${text}`);
    console.log(key, (await page.locator('h1').allTextContents()).join(' | '));
    await page.close();
  }
} finally { await browser.close(); }
