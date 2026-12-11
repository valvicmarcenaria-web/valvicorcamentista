# -*- coding: utf-8 -*-
"""QUARTOS MATEUS E MANUELA (Larissa e Rafael) — levantamento de material (sem preço)  [11/12/2026]

Fontes: A Urbanística, arq. Paloma Fabíula Rodrigues Silva —
  "Capa_Pranchas_Detalhamento_Quarto_Mateus_Larissa_e_Rafael_11-12-2025.pdf" (19 folhas) e
  "Projeto_Executivo_Quarto_Manuela_Larissa_e_Rafael_05-11-2025.pdf" (20 folhas).
Peças em _lev_mateus.py e _lev_manuela.py, sobre `base.py`.
Regra de chapa da casa: 275 × 185 a 80%, número CHEIO por cor × espessura POR AMBIENTE. Fita: arestas + 10%.
Roda: `python3 levantamento.py` → imprime o resumo e grava QUANTITATIVO.md.
"""
import math, sys, pathlib, collections
R = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(R))
import base
for _m in ('_lev_mateus', '_lev_manuela'):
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


def area_m2(amb=None):
    """O que se paga por m² cheio (estofado, espelho): regra 13."""
    f = collections.defaultdict(float)
    for it in ITENS:
        if amb and it['amb'] != amb: continue
        for _n, c, l, q, k in it.get('m2', []): f[k] += c * l * q / 1e4
    return dict(f)


def num(v, d=1):
    t = f'{v:,.0f}' if float(v).is_integer() else f'{v:,.{d}f}'
    return t.replace(',', '@').replace('.', ',').replace('@', '.')


def relatorio():
    L = ['# Quartos Mateus e Manuela (Larissa e Rafael) — quantitativo de material', '',
         'Sem preço. Chapa 275 × 185 a 80%, número cheio por cor × espessura em cada ambiente. Fita com 10% de perda. '
         'Fonte: executivos da A Urbanística (Mateus 12/2025, Manuela 11/2025). Peças em _lev_mateus.py e _lev_manuela.py.', '',
         '## Resumo', '', '| Material | m² de peças | Chapas |', '|---|---:|---:|']
    tot = chapas()
    for k, (m2, n) in sorted(tot.items()): L.append(f'| {k} | {num(m2)} | {n} |')
    L.append(f'| **Total** | **{num(sum(v[0] for v in tot.values()))}** | **{sum(v[1] for v in tot.values())}** |')
    L += ['', '| Fita de borda | metros |', '|---|---:|']
    for k, v in sorted(fita().items()):
        if v: L.append(f'| {k.replace("MDF ", "Fita ")} | {num(round(v))} |')
    L += ['', '| Ferragens e terceiros | qtd |', '|---|---:|']
    for k, v in sorted(ferragens().items()): L.append(f'| {k} | {num(round(v, 2), 2)} |')
    for k, v in sorted(area_m2().items()): L.append(f'| {k} (m²) | {num(round(v, 2), 2)} |')
    L += ['', '## Por ambiente', '']
    for a in AMBIENTES:
        its = [i for i in ITENS if i['amb'] == a]; ch = chapas(a)
        L += [f'### {a} · {len(its)} itens · {sum(v[1] for v in ch.values())} chapas', '']
        L += [f'- {i["movel"]} — {i["medida"]}' for i in its]
        L += ['', '| Material | m² | Chapas |', '|---|---:|---:|'] + [f'| {k} | {num(m2)} | {n} |' for k, (m2, n) in sorted(ch.items())]
        L += ['', '| Fita de borda | metros |', '|---|---:|'] + [f'| {k.replace("MDF ", "Fita ")} | {num(round(v))} |' for k, v in sorted(fita(a).items()) if v]
        L += ['', '| Ferragens e terceiros | qtd |', '|---|---:|'] + [f'| {k} | {num(round(v, 2), 2)} |' for k, v in sorted(ferragens(a).items())]
        L += [f'| {k} (m²) | {num(round(v, 2), 2)} |' for k, v in sorted(area_m2(a).items())]
        L += ['', '#### Peças por item', '']
        for n_, i in enumerate(its, 1):
            L += [f'**{n_}. {i["movel"]}** — {i["medida"]}', '', '| Peça | C | L | Qtd | Material | Fita (m) |', '|---|---:|---:|---:|---|---:|']
            L += [f'| {pn} | {num(c)} | {num(l)} | {q} | {k.replace("MDF ", "")} | {num(round(fm * q, 2), 2)} |' for pn, c, l, q, k, fm in i['pecas']]
            L += [f'| {fn} | | | {num(q, 2)} | {fk} | |' for fn, q, fk in i['ferr']]
            L += [f'| {mn} | {num(c)} | {num(l)} | {q} | {mk} (m²) | |' for mn, c, l, q, mk in i.get('m2', [])]
            L.append('')
        L.append('')
    return '\n'.join(L) + '\n'


if __name__ == '__main__':
    (R / 'QUANTITATIVO.md').write_text(relatorio(), encoding='utf-8')
    tot = chapas()
    print(f'{len(AMBIENTES)} ambientes · {len(ITENS)} itens · {sum(v[1] for v in tot.values())} chapas')
    for a in AMBIENTES: print(f'  {a:22s} {sum(1 for i in ITENS if i["amb"] == a):3d} itens  {sum(v[1] for v in chapas(a).values()):3d} chapas')
    for k, (m2, n) in sorted(tot.items()): print(f'  {k:34s} {m2:7.2f} m²  {n} chapas')
    for k, v in sorted(ferragens().items()): print(f'  {k:34s} {v:g}')
