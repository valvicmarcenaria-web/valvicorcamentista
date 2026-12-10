# -*- coding: utf-8 -*-
"""CONSULTÓRIO FLÁVIA COELHO — levantamento peça a peça  [10/12/2026]
Fonte: "PRJ_EXEC_FLAVIA_COELHO_rn.pdf", Rubia Nascimento, executivo de 12/2026, 10 folhas A4 (8 pranchas).
Legenda de marcenaria (prancha 1): 16 Mesa · 17 Aparador · 18 Maca · 19 Gaveteiro · 20 Gabinete.
Detalhes: mesa e aparador na prancha 8, maca na 7, gaveteiro na 6, gabinete na 4.
"≈" = medida lida pela escala ou premissa da casa (ver DÚVIDAS em levantamento.py).
⛔ FORA: logo em ACM, persianas, cadeiras, frigobar, lixeiras, espelho veneziano, dispensers, escada,
   barra de apoio, pintura (os filetes de parede e o cortineiro estão em dúvida, não no preço).
"""
from base import *

AMB = 'Consultório'


def grosso(it, nome, c, l, esp, mat, q=1, fita_borda=True):
    """Peça engrossada de `esp` cm: duas faces de 18 na cor + quadro de enchimento em Branco 15
    (tiras de 10 no perímetro). Fita só na borda aparente, uma volta."""
    P(it, f'{nome} · face', c, l, 2 * q, mat, 0)
    P(it, f'{nome} · enchimento', 2 * (c + l), 10, q, BR15, 0)
    if fita_borda: P(it, f'{nome} · borda de {esp:g} (fita larga)', 0, 0, q, mat, 2 * (c + l) / 100)


# ══ 16 · MESA (prancha 8) — tampo 225 × 60 × 5 de cantos arredondados, dois pés-painel ═════════
it = item(AMB, 'Mesa de atendimento em carvalho, tampo grosso de cantos arredondados e pés-painel',
          '225 × 60 × 75 · tampo de 5 · pés 40 × 70 × 5')
grosso(it, 'Tampo', 225, 60, 5, CH18)
grosso(it, 'Pé-painel', 70, 40, 5, CH18, q=2)
F(it, 'Usinagem dos cantos arredondados (un)', 4, 'Usinagem de canto')
F(it, 'Cantoneira de fixação tampo × pé (un)', 8, 'Suporte oculto')

# ══ 17 · APARADOR (prancha 8) — 4 portas de giro, pontas arredondadas, pés metálicos dourados ═══
# corpo 225 × 60; altura total 65 (≈ 10 de pé + 55 de caixa, a caixa inclui o tampo de 3)
it = item(AMB, 'Aparador em carvalho de quatro portas, pontas arredondadas, puxador passante e pés dourados',
          '225 × 60 × 65 · ≈ caixa 55 + pé 10 · tampo de 3')
A_AP, P_AP = 55, 60
grosso(it, 'Tampo', 225, 60, 3, CH18)
P(it, 'Base', 221, P_AP - 2, 1, CH18, 2.21 + 2 * 0.58)
P(it, 'Lateral (ponta)', A_AP - 3, 40, 2, CH18, 2 * 0.52)                # trecho reto da ponta, 40 entre curvas
P(it, 'Divisória', A_AP - 5, P_AP - 3, 1, BR15, 0.50)
P(it, 'Fundo', 221, A_AP - 3, 1, BR6, 0)                               # encostado na parede (vista 1)
P(it, 'Prateleira interna', 96, P_AP - 5, 2, BR15, 0.96)
F(it, 'Suporte de prateleira (jogo)', 2, 'Suporte de prateleira')
giro(it, 2, 49, A_AP - 5, CH18, pux='espaçado')                          # puxador passante: a folga de 2 é a pegada
giro(it, 2, 48.5, A_AP - 5, CH18, pux='espaçado')
F(it, 'Canto curvo raio 10, altura da caixa (un)', 4, 'Canto curvo')       # ⚠ ESTIMADO: MDF curvado na cor
F(it, 'Pés metálicos dourados (jogo)', 1, 'Pé metálico')

