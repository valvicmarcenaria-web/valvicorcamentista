# -*- coding: utf-8 -*-
"""CASA JÓRIA E LEANDRO — levantamento grupo D  [09/12/2026]
Folhas 26 (Quarto Laís: guarda-roupa de canto em L, mesa de cabeceira, prateleiras suspensas),
27 (Quarto casal: armário + rack + espelho + painel ripado; painel da cabeceira) e
28 (Quarto casal: guarda-roupa de correr com coluna de nichos, espelho e penteadeira,
guarda-roupa de 6 portas de giro, cabeceira estofada, mesas de cabeceira, painéis frisados).
Projeto Gabriela Viana nº 180-2026. Leitura completa em _leitura-D.md. "≈" = estimado pela escala.
Pé-direito 254 (cortes 12 a 14). Notas das folhas: interior dos armários em BRANCO (exceto nichos);
puxador cava chanfrado 45°.
⚠ A cabeceira estofada da Laís (arcos sobre painel liso Branco, 195 × 120) aparece na 26, mas é
   lançada pelo grupo C (_lev_C.py). A mesa de cabeceira da Laís (folha 25 det. 4 e folha 26) é lançada AQUI.
⛔ FORA: cama, TV, interruptores/pontos elétricos, cortinas, tapetes.
"""
from base import *


# ── helpers do grupo D ──────────────────────────────────────────────────
def div5(it, n, a, prof, mat):
    """Divisória de 5 cm entre prateleiras grossas: duas faces de 15 + frente + enchimento."""
    P(it, 'Divisória 5 cm · face', a, prof, 2 * n, mat, 0)
    P(it, 'Divisória 5 cm · frente', a, 5, n, mat, 2 * a / 100)
    P(it, 'Divisória 5 cm · enchimento', a, 10, n, BR15, 0)


def esculpido(it, n, comp):
    """Puxador esculpido vertical (cava 45° usinada na porta), 1 por par de portas — mesmo critério do grupo C."""
    F(it, f'Puxador esculpido vertical {comp:g} cm (1 por par de portas)', round(n * comp / 100, 2), 'Cava usinada')


def friso(it, nome, metros):
    F(it, nome, round(metros, 2), 'Usinagem de friso')


def espelho(it, nome, l, a, q=1):
    F(it, nome, round(q * l * a / 1e4, 2), 'Espelho prata colado')


def suspensa(it, n):
    F(it, 'Suporte oculto (peça suspensa)', n, 'Suporte oculto')


def base_recuada(it, L, prof, mat, alt=5):
    """Base recuada de 5 (mesas de cabeceira): frente na cor, laterais e traseira em Branco."""
    P(it, 'Base recuada · frente', L, alt, 1, mat, L / 100)
    P(it, 'Base recuada · traseira', L, alt, 1, BR15, 0)
    P(it, 'Base recuada · laterais', prof, alt, 2, BR15, 0)


def mesa_cab(it, L, A, prof, mat, gav, lat4=True):
    """Mesa de cabeceira: caixa na cor (tampo e base aparentes), laterais de 4 cm (2 × 18),
    gavetas embutidas no quadro, base recuada de 5. gav = [(altura, nome), ...]"""
    caixa(it, L, A, prof, mat, base_ext=True, topo_ext=True)
    if lat4: P(it, 'Engrosso da lateral (lateral de 4 cm)', A, prof, 2, mat, (A + prof) / 100)
    li = L - (8 if lat4 else 3.6)
    for a, nome in gav:
        gavetas(it, 1, li, a, prof - 3, mat, nome=nome)
    base_recuada(it, L - 10, prof - 10, mat)


# ══ QUARTO LAÍS (folha 26; mesa de cabeceira também na folha 25 det. 4) ══════════════════
it = item('Quarto Laís', 'Guarda-roupa de canto em L: 6 portas de giro Arenas (puxador esculpido) '
          '+ 2 portas de giro em espelho, nichos, 3 cabideiros, 8 gavetas e 5 sapateiras',
          '165 + 163 × 252 × 60')
