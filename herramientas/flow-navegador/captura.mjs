#!/usr/bin/env node
// Captura lo que muestra el Chrome de Flow (para revisar la biblioteca o un chat).  npm run flow:captura -- salida.png [texto a pulsar]
import { conectar, captura } from './comun.mjs';
const [archivo, clic] = process.argv.slice(2);
const { browser, page } = await conectar();
if (clic) { await page.getByText(clic, { exact: true }).first().click({ timeout: 10000 }).catch(() => {}); await page.waitForTimeout(4000); }
try { await captura(page, archivo || 'flow.png'); console.log(page.url()); }
catch (e) { console.error(e.message); process.exitCode = 1; }
finally { await browser.close(); }
