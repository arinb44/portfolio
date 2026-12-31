// Captures the real project images: screenshots of the live demos and of the diagrams in scripts/diagrams/.
// Usage: npm run capture -- <name> [<name> ...]   (no names: list them). Overwrites each output file.
import { chromium } from '@playwright/test';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

// name -> { src: a URL or a file in scripts/diagrams/, out, size: [w, h] in CSS px, scale: device pixel ratio,
//           ready: selector to wait for, wait: extra ms, prep: async (page) => optional clip rect }.
// Each entry's comment says where the image comes from.
const NFL = 'https://arinb44.github.io/NFLGamePredictorModel/'; // Streamlit run in the browser (stlite): 10-30 s to load
const NBA = 'https://machinelearningnba-p3cxa6nsk6hgcuclcwssdx.streamlit.app/~/+/';
const FC = 'https://arinb44.github.io/Falling-Constellations/'; // WebGL2: needs the real-GPU launch flags below
const openThisWeek = async (page) => {
  await page.locator('.st-key-h_this_week button').click(); // the formation's buttons carry an empty aria-label
  await page.locator('.fw-play svg').first().waitFor({ timeout: 60_000 });
  await page.waitForTimeout(2000);
};
// Streamlit's own header covers the top of the page, so stop 80 px short of it.
const belowHeader = async (page, target) => {
  await target.evaluate((h) => { h.scrollIntoView({ block: 'start' }); document.querySelector('[data-testid="stMain"]').scrollBy(0, -80); });
  await page.waitForTimeout(1500);
};
// A chart of the stock dashboard, from its heading down to the end of the drawing.
const stockChart = async (page, title) => {
  const head = page.getByText(title).first();
  await belowHeader(page, head);
  const a = await head.boundingBox();
  const charts = await page.locator('[data-testid="stVegaLiteChart"]').all();
  const boxes = (await Promise.all(charts.map((c) => c.boundingBox()))).filter((b) => b && b.y > a.y);
  const b = boxes.sort((p, q) => p.y - q.y)[0];
  return { x: b.x - 16, y: a.y - 12, width: b.width + 32, height: b.y + b.height - a.y + 20 };
};
const SHOTS = {
  // The live dashboard's This Week view (opened from the formation home screen): the game list beside the next game's panel.
  'nfl-hero': {
    src: NFL, out: 'src/assets/projects/nfl-predictor/varnish.png', size: [1280, 800], scale: 1.25, ready: '.st-key-h_this_week button', wait: 1000,
    prep: async (page) => {
      await openThisWeek(page);
      await page.evaluate(() => window.scrollTo(0, 0));
      await page.waitForTimeout(500);
    },
  },
  // The same view: the selected game's "How the prediction is built" play diagram, one route per factor from 50%.
  'nfl-waterfall': {
    src: NFL, out: 'src/assets/projects/nfl-predictor/paint-1.png', size: [1280, 900], scale: 2, ready: '.st-key-h_this_week button', wait: 1000,
    prep: async (page) => {
      await openThisWeek(page);
      const head = page.getByRole('heading', { name: 'How the prediction is built' });
      const play = page.locator('.fw-play svg').first();
      await head.evaluate((h) => h.scrollIntoView({ block: 'start' }));
      await page.waitForTimeout(1500);
      const [a, b] = [await head.boundingBox(), await play.boundingBox()];
      await page.mouse.move(0, 0); // keeps the factor table's hover toolbar hidden
      return { x: b.x - 24, y: a.y - 16, width: b.width + 48, height: b.y + b.height - a.y + 17 };
    },
  },
  // scripts/diagrams/nfl-predictor.html, from the repo README.
  'nfl-architecture': { src: 'nfl-predictor.html', out: 'src/assets/projects/nfl-predictor/underpainting.png', size: [1200, 800], wait: 500 },
  // The live MLB demo (Render free tier: wake it first, 30-60 s): the default matchup's prediction card.
  // #predict skips the batter's-box home page and opens Predictions.
  'mlb-hero': {
    src: 'https://mlb-game-predictor-sdt8.onrender.com/#predict', out: 'src/assets/projects/mlb-predictor/varnish.jpg', size: [1024, 640], scale: 1.5625,
    ready: '#predict-btn', wait: 1000,
    prep: async (page) => {
      await page.locator('#predict-btn').click();
      await page.locator('#matchup-card').waitFor({ timeout: 60_000 });
      await page.waitForTimeout(3000); // the card's calibrating animation
      await page.locator('#matchup-card').evaluate((r) => window.scrollTo(0, r.getBoundingClientRect().top + scrollY - 24));
      await page.waitForTimeout(500);
    },
  },
  // scripts/diagrams/mlb-predictor.html, from the repo README, config.yaml and render.yaml.
  'mlb-architecture': { src: 'mlb-predictor.html', out: 'src/assets/projects/mlb-predictor/underpainting.png', size: [1200, 800], wait: 500 },
  // The live NBA demo on Streamlit Community Cloud, without its wrapper (/~/+/). Wake it first if it has gone to sleep.
  // Home is now the half-court menu, so both NBA shots open the Predictions page.
  'nba-hero': { src: `${NBA}predictions`, out: 'src/assets/projects/nba-predictor/varnish.jpg', size: [1280, 800], scale: 1.25, ready: 'text=Daily slate', wait: 4000 },
  // The same demo: the "Any matchup" block (default teams), from its heading down to "Tale of the tape".
  'nba-matchup': {
    src: `${NBA}predictions`, out: 'src/assets/projects/nba-predictor/paint-1.jpg', size: [1280, 900], scale: 2, ready: 'text=Any matchup', wait: 4000,
    prep: async (page) => {
      const head = page.getByRole('heading', { name: 'Any matchup' });
      await head.evaluate((h) => h.scrollIntoView({ block: 'start' }));
      await page.waitForTimeout(1500);
      const [a, b] = [await head.boundingBox(), await page.getByRole('heading', { name: 'Tale of the tape' }).boundingBox()];
      return { x: a.x - 24, y: a.y - 4, width: a.width + 48, height: b.y - a.y - 12 }; // clear of the slate's buttons above
    },
  },
  // The live Falling Constellations page: one constellation summoned off-centre, then the sky left to draw in.
  'fc-hero': {
    src: FC, out: 'src/assets/projects/falling-constellations/varnish.jpg', size: [1280, 800], scale: 1.25, ready: '#gl', wait: 2000,
    prep: async (page) => { await page.mouse.click(330, 250); await page.waitForTimeout(9000); },
  },
  // The same page: a constellation summoned over the galaxy's core, close up.
  'fc-closeup': {
    src: FC, out: 'src/assets/projects/falling-constellations/paint-1.jpg', size: [1280, 800], scale: 2, ready: '#gl', wait: 2000,
    prep: async (page) => {
      await page.mouse.click(640, 380);
      await page.waitForTimeout(5000);
      return { x: 340, y: 180, width: 600, height: 400 };
    },
  },
  // The Canvas 2D prototype at Falling-Constellations commit 528f5d5. Serve that commit's files first:
  //   git archive 528f5d5 | tar -x -C <dir>;  python -m http.server 4417 --bind 127.0.0.1 --directory <dir>
  'fc-prototype': {
    src: 'http://127.0.0.1:4417/', out: 'src/assets/projects/falling-constellations/underdrawing-1.jpg', size: [1200, 800], ready: '#c', wait: 2000,
    prep: async (page) => { await page.mouse.click(420, 300); await page.waitForTimeout(8000); },
  },
  // scripts/diagrams/falling-constellations.html, from the repo's HANDOFF.md and src/.
  'fc-architecture': { src: 'falling-constellations.html', out: 'src/assets/projects/falling-constellations/underpainting.png', size: [1200, 800], wait: 500 },
  // scripts/diagrams/nightfall.html and nightfall-wendigo.html, from the Nightfall repo's GDScript files.
  'nightfall-architecture': { src: 'nightfall.html', out: 'src/assets/projects/nightfall/underpainting.png', size: [1200, 800], wait: 500 },
  'nightfall-wendigo': { src: 'nightfall-wendigo.html', out: 'src/assets/projects/nightfall/underdrawing-1.png', size: [1200, 800], wait: 500 },
  // The public page, https://tidetable.arinbarman.com/. Its bot check stops automated browsers, so serve the tide-table repo's demo/ folder first:
  //   python -m http.server 4418 --bind 127.0.0.1 --directory <tide-table>/demo
  'stock-hero': { src: 'http://127.0.0.1:4418/', out: 'src/assets/projects/stock-pipeline/varnish.jpg', size: [1280, 800], scale: 1.25, ready: 'text=Black Sea war', wait: 4000 },
  // The same page: how often the ranges held in 2026, the year kept aside.
  'stock-ranges': {
    src: 'http://127.0.0.1:4418/', out: 'src/assets/projects/stock-pipeline/paint-1.png', size: [1280, 900], scale: 2, ready: '#test-title', wait: 3000,
    prep: async (page) => {
      await page.locator('input[name="period"][value="after"]').check();
      const title = page.locator('#test-title');
      await title.evaluate((h) => window.scrollTo(0, h.getBoundingClientRect().top + scrollY - 120));
      await page.waitForTimeout(2000);
      const a = await title.boundingBox();
      return { x: 0, y: a.y - 48, width: 1280, height: 560 };
    },
  },
  // The Lead-lag tests page of the full dashboard. Start it in its own repo first: uv run streamlit run src/pipeline/dashboard/app.py --server.port 8502
  // Wikipedia page views against the next 5 trading days.
  'stock-tests': {
    src: 'http://localhost:8502/tests', out: 'src/assets/projects/stock-pipeline/underdrawing-1.png', size: [1280, 900], scale: 2, ready: 'text=The samples behind one test', wait: 3000,
    prep: async (page) => {
      await page.getByRole('combobox').first().click();
      await page.getByRole('option', { name: 'Wikipedia page views' }).click();
      await page.waitForTimeout(3000);
      return stockChart(page, 'Wikipedia page views: correlation');
    },
  },
  // scripts/diagrams/stock-pipeline.html, from the repo README and source.
  'stock-architecture': { src: 'stock-pipeline.html', out: 'src/assets/projects/stock-pipeline/underpainting.png', size: [1200, 800], wait: 500 },
  // scripts/diagrams/nba-predictor.html, from the repo README and workflows.
  'nba-architecture': { src: 'nba-predictor.html', out: 'src/assets/projects/nba-predictor/underpainting.png', size: [1200, 800], wait: 500 },
};

