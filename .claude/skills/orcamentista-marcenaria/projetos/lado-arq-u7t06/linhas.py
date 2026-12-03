# -*- coding: utf-8 -*-
"""LADO ARQ · U7T06 — custo e preço nas linhas de ferragem, avaliando o mesmo TSV que vai à planilha  [03/12/2026]
⭐ [Jonathan, 03/12/2026] "monte a proposta com hafele e Blum. 150 dias. formas de pagamento: a combinar"
A Base não tem linha Häfele: adota a paridade com a Hettich, que está no mesmo nível (Linha Gold, 10 anos):
dobradiça R$ 50 e corrediça R$ 150 o par. Pulsador e articulador HK-XS ficam Blum nas duas linhas (como no ICA).
Roda: `python3 linhas.py` → confere a Blum contra a planilha e imprime as duas linhas.
"""
import json, pathlib, re
import planilha as PL
R = pathlib.Path(__file__).resolve().parent
BASE = {'MDF Branco TX 18': 400, 'MDF Branco TX 15': 350, 'MDF Branco TX 6': 250, 'Fita cor': 3, 'Fita Branco TX': 2,
        'Filetagem automática': 2.5, 'Filetagem manual': 5, 'Dobradiça': 50, 'Corrediça': 300, 'Pulsador': 100,
        'Báscula HK-XS': 250, 'Cava usinada': 50, 'Desempenador de porta': 100, 'Cabideiro': 120, 'LED conjunto': 150,
        'Fonte de LED': 120, 'Sistema de correr Dominus': 800, 'Suporte de prateleira': 6.5, 'Perfil de proteção de piso': 15,
        'Espelho prata colado': 600, 'Corte por peça': 2.5, 'Consumíveis': 0.06, 'Puxador slim': 35, 'Suporte oculto': 30,
        'Alma de aço': 50, 'Perfil de LED': 65, 'Palhinha natural': 650, 'Estofamento em linho': 600,
        'Porta de espelho em alumínio': 700, 'Corrediça touch': 500, 'Sistema de correr SS-150': 600}
for k, v, *_ in PL.NOVAS: BASE.setdefault(k, v)
for k in PL.chapas_chaves(): BASE[k] = PL.FOSCO[int(k.rsplit(' ', 1)[1])]
LINHA = {'Blum': {}, 'Häfele': {'Dobradiça': 50, 'Corrediça': 150}}
GARANTIA = {'Blum': 30, 'Häfele': 10}
CH, AP, EMB = 2.75 * 1.85, 0.80, 0.03
num = lambda s: float(s.replace('.', '').replace(',', '.')) if s and not s.startswith('=') else None


PTS = {'Médio': 0.05, 'Difícil': 0.10, 'Complexo': 0.20}
D7 = 0.40   # MC alvo (D7 da aba Preço e Comissões)
NF_BASE = 1 - (0.09 + 0.02 + 0.005 + 0.005 + 0.025 * 0.91 * 2 + 0.01 * 0.91 * 2 + 0.005 * 0.91)   # BASE = 1 − encargos


def ambientes(linha):
    """{aba: (custo direto, MC do ambiente)} avaliando o TSV da planilha com os preços da linha."""
    pr = dict(BASE, **LINHA[linha]); falta = set(); out = {}
    for aba, d in PL.emitir().items():
        rows = [(l.split('\t') + [''] * 11)[:11] for l in d['tsv'].split('\n')]
        pts = [PTS[r[5]] for r in rows[d['mk']['ite_ini'] - 1:d['mk']['ite_fim']]]
        itens, cur, base, pc = [], 0.0, 0.0, 0
        for r in rows[d['mk']['pec_ini'] - 1:d['mk']['pec_fim']]:
            b, k = r[1], r[10]
            if b.startswith('TOTAL DO ITEM'):
                itens.append(round(cur, 2)); cur = base = 0.0; pc = 0; continue
            if not k or k == 'CHAVE': continue
            if k == 'Consumíveis': cur += round(round(base, 2) * 0.06, 2); continue
            if k == 'Corte por peça': cur += round(pc * pr[k], 2); continue
            if k not in pr: falta.add(k)
            h = pr.get(k, 0)
            if k.startswith('MDF'):
                j = round(num(r[3]) * num(r[4]) * num(r[5]) / 1e4, 4); v = round(j / CH / AP * h, 2)
                base += v; pc += num(r[5])
            else:
                v = round(num(r[5]) * h, 2)
                if k.startswith(('Fita', 'Filetagem')): base += v
            cur += v
        assert len(itens) == len(pts), aba
        s = sum(itens); log = sum(num(r[5]) * num(r[7]) for r in rows[d['mk']['log_ini'] - 1:d['mk']['log_fim']])
        cd = round(s + log + round((s + log) * EMB, 2), 2)
        out[aba] = (cd, round(sum(p * i for p, i in zip(pts, itens)) / s, 4))
    return out, falta


def preco(linha):
    a, falta = ambientes(linha)
    pa = {k: round(cd / (NF_BASE - (D7 + mc)), 2) for k, (cd, mc) in a.items()}
    return a, pa, falta


if __name__ == '__main__':
    for ln in LINHA:
        a, pa, falta = preco(ln)
        print('%-7s custo %11.2f  preço %12.2f  sem preço: %s' % (ln, sum(v[0] for v in a.values()), sum(pa.values()), falta or '—'))
        for k in a: print('   %-26s %10.2f  MC %.1f%%  %11.2f' % (k, a[k][0], (D7 + a[k][1]) * 100, pa[k]))
