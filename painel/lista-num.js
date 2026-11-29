const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ args: ['--no-sandbox'] });
  const p = await b.newPage();
  await p.goto('file://' + __dirname + '/programacao-segunda-30-11.html', { waitUntil:'networkidle', timeout:60000 });
  const out = await p.evaluate(() => {
    const r = [];
    document.querySelectorAll('.sheet')[0].querySelectorAll('.frente').forEach(c => {
      const quem = c.querySelector('.quem').textContent.trim();
      const onde = c.querySelector('.onde').textContent.trim();
      c.querySelectorAll('li').forEach(li => {
        const n = li.querySelector('.tn').textContent.trim();
        const t = li.querySelector('span:last-child').textContent.trim();
        r.push({ n, quem, onde, t });
      });
    });
    return r;
  });
  let ultimo = '';
  out.forEach(x => {
    if (x.quem !== ultimo) { console.log('\n── ' + x.quem + '  ·  ' + x.onde); ultimo = x.quem; }
    console.log('  ' + String(x.n).padStart(2) + '. ' + x.t);
  });
  console.log('\nTOTAL: ' + out.length + ' tarefas');
  await b.close();
})();
