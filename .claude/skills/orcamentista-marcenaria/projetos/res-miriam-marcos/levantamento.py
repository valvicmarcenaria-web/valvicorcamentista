# -*- coding: utf-8 -*-
"""RES. MIRIAM E MARCOS — levantamento de material (sem preço)  [04/12/2026]

Fonte: "RES_MM_CADERNO_DE_PROJETO.pdf", Distinto Arquitetura (Esther Sousa), executivo R00 de 03/12/2026,
10 folhas A4 · R. Maria Ferreira da Silva, 309 · Fernão Dias · BH. Marcenaria nas vistas 01 a 06 (folhas 04 a 08).
Tabela de marcenaria (folha 01):
  M01 Quarto  · painel em MDF Areia Guararapes com porta de giro mimetizada, puxador cava, junta seca,
                rodapé metálico em L, tranca e chave.
  M02 Closet  · armário com fundo em MDF Branco TX e 9 prateleiras em L.
  M03 Closet  · closet em Branco TX: gavetas, sapateiras, cabideiros, prateleiras, cabideiros e prateleiras em L.
  M04 Sala    · armário sob a escada em Areia Guararapes, tampo em Itapuã Duratex, 4 portas de giro com
                puxador cava e prateleira removível ("oratório" na vista 06).
⚠ Leitura do closet (ver DÚVIDAS no fim): parede longa (vista 04) de 347 e as duas cabeceiras (vistas 05) de 162.
  O bloco de sapateiras sob a escada aparece na vista 04 (60 + 42) e na vista 05 direita (70 + 27): contado UMA vez.
Regra de chapa da casa: 275 × 185 a 80% de aproveitamento, número cheio por cor × espessura por ambiente. Fita +10%.
Roda: `python3 levantamento.py` → imprime o resumo e grava QUANTITATIVO.md.
"""
import math, sys, pathlib, collections
R = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(R))
from base import *

AR18, AR15 = 'MDF Areia Guararapes 18', 'MDF Areia Guararapes 15'
IT18 = 'MDF Itapuã Duratex 18'


def cabideiro(it, n, L, nome='Cabideiro'):
    F(it, f'{nome} (barra de {L:g})', n, 'Cabideiro')


def prat_L(it, n, a, b, prof, k=BR15):
    """Prateleira em L: duas peças, a segunda descontando a profundidade da primeira."""
    P(it, 'Prateleira em L · braço 1', a, prof, n, k, a / 100)
    P(it, 'Prateleira em L · braço 2', b - prof, prof, n, k, (b - prof) / 100)
    F(it, 'Fixação da prateleira em L', n, 'Fixação invisível')


def sapateiras(it, n, l, prof):
    """Gaveta-sapateira baixa: frente, laterais baixas e fundo vazado."""
    li = l - 6.6
    P(it, 'Sapateira · frente', l, 12, n, BR18)
    P(it, 'Sapateira · lateral', prof - 5, 7, 2 * n, BR15, (prof - 5) / 100)
    P(it, 'Sapateira · traseira', li, 7, n, BR15, li / 100)
    P(it, 'Sapateira · fundo', li + 1, prof - 6, n, BR6, 0)
    F(it, 'Corrediça · sapateira', n, 'Corrediça Hettich')
    for _ in range(n): puxador(it, l, 'cava')


def torre(it, L, A, P_, ndiv=0, lat_ext=0):
    """Closet em Branco TX: tudo na mesma cor, laterais de 18, base e teto de 15."""
    P(it, 'Lateral', A, P_, 2, BR18, A / 100)
    if ndiv: P(it, 'Divisória', A - 3, P_ - 1, ndiv, BR18, (A - 3) / 100)
    P(it, 'Base', L - 3.6, P_, 1, BR15, (L - 3.6) / 100)
    P(it, 'Teto', L - 3.6, P_, 1, BR15, (L - 3.6) / 100)
    P(it, 'Fundo', L - 2, A - 2, 1, BR6, 0)
    P(it, 'Rodapé recuado', L, 5, 1, BR15, 0)


