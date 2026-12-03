// Uso: node render.js URL SAIDA.png [largura altura]
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const [url, saida, w, h] = process.argv.slice(2);
  const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const page = await browser.newPage({ viewport: { width: +(w || 1280), height: +(h || 720) }, deviceScaleFactor: 1 });
  page.on('console', m => console.log('[pagina]', m.text()));
  page.on('pageerror', e => console.log('[erro]', e.message));
  await page.goto(url);
  await page.waitForFunction(() => window.__pronto === true, null, { timeout: 600000 });
  const info = await page.evaluate(() => window.__info);
  console.log(JSON.stringify(info));
  const dataUrl = await page.evaluate(() => document.querySelector('canvas').toDataURL('image/png'));
  fs.writeFileSync(saida, Buffer.from(dataUrl.split(',')[1], 'base64'));
  await browser.close();
})();
