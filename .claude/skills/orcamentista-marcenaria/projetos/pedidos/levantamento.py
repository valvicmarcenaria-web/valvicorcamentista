# -*- coding: utf-8 -*-
"""PEDIDOS — quantitativo de INSUMOS por cliente e por ambiente (sem preço)  [12/12/2026]

Clientes: Raquel Franco · Sandra Duarte · Attos Henrique (Costa Laguna) · Alexandre e Gisele.
Peças em _lev_<cliente>.py sobre base.py; a leitura de cada projeto em _leitura-<cliente>.md.
Chapa 275 × 185 a 80% (4,07 m² útil), número CHEIO por material × espessura POR CLIENTE (uma obra, um plano de
corte). Fita de borda: arestas + 10%. Só insumo: serviço (usinagem, cava, recorte) fica fora da lista de compra.
Roda: python3 levantamento.py → imprime o resumo.
"""
import collections, math, pathlib, sys

R = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(R))
import base

CLIENTES = [('Raquel Franco', '_lev_raquel'), ('Sandra Duarte', '_lev_sandra'),
            ('Attos Henrique · Costa Laguna', '_lev_attos'), ('Alexandre e Gisele', '_lev_alexandre_gisele')]
PENDENTE = {}
CHAPAS_FIX = {}     # (cliente, material) → nº de chapas fixado pelo Jonathan


def _duvidas(mod):
    """As dúvidas numeradas da leitura (_leitura-<cliente>.md, seção "## Dúvidas"), sem a marcação."""
    import re
    f = R / ('_leitura-' + mod[5:].replace('_', '-') + '.md')
    if not f.exists(): return []
    out, dentro = [], False
    for ln in f.read_text().splitlines():
        if ln.startswith('## '): dentro = ln.startswith('## Dúvidas'); continue
        if not dentro: continue
        if re.match(r'^\d+\.', ln): out.append(re.sub(r'^\d+\.\s*', '', ln))
        elif ln.strip() and out and ln.startswith((' ', '\t')): out[-1] += ' ' + ln.strip()
    return [x.replace('**', '') for x in out]


for cli, mod in CLIENTES:
    if not (R / f'{mod}.py').exists():
        continue
    n0 = len(base.ITENS)
    m = __import__(mod)
    for it in base.ITENS[n0:]:
        it['cliente'] = cli
    PENDENTE[cli] = getattr(m, 'PENDENTE', None) or _duvidas(mod)
    for k, n in getattr(m, 'CHAPAS', {}).items():
        CHAPAS_FIX[(cli, k)] = n
ITENS = base.ITENS

# ⭐ [Jonathan 12/12/2026] tecido: arredonda para o metro cheio e mais 1 m de sobra por segurança (por cliente)
for _cli in {i['cliente'] for i in ITENS}:
    _its = [i for i in ITENS if i['cliente'] == _cli and any(k == 'Tecido do estofado' for *_x, k in i['ferr'])]
    if _its:
        _tot = sum(q for i in _its for _n, q, k in i['ferr'] if k == 'Tecido do estofado')
        base.F(_its[-1], 'Tecido · arredondamento para o metro cheio + 1 m de sobra (m)',
               round(math.ceil(round(_tot, 4)) + 1 - _tot, 2), 'Tecido do estofado')
CLI = [c for c, _ in CLIENTES if any(i['cliente'] == c for i in ITENS)]

AREA, APROV = 2.75 * 1.85, 0.80
UTIL = AREA * APROV
PERDA_FITA = 0.10

SERVICO = {'Usinagem de ripa', 'Usinagem de moldura', 'Cava usinada', 'Recorte de espelho', 'Recorte em CNC',
           'Recorte para spot', 'Furo de serra-copo', 'Estofado', 'Usinagem almofadada', 'Usinagem de curva'}
NOME = {'Dobradiça Hettich': 'Dobradiça Hettich com amortecimento', 'Corrediça Hettich': 'Corrediça oculta Hettich',
        'LED conjunto': 'Fita de LED 110 V com perfil', 'Suporte de prateleira': 'Suporte de prateleira (conjunto de 4)'}
UNID = {'Corrediça oculta Hettich': 'par', 'Suporte de prateleira (conjunto de 4)': 'prateleira',
        'Articulador Blum HK-xs': 'conjunto', 'Pé metálico': 'jogo',
        'Perfil de metalon anti-empeno': 'un', 'Suspensor de armário': 'par'}


def servico(k):
    return k in SERVICO or k.lower().startswith(('usinagem', 'recorte', 'serviço'))


def insumos(filtro=lambda it: True):
    """{(nome do insumo, unidade): quantidade} — ferragens, perfis, vidro, espuma, tecido…"""
    out = collections.defaultdict(float)
    for it in ITENS:
        if not filtro(it): continue
        for n, q, k in it['ferr']:
            if servico(k): continue
            nome = NOME.get(k, k)
            u = UNID.get(nome) or ('m²' if '(m²)' in n else 'm' if '(m' in n or k.startswith(('Perfil', 'Metalon', 'Tecido'))
                                   or 'LED' in k else 'un')
            out[(nome, u)] += q
        for n, c, l, q, k in it['m2']:
            if servico(k): continue
            out[(NOME.get(k, k), 'm²')] += c * l * q / 1e4
    return dict(out)


def chapas(cli):
    m2 = collections.defaultdict(float)
    fita = collections.defaultdict(float)
    for it in ITENS:
        if it['cliente'] != cli: continue
        for _n, c, l, q, k, fm in it['pecas']:
            m2[k] += c * l * q / 1e4
            fita[k] += fm * q * (1 + PERDA_FITA)
    return {k: (v, CHAPAS_FIX.get((cli, k), math.ceil(round(v / UTIL, 4))), fita[k]) for k, v in m2.items()}


def num(v, d=1):
    t = f'{v:,.0f}' if float(v).is_integer() else f'{v:,.{d}f}'
    return t.replace(',', '@').replace('.', ',').replace('@', '.')


if __name__ == '__main__':
    for cli in CLI:
        print(f'\n══ {cli}')
        for k, (a, n, f) in sorted(chapas(cli).items()):
            print(f'  {k:42} {num(a, 2):>7} m²  {n:3} chapa(s)  fita {num(f, 0):>6} m')
        for (k, u), q in sorted(insumos(lambda it: it['cliente'] == cli).items()):
            print(f'  {k:52} {num(q, 2):>8} {u}')
