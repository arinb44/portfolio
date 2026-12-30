// The text boxes of the #stock-pipeline stop, for output/project-visuals/tools/contrast.py --boxes (same element order as
// its boxes.cjs, which can only measure a page's first card), and optional screenshots of the stop with its loop playing.
// Run from the project root, with `npm run build` and `npm run preview -- --port 4402` up:
//   node output/tide-table-art/scripts/tide_boxes.cjs http://localhost:4402/ <out json> [<shots dir>]
const { chromium } = require('playwright'), fs = require('fs');
const CARD = '#stock-pipeline .card ';
const SEL = [CARD + '.count', CARD + 'h3', CARD + '.line', CARD + '.meta', CARD + '.links a:nth-child(2)', CARD + '.links a:nth-child(3)', CARD + '.next',
             '.site h1', '.site .tagline', 'nav li:nth-child(1) a', 'nav li:nth-child(2) a', 'nav li:nth-child(3) a', 'nav li:nth-child(4) a'];
(async () => {
  const b = await chromium.launch({ channel: 'chromium' }), out = {}, [url, json, shots] = process.argv.slice(2);
  for (const [width, height] of [[1280, 800], [1440, 900], [1920, 1080]]) {
    const p = await b.newPage({ viewport: { width, height } });
    await p.goto(url); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500); await p.keyboard.press('Escape');
    await p.waitForSelector('html.revealed'); await p.waitForTimeout(1500);
    await p.evaluate(() => document.querySelector('#stock-pipeline').scrollIntoView({ behavior: 'instant' })); await p.waitForTimeout(1500);
    out[`${width}x${height}`] = await p.evaluate(s => s.map(q => { const r = document.querySelector(q)?.getBoundingClientRect(); return r?.width ? [Math.floor(r.left), Math.floor(r.top), Math.ceil(r.right), Math.ceil(r.bottom)] : null; }), SEL);
    if (shots) {
      await p.waitForFunction(() => { const l = document.querySelector('[data-loop="stock-pipeline"]'); return l.classList.contains('started') && l.querySelector('video').currentTime > 1; });
      await p.screenshot({ path: `${shots}/home-${width}.png` });
      console.log(await p.evaluate(() => { const v = document.querySelector('[data-loop="stock-pipeline"] video'); return `${v.currentSrc} ${v.paused ? 'paused' : 'playing'} ${v.currentTime.toFixed(1)} s`; }));
    }
    await p.close();
  }
  await b.close(); fs.writeFileSync(json, JSON.stringify(out)); console.log(JSON.stringify(out));
})();
