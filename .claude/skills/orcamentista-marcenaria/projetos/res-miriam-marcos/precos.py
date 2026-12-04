# -*- coding: utf-8 -*-
"""RES. MIRIAM E MARCOS — preço na linha Häfele  [04/12/2026]
⭐ [Jonathan, 04/12/2026] "1 - está certo · 2 - considere o custo de 150 · 3 - ok · 4 - é painel ·
   me apresente os valores em tabela no padrão Häfele"
Mesma conta da planilha (U7T06/Karylen): chapa por m² ÷ 5,0875 ÷ 0,80 × preço da Base; fita + filetagem;
consumíveis 6% sobre chapa e fita; corte R$ 2,50 por peça; ferragem; frete 350 + 180 por ambiente;
embalagem 3%; MC = 40% + pontos de complexidade (regra da Karylen); preço = custo ÷ (BASE − MC).
Häfele = paridade com a Hettich: dobradiça R$ 50, corrediça R$ 150 o par. Fechadura com chave R$ 150 (Jonathan).
"""
import levantamento as L
PRECO = {'MDF Branco TX 18': 400, 'MDF Branco TX 15': 350, 'MDF Branco TX 6': 250,
         'MDF Areia Guararapes 18': 700, 'MDF Areia Guararapes 15': 550, 'MDF Itapuã Duratex 18': 700,
         'Dobradiça Hettich': 50, 'Corrediça Hettich': 150, 'Cabideiro': 120, 'Cava usinada': 50,
         'Fixação invisível': 35, 'Suporte de prateleira': 6.5, 'Perfil de proteção de piso': 15,
         'Fechadura com chave': 150}
FITA_COR, FITA_BR, FILET, CORTE, CONS, EMB, FRETE = 3, 2, 2.5, 2.5, 0.06, 0.03, 350 + 180
CH, AP, MC_ALVO = 2.75 * 1.85, 0.80, 0.40
BASE = 1 - (0.09 + 0.02 + 0.005 + 0.005 + 0.025 * 0.91 * 2 + 0.01 * 0.91 * 2 + 0.005 * 0.91)
PTS = {'Médio': 0.05, 'Difícil': 0.10, 'Complexo': 0.20}


def complexidade(nome):
    n = nome.lower()
    if any(k in n for k in ('pivotante', 'adega', 'ripado vazado', 'altura regul')): return 'Complexo'
    if any(k in n for k in ('ripad', 'palhinha', 'vidro', 'espelh', 'mão francesa', 'correr', 'báscula',
                            'basculas', 'cabeceira', 'led', 'escrivaninha', 'chopeira')): return 'Difícil'
    return 'Médio'


def item(it):
    mdf = sum(round(round(c * l * q / 1e4, 4) / CH / AP * PRECO[k], 2) for _n, c, l, q, k, _f in it['pecas'])
    fc = round(sum(fm * q for *_x, q, k, fm in it['pecas'] if 'Branco TX' not in k) * 1.1, 2)
    fb = round(sum(fm * q for *_x, q, k, fm in it['pecas'] if 'Branco TX' in k) * 1.1, 2)
    fita = round(fc * FITA_COR, 2) + round(fb * FITA_BR, 2) + round((fc + fb) * FILET, 2)
    fer = sum(round(q * PRECO[k], 2) for _n, q, k in it['ferr'])
    pc = sum(q for _n, _c, _l, q, k, _f in it['pecas'])
    return dict(mdf=mdf, fita=fita, fer=fer, cons=round((mdf + fita) * CONS, 2), corte=pc * CORTE,
                tot=round(mdf + fita + fer + round((mdf + fita) * CONS, 2) + pc * CORTE, 2),
                dif=complexidade(it['movel']))


def ambientes():
    out = {}
    for a in L.AMBIENTES:
        its = [(i, item(i)) for i in L.ITENS if i['amb'] == a]
        s = sum(v['tot'] for _i, v in its)
        cd = round(s + FRETE + round((s + FRETE) * EMB, 2), 2)
        mc = MC_ALVO + sum(PTS[v['dif']] * v['tot'] for _i, v in its) / s
        out[a] = dict(itens=its, cd=cd, mc=mc, preco=round(cd / (BASE - mc), 2))
    return out


if __name__ == '__main__':
    A = ambientes()
    for a, d in A.items():
        print(f"{a:8s} custo {d['cd']:10.2f}  MC {d['mc']*100:.1f}%  preço {d['preco']:11.2f}")
        for i, v in d['itens']: print(f"    {v['tot']:9.2f} {v['dif']:8s} {i['movel'][:70]}")
    print('TOTAL custo %.2f  preço %.2f' % (sum(d['cd'] for d in A.values()), sum(d['preco'] for d in A.values())))