const names = process.argv.slice(2);
if (!names.length) {
  console.log(Object.keys(SHOTS).join('\n') || '(no shots yet)');
  process.exit(0);
}
for (const n of names) if (!SHOTS[n]) throw new Error(`Unknown shot: ${n}`);

// The real GPU, as in playwright.config.ts: some demos draw with WebGL2.
const browser = await chromium.launch({ channel: 'chromium', args: ['--use-angle=d3d11', '--ignore-gpu-blocklist'] });
try {
  for (const n of names) {
    const { src, out, size: [width, height], scale = 1, ready, wait = 0, prep, timeout = 90_000 } = SHOTS[n];
    const page = await browser.newPage({ viewport: { width, height }, deviceScaleFactor: scale });
    const url = /^https?:/.test(src) ? src : pathToFileURL(resolve('scripts/diagrams', src)).href;
    await page.goto(url, { waitUntil: 'load', timeout });
    if (ready) await page.locator(ready).first().waitFor({ timeout });
    await page.waitForTimeout(wait);
    const clip = prep ? await prep(page) : undefined;
    await page.screenshot({ path: resolve(out), clip, quality: out.endsWith('.jpg') ? 85 : undefined });
    await page.close();
    console.log(`${n} -> ${out}`);
  }
} finally {
  await browser.close();
}
