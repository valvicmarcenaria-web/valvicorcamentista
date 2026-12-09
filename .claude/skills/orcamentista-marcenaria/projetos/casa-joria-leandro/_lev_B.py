# -*- coding: utf-8 -*-
"""CASA JÓRIA E LEANDRO — levantamento grupo B  [09/12/2026]
Folhas 18 (bancada da Área gourmet), 19 (bancadas 1 e 2 da Lavanderia + aéreo), 20 (armário da lavanderia,
Lavabo, Demi suíte), 21 (Banho suíte 1) e 22 (Banho suíte 2). Projeto Gabriela Viana nº 180-2026.
Leitura completa em _leitura-B.md. "≈" = medida estimada pela escala (ver Dúvidas).
Notas das folhas: interior dos armários em BRANCO (exceto nichos/vidro); puxador cava chanfrado 45° nos
armários de bancada e da lavanderia; armários de banheiro com portas de espelho passantes 1 cm (sem puxador).
⛔ FORA: bancadas, testeiras, rodopias, ilha e prateleiras em granito/quartzo, sóculos em alvenaria,
   churrasqueira, box de vidro, cubas, metais, eletros, torre de tomadas.
"""
from base import *

PROF_BANC = 57      # ≈ corpo dos armários sob bancada de 60 (não cotado)


def painel_alto(it, L, A, mat, nome='Painel liso de parede'):
    """Painel de parede suspenso (não chega ao piso): chapa de 18 na cor + sarrafos; sem perfil de piso."""
    import math
    fl = math.ceil(L / 270)                     # peça inteira enquanto couber na chapa
    P(it, nome, A, round(L / fl, 1), fl, mat, 2 * A / 100 + 2 * L / fl / 100)
    P(it, 'Sarrafo de fixação', A, 10, math.ceil(L / 60) + 1, BR15, 0)


def portas_espelho(it, larguras, a, base):
    """Porta de giro em MDF 18 com espelho prata colado na frente, passante 1 cm (sem puxador)."""
    for l in larguras:
        P(it, f'Porta de espelho · base MDF {l}', a, l, 1, base)
    F(it, 'Dobradiça', ndob(a) * len(larguras), 'Dobradiça Hettich')
    F(it, 'Espelho prata colado nas portas (m²)', round(sum(larguras) * a / 1e4, 2), 'Espelho prata colado')


# ══ ÁREA GOURMET (folha 18; isométrica também na 19) ═════════════════════
it = item('Área gourmet', 'Armário inferior do cooktop (braço em L), 3 portas, 2 gavetas e 1 gavetão',
          f'195 × 77 × ≈{PROF_BANC}')
caixa(it, 195, 77, PROF_BANC, LD18, ndiv=2, lat_ext=1)      # módulos 30 | 80 | 85; cabeceira do cooktop aparente
giro(it, 1, 30, 77, LD18)
giro(it, 1, 43, 77, LD18)
giro(it, 1, 42, 77, LD18)
gavetas(it, 2, 80, 19, PROF_BANC - 2, LD18)
gavetas(it, 1, 80, 38, PROF_BANC - 2, LD18, nome='Gavetão')
prat(it, 1, 30, PROF_BANC)
prat(it, 1, 85, PROF_BANC, BR18)
P(it, 'Lateral do armário sob a churrasqueira (Vista 2)', 77, 60, 1, LD18)   # ⚠ ver Dúvida 2

it = item('Área gourmet', 'Armário inferior da pia, 3 portas', f'110 × 77 × ≈{PROF_BANC}')
caixa(it, 110, 77, PROF_BANC, LD18, ndiv=1, lat_ext=1)      # lado do nicho da lava-louças aparente
giro(it, 1, 36, 77, LD18)
giro(it, 2, 37, 77, LD18)
prat(it, 1, 36, PROF_BANC)
prat(it, 1, 74, PROF_BANC, BR18)

it = item('Área gourmet', 'Painel liso com 2 prateleiras de 5 cm e LED (parede da pia)', '175 × 71 × 30')
painel_alto(it, 175, 71, LD18)
prat_grossa(it, 2, 175, 30, LD15)                             # "cava ao fundo para iluminação com fita de LED"
F(it, 'Fonte de LED', 1, 'Fonte de LED')

it = item('Área gourmet', 'Painel liso com 2 prateleiras de 5 cm e LED (ao lado da churrasqueira)', '60 × 71 × 30')
painel_alto(it, 60, 71, LD18)
prat_grossa(it, 2, 60, 30, LD15)
F(it, 'Fonte de LED', 1, 'Fonte de LED')

it = item('Área gourmet', 'Painel ripado (ripas de 5 em 5 cm), sobre a ilha', '50 × 114 × ≈5')
ripado(it, 50, 114, LD18, ripa=5, vao=5)
P(it, 'Sarrafo de fixação', 114, 10, 2, BR15, 0)

# ══ LAVANDERIA (folhas 19 e 20) ══════════════════════════════════════════
it = item('Lavanderia', 'Bancada 1 · armário inferior do tanque, 4 portas', f'127 × 70 × ≈{PROF_BANC}')
caixa(it, 127, 70, PROF_BANC, BR18, ndiv=1, lat_ext=1)
giro(it, 1, 31, 70, BR18)
giro(it, 3, 32, 70, BR18)
prat(it, 2, 62, PROF_BANC)

