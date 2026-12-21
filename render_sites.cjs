// Rend chaque site dans un vrai navigateur (comme l'extension FindKeywords) et
// extrait une fiche compacte : titre, meta, H1/H2/H3, menu, debut du corps.
// Un contexte neuf par site : reutiliser une page provoque des
// « Execution context was destroyed » des qu'un site redirige.
const { chromium } = require('playwright');
const fs = require('fs');

const IN = 'crm/sourcing/A-RENDRE.json';
const OUT = 'crm/sourcing/render/FICHES.jsonl';
const UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36';
const CONC = 6;

const cibles = JSON.parse(fs.readFileSync(IN, 'utf8'));
const deja = new Set();
if (fs.existsSync(OUT)) {
  for (const l of fs.readFileSync(OUT, 'utf8').split('\n')) {
    if (!l.trim()) continue;
    try { const o = JSON.parse(l); if (o.fiche) deja.add(o.email); } catch (e) {}
  }
}
const reste = cibles.filter(c => !deja.has(c.email));
console.log(`${cibles.length} cibles, ${deja.size} deja lues, ${reste.length} a faire`);

const out = fs.createWriteStream(OUT, { flags: 'a' });
let i = 0, ok = 0, ko = 0;

const EXTRAIT = () => {
  const txt = (s, n) => Array.from(document.querySelectorAll(s))
    .map(e => (e.innerText || '').replace(/\s+/g, ' ').trim())
    .filter(x => x && x.length < 160).slice(0, n);
  const meta = n => {
    const e = document.querySelector(`meta[name="${n}"]`) || document.querySelector(`meta[property="og:${n}"]`);
    return e ? (e.content || '') : '';
  };
  return {
    titre: (document.title || '').slice(0, 150),
    meta: meta('description').slice(0, 300),
    h1: txt('h1', 3), h2: txt('h2', 10), h3: txt('h3', 10),
    nav: txt('nav a, header a', 18),
    corps: (document.body.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 900),
  };
};

async function lire(nav, dom) {
  for (const url of [`https://${dom}`, `https://www.${dom}`, `http://${dom}`]) {
    for (let essai = 0; essai < 2; essai++) {
      const ctx = await nav.newContext({ userAgent: UA, viewport: { width: 1280, height: 900 }, ignoreHTTPSErrors: true });
      const page = await ctx.newPage();
      try {
        await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 25000 });
        await page.waitForTimeout(3000);
        const d = await page.evaluate(EXTRAIT);
        await ctx.close();
        if (d && (d.corps || '').length > 60) return d;
        break; // page vide : inutile de reessayer la meme url
      } catch (e) {
        await ctx.close().catch(() => {});
        if (!/destroyed|Timeout/i.test(e.message)) break; // erreur reseau : url suivante
      }
    }
  }
  return null;
}

async function worker(nav) {
  while (true) {
    const n = i++; if (n >= reste.length) break;
    const c = reste[n];
    let d = null;
    try { d = await lire(nav, c.domaine); } catch (e) {}
    if (d) ok++; else ko++;
    out.write(JSON.stringify({ ...c, fiche: d }) + '\n');
    if ((ok + ko) % 25 === 0) console.log(`  ${ok + ko}/${reste.length}  lus=${ok} echecs=${ko}`);
  }
}

(async () => {
  const nav = await chromium.launch({ args: ['--no-sandbox'] });
  await Promise.all(Array.from({ length: CONC }, () => worker(nav)));
  await nav.close(); out.end();
  console.log(`fini : lus=${ok} echecs=${ko}`);
})();
