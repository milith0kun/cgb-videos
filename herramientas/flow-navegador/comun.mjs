// Conexión al Chrome de depuración (puerto 9222) donde está abierta la sesión de Google Flow del usuario.
// Usa el Playwright instalado con el servidor google-flow (repos/flow-candidatos/gflow-mitanshp5).
import { pathToFileURL } from 'node:url';
import { join, resolve } from 'node:path';
import { writeFileSync } from 'node:fs';
export const RAIZ = resolve(import.meta.dirname, '..', '..');
export const REPO_FLOW = join(RAIZ, 'repos/flow-candidatos/gflow-mitanshp5');
export async function conectar() {
  const { chromium } = await import(pathToFileURL(join(REPO_FLOW, 'node_modules/playwright/index.mjs')).href);
  const browser = await chromium.connectOverCDP('http://127.0.0.1:9222');
  const ctx = browser.contexts()[0];
  const page = ctx.pages().find(p => p.url().includes('flow.google.com')) ?? ctx.pages()[0];
  return { browser, page };
}
// page.screenshot se cuelga en Flow: captura por CDP directo. Si la pestaña no está al frente (ventana tapada
// o en segundo plano) Chrome no pinta y la captura espera para siempre: se trae al frente y se pone un límite.
export async function captura(page, archivo, limite = 20000) {
  const cdp = await page.context().newCDPSession(page);
  await cdp.send('Page.bringToFront');
  let reloj;
  const { data } = await Promise.race([
    cdp.send('Page.captureScreenshot', { format: 'png' }),
    new Promise((_, no) => { reloj = setTimeout(() => no(Error('Chrome no pintó la pestaña de Flow: restaura su ventana (no minimizada) y repite.')), limite); }),
  ]).finally(() => clearTimeout(reloj));
  writeFileSync(archivo, Buffer.from(data, 'base64'));
}
export const urlProyecto = id => `https://flow.google.com/project/${id}`;
