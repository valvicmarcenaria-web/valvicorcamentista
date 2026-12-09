# -*- coding: utf-8 -*-
"""CASA JÓRIA E LEANDRO — levantamento grupo C  [09/12/2026]
Folhas 23 (prateleiras da Despensa; mesa, gaveteiro, aéreo e caixa de tomadas do Escritório),
24 (mesa e armário do Escritório; mesa, painel, aéreo e torre do Quarto Júlia) e
25 (painel e guarda-roupa do Quarto Júlia; penteadeira e cabeceira do Quarto Laís).
Projeto Gabriela Viana nº 180-2026. Leitura completa em _leitura-C.md. "≈" = estimado pela escala.
Ambientes pela planta 11: o ESCRITÓRIO é um cômodo próprio (quarto de cima à esquerda, com mesa em L,
cadeira de escritório, sofá-cama e o guarda-roupa de 182); Quarto Júlia (embaixo à esquerda) e
Quarto Laís (em cima à direita) são os outros dois quartos.
Notas das folhas: interior dos armários em BRANCO (exceto nichos); puxador cava chanfrado 45°.
⛔ FORA: cadeira, sofá-cama, cortina; pontos elétricos (só a caixa de tomadas embutida entra).
⚠ Quarto Laís: guarda-roupa, prateleiras e mesa de cabeceira ficam com o grupo D (folha 26).
   A cabeceira estofada da Laís aparece inteira na 26 e só em parte na 25: lançada AQUI (ver Dúvida 14).
"""
import math
from base import *

PE_DIREITO = 254     # corte D-D (folha 13): aéreo 69 + 35 até o forro a 254


# ── helpers do grupo C ──────────────────────────────────────────────────
def tampo15(it, rets, mat, faixas_ap=(), faixas_int=()):
    """Tampo/mesa de 15 cm de espessura (caixa): face superior e inferior na cor (a de baixo aparece,
    mesa suspensa), faixas de 15 na cor nos lados sem gaveta e travessas internas em Branco."""
    for i, (c, l) in enumerate(rets, 1):
        P(it, f'Tampo · face superior (trecho {i})', c, l, 1, mat, 0)
        P(it, f'Tampo · face inferior (trecho {i})', c, l, 1, mat, 0)
    for c in faixas_ap:
        P(it, 'Tampo · faixa aparente 15', c, 15, 1, mat, 2 * c / 100)
    for c in faixas_int:
        P(it, 'Tampo · travessa interna 15', c, 12, 1, BR15, 0)


def suspensa(it, n):
    """Mesa/penteadeira suspensa: suporte metálico oculto na parede."""
    F(it, 'Suporte oculto da mesa suspensa', n, 'Suporte oculto')


def pux_ld(it, n, comp):
    """Puxador esculpido em Lâmina Dourada: peça em LD18 + usinagem do encaixe na porta."""
    P(it, 'Puxador esculpido em Lâmina Dourada', comp, 4, n, LD18, 2 * comp / 100)
    F(it, 'Usinagem do puxador esculpido (m)', round(n * comp / 100, 2), 'Cava usinada')


def area_arco(w, h):
    """Área de um arco (retângulo + meio círculo no topo), em m²."""
    r = w / 2
    return (w * (h - r) + math.pi * r * r / 2) / 1e4


def cabeceira_arcos(it, arcos, fundo=BR15):
    """Cabeceira estofada em arcos: base de MDF recortada por arco + estofamento em linho."""
    for w, h in arcos:
        P(it, f'Base do arco estofado {w}×{h}', h, w, 1, fundo, 0)
    F(it, 'Estofamento dos arcos (m²)', round(sum(area_arco(w, h) for w, h in arcos), 2),
      'Estofamento em linho')