it = item('Lavanderia', 'Armário aéreo, 6 portas', '257 × 59 × 35')
caixa(it, 257, 59, 35, BR18, ndiv=2, lat_ext=1, base_ext=True)  # vãos 80 | 88 | 89
for l in (40, 40, 44, 44, 44, 45):
    giro(it, 1, l, 59, BR18)
prat(it, 3, 85, 35, BR18)

it = item('Lavanderia', 'Bancada 2 · armário inferior, 2 portas e 8 gavetões', f'290 × 70 × ≈{PROF_BANC}')
# 6 módulos 48/48/49/48/49/48 → 290 passa da chapa: duas caixas de 145 lado a lado
caixa(it, 145, 70, PROF_BANC, BR18, ndiv=2, lat_ext=1)      # ponta livre (isométrica) aparente
caixa(it, 145, 70, PROF_BANC, BR18, ndiv=2, lat_ext=0)      # encostada na parede + junção
gavetas(it, 6, 48, 35, PROF_BANC - 2, BR18, nome='Gavetão')
gavetas(it, 2, 49, 35, PROF_BANC - 2, BR18, nome='Gavetão')
giro(it, 1, 48, 70, BR18)
giro(it, 1, 49, 70, BR18)
prat(it, 2, 46, PROF_BANC)

it = item('Lavanderia', 'Armário alto, 4 portas (sobre sóculo de alvenaria)', '177 × 209 × 60')
caixa(it, 177, 209, 60, BR18, ndiv=1, lat_ext=2, topo_ext=True)   # vãos 84 | 84
for l in (43, 41, 41, 43):
    giro(it, 1, l, 209, BR18)
prat(it, 8, 84, 60, BR18)                                      # ≈4 por vão (não desenhado)

# ══ LAVABO (folha 20) — bancada existente e prateleira em quartzo: nada de marcenaria ══

# ══ DEMI SUÍTE (folha 20) ════════════════════════════════════════════════
it = item('Demi suíte', 'Armário suspenso, 4 portas de espelho passantes, LED frontal e abaixo', '122 × 99 × 15')
P(it, 'Lateral aparente (2 cm, cava frontal p/ LED)', 99, 15, 2, BR18, (99 + 15) / 100)
P(it, 'Base aparente (LED abaixo)', 118.4, 15, 1, BR18, 1.18)
P(it, 'Teto', 118.4, 15, 1, BR15, 1.18)
P(it, 'Divisória', 95.4, 14, 1, BR15, 0.95)
P(it, 'Fundo', 120, 97, 1, BR6, 0)
prat(it, 4, 58, 15)
portas_espelho(it, [28, 31, 31, 28], 99, BR18)
led(it, round(2 * 0.99 + 1.22, 2))

# ══ BANHO SUÍTE 1 (folha 21) — MDF Eucatex Arenas ═══════════════════════
it = item('Banho suíte 1', 'Armário suspenso, 3 portas de espelho + 3 nichos, LED frontal e abaixo', '177 × 90 × 15')
P(it, 'Lateral aparente', 90, 15, 2, AN18, (90 + 15) / 100)
P(it, 'Base aparente (LED abaixo)', 173.4, 15, 1, AN18, 1.73)
P(it, 'Teto (aparente nos nichos)', 173.4, 15, 1, AN18, 1.73)
P(it, 'Divisória portas | nichos', 86.4, 14, 1, AN18, 0.86)
P(it, 'Prateleira dos nichos', 73.4, 14, 2, AN18, 0.73)
P(it, 'Fundo dos nichos (aparente)', 75, 87, 1, AN15, 0)
P(it, 'Fundo atrás das portas', 98, 87, 1, BR6, 0)
prat(it, 2, 96, 15, BR18)
portas_espelho(it, [31, 34, 31], 90, AN18)
led(it, round(1.77 + 2 * 0.90, 2))

it = item('Banho suíte 1', 'Painel ripado acima do armário (oculta cabos da iluminação)', '177 × 44 × ≈5')
ripado(it, 177, 44, AN18, ripa=5, vao=5)
P(it, 'Sarrafo de fixação', 44, 10, 4, BR15, 0)

# ══ BANHO SUÍTE 2 (folha 22) — MDF Duratex Gianduia Puro ═════════════════
it = item('Banho suíte 2', 'Armário suspenso, 4 portas de espelho + 3 nichos, LED frontal e abaixo', '222 × 95 × 15')
P(it, 'Lateral aparente', 95, 15, 2, GI18, (95 + 15) / 100)
P(it, 'Base aparente (LED abaixo)', 218.4, 15, 1, GI18, 2.18)
P(it, 'Teto (aparente nos nichos)', 218.4, 15, 1, GI18, 2.18)
P(it, 'Divisória dos nichos', 91.4, 14, 2, GI18, 0.91)
P(it, 'Prateleira dos nichos', 41, 14, 2, GI18, 0.41)
P(it, 'Fundo dos nichos (aparente)', 43, 93, 1, GI15, 0)
P(it, 'Fundo atrás das portas', 43, 93, 1, BR6, 0)
P(it, 'Fundo atrás das portas', 130, 93, 1, BR6, 0)
prat(it, 2, 41, 15)
prat(it, 2, 128, 15, BR18)
portas_espelho(it, [45, 42, 44, 42], 95, GI18)
led(it, round(2.22 + 2 * 0.95, 2))

it = item('Banho suíte 2', 'Painel ripado acima do armário (oculta cabos da iluminação)', '222 × 34 × ≈5')
ripado(it, 222, 34, GI18, ripa=5, vao=5)
P(it, 'Sarrafo de fixação', 34, 10, 5, BR15, 0)