# ══ 18 · MACA (prancha 7) — caixa 205 × 80 × 75 em Verde Jade, estofado com cabeceira articulada ══
it = item(AMB, 'Maca clínica em Verde Jade com estofado caramelo, cabeceira articulada a pistão e rodízios',
          '205 × 80 × 75 · topo de 10 · pernas-painel de 10 · cabeceira 55 · rodízio 5')
P(it, 'Tampo da caixa (sob o estofado)', 205, 80, 1, VJ18, 2 * (205 + 80) / 100)
P(it, 'Saia do tampo (frente e costas)', 205, 10, 2, VJ18, 2 * 2.05)
P(it, 'Saia do tampo (cabeceiras)', 76, 10, 2, VJ18, 2 * 0.76)
grosso(it, 'Perna-painel', 60, 80, 10, VJ18, q=2)                       # 10|185|10 na vista frontal
P(it, 'Costas (fechamento sob o tampo)', 185, 60, 1, VJ18, 2 * 1.85)    # foto: fundo verde atrás do gaveteiro
P(it, 'Base de rodízio (travessa)', 80, 10, 2, VJ18, 2 * 0.8)
P(it, 'Estofado · base fixa', 146, 74, 1, VJ18, 0)   # na chapa de Verde já aberta
P(it, 'Estofado · base da cabeceira', 55, 74, 1, VJ18, 0)   # na chapa de Verde já aberta
M2(it, 'Estofado clínico caramelo, corvin hospitalar (m²)', 201, 74, 1, 'Estofado')
F(it, 'Pistão a gás bloqueável, acionamento manual (un)', 1, 'Pistão bloqueável')     # ⚠ ESTIMADO
F(it, 'Dobradiça piano / articulação da cabeceira (un)', 1, 'Articulação de cabeceira')  # ⚠ ESTIMADO
F(it, 'Suporte metálico para rolo de papel (un)', 1, 'Suporte de rolo')                 # ⚠ ESTIMADO
F(it, 'Rodízio com trava, carga de maca (un)', 6, 'Rodízio com trava')                   # ⚠ ESTIMADO
F(it, 'Reforço metálico do leito (quadro)', 1, 'Reforço metálico')                      # ⚠ ESTIMADO

# ══ 19 · GAVETEIRO (prancha 6) — 50 × 60 × 60, três gavetas, cava, rodízios de silicone ═════════
it = item(AMB, 'Gaveteiro volante em Verde Jade de três gavetas com puxador cava e rodízios de silicone',
          '50 × 60 × 60 · caixa 55 + rodízio 5 · frentes 46 × 14')
caixa(it, 50, 55, 60, VJ18, base_ext=True, topo_ext=True, fundo=False)
P(it, 'Fundo aparente', 48, 53, 1, VJ18, 0)                            # volante: as costas aparecem
gavetas(it, 3, 46, 14, 55, VJ18, pux='cava')
F(it, 'Rodízio de silicone com trava (un)', 4, 'Rodízio de silicone')     # ⚠ ESTIMADO

# ══ 20 · GABINETE (prancha 4) — 50 × 60 × 60, um gavetão com tranca, cava, rodízios ═════════════
it = item(AMB, 'Gabinete volante em Verde Jade com gavetão de tranca, puxador cava e rodízios de silicone',
          '50 × 60 × 60 · caixa 55 + rodízio 5 · frente 46 × 48')
caixa(it, 50, 55, 60, VJ18, base_ext=True, topo_ext=True, fundo=False)
P(it, 'Fundo aparente', 48, 53, 1, VJ18, 0)
gavetas(it, 1, 46, 48, 55, VJ18, pux='cava', nome='Gavetão')
F(it, 'Tranca com chave (un)', 1, 'Fechadura com chave')
F(it, 'Rodízio de silicone com trava (un)', 4, 'Rodízio de silicone')     # ⚠ ESTIMADO