# ══ M01 · QUARTO — painel com porta de giro mimetizada (vista 01) ═══════════
it = item('Quarto', 'M01 · Painel em Areia com porta de giro mimetizada, junta seca e rodapé metálico', '186 × 287')
P(it, 'Painel fixo (à esquerda da porta)', 208, 111, 1, AR18, (208 + 111) / 100)
P(it, 'Faixa superior, acima da junta seca', 186, 76, 1, AR18, (186 + 76) / 100)
P(it, 'Sarrafo de fixação', 287, 10, 3, BR15, 0)
P(it, 'Marco da porta (montantes e travessa)', 208, 15, 2, AR18, 2 * 2.08)
P(it, 'Marco da porta · travessa', 70, 15, 1, AR18, 0.70)
# porta de 4,5 cm (det. puxador): duas faces de 15 em Areia e núcleo de 15
P(it, 'Porta mimetizada · faces', 208, 62, 2, AR15, 2 * (2.08 + 0.62))
P(it, 'Porta mimetizada · núcleo', 208, 62, 1, BR15, 0)
F(it, 'Dobradiça da porta mimetizada', 4, 'Dobradiça Hettich')
F(it, 'Puxador cava usinado na porta (m)', 2.08, 'Cava usinada')
F(it, 'Fechadura com tranca e chave', 1, 'Fechadura com chave')          # ⚠ chave nova, a cotar
F(it, 'Rodapé metálico em L (m)', 1.86, 'Perfil de proteção de piso')

# ══ M02 · CLOSET — armário com fundo e 9 prateleiras em L (vistas 02 e 03) ═══
it = item('Closet', 'M02 · Armário aberto com fundo em Branco TX e 9 prateleiras em L', '109 + 99 × 287 × 35')
P(it, 'Fundo (vista 02)', 287, 109, 1, BR15, 0)
P(it, 'Fundo (vista 03)', 287, 99, 1, BR15, 0)
prat_L(it, 9, 109, 99, 35, BR18)
P(it, 'Base com rodapé', 109, 35, 1, BR18, 1.09)
P(it, 'Base com rodapé · braço 2', 64, 35, 1, BR18, 0.64)

# ══ M03 · CLOSET — parede longa (vista 04) ══════════════════════════════════
it = item('Closet', 'M03 · Bloco sob a escada: gaveta, 4 sapateiras, prateleiras e coluna de prateleiras em L', '102 × ≈120 × 60')
torre(it, 60, 120, 60)
gavetas(it, 1, 60, 14, 60, BR18, pux='cava')
sapateiras(it, 4, 60, 60)
prat(it, 2, 60, 60, BR18)
P(it, 'Tampa do fundo falso abaixo da gaveta', 57, 57, 1, BR15, 0.57)
P(it, 'Coluna em L · lateral', 120, 42, 1, BR18, 1.20)
prat_L(it, 3, 42, 60, 42, BR18)
cabideiro(it, 1, 42, 'Cabideiro em L')

it = item('Closet', 'M03 · Dois módulos centrais: cabideiro, prateleiras e 5 gavetas cada', '186 × 270 × 60')
torre(it, 186, 255, 60, ndiv=1)
for _ in range(2):
    gavetas(it, 5, 80, 16, 60, BR18, pux='cava')
    prat(it, 2, 80, 60, BR18)
    cabideiro(it, 1, 80)

it = item('Closet', 'M03 · Canto da parede longa: prateleiras e cabideiros em L', '60 + 48 × 270 × 60')
P(it, 'Lateral', 255, 60, 1, BR18, 2.55)
prat_L(it, 2, 78, 60, 60, BR18)
cabideiro(it, 2, 78, 'Cabideiro em L')

# ══ M03 · CLOSET — cabeceira de cima (vista 05 esquerda) ═══════════════════
it = item('Closet', 'M03 · Parede curta: canto com 5 gavetas, cabideiro longo e coluna com gaveta', '162 × 270 × 60')
torre(it, 162, 255, 60, ndiv=2)
gavetas(it, 5, 60, 16, 60, BR18, pux='cava')
prat_L(it, 2, 60, 102, 60, BR18)
cabideiro(it, 1, 50, 'Cabideiro em L'); cabideiro(it, 1, 47)
prat(it, 2, 47, 60, BR18)
gavetas(it, 1, 47, 28, 60, BR18, pux='cava')

