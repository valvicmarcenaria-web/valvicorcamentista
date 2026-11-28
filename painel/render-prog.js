const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ args: ['--no-sandbox'] });
  const p = await b.newPage();
  await p.goto('file://' + __dirname + '/programacao-segunda-30-11.html', { waitUntil:'networkidle', timeout:60000 });
  try { await p.evaluate(() => document.fonts.ready); } catch(e) {}
  const m = await p.evaluate(() => [...document.querySelectorAll('.sheet')].map((s,i) =>
    ({ folha:i+1, h:s.clientHeight, sc:s.scrollHeight })));
  m.forEach(x => console.log('folha '+x.folha+': '+(x.sc-x.h>1 ? ('TRANSBORDA '+(x.sc-x.h)+'px') : 'cabe')+'  ('+x.sc+'/'+x.h+'px)'));
  await p.pdf({ path: __dirname + '/Valvic_Programacao_Segunda_30_11.pdf', width:'420mm', height:'297mm',
                printBackground:true, margin:{top:0,right:0,bottom:0,left:0} });
  await b.close();
})();
