# -*- coding: utf-8 -*-
"""CONSULTÓRIO FLÁVIA COELHO — preço PRELIMINAR na linha Häfele  [10/12/2026]
⚠ Antes das respostas às dúvidas. Mesmo motor da Jória e Leandro: chapa por m² ÷ 5,0875 ÷ 0,80 × preço;
fita + filetagem; consumíveis 6%; corte R$ 2,50 por peça; ferragem; frete 350 + 180; embalagem 3%;
preço = custo ÷ (BASE − MC). MC no piso da casa, 35%, até o Jonathan dizer outra.
"""
import levantamento as L
PRECO = {'MDF Branco TX 18': 400, 'MDF Branco TX 15': 350, 'MDF Branco TX 6': 250,
         'MDF Carvalho Hanover Duratex 18': 700, 'MDF Carvalho Hanover Duratex 15': 550,
         'MDF Verde Jade Arauco 18': 700, 'MDF Verde Jade Arauco 15': 550,
         'Dobradiça Hettich': 50, 'Corrediça Hettich': 150, 'Cava usinada': 50, 'Suporte de prateleira': 6.5,
         'Suporte oculto': 30, 'Pé metálico': 300, 'Fechadura com chave': 150, 'Estofado': 600,
         'Canto curvo': 250,                 # ⚠ ESTIMADO · MDF curvado na cor, por canto da altura da caixa
         'Usinagem de canto': 15,            # ⚠ ESTIMADO · canto arredondado do tampo na CNC
         'Pistão bloqueável': 350,           # ⚠ ESTIMADO · a cotar
         'Articulação de cabeceira': 120,    # ⚠ ESTIMADO · a cotar
         'Suporte de rolo': 80,              # ⚠ ESTIMADO · a cotar
         'Rodízio com trava': 60,            # ⚠ ESTIMADO · a cotar (carga de maca)
         'Rodízio de silicone': 45,          # ⚠ ESTIMADO · a cotar
         'Reforço metálico': 400}            # ⚠ ESTIMADO · quadro de metalon sob o leito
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
# ⭐ [Jonathan, 10/12/2026] "pode subir a MC dos itens 16, 17 para 45% e reduzir os demais para 30%"
#   16 = mesa (item 1 do levantamento), 17 = aparador (item 2); maca, gaveteiro e gabinete a 30%.
#   Depois: "suba mais 5% nos itens 16 e 17" → 50%.
MC_FIXA = 0.30
MC_ITEM = {1: 0.50, 2: 0.50}          # {nº do item na ordem do levantamento: MC}
MC_AMB = {}
AJUSTE = {}
ABAIXO_DE = {}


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