def frisado(it, L, A, passo=4):
    """Usinagem de frisos verticais a cada `passo` cm num painel L × A (m de friso)."""
    n = int(L // passo)
    F(it, f'Frisos verticais a cada {passo} cm ({n} × {A / 100:g} m)', round(n * A / 100, 2), 'Usinagem de friso')


def caixa_tomadas(it, n=1):
    F(it, 'Caixa de tomadas embutida (3 tomadas + 1 rede)', n, 'Caixa de tomadas embutida')


# ══ DESPENSA (folha 23, detalhe 1) ═══════════════════════════════════════
it = item('Despensa', 'Prateleiras em L sem portas, 5 níveis, MDF Branco liso, suporte metálico invisível',
          '105 + 107 × 212 × 61/21')
# planta: braço largo 84+21 = 105 × 61 de prof.; braço estreito 107 × 21 (168 = 61 + 107 na outra parede)
P(it, 'Prateleira · braço largo (2 cm)', 105, 61, 5, BR18, (84 + 61) / 100)
P(it, 'Prateleira · braço estreito (2 cm)', 107, 21, 5, BR18, (107 + 21) / 100)
F(it, 'Suporte metálico invisível (2 por braço × 5 níveis)', 20, 'Suporte oculto')


# ══ ESCRITÓRIO (folha 23, vistas 1 e 2; isométrica e armário na folha 24) ═══
it = item('Escritório', 'Painel liso Gianduia Puro atrás da mesa, afastado 10 da parede (cava para cortina)',
          '265 × 110 × 10')
painel(it, 265, 110, GI18)
P(it, 'Retorno lateral do painel (afastamento de 10)', 110, 10, 2, GI18)

it = item('Escritório', 'Mesa em L suspensa a 80 do piso, tampo de 15, 4 gavetas, cantos arredondados',
          '160 × 50 + 170 × 70 × 15')
# trecho 1: 160 × 50 junto ao painel; trecho 2 (retorno na parede da direita): 120 × 70 (170 − 50)
tampo15(it, [(160, 50), (120, 70)], GI18,
        faixas_ap=(50, 70),                     # ponta esquerda e cabeça do retorno (frentes livres = gavetas)
        faixas_int=(160, 170, 50, 70))          # costas (painel/parede) e travessas entre gavetas
gavetas(it, 2, 45, 12, 45, GI18)                # frente do trecho 1 (45 + 45)
gavetas(it, 1, 61, 12, 60, GI18)                # retorno (61 + 60)
gavetas(it, 1, 60, 12, 60, GI18)
caixa_tomadas(it)
suspensa(it, 4)

it = item('Escritório', 'Gaveteiro suspenso sob a mesa, 3 gavetas (+ 1 no tampo), base recuada 5',
          '45 × 60 × 50')
caixa(it, 45, 55, 50, GI18, base_ext=True)
gavetas(it, 3, 45, 18, 48, GI18)
P(it, 'Base recuada 5 (efeito flutuante)', 35, 5, 1, GI18, 0.35)

it = item('Escritório', 'Aéreo 3 portas de giro + coluna de 2 nichos com fundo Lâmina Dourada, LED abaixo',
          '180 × 69 × 30')
caixa(it, 180, 69, 30, GI18, base_ext=True, topo_ext=True, fundo=False)   # fundo do aéreo a 150 do piso
P(it, 'Divisória portas | nichos (face do nicho)', 66, 29, 1, GI18, 0.66)
P(it, 'Fundo atrás das portas', 134, 67, 1, BR6, 0)
P(it, 'Prateleira do nicho', 43, 28, 1, GI18, 0.43)
P(it, 'Fundo dos nichos em Lâmina Dourada', 43, 67, 1, LD6, 0)
giro(it, 3, 45, 69, GI18)
prat(it, 1, 133, 30, BR18)
led(it, 1.80)

it = item('Escritório', 'Guarda-roupa 6 portas de giro Arenas, puxadores esculpidos (133), nichos, '
          'cabideiros, gavetas e 5 sapateiras', '182 × 254 × 60')
caixa(it, 182, 244, 60, AN18, ndiv=2)
P(it, 'Rodapé 10', 182, 10, 1, AN18, 1.82)
giro(it, 6, 30, 244, AN18, pux='esculpido')
F(it, 'Puxador esculpido vertical 133 cm (1 por par de portas)', round(3 * 1.33, 2), 'Cava usinada')
interno(it, 58, 57, prat=3, sap=5)              # coluna 1: 4 nichos (43/28/28/28) + 5 sapateiras de 21
interno(it, 58, 57, prat=2, cab=1, gav=[(17, 58)] * 4)   # coluna 2: nichos 43/28, cabideiro 100, 4 gavetas
interno(it, 58, 57, prat=2, cab=1, gav=[(17, 58)] * 4)   # coluna 3: idem


# ══ QUARTO JÚLIA (folha 24, planta 3 e vistas 1-2; folha 25, isométrica 1 e detalhe 2) ═══
it = item('Quarto Júlia', 'Painel liso Arenas com cabeceira estofada em 6 arcos', '168 × 140')
painel(it, 168, 140, AN18, nome='Painel liso (fundo da cabeceira)')
cabeceira_arcos(it, [(13, 95), (44, 129), (26, 108), (14, 125), (44, 140), (26, 112)])

it = item('Quarto Júlia', 'Painel frisado Arenas (frisos de 4) nas duas paredes da mesa', '111 + 104 × 140')
painel(it, 111, 140, AN18, nome='Painel frisado · parede da cabeceira')
painel(it, 104, 140, AN18, nome='Painel frisado · parede do aéreo')
frisado(it, 111, 125)                           # frisos acima e abaixo da mesa (140 − 15 do tampo)
frisado(it, 104, 125)

it = item('Quarto Júlia', 'Espelho em arco sobre o painel, LED atrás no contorno', '≈40 × ≈80')
P(it, 'Base do espelho (afasta da parede para o LED)', 80, 40, 1, BR15, 0)
F(it, 'Espelho em arco (m²)', 0.32, 'Espelho prata colado')
led(it, 1.85)

it = item('Quarto Júlia', 'Mesa em L suspensa a 80 do piso, tampo de 15, 3 gavetas, ponta arredondada (raio 25)',
          '167 × 50 + 104 × 56 × 15')
tampo15(it, [(167, 50), (54, 56)], AN18,
        faixas_ap=(65, 56),                     # ponta arredondada (50 + curva) e cabeça do retorno
        faixas_int=(167, 104, 50))
gavetas(it, 2, 43, 12, 45, AN18)
gavetas(it, 1, 50, 12, 50, AN18)
caixa_tomadas(it)
suspensa(it, 3)

it = item('Quarto Júlia', 'Aéreo sobre a mesa: 2 portas de giro + nicho com fundo Lâmina Dourada, LED',
          '104 × 114 × 30')
caixa(it, 104, 114, 30, AN18, base_ext=True, fundo=False)   # do 140 ao forro (254)
P(it, 'Prateleira portas | nicho (teto do nicho)', 101, 30, 1, AN18, 1.01)
P(it, 'Fundo atrás das portas', 102, 79, 1, BR6, 0)
P(it, 'Fundo do nicho em Lâmina Dourada', 102, 35, 1, LD6, 0)
giro(it, 2, 52, 79, AN18)
prat(it, 1, 100, 30, BR18)
led(it, 1.04)

it = item('Quarto Júlia', 'Torre do guarda-roupa: 2 portas Arenas com puxador esculpido Lâmina Dourada, '
          'nichos e 5 sapateiras', '61 × 254 × 60')
caixa(it, 61, 239, 60, AN18, lat_ext=1)        # o outro lado é a lateral de nichos (item seguinte)
P(it, 'Rodapé 15', 61, 15, 1, AN18, 0.61)
giro(it, 2, 30.5, 239, AN18, pux='esculpido')
pux_ld(it, 2, 100)
interno(it, 57, 57, prat=3, sap=5)              # nichos 38/28/28/28 + 5 sapateiras de 21

it = item('Quarto Júlia', 'Lateral do guarda-roupa: 3 nichos com fundo Lâmina Dourada + 1 porta Sal Rosa, LED',
          '60 × 254 × 20')
P(it, 'Lateral / requadro do nicho', 254, 20, 2, AN18)
P(it, 'Topo e base', 57, 20, 2, AN18, 1.14)
P(it, 'Prateleira dos nichos', 50, 20, 3, AN18, 1.5)
P(it, 'Fundo dos nichos em Lâmina Dourada', 151, 50, 1, LD6, 0)
P(it, 'Fundo atrás da porta', 65, 50, 1, BR6, 0)
P(it, 'Porta de giro Sal Rosa', 65, 50, 1, SR18)
F(it, 'Dobradiça', 2, 'Dobradiça Hettich')
puxador(it, 50, 'chanfrado')
prat(it, 1, 50, 20)
led(it, 1.0)

it = item('Quarto Júlia', 'Guarda-roupa de canto em L: 2 portas Arenas (puxador esculpido Lâmina Dourada) '
          '+ 2 portas de espelho', '141 × 144 × 254 · prof. 60/46')
# braço 1 (141, prof. 60): colunas 46 | 46 | 46 (a 3ª é o canto morto atrás do braço 2)
caixa(it, 141, 239, 60, AN18, ndiv=2, lat_ext=1)
P(it, 'Fechamento do canto (frente da coluna morta)', 239, 46, 1, BR15, 0)
P(it, 'Rodapé 15 · braço 1', 141, 15, 1, AN18, 1.41)
giro(it, 2, 46, 239, AN18, pux='esculpido')
pux_ld(it, 2, 100)
interno(it, 46, 57, prat=2, cab=1, gav=[(17, 46)] * 4)
interno(it, 46, 57, prat=2, cab=1, gav=[(17, 46)] * 4)
# braço 2 (84 livres além dos 60 do braço 1, prof. 46): colunas 40 | 40
caixa(it, 84, 239, 46, AN18, ndiv=1, lat_ext=1)
P(it, 'Rodapé 15 · braço 2', 84, 15, 1, AN18, 0.84)
F(it, 'Porta de giro de espelho 42 × 239 (2 folhas)', round(2 * 0.42 * 2.39, 2), 'Porta de espelho')
F(it, 'Dobradiça · portas de espelho', 2 * ndob(239), 'Dobradiça Hettich')
puxador(it, 42, 'chanfrado'); puxador(it, 42, 'chanfrado')
interno(it, 40, 43, prat=2, cab=1)                                   # vestido longo 171
interno(it, 40, 43, prat=2, cab=1, gav=[(17, 40)] * 4)


# ══ QUARTO LAÍS (folha 25, detalhes 3 e 4) ═══════════════════════════════
it = item('Quarto Laís', 'Penteadeira suspensa a 80 do piso: tampo báscula com espelho interno iluminado, '
          '2 gavetas', '160 × 15 × 50')
tampo15(it, [(160, 50)], AN18, faixas_ap=(50, 50), faixas_int=(160, 80))
P(it, 'Tampo báscula (abre para cima)', 72, 42, 1, AN18)
F(it, 'Dobradiça · tampo báscula', 2, 'Dobradiça Hettich')
F(it, 'Pistão · tampo báscula', 2, 'Pistão com amortecimento')
F(it, 'Espelho interno do tampo (72 × 42)', round(0.72 * 0.42, 2), 'Espelho prata colado')
P(it, 'Fundo do compartimento sob o tampo', 72, 42, 1, BR15, 0)
gavetas(it, 2, 80, 12, 45, AN18)
led(it, round(2 * (72 + 42) / 100, 2))           # fita no entorno do espelho interno
caixa_tomadas(it)
suspensa(it, 3)

it = item('Quarto Laís', 'Aéreo sobre a penteadeira: 3 portas de giro + coluna de 2 nichos arredondados, LED',
          '160 × 65 × 30')
caixa(it, 160, 65, 30, AN18, base_ext=True, topo_ext=True, fundo=False)   # fundo a 170 do piso
P(it, 'Divisória nichos | portas (face do nicho)', 62, 29, 1, AN18, 0.62)
P(it, 'Prateleira do nicho', 39, 28, 1, AN18, 0.39)
P(it, 'Fundo dos nichos em Arenas', 39, 63, 1, AN15, 0)
P(it, 'Fundo atrás das portas', 119, 63, 1, BR6, 0)
giro(it, 1, 41, 65, AN18)
giro(it, 2, 39, 65, AN18)
prat(it, 1, 117, 30, BR18)
led(it, 1.60)

it = item('Quarto Laís', 'Cabeceira estofada rosa em 7 arcos sobre painel liso (inteira na folha 26)',
          '195 × 120')
cabeceira_arcos(it, [(25, 96), (45, 120), (15, 107), (25, 93), (27, 96), (44, 120), (14, 107)])
