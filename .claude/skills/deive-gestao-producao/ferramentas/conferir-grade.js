/**
 * Confere a grade renderizada de um painel de produção.
 *
 *     node conferir-grade.js caminho/painel.html [DIA,DIA,DIA...]
 *
 * Por que existe: num painel real, cinco pessoas ficaram sem frente na sexta-feira e
 * ninguém viu na revisão. A causa foi um helper que usava UM contador para duas coisas —
 * índice do array de células e posição do dia — de modo que toda linha com colspan no meio
 * perdia a última célula EM SILÊNCIO.
 *
 * Medir se a folha cabe não pega esse erro: a folha cabe MELHOR quando falta célula.
 * A única forma de conferir é olhar a grade depois de renderizada, pessoa por pessoa.
 *
 * O que ele reporta:
 *   · o que caiu em cada dia, para cada pessoa
 *   · DIAS A MENOS / A MAIS quando a soma dos colspan não fecha com o número de dias
 *   · células vazias, que podem ser intencionais (off) ou podem ser o erro
 *
 * Sai com código 1 se alguma linha não fechar — serve em verificação automática.
 */
const { chromium } = require('playwright');
const path = require('path');

const arquivo = process.argv[2];
const dias = (process.argv[3] || 'SEG,TER,QUA,QUI,SEX,SAB,DOM').split(',');

if (!arquivo) {
  console.error('uso: node conferir-grade.js caminho/painel.html [SEG,TER,QUA,QUI,SEX]');
  process.exit(2);
}

(async () => {
  const b = await chromium.launch({ args: ['--no-sandbox'] });
  const p = await b.newPage();
  await p.goto('file://' + path.resolve(arquivo), { waitUntil: 'networkidle', timeout: 60000 });

  const folhas = await p.evaluate(() => {
    const res = [];
    document.querySelectorAll('table.grade, table.mx').forEach((tb, iTab) => {
      const linhas = [];
      tb.querySelectorAll('tbody tr').forEach(tr => {
        const rot = tr.querySelector('td.pes .nm') || tr.querySelector('td.nvc .t')
                 || tr.querySelector('td.pes') || tr.querySelector('th');
        const nome = rot ? rot.textContent.trim().split('\n')[0] : '(sem rótulo)';
        const cels = [...tr.querySelectorAll('td:not(.pes):not(.nvc)')].map(td => ({
          span: td.colSpan || 1,
          txt: td.innerText.replace(/\s+/g, ' ').trim().slice(0, 110)
        }));
        linhas.push({ nome, cels });
      });
      res.push({ folha: iTab + 1, linhas });
    });
    return res;
  });

  await b.close();

  let problemas = 0;
  folhas.forEach(f => {
    console.log('\n═══ FOLHA ' + f.folha + ' ' + '═'.repeat(44));
    f.linhas.forEach(r => {
      const total = r.cels.reduce((s, c) => s + c.span, 0);
      const fecha = total === dias.length;
      if (!fecha) problemas++;
      console.log('\n■ ' + r.nome + (fecha ? '' :
        '   ⚠ cobre ' + total + ' de ' + dias.length + ' dias — ' +
        (total < dias.length ? 'FALTA ' + (dias.length - total) : 'SOBRA ' + (total - dias.length))));
      let i = 0;
      r.cels.forEach(c => {
        const faixa = c.span > 1 ? dias.slice(i, i + c.span).join('+') : (dias[i] || '?');
        console.log('   ' + String(faixa).padEnd(16) + (c.txt || '· vazio ·'));
        i += c.span;
      });
    });
  });

  console.log('\n' + '─'.repeat(56));
  if (problemas) {
    console.log('✗ ' + problemas + ' linha(s) não fecham o número de dias. NÃO ENTREGAR.');
    process.exit(1);
  }
  console.log('✓ todas as linhas cobrem os ' + dias.length + ' dias.');
  console.log('  Confira ainda assim, acima, se o conteúdo de cada dia é o que você pediu.');
})();
