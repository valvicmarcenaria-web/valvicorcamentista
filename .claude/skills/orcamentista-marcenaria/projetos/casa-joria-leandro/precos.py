# -*- coding: utf-8 -*-
"""CASA JÓRIA E LEANDRO — preço PRELIMINAR na linha Häfele  [09/12/2026]
⚠ Antes das respostas às dúvidas do levantamento. Chapas coloridas a R$ 700/550/350 (18/15/6), Branco TX
  400/350/250; preços do U7T06 (Odiney) nas ferragens; sem linha na base, marcados ESTIMADO.
Mesma conta da planilha (U7T06/Karylen): chapa por m² ÷ 5,0875 ÷ 0,80 × preço da Base; fita + filetagem;
consumíveis 6% sobre chapa e fita; corte R$ 2,50 por peça; ferragem; frete 350 + 180 por ambiente;
embalagem 3%; MC = 40% + pontos de complexidade (regra da Karylen); preço = custo ÷ (BASE − MC).
Häfele = paridade com a Hettich: dobradiça R$ 50, corrediça R$ 150 o par. Fechadura com chave R$ 150 (Jonathan).
"""
import levantamento as L
PRECO = {'MDF Branco TX 18': 400, 'MDF Branco TX 15': 350, 'MDF Branco TX 6': 250,
         'MDF Gianduia Puro Duratex 18': 700, 'MDF Gianduia Puro Duratex 15': 550, 'MDF Gianduia Puro Duratex 6': 350,
         'MDF Arenas Eucatex 18': 700, 'MDF Arenas Eucatex 15': 550, 'MDF Arenas Eucatex 6': 350,
         'MDF Lâmina Dourada Eucatex 18': 700, 'MDF Lâmina Dourada Eucatex 15': 550, 'MDF Lâmina Dourada Eucatex 6': 350,
         'MDF Sal Rosa Arauco 18': 700, 'MDF Sal Rosa Arauco 15': 550,
         'Dobradiça Hettich': 50, 'Corrediça Hettich': 150, 'Pistão com amortecimento': 30, 'Cabideiro': 120,
         'Cava usinada': 50, 'Suporte de prateleira': 6.5, 'Fixação invisível': 35, 'LED conjunto': 150,
         'Fonte de LED': 120, 'Espelho prata colado': 600, 'Porta de espelho': 700,
         'Porta de vidro reflecta bronze': 660, 'Vidro temperado 8 mm': 400, 'Usinagem de ripa': 3,
         'Sistema de correr Dominus': 800, 'Perfil de proteção de piso': 15, 'Estofamento em linho': 600,
         'Suporte oculto': 30, 'Kit porta de correr de passagem': 700,
         'Usinagem de friso': 5,                               # ⚠ ESTIMADO · a cotar
         'Caixa de tomadas embutida': 150,                     # ⚠ ESTIMADO · a cotar
         'Porta tempero / pano de prato': 250,                 # ⚠ ESTIMADO · a cotar
         'Recorte em espelho': 30}                             # ⚠ ESTIMADO · a cotar (grupo A)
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
    fer = sum(round(q * PRECO[k], 2) for _n, q, k in it['ferr'])   # KeyError = chave sem preço: cadastrar
    fer += sum(round(c * l * q / 1e4 * PRECO[k], 2) for _n, c, l, q, k in it.get('m2', []))   # M2(): área cheia
    pc = sum(q for _n, _c, _l, q, k, _f in it['pecas'])
    return dict(mdf=mdf, fita=fita, fer=fer, cons=round((mdf + fita) * CONS, 2), corte=pc * CORTE,
                tot=round(mdf + fita + fer + round((mdf + fita) * CONS, 2) + pc * CORTE, 2),
                dif=complexidade(it['movel']))


# Ajustes de margem por item (pontos percentuais), quando o Jonathan pedir.
# ⭐ [Jonathan, 09/12/2026] "vamos abaixar a MC para 35%" → depois "pode reduzir a MC para 30%;
#   gourmet mantém 35%; escritório itens 33 a 36 mantém 35%". MC única, sem pontos de complexidade.
MC_FIXA = 0.30
MC_ITEM = {}          # {nº do item (1..63, ordem do levantamento): MC} — preenchido abaixo
MC_AMB = {'Área gourmet': 0.35}
AJUSTE = {}
ABAIXO_DE = {}


MC_ITEM.update({n: 0.35 for n in (33, 34, 35, 36)})

# ⭐ [Jonathan, 03/12/2026, U7T06] linhas de ferragem: Häfele em paridade com a Hettich (corrediça R$ 150 o par,
#   10 anos); Blum com a corrediça da Base (R$ 300, 30 anos). Dobradiça R$ 50 e pistão iguais nas duas.
LINHA = {'Häfele': {'Corrediça Hettich': 150}, 'Blum': {'Corrediça Hettich': 300}}
GARANTIA = {'Häfele': 10, 'Blum': 30}


def usar(linha):
    PRECO.update(LINHA[linha])


def chave(nome, d): return next((k for k in d if nome.startswith(k)), None)


def ambientes():
    """Margem por item: frete e embalagem do ambiente rateados pelo custo; preço = custo ÷ (BASE − MC do item)."""
    out, precos = {}, {}
    for a in L.AMBIENTES:
        its = [(i, item(i)) for i in L.ITENS if i['amb'] == a]
        s = sum(v['tot'] for _i, v in its)
        cd = round(s + FRETE + round((s + FRETE) * EMB, 2), 2)
        # frete rateado pelo MATERIAL (chapa + fita), que não muda de uma linha de ferragem para outra:
        # assim a peça sem gaveta tem o mesmo preço na Häfele e na Blum
        sm = sum(v['mdf'] + v['fita'] for _i, v in its)
        for i, v in its:
            v['cd'] = round((v['tot'] + FRETE * (v['mdf'] + v['fita']) / sm) * (1 + EMB), 2)
            n = L.ITENS.index(i) + 1
            v['n'] = n
            v['mc'] = MC_ITEM.get(n, MC_AMB.get(a, MC_FIXA))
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
