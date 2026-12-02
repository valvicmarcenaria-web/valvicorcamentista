# -*- coding: utf-8 -*-
"""LADO ARQ · U7T06 — levantamento de material da casa (sem preço)  [02/12/2026]

⭐ [Jonathan, 02/12/2026] "Faça a leitura desses projetos e levantamento de material!" — pastas do Drive
   "MARCENARIA" (14 pranchas LADO ARQ_U7T06_MARCENARIA …) e "IMAGENS 3D" (1º e 2º pavimentos).
Leitura em quatro grupos (_leitura-A..D.md) e o código das peças em _lev_A..D.py, sobre `base.py`.

Regra de chapa da casa: 275 × 185 (5,0875 m²) a 80% de aproveitamento, número CHEIO por cor × espessura
POR AMBIENTE (meia chapa não existe na nota do fornecedor). Fita: arestas + 10%.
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
# ⭐ um nome por padrão: os quatro grupos escreveram o mesmo MDF de jeitos diferentes
NOME = {'MDF Branco Supremo ': 'MDF Branco Supremo Arauco ', 'MDF Petra Magma ': 'MDF Petra Magma Guararapes ',
        'MDF Tijolo ': 'MDF Tijolo Guararapes '}
def _nome(k):
    for a, b in NOME.items():
        if k.startswith(a) and not k.startswith(b): return b + k[len(a):]
    return k
for _it in ITENS:
    _it['pecas'] = [(n, c, l, q, _nome(k), fm) for n, c, l, q, k, fm in _it['pecas']]
AREA, APROV = 2.75 * 1.85, 0.80
AMBIENTES = list(dict.fromkeys(i['amb'] for i in ITENS))


def chapas(amb=None):
    """{material: (m² de peças, chapas cheias)} por ambiente (ou da casa, somando ambiente a ambiente)."""
    out = collections.defaultdict(lambda: [0.0, 0])
    for a in ([amb] if amb else AMBIENTES):
        m2 = collections.defaultdict(float)
        for it in ITENS:
            if it['amb'] != a: continue
            for _n, c, l, q, k, _f in it['pecas']:
                m2[k] += c * l * q / 1e4
        for k, v in m2.items():
            out[k][0] += v
            out[k][1] += math.ceil(round(v / (AREA * APROV), 4))
    return dict(out)


def fita(amb=None):
    f = collections.defaultdict(float)
    for it in ITENS:
        if amb and it['amb'] != amb: continue
        for _n, _c, _l, q, k, fm in it['pecas']:
            f[k] += fm * q * 1.10
    return dict(f)


def ferragens(amb=None):
    f = collections.defaultdict(float)
    for it in ITENS:
        if amb and it['amb'] != amb: continue
        for n, q, k in it['ferr']:
            f[k] += q
        for n, c, l, q, k in it['m2']:
            f[k + ' (m²)'] += c * l * q / 1e4
    return dict(f)


def num(v, d=1):
    """número em pt-BR: inteiro sem casa, o resto com `d` casas."""
    t = f'{v:,.0f}' if float(v).is_integer() else f'{v:,.{d}f}'
    return t.replace(',', '@').replace('.', ',').replace('@', '.')


def relatorio():
    L = ['# Lado Arq · U7T06 — quantitativo de material', '',
         'Sem preço. Chapa 275 × 185 a 80%, número cheio por cor × espessura em cada ambiente. '
         'Fita com 10% de perda. Fonte: _leitura-A..D.md e _lev_A..D.py.', '']
    L += ['## Resumo da casa', '', '| Material | m² de peças | Chapas |', '|---|---:|---:|']
    tot = chapas()
    for k, (m2, n) in sorted(tot.items()):
        L.append(f'| {k} | {num(m2)} | {n} |')
    L.append(f'| **Total** | **{num(sum(v[0] for v in tot.values()))}** | **{sum(v[1] for v in tot.values())}** |')
    L += ['', '| Fita de borda (padrão da face) | metros |', '|---|---:|']
    for k, v in sorted(fita().items()):
        if v: L.append(f'| {k.replace("MDF ", "Fita ")} | {num(round(v))} |')
    L += ['', '| Ferragens, iluminação e terceiros | qtd |', '|---|---:|']
    for k, v in sorted(ferragens().items()):
        L.append(f'| {k} | {num(round(v, 1))} |')
    L += ['', '## Por ambiente', '']
    for a in AMBIENTES:
        its = [i for i in ITENS if i['amb'] == a]
        ch = chapas(a)
        L += [f'### {a} · {len(its)} móveis · {sum(v[1] for v in ch.values())} chapas', '']
        for i in its:
            L.append(f'- {i["movel"]} — {i["medida"]}')
        L += ['', '| Material | m² | Chapas |', '|---|---:|---:|']
        L += [f'| {k} | {num(m2)} | {n} |' for k, (m2, n) in sorted(ch.items())]
        fe = ferragens(a)
        if fe:
            L += ['', 'Ferragens e terceiros: ' + ' · '.join(f'{k} {num(round(v, 1))}' for k, v in sorted(fe.items()))]
        L.append('')
    return '\n'.join(L)


if __name__ == '__main__':
    txt = relatorio()
    (R / 'QUANTITATIVO.md').write_text(txt, encoding='utf-8')
    tot = chapas()
    print(f'{len(AMBIENTES)} ambientes · {len(ITENS)} móveis · {sum(v[1] for v in tot.values())} chapas')
    for a in AMBIENTES:
        print(f'  {a:38s} {sum(v[1] for v in chapas(a).values()):>4} chapas · '
              f'{sum(1 for i in ITENS if i["amb"] == a)} móveis')