# perna A (vista 2): 51 + 51 + canto de 60 · perna B (vista 3): 51 + 51 (+ 60 da perna A)
caixa(it, 165, 242, 60, AN18, ndiv=2, lat_ext=1)          # ponta livre aparente; canto contra a parede
caixa(it, 105, 242, 60, AN18, ndiv=1, lat_ext=1)          # ponta livre aparente; encosta na perna A
P(it, 'Rodapé 10 (frentes das duas pernas)', 105, 10, 2, AN18, 1.05)
giro(it, 6, 25.5, 242, AN18, pux='espaçado')              # 2 portas por módulo de 51
esculpido(it, 3, 100)                                      # ≈100 (igual à Júlia, folha 25)
F(it, 'Porta de giro em espelho com quadro (m²)', round(2 * 0.255 * 2.42, 2), 'Porta de espelho')
F(it, 'Dobradiça (portas de espelho)', 2 * ndob(242), 'Dobradiça Hettich')
interno(it, 49, 57, prat=3, cab=1, gav=[(17, 49)] * 3 + [(15, 49)])   # A1 (portas de espelho): nichos 37/32, cab. 104, 4 gavetas
interno(it, 49, 57, prat=2, cab=1)                                      # A2: nichos 37/32, cabideiro até embaixo
interno(it, 49, 57, prat=3, cab=1, gav=[(17, 49)] * 3 + [(15, 49)])   # B1: idem A1
interno(it, 49, 57, prat=4, sap=5)                                      # B2: nichos 47/28/28/28 + 5 sapateiras

it = item('Quarto Laís', 'Mesa de cabeceira Arenas, 1 gavetão + 1 gaveta + nicho em Lâmina Dourada, '
          'cantos arredondados, base recuada', '75 × 45 × 35')
caixa(it, 75, 40, 35, AN18, ndiv=1, base_ext=True, topo_ext=True)
gavetas(it, 1, 36, 38, 32, AN18, nome='Gavetão')
gavetas(it, 1, 35, 20, 32, AN18)
P(it, 'Nicho · base em Lâmina Dourada', 35, 32, 1, LD15, 0.35)
P(it, 'Nicho · forro do teto e laterais em Lâmina Dourada', 32, 18, 3, LD6, 0)
P(it, 'Nicho · fundo em Lâmina Dourada', 35, 18, 1, LD6, 0)
base_recuada(it, 65, 25, AN18)

it = item('Quarto Laís', 'Prateleiras suspensas de 5 cm em Arenas (3 níveis, 3 divisórias), cantos '
          'arredondados, suporte metálico invisível, LED ao fundo', '191 × 75 × 25')
prat_grossa(it, 3, 191, 25, AN15, led=False, invis=False)
div5(it, 3, 30, 25, AN15)
F(it, 'Suporte metálico invisível (4 por prateleira)', 12, 'Suporte oculto')
led(it, round(3 * 1.91, 2))                               # cava ao fundo sob as 3 prateleiras


# ══ QUARTO CASAL (folhas 27 e 28) ══════════════════════════════════════════════════════
it = item('Quarto casal', 'Armário alto Gianduia ao lado do rack, 1 porta de giro, 5 prateleiras internas',
          '50 × 254 × 50')
caixa(it, 50, 249, 50, GI18)
giro(it, 1, 50, 249, GI18)
prat(it, 5, 46, 50)

it = item('Quarto casal', 'Rack Gianduia, 4 gavetões + 8 gavetas, puxador cava 45°, base recuada 5 '
          '(também sob o armário)', '200 × 85 × 50')
caixa(it, 200, 80, 50, GI18, ndiv=3, lat_ext=1, topo_ext=True)
gavetas(it, 4, 50, 22, 47, GI18)
gavetas(it, 4, 50, 19, 47, GI18)
gavetas(it, 4, 50, 39, 47, GI18, nome='Gavetão')
P(it, 'Base recuada 5 · frente (rack + armário)', 245, 5, 1, GI18, 2.45)
P(it, 'Base recuada 5 · traseira e travessas', 245, 5, 1, BR15, 0)
P(it, 'Base recuada 5 · travessas', 40, 5, 6, BR15, 0)

it = item('Quarto casal', 'Espelho lapidado colado na parede ao lado do rack', '72 × 244')
espelho(it, 'Espelho simples lapidado colado na parede (m²)', 72, 244)

it = item('Quarto casal', 'Painel ripado Arenas, ripas de 2 a cada 2 cm, ao lado do espelho', '38 × 244')
ripado(it, 38, 244, AN18, ripa=2, vao=2)

it = item('Quarto casal', 'Painel da cabeceira Gianduia: laterais lisas com friso de 2 cm + centro '
          'frisado (frisos de 2 a cada 4 cm) acima da cabeceira', '300 × 254')
painel(it, 300, 254, GI18, nome='Painel de parede · cabeceira')
friso(it, 'Frisos verticais das laterais (2 × 2,54 m)', 2 * 2.54)
friso(it, 'Frisado central 173 × 127: 44 frisos (m)', 44 * 1.27)

it = item('Quarto casal', 'Cabeceira estofada em 6 módulos (3 × 2) sobre o painel', '173 × 128')
P(it, 'Base dos módulos estofados', 64, 57.7, 6, BR15, 0)
F(it, 'Estofamento da cabeceira (m²)', round(1.73 * 1.28, 2), 'Estofamento em linho')

