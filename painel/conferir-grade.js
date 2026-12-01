const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ args: ['--no-sandbox'] });
  const p = await b.newPage();
  await p.goto('file://' + __dirname + '/programacao-semana-01-04-12.html', { waitUntil:'networkidle', timeout:60000 });
  const out = await p.evaluate(() => {
    const res = [];
    document.querySelectorAll('table.grade').forEach(tb => {
      tb.querySelectorAll('tbody tr').forEach(tr => {
        const nome = tr.querySelector('td.pes .nm')?.textContent.trim();
        const cels = [...tr.querySelectorAll('td:not(.pes)')].map(td => ({
          span: td.colSpan,
          txt: td.innerText.replace(/\s+/g,' ').trim().slice(0,120)
        }));
        res.push({ nome, cels });
      });
    });
    return res;
  });
  const dias = ['TER','QUA','QUI','SEX'];
  out.forEach(r => {
    console.log('\n■ ' + r.nome);
    let i = 0;
    r.cels.forEach(c => {
      const faixa = c.span > 1 ? dias.slice(i, i+c.span).join('+') : dias[i];
      console.log('   ' + String(faixa).padEnd(11) + (c.txt || '(vazio)'));
      i += c.span;
    });
  });
  await b.close();
})();
