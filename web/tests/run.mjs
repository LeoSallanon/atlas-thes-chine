// Tests de bout en bout du site assemblé (web/dist) servi sous /atlas-thes-chine/ — bureau et mobile.
// Usage : npm run build && npm test   (écrit reports/web_tests.json et des captures dans reports/screenshots/)
import { chromium, devices } from 'playwright';
import { mkdirSync, writeFileSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { serve } from '../serve.mjs';

const here = dirname(fileURLToPath(import.meta.url));
const reports = join(here, '..', '..', 'reports');
const shots = join(reports, 'screenshots');
mkdirSync(shots, { recursive: true });
const srv = await serve(0);
const BASE = `http://127.0.0.1:${srv.address().port}/atlas-thes-chine/`;
const results = [];
const check = (name, ok, detail = '') => { results.push({ name, ok: !!ok, detail: String(detail) }); console.log(`${ok ? 'PASS' : 'FAIL'}  ${name}${detail ? '  — ' + detail : ''}`); };

const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });

async function run(label, ctxOpts) {
  const ctx = await browser.newContext({ ...ctxOpts, deviceScaleFactor: 1 });
  const page = await ctx.newPage();
  const errors = [], bad = [];
  page.on('pageerror', (e) => errors.push(e.message));
  page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
  page.on('response', (r) => { if (r.status() >= 400) bad.push(`${r.status()} ${r.url()}`); });
  await page.goto(BASE, { waitUntil: 'load' });
  await page.waitForFunction(() => document.documentElement.dataset.ready === '1', null, { timeout: 60000 });
  await page.waitForTimeout(1500);
  check(`${label} : chargement sans erreur JS`, errors.length === 0, errors.slice(0, 3).join(' | '));
  check(`${label} : aucune ressource en échec sous le chemin de base`, bad.length === 0, bad.slice(0, 3).join(' | '));
  check(`${label} : canvas de carte présent`, await page.locator('#map canvas').count() > 0);
  const nMk = await page.locator('.mk, .cluster').count();
  check(`${label} : marqueurs (lieux ou groupes) affichés`, nMk > 0, `${nMk} marqueurs`);
  const rows = await page.locator('#teatable tbody tr').count();
  check(`${label} : tableau accessible complet (51 lignes)`, rows === 51, `${rows} lignes`);
  await page.screenshot({ path: join(shots, `${label}-accueil.png`) });

  // recherche (insensible aux accents, pinyin, hanzi)
  await page.fill('#q', 'liu bao');
  await page.waitForTimeout(400);
  const r1 = await page.locator('#teatable tbody tr').count();
  check(`${label} : recherche « liu bao »`, r1 >= 1 && r1 < 51, `${r1} lignes`);
  await page.fill('#q', '普洱');
  await page.waitForTimeout(300);
  const r2 = await page.locator('#teatable tbody tr').count();
  check(`${label} : recherche en hanzi « 普洱 »`, r2 >= 1 && r2 < 51, `${r2} lignes`);
  await page.fill('#q', 'Anxi');
  await page.press('#q', 'Enter');
  await page.waitForSelector('#card:not([hidden])');
  const title = await page.textContent('#card h3');
  check(`${label} : Entrée ouvre la fiche du premier résultat`, /Tieguanyin|Anxi|Benshan|Huangjin/i.test(title || ''), title);
  check(`${label} : la fiche cite des sources`, (await page.locator('#card a[href^="http"]').count()) > 0);
  await page.screenshot({ path: join(shots, `${label}-fiche.png`) });
  await page.click('#reset');
  await page.waitForTimeout(300);

  // filtre famille
  await page.locator('#f-family input[value="vert"]').check();
  await page.waitForTimeout(500);
  const rv = await page.locator('#teatable tbody tr').count();
  check(`${label} : filtre famille « thés verts »`, rv > 0 && rv < 51, `${rv} lignes`);
  await page.click('#reset');

  // mode classe révisée
  await page.locator('input[name=mode][value=rev]').check();
  await page.waitForTimeout(600);
  const na = await page.locator('.badge.na').count();
  check(`${label} : mode « classe révisée » (badges non établis grisés)`, na > 0, `${na} badges grisés`);
  await page.locator('input[name=mode][value=orig]').check();

  // couches
  await page.locator('details:has(#layers) summary').click();
  await page.locator('#layers input[value=koppen]').check();
  await page.waitForTimeout(500);
  const vis = await page.evaluate(() => window.__map ? window.__map.getLayoutProperty('koppen', 'visibility') : document.querySelector('#kg-legend').hidden === false ? 'visible' : 'none');
  check(`${label} : couche Köppen activable`, vis === 'visible', vis);
  await page.screenshot({ path: join(shots, `${label}-koppen.png`) });

  // téléchargement PDF
  const pdf = await page.request.get(BASE + 'atlas-thes-chine-A3.pdf');
  check(`${label} : PDF téléchargeable (200, application/pdf)`, pdf.ok() && /pdf/.test(pdf.headers()['content-type']), `${pdf.status()} ${(await pdf.body()).length} octets`);

  // clavier : lien d'évitement puis champ de recherche atteignables
  await page.goto(BASE, { waitUntil: 'load' });
  await page.waitForFunction(() => document.documentElement.dataset.ready === '1');
  await page.waitForTimeout(1500);
  await page.keyboard.press('Tab');
  const first = await page.evaluate(() => document.activeElement?.className + ':' + document.activeElement?.textContent?.trim().slice(0, 30));
  check(`${label} : premier Tab = lien d'évitement`, /skip/.test(first), first);
  let reached = false;
  for (let i = 0; i < 25 && !reached; i++) { await page.keyboard.press('Tab'); reached = await page.evaluate(() => document.activeElement?.id === 'q'); }
  check(`${label} : champ de recherche atteignable au clavier`, reached);
  const badge = page.locator('.mk button').first();
  if (await badge.count()) {
    await badge.focus(); await page.keyboard.press('Enter');
    await page.waitForSelector('#card:not([hidden])', { timeout: 5000 }).catch(() => {});
    check(`${label} : badge activable au clavier (Entrée)`, !(await page.locator('#card').getAttribute('hidden') !== null));
  } else {
    const cl = page.locator('.cluster').first();
    check(`${label} : groupes de marqueurs focalisables`, (await cl.count()) > 0 && (await cl.evaluate((e) => e.tagName)) === 'BUTTON');
  }
  // noms accessibles
  const unnamed = await page.evaluate(() => [...document.querySelectorAll('button, a, input')].filter((e) => {
    if (e.type === 'hidden' || e.closest('[hidden]')) return false;
    const n = e.getAttribute('aria-label') || e.textContent.trim() || (e.labels && e.labels[0]?.textContent.trim()) || e.title;
    return !n;
  }).map((e) => e.outerHTML.slice(0, 80)));
  check(`${label} : tous les contrôles ont un nom accessible`, unnamed.length === 0, unnamed.slice(0, 3).join(' | '));
  const hscroll = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
  check(`${label} : pas de défilement horizontal de la page`, hscroll <= 1, `${hscroll}px`);
  // fiche via paramètre d'URL et zoom avant
  await page.goto(BASE + '?the=T51', { waitUntil: 'load' });
  await page.waitForSelector('#card:not([hidden])', { timeout: 30000 }).catch(() => {});
  const t51 = await page.textContent('#card h3').catch(() => '');
  check(`${label} : lien direct ?the=T51`, /Liu Bao/i.test(t51 || ''), t51);
  await page.waitForTimeout(2500);
  await page.screenshot({ path: join(shots, `${label}-zoom-liubao.png`) });
  await ctx.close();
}

