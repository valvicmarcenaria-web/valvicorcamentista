# -*- coding: utf-8 -*-
"""CASA DANIELA E FRANCISCO · Quarto das Crianças — preço PRELIMINAR na linha Häfele  [08/12/2026]
⚠ Antes das respostas às DÚVIDAS do levantamento. Preços sem linha na base, todos marcados ESTIMADO:
  MDF Cru 18 = Branco TX 18 · Porta de vidro com perfil = reflecta com perfil (R$ 660/m²) ·
  Perfil metálico de acabamento R$ 60/m · Pino em relevo R$ 6/un · Furação de spot R$ 15/un.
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
         'MDF Bege Papiro Duratex 18': 700, 'MDF Bege Papiro Duratex 15': 550, 'MDF Bege Papiro Duratex 6': 350,
         'MDF Cinza Puro 18': 700, 'MDF Cinza Puro 15': 550, 'MDF Cinza Puro 6': 350,
         'MDF Rosa Milkshake Guararapes 18': 700,
         'MDF Savana Dual Syncro 18': 700, 'MDF Savana Dual Syncro 15': 550, 'MDF Savana Dual Syncro 6': 350,
         'MDF Cru 18': 400,                                    # ⚠ ESTIMADO: Branco TX 18
         'Laca / pintura': 650, 'LED conjunto': 150, 'Fonte de LED': 120,
         'Porta de vidro com perfil': 660,                     # ⚠ ESTIMADO: reflecta com perfil
         'Sistema de correr Dominus': 800, 'Kit porta de correr de passagem': 700,
         'Perfil metálico de acabamento': 60,                  # ⚠ ESTIMADO
         'Pino em relevo': 6,                                  # ⚠ ESTIMADO
         'Furação de spot': 15}                                # ⚠ ESTIMADO
FITA_COR, FITA_BR, FILET, CORTE, CONS, EMB, FRETE = 3, 2, 2.5, 2.5, 0.06, 0.03, 350 + 180
CH, AP, MC_ALVO = 2.75 * 1.85, 0.80, 0.40
BASE = 1 - (0.09 + 0.02 + 0.005 + 0.005 + 0.025 * 0.91 * 2 + 0.01 * 0.91 * 2 + 0.005 * 0.91)
PTS = {'Médio': 0.05, 'Difícil': 0.10, 'Complexo': 0.20}


def complexidade(nome):
    n = nome.lower()
    if any(k in n for k in ('pivotante', 'adega', 'ripado vazado', 'altura regul', 'curv', 'relevo')): return 'Complexo'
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


# ⭐ [Jonathan, 09/12/2026] "roupeiro da Cecília pode reduzir em 20% na MC · escrivaninha e painel de
#   prateleiras pode reduzir em 10% de MC · o roupeiro do Fábio fica mais barato que o da Cecília"
#   Lido em pontos percentuais sobre a MC do item (40% + pontos). O do Fábio fica logo abaixo do da Cecília.
AJUSTE = {'Armário em Bege Papiro': -0.20, 'Escrivaninha': -0.10, 'Painel de prateleiras': -0.10}
ABAIXO_DE = {'Armário em Cinza Puro': 'Armário em Bege Papiro'}   # preço do 1º < preço do 2º


def chave(nome, d): return next((k for k in d if nome.startswith(k)), None)


def ambientes():
    """Margem por item: frete e embalagem do ambiente rateados pelo custo; preço = custo ÷ (BASE − MC do item)."""
    out, precos = {}, {}
    for a in L.AMBIENTES:
        its = [(i, item(i)) for i in L.ITENS if i['amb'] == a]
        s = sum(v['tot'] for _i, v in its)
        cd = round(s + FRETE + round((s + FRETE) * EMB, 2), 2)
        for i, v in its:
            v['cd'] = round(cd * v['tot'] / s, 2)
            v['mc'] = MC_ALVO + PTS[v['dif']] + AJUSTE.get(chave(i['movel'], AJUSTE), 0)
            v['preco'] = round(v['cd'] / (BASE - v['mc']), 2); precos[i['movel']] = v
        out[a] = dict(itens=its, cd=cd)
    for i in L.ITENS:
        k = chave(i['movel'], ABAIXO_DE)
        if not k: continue
        v = precos[i['movel']]; ref = next(w for n, w in precos.items() if n.startswith(ABAIXO_DE[k]))
        while v['preco'] >= ref['preco'] * 0.97:          # pelo menos 3% abaixo, MC em pontos inteiros
            v['mc'] = round(v['mc'] - 0.01, 2); v['preco'] = round(v['cd'] / (BASE - v['mc']), 2)
    for d in out.values():
        d['preco'] = sum(v['preco'] for _i, v in d['itens'])
        d['mc'] = 1 - (1 - BASE) - d['cd'] / d['preco']
    return out


if __name__ == '__main__':
    A = ambientes()
    for a, d in A.items():
        print(f"{a:8s} custo {d['cd']:10.2f}  MC {d['mc']*100:.1f}%  preço {d['preco']:11.2f}")
        for i, v in d['itens']: print(f"    {v['cd']:9.2f} {v['dif']:8s} MC {v['mc']*100:4.0f}%  {v['preco']:10.2f}  {i['movel'][:60]}")
    print('TOTAL custo %.2f  preço %.2f' % (sum(d['cd'] for d in A.values()), sum(d['preco'] for d in A.values())))
