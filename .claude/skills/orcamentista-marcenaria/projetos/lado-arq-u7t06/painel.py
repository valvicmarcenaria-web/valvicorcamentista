# -*- coding: utf-8 -*-
"""LADO ARQ · U7T06 — Painel e Preço e Comissões ligados às 16 abas  [02/12/2026]
Mesmas posições da Karylen: Painel linhas 22–41 (ambientes) e 42 (total); Preço linhas 41–60 e 61.
Roda: `python3 painel.py` → _req/painel.json  {intervalo: matriz de fórmulas}
"""
import json, pathlib
import planilha as PL
R = pathlib.Path(__file__).resolve().parent
o = PL.emitir()
P = "'Preço e Comissões'!"
out = {}
out['Painel!B2'] = [['  ' + PL.OBRA + ' · 16 ambientes · ferragem Hettich · ⛔ pedra, vidro de box, eletro e '
                     'luminária fora · ⚠ preço é PISO enquanto a Base (importada) não for autorizada']]
out['Painel!B7:J7'] = [['=COUNTA($B$22:$B$41)&" ambiente(s)"', '', '=$D$42&" itens"', '', '=$E$42&" chapas"', '',
                        '=$K$42', '', "=%s$E$33" % P]]
amb, prc = [], []
for i, (k, d) in enumerate(o.items()):
    m, n, a = d['mk'], d['n'], "'%s'!" % k
    r, rp = 22 + i, 41 + i
    S = lambda crit, col='I': 'SUMIF(%s$K$%d:$K$%d;"%s";%s$%s$%d:$%s$%d)' % (a, m['pec_ini'], n, crit, a, col, m['pec_ini'], col, n)
    amb.append([k, '', '=COUNTIF(%s$B$%d:$B$%d;"ITEM *")' % (a, m['ite_ini'], m['ite_fim']),
                '=SUM(%s$F$%d:$F$%d)' % (a, m['amb_ini'], m['amb_chapa_fim']),
                '=ROUND(%s;2)' % S('MDF*'), '=ROUND(%s+%s;2)' % (S('Fita*'), S('Filetagem*')),
                '=ROUND($K%d-$F%d-$G%d-$I%d-$J%d;2)' % ((r,) * 5), '=ROUND(%s;2)' % S('logística'),
                '=ROUND(%s+%s+%s;2)' % (S('Corte*'), S('Consumíveis'), S('embalagem')), '=%s$I$%d' % (a, m['cd'])])
    prc.append([k, '=%s$I$%d' % (a, m['cd']),
                '=IF(%s$I$%d>=0,15;"Complexo";IF(%s$I$%d>=0,075;"Difícil";"Médio"))' % (a, m['mc'], a, m['mc']),
                '=ROUND($D$7+%s$I$%d;4)' % (a, m['mc']), '=IFERROR($G%d/$G$61;0)' % rp,
                '=IFERROR(ROUND($C%d/($D$27-$E%d);2);0)' % (rp, rp), '=ROUND($G%d*$E%d;2)' % (rp, rp)])
amb += [[''] * 10] * (20 - len(amb))
prc += [[''] * 7] * (20 - len(prc))
out['Painel!B22:K41'] = amb
out['Painel!G51:G57'] = [["=%s$E$31" % P], ["=%s$D$7" % P], ["=%s$D$26" % P], ["=%s$D$27" % P], ["=%s$E$33" % P],
                         ["=%s$H$61" % P], ["=%s$D$34" % P]]
ks = list(o.items())
out['Painel!B81:G82'] = [
    ['⭐ CONFERÊNCIA VIVA · linhas com chave e R$ 0,00 em todo o projeto', '', '', '', '',
     '=' + '+'.join("'%s'!$I$%d" % (k, d['mk']['conf'] + 1) for k, d in ks)],
    ['⭐ CONFERÊNCIA VIVA · as 48 conferências das 16 abas somadas', '', '', '', '',
     '=' + '+'.join("SUM('%s'!$I$%d:$I$%d)" % (k, d['mk']['conf'], d['mk']['conf'] + 2) for k, d in ks)]]
out["'Preço e Comissões'!B41:H60"] = prc
out["'Preço e Comissões'!C62"] = [['=ROUND($C$61-Painel!$K$42;2)']]
(R / '_req' / 'painel.json').write_text(json.dumps(out, ensure_ascii=False), encoding='utf-8')
for k, v in out.items(): print(k, len(json.dumps(v, ensure_ascii=False)))
