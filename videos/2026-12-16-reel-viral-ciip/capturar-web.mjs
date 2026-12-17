import { chromium } from 'playwright';
const browser = await chromium.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: true });
try {
  for (const [k, url] of [['home','https://cgbacademy.com/'],['ciip','https://cgbacademy.com/ciip-latam'],['catalogo','https://cgbacademy.com/catalogo']]) {
    const page = await browser.newPage({ viewport: { width: 430, height: 932 }, deviceScaleFactor: 2.5, isMobile: true, hasTouch: true });
    try {
      await page.goto(url, { waitUntil: 'networkidle', timeout: 60000 });
      await page.waitForTimeout(2500);
      await page.evaluate(() => document.fonts.ready);
      await page.screenshot({ path: `assets/web/${k}-top.png` });
      await page.evaluate(async () => { for (let y=0;y<4000;y+=500){ window.scrollTo(0,y); await new Promise(r=>setTimeout(r,250)); } window.scrollTo(0,0); });
      await page.waitForTimeout(800);
      await page.screenshot({ path: `assets/web/${k}-full.png`, fullPage: true, clip: { x:0, y:0, width:430, height: 3200 } });
      console.log(k, 'ok', await page.title());
    } catch (e) { console.log(k, 'ERR', e.message.slice(0,120)); }
    await page.close();
  }
} finally { await browser.close(); }