await run('bureau', { viewport: { width: 1440, height: 900 } });
// dégradation sans WebGL : tableau, recherche, fiche et PDF restent accessibles
{
  const b2 = await chromium.launch({ args: ['--disable-webgl', '--disable-webgl2', '--disable-3d-apis', '--disable-gpu'] });
  const pg = await b2.newPage({ viewport: { width: 1280, height: 800 } });
  const errs = []; pg.on('pageerror', (e) => errs.push(e.message));
  await pg.goto(BASE, { waitUntil: 'load' });
  await pg.waitForFunction(() => document.documentElement.dataset.ready === '1', null, { timeout: 30000 }).catch(() => {});
  const rows = await pg.locator('#teatable tbody tr').count();
  const msg = await pg.locator('.nomap').count();
  check('sans WebGL : message de repli et tableau complet', rows === 51 && msg === 1, `${rows} lignes, repli=${msg}, erreurs=${errs.length}`);
  await pg.fill('#q', 'Longjing'); await pg.press('#q', 'Enter');
  check('sans WebGL : fiche consultable', /Longjing/.test(await pg.textContent('#card h3').catch(() => '')));
  await pg.screenshot({ path: join(shots, 'sans-webgl.png') });
  await b2.close();
}
await run('mobile', { ...devices['Pixel 7'] });
await browser.close();
srv.close();
const failed = results.filter((r) => !r.ok).length;
writeFileSync(join(reports, 'web_tests.json'), JSON.stringify({ date: new Date().toISOString(), base: '/atlas-thes-chine/', passed: results.length - failed, failed, results }, null, 1));
console.log(`\n${results.length - failed}/${results.length} réussis`);
process.exit(failed ? 1 : 0);