it = item('Quarto casal', 'Mesa de cabeceira esquerda Arenas, 2 gavetas, puxador cava 45°, base recuada',
          '53 × 58 × 35')
mesa_cab(it, 53, 53, 35, AN18, [(26, 'Gaveta'), (24, 'Gaveta')])

it = item('Quarto casal', 'Mesa de cabeceira direita Arenas, 2 gavetões, puxador cava 45°, base recuada',
          '65 × 58 × 35')
mesa_cab(it, 65, 53, 35, AN18, [(26, 'Gavetão'), (24, 'Gavetão')])

it = item('Quarto casal', 'Guarda-roupa de correr Arenas (2 portas de 107), 3 cabideiros, 8 gavetas, '
          '5 sapateiras; fundo aparente para o quarto em Arenas com 2 frisos de 2 cm',
          '250 × 254 × 60')
caixa(it, 220, 244, 60, AN18, ndiv=3, lat_ext=0, fundo=False)   # corpo de 4 × 52; a coluna de nichos (30) é o item seguinte
P(it, 'Rodapé 10', 220, 10, 1, AN18, 2.2)
P(it, 'Porta de correr', 242, 107, 2, AN18)
F(it, 'Sistema de correr (folha)', 2, 'Sistema de correr Dominus')
P(it, 'Fundo aparente com frisos (face do quarto, 165 visíveis)', 254, 82.5, 2, AN18, 2.54)
friso(it, 'Frisos de 2 cm no fundo aparente (2 × 2,54 m)', 2 * 2.54)
P(it, 'Fundo (trecho escondido atrás da parede da cabeceira)', 85, 242, 1, BR6, 0)
interno(it, 50, 57, prat=2, cab=1)                                   # mód. 1: nichos 36/30, cabideiro 171
interno(it, 50, 57, prat=3, cab=1, gav=[(17, 50)] * 4)               # mód. 2: nichos, cabideiro 104, 4 gavetas
interno(it, 50, 57, prat=3, cab=1, gav=[(17, 50)] * 4)               # mód. 3: idem
interno(it, 50, 57, prat=4, sap=5)                                   # mód. 4: nichos 43/28/28/28 + 5 sapateiras

it = item('Quarto casal', 'Coluna de 5 nichos Arenas na ponta do guarda-roupa de correr, fundo Gianduia, '
          'LED ao fundo em cada nicho', '60 × 254 × 28')
P(it, 'Lateral da coluna (4 cm = 2 × 18)', 254, 28, 4, AN18, (254 + 28) / 100)
P(it, 'Prateleira / base / teto dos nichos', 52, 28, 6, AN18, 0.52)
P(it, 'Faixa de fechamento (14 em cima e embaixo)', 52, 14, 2, AN18, 0.52)
P(it, 'Fundo dos nichos em Gianduia', 226, 52, 1, GI15, 0)
led(it, round(5 * 0.52, 2))

it = item('Quarto casal', 'Espelho lapidado com LED nas laterais + penteadeira suspensa a 80 do piso '
          'em Gianduia, 2 gavetas (fim do corredor do closet)', '71 × 174 (espelho) · 71 × 15 × 38')
espelho(it, 'Espelho simples lapidado (m²)', 63, 174)
led(it, round(2 * 1.74, 2))
P(it, 'Penteadeira · tampo e base', 71, 38, 2, GI18)
P(it, 'Penteadeira · laterais', 11.4, 38, 2, GI18, 0.38)
P(it, 'Penteadeira · travessa traseira', 67.4, 11.4, 1, BR15, 0)
gavetas(it, 1, 35, 11.4, 35, GI18)
gavetas(it, 1, 36, 11.4, 35, GI18)
suspensa(it, 2)

it = item('Quarto casal', 'Guarda-roupa 6 portas de giro Arenas, puxadores esculpidos (133), nichos, '
          '2 cabideiros, 8 gavetas e 5 sapateiras', '165 × 254 × 51')
caixa(it, 165, 244, 51, AN18, ndiv=2, lat_ext=1)
P(it, 'Rodapé 10', 165, 10, 1, AN18, 1.65)
giro(it, 6, 27.5, 244, AN18, pux='espaçado')
esculpido(it, 3, 133)
interno(it, 50, 48, prat=4, sap=5)                                   # col. 1: nichos 43/28/28/28 + 5 sapateiras
interno(it, 50, 48, prat=2, cab=1, gav=[(17, 50)] * 4)               # col. 2: nicho 69, cabideiro 104, 4 gavetas
interno(it, 50, 48, prat=2, cab=1, gav=[(17, 50)] * 4)               # col. 3: idem