# ══ M03 · CLOSET — cabeceira de baixo, sob a escada (vista 05 direita) ══════
it = item('Closet', 'M03 · Parede curta sob a escada: canto com 5 gavetas, prateleira e cabideiro em L', '60 × 270 × 60')
torre(it, 60, 255, 60)
gavetas(it, 5, 60, 16, 60, BR18, pux='cava')
prat(it, 1, 60, 60, BR18)
cabideiro(it, 1, 60, 'Cabideiro em L')
P(it, 'Fechamento inclinado sob a escada', 114, 60, 1, BR18, 1.14)

# ══ M04 · SALA — armário e oratório sob a escada (vista 06) ═════════════════
it = item('Sala', 'M04 · Armário sob a escada com 4 portas cava, prateleira removível e tampo Itapuã; painel do oratório', '191 × 47 × 60 · painel até 166')
P(it, 'Lateral', 42, 60, 2, AR18, 2 * (0.42 + 0.60))
P(it, 'Divisória', 39, 59, 1, BR15, 0.39)
P(it, 'Base', 187, 60, 1, BR15, 1.87)
P(it, 'Fundo', 189, 40, 1, BR6, 0)
P(it, 'Rodapé recuado', 191, 5, 1, AR18, 0)
giro(it, 4, 47, 35, AR18, pux='cava')
P(it, 'Prateleira removível', 186, 55, 1, BR15, 1.86)
P(it, 'Tampo em Itapuã', 191, 60, 1, IT18, 1.91 + 1.20)
P(it, 'Painel do oratório (triângulo sob a escada, cortado de dois retângulos)', 166, 96, 2, AR18, 2.25 + 1.19)
P(it, 'Sarrafo de fixação do painel', 166, 10, 3, BR15, 0)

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


DUVIDAS = [
 'Closet: o bloco de sapateiras sob a escada aparece na vista 04 (60 + 42) e na vista 05 da direita (70 + 27). Contei uma vez só, com as medidas da vista 04.',
 'Closet: os cantos de 60 das cabeceiras foram lidos como módulos próprios, com 5 gavetas cada. O canto da parede longa (vista 04, à direita) ficou só com prateleiras e cabideiros em L. Confirmar se algum canto se repete entre as vistas.',
 'M01: a porta mimetizada tem 4,5 cm (det. puxador), lida como duas faces de 15 em Areia e núcleo de 15. A espessura do painel fixo não está cotada: adotei 18.',
 'M01: tranca e chave não têm preço na base (chave nova: Fechadura com chave).',
 'M02: fundo e prateleiras sem espessura indicada. Adotei 15 no fundo e 18 nas prateleiras (cota de 2 na vista).',
 'M04: o painel triangular do oratório (Areia, sob a escada) foi contado como dois retângulos, por causa do corte. Confirmar se o painel é de Areia ou se a parede fica pintada.',
 'M04: tampo em Itapuã Duratex. Adotei 18 mm; a vista sugere 2 a 3 cm.',
 'Itapuã Duratex e Areia Guararapes: conferir se existem em 15 e em 18 no fornecedor.',
]


def relatorio():
    L = ['# Res. Miriam e Marcos — quantitativo de material', '',
         'Sem preço. Chapa 275 × 185 a 80%, número cheio por cor × espessura em cada ambiente. Fita com 10% de perda. '
         'Fonte: caderno executivo da Distinto Arquitetura, R00 de 03/12/2026.', '',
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
    L += ['## Dúvidas para a arquiteta', ''] + [f'{i}. {d}' for i, d in enumerate(DUVIDAS, 1)]
    return '\n'.join(L) + '\n'


if __name__ == '__main__':
    (R / 'QUANTITATIVO.md').write_text(relatorio(), encoding='utf-8')
    tot = chapas()
    print(f'{len(AMBIENTES)} ambientes · {len(ITENS)} itens · {sum(v[1] for v in tot.values())} chapas')
    for k, (m2, n) in sorted(tot.items()): print(f'  {k:28s} {m2:7.2f} m²  {n} chapas')
    for k, v in sorted(ferragens().items()): print(f'  {k:28s} {v:g}')
    for k, v in sorted(fita().items()): print(f'  fita {k:23s} {v:.1f} m')
