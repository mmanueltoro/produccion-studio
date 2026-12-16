// Renderiza cuadros del reel con Chromium sin interfaz.
// Uso: node render.js <dir_salida> <t0> <t1> <fps|"t1,t2,..."> [shard i/n]
const { chromium } = require('playwright');
const path = require('path'); const fs = require('fs');
(async () => {
  const [outDir, a0, a1, a2, shard] = process.argv.slice(2);
  fs.mkdirSync(outDir, { recursive: true });
  let times = [];
  if (a2 && a2.includes(',')) times = a2.split(',').map(Number);
  else { const fps = Number(a2 || 30); const n0 = Math.round(Number(a0) * fps), n1 = Math.round(Number(a1) * fps); for (let n = n0; n < n1; n++) times.push(n / fps); }
  const [si, sn] = (shard || '0/1').split('/').map(Number);
  const browser = await chromium.launch({ args: ['--no-sandbox', '--disable-gpu', '--use-gl=swiftshader'] });
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.resolve(__dirname, 'index.html'));
  await page.evaluate(() => window.ready);
  await page.waitForTimeout(300);
  const t0 = Date.now(); let k = 0;
  for (let i = 0; i < times.length; i++) {
    if (i % sn !== si) continue;
    const t = times[i]; const name = a2 && a2.includes(',') ? `t_${t.toFixed(2)}.jpg` : `f${String(i + 1).padStart(5, '0')}.jpg`;
    const fp = path.join(outDir, name); if (fs.existsSync(fp)) continue;
    await page.evaluate(tt => window.seek(tt), t);
    await page.evaluate(() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))));
    await page.screenshot({ path: fp, type: 'jpeg', quality: 94 });
    k++; if (k % 50 === 0) console.log(`${k} cuadros · ${((Date.now() - t0) / 1000 / k).toFixed(2)} s/cuadro`);
  }
  await browser.close(); console.log('listo', k, 'cuadros en', ((Date.now() - t0) / 1000).toFixed(0), 's');
})();
