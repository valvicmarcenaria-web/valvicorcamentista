# -*- coding: utf-8 -*-
"""CASA JÓRIA E LEANDRO — levantamento de material do apartamento (sem preço)  [09/12/2026]

Fonte: "R1_A3_Jória_Leandro.pdf", Gabriela Viana, projeto de reforma e decoração nº 180-2026 (emissão set/2026),
38 folhas A3 · Rua José Silva Martins, 414/201 · Cidade Nova · BH. Marcenaria nas folhas 15 a 28.
Leitura em quatro grupos (_leitura-A..D.md) e o código das peças em _lev_A..D.py, sobre `base.py`:
  A · sala integrada e cozinha (15–17) · B · área gourmet, lavanderia, lavabo, demi suíte, banhos (18–22)
  C · despensa, escritório/quarto Júlia, penteadeira e cabeceira da Laís (23–25) · D · quarto Laís e casal (26–28)
Regra de chapa da casa: 275 × 185 a 80%, número CHEIO por cor × espessura POR AMBIENTE. Fita: arestas + 10%.
Roda: `python3 levantamento.py` → imprime o resumo e grava QUANTITATIVO.md.
"""
import math, sys, pathlib, collections
R = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(R))
import base
for _m in ('_lev_A', '_lev_B', '_lev_C', '_lev_D'):
    if (R / f'{_m}.py').exists():
        __import__(_m)
ITENS = base.ITENS
NOME = {}   # ⭐ um nome por padrão, se os grupos escreverem o mesmo MDF de jeitos diferentes
def _nome(k):
    for a, b in NOME.items():
        if k.startswith(a) and not k.startswith(b): return b + k[len(a):]
    return k
for _it in ITENS:
    _it['pecas'] = [(n, c, l, q, _nome(k), fm) for n, c, l, q, k, fm in _it['pecas']]
AREA, APROV = 2.75 * 1.85, 0.80
AMBIENTES = list(dict.fromkeys(i['amb'] for i in ITENS))


def chapas(amb=None):
    out = collections.defaultdict(lambda: [0.0, 0])
    for a in ([amb] if amb else AMBIENTES):
        m2 = collections.defaultdict(float)
        for it in ITENS:
            if it['amb'] != a: continue
            for _n, c, l, q, k, _f in it['pecas']: m2[k] += c * l * q / 1e4
        for k, v in m2.items():
            out[k][0] += v; out[k][1] += math.ceil(round(v / (AREA * APROV), 4))
    return dict(out)


def fita(amb=None):
    f = collections.defaultdict(float)
    for it in ITENS:
        if amb and it['amb'] != amb: continue
        for _n, _c, _l, q, k, fm in it['pecas']: f[k] += fm * q * 1.10
    return dict(f)


def ferragens(amb=None):
    f = collections.defaultdict(float)
    for it in ITENS:
        if amb and it['amb'] != amb: continue
        for n, q, k in it['ferr']: f[k] += q
    return dict(f)


def num(v, d=1):
    t = f'{v:,.0f}' if float(v).is_integer() else f'{v:,.{d}f}'
    return t.replace(',', '@').replace('.', ',').replace('@', '.')


def relatorio():
    L = ['# Casa Jória e Leandro — quantitativo de material', '',
         'Sem preço. Chapa 275 × 185 a 80%, número cheio por cor × espessura em cada ambiente. Fita com 10% de perda. '
         'Fonte: executivo da Gabriela Viana, nº 180-2026. Leitura completa em _leitura-A..D.md.', '',
         '## Resumo', '', '| Material | m² de peças | Chapas |', '|---|---:|---:|']
    tot = chapas()
    for k, (m2, n) in sorted(tot.items()): L.append(f'| {k} | {num(m2)} | {n} |')
    L.append(f'| **Total** | **{num(sum(v[0] for v in tot.values()))}** | **{sum(v[1] for v in tot.values())}** |')
    L += ['', '| Fita de borda | metros |', '|---|---:|']
    for k, v in sorted(fita().items()):
        if v: L.append(f'| {k.replace("MDF ", "Fita ")} | {num(round(v))} |')
    L += ['', '| Ferragens e terceiros | qtd |', '|---|---:|']
    for k, v in sorted(ferragens().items()): L.append(f'| {k} | {num(round(v, 2), 2)} |')
    L += ['', '## Por ambiente', '']
    for a in AMBIENTES:
        its = [i for i in ITENS if i['amb'] == a]; ch = chapas(a)
        L += [f'### {a} · {len(its)} itens · {sum(v[1] for v in ch.values())} chapas', '']
        L += [f'- {i["movel"]} — {i["medida"]}' for i in its]
        L += ['', '| Material | m² | Chapas |', '|---|---:|---:|'] + [f'| {k} | {num(m2)} | {n} |' for k, (m2, n) in sorted(ch.items())]
        L.append('')
    return '\n'.join(L) + '\n'


if __name__ == '__main__':
    (R / 'QUANTITATIVO.md').write_text(relatorio(), encoding='utf-8')
    tot = chapas()
    print(f'{len(AMBIENTES)} ambientes · {len(ITENS)} itens · {sum(v[1] for v in tot.values())} chapas')
    for a in AMBIENTES: print(f'  {a:22s} {sum(1 for i in ITENS if i["amb"] == a):3d} itens  {sum(v[1] for v in chapas(a).values()):3d} chapas')
    for k, (m2, n) in sorted(tot.items()): print(f'  {k:34s} {m2:7.2f} m²  {n} chapas')
    for k, v in sorted(ferragens().items()): print(f'  {k:34s} {v:g}')
