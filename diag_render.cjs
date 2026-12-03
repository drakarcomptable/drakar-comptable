// Diagnostic : pourquoi certains sites ne rendent rien.
const { chromium } = require('playwright');
const UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36';
(async () => {
  const b = await chromium.launch({ args: ['--no-sandbox'] });
  for (const d of process.argv.slice(2)) {
    const ctx = await b.newContext({ userAgent: UA, ignoreHTTPSErrors: true });
    const p = await ctx.newPage();
    try {
      const r = await p.goto('https://' + d, { waitUntil: 'domcontentloaded', timeout: 25000 });
      await p.waitForTimeout(2500);
      const len = await p.evaluate(() => (document.body.innerText || '').trim().length);
      console.log(d, '| status', r && r.status(), '| texte', len);
    } catch (e) {
      console.log(d, '| ERREUR', e.message.split('\n')[0].slice(0, 90));
    }
    await ctx.close();
  }
  await b.close();
})();
