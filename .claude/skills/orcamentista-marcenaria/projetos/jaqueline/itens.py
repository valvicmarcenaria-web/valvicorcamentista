# -*- coding: utf-8 -*-
"""JAQUELINE · Alphaville/MG — levantamento peça a peça  [03/12/2026]

Fonte: MARCENARIA_JACQUELINE.pdf — BEJO Arquitetura, executivo outubro/2026,
22 pranchas lidas uma a uma. Nada foi estimado por metro linear.

⭐ PREMISSAS FIXADAS PELO JONATHAN
   · nome no documento: JAQUELINE (o carimbo das 22 pranchas)
   · MDF Melamínico Fosco — 6 mm R$ 300 · 15 mm R$ 500 · 18 mm R$ 600
   · dois cenários de ferragem: Häfele (MC alvo 40%) e Blum (MC alvo 50%)

⚠ COM MC ALVO DIFERENTE POR CENÁRIO A PARIDADE DE PREÇO NÃO EXISTE.
  Um móvel que não leva ferragem nenhuma sai mais caro na versão Blum só por
  causa da margem. O relatório abre quanto da diferença é ferragem e quanto é
  margem, para a proposta não dizer "só muda a ferragem".

⛔ O QUE NÃO É ESCOPO
  · PEDRA — regra 19 da casa. Há tampo em cozinha, gourmet e closet; todos
    saem da marmoraria. O "5" no topo das elevações é a espessura da pedra.
  · eletros: forno, microondas, lava-louça. O NICHO é nosso, o aparelho não.
  · fonte, driver, circuito e interruptor da iluminação são da elétrica.

⛔ DIVERGÊNCIAS ENTRE PLANTA E ELEVAÇÃO (o executivo não fecha consigo mesmo)
  · cozinha, bancada da parede: planta 158,4 · elevação 171  → uso a ELEVAÇÃO
  · cozinha, ilha:              planta 123   · elevação 140  → uso a ELEVAÇÃO
  · gourmet, lado curto do L:   planta 185   · elevação 289  → uso a ELEVAÇÃO
  A elevação traz as frentes e a ferragem, que é o que move o preço. Medição
  no local antes de cortar, como sempre.

★ = preço arbitrado por mim, não veio da Base de Custos. Está listado no fim.
"""
import importlib.util, pathlib, sys

P = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location('motor_mc', P/'motor_mc.py')
M = importlib.util.module_from_spec(spec); sys.modules['motor_mc'] = M
spec.loader.exec_module(M)

br  = lambda v: f'{v:,.0f}'.replace(',', '.')
br1 = lambda v: f'{v:,.1f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
br2 = lambda v: f'{v:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')

# ── bases de custo ──────────────────────────────────────────────────────────
CH_M2, APROV = 2.75*1.85, 0.80          # chapa cheia e aproveitamento da casa
PRECO  = {6: 300.0, 15: 500.0, 18: 600.0}   # MDF Melamínico Fosco
FITA_M = 3.0 + 2.5                      # fita cor 22 mm + filetagem na máquina
CORTE_CH, CORTE_PC = 2.0, 2.5           # regra 10 da casa
CONS   = 0.06                           # consumíveis sobre chapa + fita + corte

# ── ferragem: o que muda entre os cenários ──────────────────────────────────
#   dobradiça  Blum Clip Top Blumotion 50  ×  Häfele Metalla 35
#   corrediça  Blum Movento        400/par ×  Häfele Matrix Box 150/par
# ⛔ articulador e pulsador NÃO mudam: a casa não tem Häfele Free Flap nem
#   push-to-open Häfele cotados. Não se inventa preço — fica Blum nos dois e
#   a proposta declara isso, como foi feito no projeto anterior.
FER = {
    'dobr':  dict(blum= 50.0, haf= 35.0),
    'corr':  dict(blum=400.0, haf=150.0),
    'artic': dict(blum=390.0, haf=390.0),   # Blum Aventos HK-S
    'puls':  dict(blum=100.0, haf=100.0),   # Blum TIP-ON
}
FER_FIXA = {
    'cava':    50.0,    # cava 35° usinada, por peça — Base de Custos
    'puxador': 90.0,    # ★ Sottile slim 160 dourado · Zen Design
    'cabide':  60.0,    # cabideiro oval inox
}

# ── terceiros ───────────────────────────────────────────────────────────────
VIDRO_M2   = 660.0    # porta de giro reflecta bronze + perfil bronze + puxador
VIDRO_MIN  = 280.0    # piso por folha pequena (ref. Kenia & Fábio 12/06/2026)
ESPELHO_M2 = 600.0    # espelho prata
SERRALHA   = 350.0    # ★ pé metálico sob medida da mesa de cabeceira
LED_M      = 150.0    # LED COB: fita + perfil + usinagem, por metro

PCS, FERR, TER, LED = {}, {}, {}, {}
AMB  = {}             # móvel -> ambiente


def mov(nome, ambiente):
    PCS.setdefault(nome, []); TER.setdefault(nome, 0.0); LED.setdefault(nome, 0.0)
    FERR.setdefault(nome, dict.fromkeys(list(FER) + list(FER_FIXA), 0))
    AMB[nome] = ambiente


def a(k, esp, desc, c, l, q=1, fc=2):
    """peça: espessura, descrição, comprimento, largura, quantidade, nº de
    bordas com fita (0 = nenhuma, 1 = uma longa, 2 = duas longas, 4 = tudo)."""
    PCS[k].append((esp, desc, c, l, q, fc))


def f(k, **kw):
    for key, v in kw.items(): FERR[k][key] += v


def ter(k, v): TER[k] += v
def led(k, m): LED[k] += m


def gaveta(k, n, larg, prof, alt=15, esp_f=18, frente=None, h_frente=None):
    """n CAIXAS de gaveta. `frente` é o nº de FRENTES visíveis (a gaveta dupla
    tem 2 caixas e 1 frente). Cada caixa leva 1 par de corrediça."""
    nf = n if frente is None else frente
    if nf:
        a(k, esp_f, 'Frente de gaveta', larg, h_frente or alt+10, nf, 4)
    a(k, 15, 'Gaveta · lateral',        prof-6, alt, 2*n, 1)
    a(k, 15, 'Gaveta · frente e fundo', larg-8, alt, 2*n, 1)
    a(k,  6, 'Gaveta · fundo',          larg-8, prof-8, n, 0)
    f(k, corr=n)


# ════════════════════════════════════════════════════════════════════════════
# 01 · COZINHA  — pranchas 01 a 06
# ════════════════════════════════════════════════════════════════════════════
K = 'Armário superior'; mov(K, '01 Cozinha')
# 70 × 88 × 35, suspenso de 190 a 278. Duas portas de abrir com puxador fecho
# toque (41,5) e um basculante com puxador passante (41,5).
a(K, 15, 'Lateral',               88, 35, 2, 1)
a(K, 15, 'Base e tampo',        66.4, 35, 2, 1)
a(K, 15, 'Divisória horizontal',66.4, 35, 1, 1)
a(K, 15, 'Prateleira',          66.4, 33, 2, 1)
a(K,  6, 'Fundo',                 70, 88, 1, 0)
a(K, 18, 'Porta de abrir',      32.6, 41.5, 2, 4)
a(K, 18, 'Porta basculante',      69, 41.5, 1, 4)
f(K, dobr=6, artic=1, puls=2, cava=1)      # cava = o puxador passante usinado

K = 'Torre de forno e microondas'; mov(K, '01 Cozinha')
# 70 × 278 × 60. Topo com 2 portas de vidro (33,2 × 83), 120 de nicho para
# forno e microondas, 2 gavetões de 28,8 e rodapé de 10.
a(K, 15, 'Lateral',              268, 60, 2, 1)
a(K, 15, 'Horizontal estrutural',66.4, 60, 5, 1)
a(K,  6, 'Fundo',                 70, 268, 1, 0)
a(K, 15, 'Rodapé',                70, 10, 1, 1)
gaveta(K, 2, 68, 60, alt=20, h_frente=28.8)
ter(K, 2*VIDRO_MIN)                        # 2 portas de vidro reflecta bronze
f(K, dobr=4, cava=2)

K = 'Bancada da parede'; mov(K, '01 Cozinha')
# 171 × 81 × 50 — módulos 38,2 | 38,1 | 38,1 | 50. Cava em 35° em tudo.
a(K, 15, 'Lateral e divisória',   71, 50, 5, 1)
a(K, 15, 'Base',               167.4, 50, 1, 1)
a(K, 15, 'Travessa superior',  167.4, 10, 2, 1)
a(K,  6, 'Fundo',                171, 71, 1, 0)
a(K, 15, 'Rodapé',               171, 10, 1, 1)
a(K, 18, 'Porta de abrir',      38.2, 71, 3, 4)
a(K, 15, 'Prateleira interna',  36.4, 48, 3, 1)
gaveta(K, 2, 50, 50, alt=15, h_frente=32, frente=1)    # gaveta dupla
gaveta(K, 1, 50, 50, alt=15, h_frente=33)              # gavetão
f(K, dobr=6, cava=5)

K = 'Ilha'; mov(K, '01 Cozinha')
# 140 × 77 (+10 rodapé, +5 pedra) × 30. Frentes 65,2 | 65,2 em duas linhas de
# 37,3: gaveta dupla, gavetão, gavetão, gavetão. Costas à vista.
a(K, 15, 'Lateral e divisória',   72, 30, 3, 1)
a(K, 15, 'Base',               136.4, 30, 1, 1)
a(K, 15, 'Travessa superior',  136.4, 10, 1, 1)
a(K, 18, 'Costas à vista',       140, 72, 1, 4)
a(K, 15, 'Rodapé',               140, 10, 1, 1)
gaveta(K, 2, 65.2, 30, alt=15, h_frente=37.3, frente=1)   # gaveta dupla
gaveta(K, 3, 65.2, 30, alt=15, h_frente=37.3)             # 3 gavetões
f(K, cava=4)

# ════════════════════════════════════════════════════════════════════════════
# 02 · ESPAÇO GOURMET — pranchas 07 a 11
# ════════════════════════════════════════════════════════════════════════════
K = 'Bancada em L · trecho principal'; mov(K, '02 Espaço gourmet')
# 345 × 80 (+10 rodapé) × 50,3 — 58 gavetão | 67 lava-louça | 218 (4 portas de
# 40,4, uma com lixeira, + módulo 50 com gaveta dupla e gavetão)
a(K, 15, 'Lateral e divisória',   80, 50, 8, 1)
a(K, 15, 'Base',                 341, 50, 1, 1)
a(K, 15, 'Travessa superior',    341, 10, 2, 1)
a(K,  6, 'Fundo',                345, 80, 1, 0)
a(K, 15, 'Rodapé',               345, 10, 1, 1)
a(K, 18, 'Porta de abrir',      40.4, 80, 4, 4)
a(K, 15, 'Prateleira interna',  38.6, 48, 4, 1)
gaveta(K, 1, 58, 50, alt=18, h_frente=80)                 # gavetão alto
gaveta(K, 2, 50, 50, alt=18, h_frente=36.5, frente=1)     # gaveta dupla
gaveta(K, 1, 50, 50, alt=18, h_frente=37.5)               # gavetão
f(K, dobr=8, cava=7)

K = 'Bancada em L · trecho do canto'; mov(K, '02 Espaço gourmet')
# 130 × 76,5 (+10 rodapé) × 50,3 — porta tempero 30 + 2 portas de 45,1 com
# dobradiça de 165° para aproveitar o canto
a(K, 15, 'Lateral e divisória', 76.5, 50, 4, 1)
a(K, 15, 'Base',               126.4, 50, 1, 1)
a(K, 15, 'Travessa superior',  126.4, 10, 1, 1)
a(K,  6, 'Fundo',                130, 76.5, 1, 0)
a(K, 15, 'Rodapé',               130, 10, 1, 1)
a(K, 18, 'Porta tempero',         30, 76.5, 1, 4)
a(K, 18, 'Porta de abrir 165°', 45.1, 76.5, 2, 4)
a(K, 15, 'Prateleira interna',  43.3, 48, 2, 1)
a(K, 15, 'Prateleira do tempero', 28, 20, 2, 1)
f(K, dobr=6, cava=3)

K = 'Balcão central'; mov(K, '02 Espaço gourmet')
# 270 × 77 (+10 rodapé, +5 pedra) × 30 — três módulos de 83,5. Interno
# (prancha 11): gaveta 16,1 + gaveta 16,1 + gavetão 37,3 nos dois primeiros,
# gavetão + gavetão no terceiro. Oito caixas, seis frentes.
a(K, 15, 'Lateral e divisória',   72, 30, 4, 1)
a(K, 15, 'Base',               262.4, 30, 1, 1)
a(K, 15, 'Travessa superior',  262.4, 10, 1, 1)
a(K, 18, 'Costas à vista',       270, 72, 1, 4)
a(K, 15, 'Rodapé',               270, 10, 1, 1)
gaveta(K, 4, 83.5, 30, alt=14, h_frente=37.3, frente=2)   # 2 gavetas duplas
gaveta(K, 4, 83.5, 30, alt=15, h_frente=37.3)             # 4 gavetões
f(K, cava=6)

# ════════════════════════════════════════════════════════════════════════════
# 03 · QUARTO DO CASAL — pranchas 12 a 16
# ⭐ o ripado é de ripas de 4 cm com 1 cm entre elas → 1 ripa a cada 5 cm
# ════════════════════════════════════════════════════════════════════════════
def ripado(k, extensao, altura):
    n = int(round(extensao/5))
    # ⚠ c = a ALTURA da ripa (é o lado comprido, o que leva fita); l = os 4 cm
    a(k, 18, f'Ripa 4 cm ({n} un)', altura, 4, n, 2)
    return n

K = 'Cabeceira ripada com prateleira e LED'; mov(K, '03 Quarto do casal')
# 390 de extensão × 110 de altura (103 + 5 do corte DD), profundidade 27 + 3.
# O trecho ripado tem 290; a prateleira é repartida 100 | 168,8 | 120.
a(K, 15, 'Painel de fundo',      390, 110, 1, 1)
a(K, 18, 'Prateleira',           100, 27, 1, 4)
a(K, 18, 'Prateleira',         168.8, 27, 1, 4)
a(K, 18, 'Prateleira',           120, 27, 1, 4)
a(K, 15, 'Montante lateral',     110, 30, 2, 1)
N_RIP_CAB = ripado(K, 290, 110)
led(K, 3.9)                               # fita de LED na prateleira, 3000 K

K = 'Painel da parede oposta'; mov(K, '03 Quarto do casal')
# 485 × 278 — painel liso 227,5 × 210, painel ripado 175 × 278 e faixa
# superior ripada de 485 × 68
a(K, 18, 'Painel liso',        227.5, 210, 1, 4)
a(K,  6, 'Fundo do ripado',      175, 278, 1, 0)
a(K,  6, 'Fundo da faixa',       485, 68, 1, 0)
N_RIP_PAR = ripado(K, 175, 278)
N_RIP_FX  = ripado(K, 485, 68)
led(K, 3.9)                               # perfil de LED 3000 K

K = 'Gaveteiro suspenso'; mov(K, '03 Quarto do casal')
# 260 × 25 × 45, suspenso a 40 do chão — 4 gavetas de 64,3
a(K, 15, 'Lateral e divisória',   25, 45, 5, 1)
a(K, 15, 'Base e tampo',       256.4, 45, 2, 1)
a(K,  6, 'Fundo',                260, 25, 1, 0)
gaveta(K, 4, 64.3, 45, alt=12, h_frente=25)
f(K, cava=4)

K = 'Mesas de cabeceira (2 un)'; mov(K, '03 Quarto do casal')
# 75 × 45, altura 60 + 8 de pé metálico — nicho aberto de 17,3 e 2 gavetas
# de 16,1 com separador de 2,5, gavetas de 30 de profundidade
a(K, 15, 'Lateral',               60, 45, 4, 1)
a(K, 18, 'Tampo',               75, 45, 2, 4)
a(K, 15, 'Base',               71.4, 45, 2, 1)
a(K, 15, 'Divisória horizontal',71.4, 45, 2, 1)
a(K,  6, 'Fundo',                 75, 60, 2, 0)
gaveta(K, 4, 71.4, 30, alt=13, h_frente=16.1)     # 2 por mesa
ter(K, 2*SERRALHA)                                 # pé metálico sob medida
f(K, cava=4)

# ════════════════════════════════════════════════════════════════════════════
# 04 · CLOSET — pranchas 16 a 22
# ════════════════════════════════════════════════════════════════════════════
ALT_C, PROF_C, ROD_C = 278, 60, 6
CX = ALT_C - ROD_C      # 272, a caixa acima do rodapé


def parede_closet(k, modulos, gavetas_em, prateleiras_em, cabides, sapatos):
    """Uma parede de 320 × 278 × 60. `modulos` são as larguras internas."""
    larg = sum(modulos) + 1.8*(len(modulos)+1)
    a(k, 15, 'Lateral e divisória',  CX, PROF_C, len(modulos)+1, 1)
    a(k, 15, 'Base e tampo',        larg-3.6, PROF_C, 2, 1)
    for m in modulos:
        a(k, 15, 'Maleiro',           m, PROF_C, 1, 1)
    a(k,  6, 'Fundo',              larg, CX, 1, 0)
    a(k, 15, 'Rodapé',             larg, ROD_C, 1, 1)
    for m, n in prateleiras_em:
        a(k, 15, 'Prateleira',        m, PROF_C-2, n, 1)
    for m, n in sapatos:
        a(k, 15, 'Prateleira de sapatos', m, PROF_C-2, n, 1)
    if gavetas_em:
        m, n = gavetas_em
        gaveta(k, n, m, PROF_C, alt=18, h_frente=22.5)
        f(k, cava=n)
    f(k, cabide=cabides)
    return larg


K = 'Armário lado Humberto'; mov(K, '04 Closet')
# 320 = 55,2 | 84,6 | 84,9 | 84,3 — maleiro em todos; 4 prateleiras e sapateira
# no 55,2; ternos + 2 prateleiras de sapato no 84,6; blusas + 4 gavetas no
# 84,9; blusas + calças no 84,3
parede_closet(K, [55.2, 84.6, 84.9, 84.3],
              gavetas_em=(84.9, 4),
              prateleiras_em=[(55.2, 4)],
              cabides=4,                       # ternos, blusas, blusas, calças
              sapatos=[(84.6, 2), (55.2, 1)])
a(K, 15, 'Divisória de prateleira', 84.3, PROF_C-2, 1, 1)   # blusas × calças

K = 'Armário lado Jaqueline'; mov(K, '04 Closet')
# 320 = 84,3 | 84,9 | 84,6 | 55,2 — blusas + calças; blusas + 4 gavetas;
# vestidos (185 de cabide alto) + sapateira; 4 prateleiras e sapateira
parede_closet(K, [84.3, 84.9, 84.6, 55.2],
              gavetas_em=(84.9, 4),
              prateleiras_em=[(55.2, 4)],
              cabides=4,                       # blusas, calças, blusas, vestidos
              sapatos=[(84.6, 1), (55.2, 1)])
a(K, 15, 'Divisória de prateleira', 84.3, PROF_C-2, 1, 1)

K = 'Portas de vidro do closet'; mov(K, '04 Closet')
# ⭐ 12 folhas de giro em vidro reflecta bronze com perfil metálico bronze e
#   puxador slim Luna Rometal — 6 de cada lado, cobrindo 260 dos 320.
#   O vidro é do VIDRACEIRO; a dobradiça e a instalação são nossas.
N_PORTAS, L_PORTA, H_PORTA = 12, 0.42, 2.67
ter(K, N_PORTAS*max(L_PORTA*H_PORTA*VIDRO_M2, VIDRO_MIN))
f(K, dobr=N_PORTAS*3)

K = 'Penteadeira do closet'; mov(K, '04 Closet')
# 242 = 60 | 122 | 60 × 278. Duas torres (maleiro, 3 prateleiras, nicho de 36,
# módulo inferior de 68,7), espelho prata 118 × 201,5 com perfil de LED 4000 K,
# bancada de 122 a 65 do chão com gaveta 40 | tampa de vidro 42 | gaveta 40.
a(K, 15, 'Torre · lateral',      CX, 55, 4, 1)
a(K, 15, 'Torre · horizontal', 56.4, 55, 12, 1)   # 6 por torre
a(K,  6, 'Torre · fundo',         60, CX, 2, 0)
a(K, 15, 'Rodapé',               242, ROD_C, 1, 1)
a(K, 18, 'Bancada · tampo',      122, 55, 1, 4)
a(K, 15, 'Bancada · base',       122, 55, 1, 1)
a(K, 15, 'Bancada · divisória', 11.5, 55, 2, 1)
gaveta(K, 2, 40, 55, alt=9, h_frente=11.5)
# ⭐⭐ o porta-joias: 30 nichos de divisória fina (prancha 17)
a(K,  6, 'Divisória do porta-joias · vertical',   50, 8, 6, 2)
a(K,  6, 'Divisória do porta-joias · horizontal', 38, 8, 7, 2)
ter(K, max(0.42*0.55*VIDRO_M2, VIDRO_MIN))        # tampa que abre pra cima
ter(K, 1.18*2.015*ESPELHO_M2)                     # espelho prata
f(K, artic=1, cava=2)
led(K, 4.0)                                       # perfil embutido 4000 K


# ════════════════════════════════════════════════════════════════════════════
# CÁLCULO
# ════════════════════════════════════════════════════════════════════════════
MOVEIS = list(PCS)
AMBS   = sorted({AMB[k] for k in MOVEIS})


def custos(cen):
    """cen = 'blum' ou 'haf'. Devolve o custo direto de cada móvel."""
    area  = {e: 0.0 for e in PRECO}      # área líquida por espessura, m²
    a_mov = {k: {e: 0.0 for e in PRECO} for k in MOVEIS}
    fita  = dict.fromkeys(MOVEIS, 0.0)
    npc   = dict.fromkeys(MOVEIS, 0)
    for k in MOVEIS:
        for esp, d, c, l, q, fc in PCS[k]:
            m2 = c/100*l/100*q
            area[esp] += m2; a_mov[k][esp] += m2
            npc[k]    += q
            # fita: fc bordas. 1 e 2 são as longas; 4 é o perímetro inteiro.
            if   fc == 1: fita[k] += c/100*q
            elif fc == 2: fita[k] += 2*c/100*q
            elif fc == 4: fita[k] += 2*(c+l)/100*q
    chapas   = {e: area[e]/(CH_M2*APROV) for e in area}
    custo_ch = {e: chapas[e]*PRECO[e] for e in area}
    at       = sum(area.values())

    ch, corte, fer, cdi = {}, {}, {}, {}
    for k in MOVEIS:
        ch[k]    = sum(a_mov[k][e]/(CH_M2*APROV)*PRECO[e] for e in PRECO)
        corte[k] = sum(a_mov[k].values())/(CH_M2*APROV)*CORTE_CH + npc[k]*CORTE_PC
        fer[k]   = (sum(FERR[k][x]*FER[x][cen]  for x in FER)
                  + sum(FERR[k][x]*FER_FIXA[x]  for x in FER_FIXA))
        material = (ch[k] + fita[k]*FITA_M + corte[k])*(1 + CONS)
        cdi[k]   = (material + fer[k] + TER[k] + LED[k]*LED_M)*(1 + M.EMBALAGEM)
    return dict(area=area, chapas=chapas, custo_ch=custo_ch, at=at, npc=npc,
                ch=ch, fita=fita, corte=corte, fer=fer, cdi=cdi,
                CD=sum(cdi.values()))


# ⭐ [Jonathan 03/12/2026] "adicione 5% de RT" — há escritório de arquitetura
#   no projeto (BEJO), e a RT entra a METADE da alíquota padrão da casa, que
#   é 10%. Sem comissão de vendedor.
#     sem RT e sem vendedor ... 84,88%
#     RT de 5%, sem vendedor .. 80,48%   ← o que vale aqui
#     RT de 10% e vendedor .... 67,30%
#   São 4,4 pontos de base a menos: com a MC alvo mantida, o preço sobe.
RT_ON, VEND_ON  = 0.05, False
BASE    = M.base(parcelas=0, rt=RT_ON, vendedor=VEND_ON)
MC_HAF, MC_BLUM = 0.40, 0.50
C_HAF, C_BLUM   = custos('haf'), custos('blum')
# ⭐ POLÍTICA C — item COMPRADO PRONTO não paga a MC da marcenaria.
#   As 12 folhas de vidro do closet vêm do vidraceiro prontas, com perfil e
#   puxador. Marcar 50% de MC sobre elas faria o cliente pagar R$ 63 mil por
#   vidro que custa R$ 9 mil. A casa já resolveu isso no closet do Arthur &
#   Yasmim: cascata de REVENDA (nota fiscal, margem de erro, coordenação e
#   montagem — nada de produção, projeto, gestão nem MC) mais uma margem fixa
#   por folha, que paga receber, guardar, pendurar e garantir.
REVENDA  = [k for k in MOVEIS if k == 'Portas de vidro do closet']
LIQ      = 1 - M.NF
RT_REV   = LIQ*(RT_ON or 0.0)       # ⛔ a RT incide sobre o faturado, revenda
LIQ2_REV = LIQ - RT_REV             #    inclusive — senão sai do nosso bolso
BASE_REV = 1 - (M.NF + M.ERRO + RT_REV
                + LIQ2_REV*(M.PRODUCAO['coordenacao'] + M.PRODUCAO['montagem']))
MARG_FOLHA = 400.0            # ★ por folha, como no Arthur & Yasmim


def preco(k, custo, mc):
    if k in REVENDA:
        return round((custo + N_PORTAS*MARG_FOLHA)/BASE_REV/10)*10
    return round(custo/(BASE-mc)/10)*10


PV_HAF  = {k: preco(k, C_HAF ['cdi'][k], MC_HAF ) for k in MOVEIS}
PV_BLUM = {k: preco(k, C_BLUM['cdi'][k], MC_BLUM) for k in MOVEIS}
T_HAF, T_BLUM = sum(PV_HAF.values()), sum(PV_BLUM.values())


if __name__ == '__main__':
    W = 104
    print('═'*W)
    print('JAQUELINE · ALPHAVILLE/MG — LEVANTAMENTO PEÇA A PEÇA')
    print('BEJO Arquitetura · executivo outubro/2026 · 22 pranchas')
    print(f'MDF Melamínico Fosco · base de encargos {BASE*100:.2f}% · '
          f'{("RT de %.0f%%" % (RT_ON*100)) if RT_ON else "SEM RT"} · '
          f'{"com" if VEND_ON else "SEM"} comissão de vendedor')
    print('═'*W)

    print(f'\n{"CHAPA":<14}{"área líquida":>14}{"chapas":>9}{"R$/chapa":>11}{"custo":>12}')
    print('─'*W)
    for e in sorted(PRECO):
        print(f'{e:>3} mm{"":<8}{br1(C_BLUM["area"][e]):>12} m²'
              f'{C_BLUM["chapas"][e]:>9.1f}{br(PRECO[e]):>11}'
              f'{br(C_BLUM["custo_ch"][e]):>12}')
    print('─'*W)
    print(f'{"TOTAL":<14}{br1(C_BLUM["at"]):>12} m²'
          f'{sum(C_BLUM["chapas"].values()):>9.1f}{"":>11}'
          f'{br(sum(C_BLUM["custo_ch"].values())):>12}')
    print(f'  {sum(C_BLUM["npc"].values())} peças cortadas · '
          f'{br1(sum(C_BLUM["fita"].values()))} m de fita de borda')

    print(f'\n{"═"*W}')
    print('O CUSTO DIRETO, MÓVEL A MÓVEL  (cenário Blum)')
    print(f'{"═"*W}')
    print(f'{"":<36}{"chapa":>10}{"fita":>9}{"corte":>8}{"ferragem":>11}'
          f'{"terc.+LED":>11}{"custo":>11}')
    print('─'*W)
    amb_ant = None
    for k in MOVEIS:
        if AMB[k] != amb_ant:
            amb_ant = AMB[k]
            print(f'  ▸ {amb_ant}')
        print(f'    {k:<32}{br(C_BLUM["ch"][k]):>10}'
              f'{br(C_BLUM["fita"][k]*FITA_M):>9}{br(C_BLUM["corte"][k]):>8}'
              f'{br(C_BLUM["fer"][k]):>11}'
              f'{br(TER[k]+LED[k]*LED_M):>11}{br(C_BLUM["cdi"][k]):>11}')
    print('─'*W)
    print(f'    {"CUSTO DIRETO":<32}{"":>10}{"":>9}{"":>8}{"":>11}{"":>11}'
          f'{br(C_BLUM["CD"]):>11}')

    print(f'\n{"═"*W}')
    print('OS DOIS CENÁRIOS  ·  Häfele a MC 40%  ×  Blum a MC 50%')
    print(f'{"═"*W}')
    print(f'{"":<36}{"custo Häf.":>12}{"Häfele 40%":>13}'
          f'{"custo Blum":>12}{"Blum 50%":>12}{"Δ preço":>12}')
    print('─'*W)
    for amb in AMBS:
        ks = [k for k in MOVEIS if AMB[k] == amb]
        print(f'  ▸ {amb}')
        for k in ks:
            print(f'    {k:<32}{br(C_HAF["cdi"][k]):>12}{br(PV_HAF[k]):>13}'
                  f'{br(C_BLUM["cdi"][k]):>12}{br(PV_BLUM[k]):>12}'
                  f'{br(PV_BLUM[k]-PV_HAF[k]):>12}')
        print(f'    {"— subtotal":<32}{br(sum(C_HAF["cdi"][k] for k in ks)):>12}'
              f'{br(sum(PV_HAF[k] for k in ks)):>13}'
              f'{br(sum(C_BLUM["cdi"][k] for k in ks)):>12}'
              f'{br(sum(PV_BLUM[k] for k in ks)):>12}'
              f'{br(sum(PV_BLUM[k]-PV_HAF[k] for k in ks)):>12}')
    print('─'*W)
    print(f'  {"TOTAL":<34}{br(C_HAF["CD"]):>12}{br(T_HAF):>13}'
          f'{br(C_BLUM["CD"]):>12}{br(T_BLUM):>12}{br(T_BLUM-T_HAF):>12}')
    MARC = [k for k in MOVEIS if k not in REVENDA]
    cdm_h, cdm_b = (sum(C_HAF ['cdi'][k] for k in MARC),
                    sum(C_BLUM['cdi'][k] for k in MARC))
    pvm_h, pvm_b = (sum(PV_HAF [k] for k in MARC),
                    sum(PV_BLUM[k] for k in MARC))
    print(f'\n  MC CONFERIDA')
    print(f'    marcenaria (14 móveis) .. Häfele {M.mc(pvm_h, cdm_h, rt=RT_ON, vendedor=VEND_ON)*100:>5.1f}%'
          f'   ·   Blum {M.mc(pvm_b, cdm_b, rt=RT_ON, vendedor=VEND_ON)*100:>5.1f}%')
    print(f'    revenda (vidro do closet)  margem fixa de R$ {br(MARG_FOLHA)} por folha, '
          f'sem MC')
    print(f'    contrato inteiro ........ Häfele {M.mc(T_HAF, C_HAF["CD"], rt=RT_ON, vendedor=VEND_ON)*100:>5.1f}%'
          f'   ·   Blum {M.mc(T_BLUM, C_BLUM["CD"], rt=RT_ON, vendedor=VEND_ON)*100:>5.1f}%')
    print('    ⚠ a MC do contrato é menor que a da marcenaria porque R$ '
          f'{br(sum(PV_BLUM[k] for k in REVENDA))} de vidro')
    print('      entram por revenda. É assim que tem de ser — e é assim que o')
    print('      Painel da planilha vai ler.')

    # ── a parte da diferença que é margem, não ferragem ─────────────────────
    print(f'\n{"═"*W}')
    print('⚠ QUANTO DA DIFERENÇA É FERRAGEM E QUANTO É SÓ MARGEM')
    print(f'{"═"*W}')
    pv_iso = {k: preco(k, C_BLUM['cdi'][k], MC_HAF) for k in MOVEIS}
    t_iso  = sum(pv_iso.values())
    sem_fer = [k for k in MOVEIS
               if abs(C_BLUM['cdi'][k] - C_HAF['cdi'][k]) < 0.01]
    print(f'  Blum na MC do Häfele (40%) custaria R$ {br(t_iso)}')
    print(f'    · ferragem .......... R$ {br(t_iso - T_HAF):>10}  '
          f'({(t_iso-T_HAF)/(T_BLUM-T_HAF)*100:.0f}% da diferença)')
    print(f'    · só a margem ....... R$ {br(T_BLUM - t_iso):>10}  '
          f'({(T_BLUM-t_iso)/(T_BLUM-T_HAF)*100:.0f}% da diferença)')
    print(f'  {len(sem_fer)} dos {len(MOVEIS)} móveis não levam ferragem que muda '
          f'de marca e ainda assim')
    print(f'  mudam de preço entre os cenários:')
    for k in sem_fer:
        print(f'    · {k:<40}{br(PV_HAF[k]):>9} → {br(PV_BLUM[k]):>9}')
    print('  ⛔ A proposta NÃO pode dizer "só muda a ferragem". São duas linhas')
    print('     do mesmo projeto, cada uma com a sua garantia e condição.')

    print(f'\n{"═"*W}')
    print('O QUE ENTRA DE FERRAGEM E DE TERCEIROS')
    print(f'{"═"*W}')
    tot = {x: sum(FERR[k][x] for k in MOVEIS) for x in list(FER)+list(FER_FIXA)}
    rot = {'dobr':'Dobradiça', 'corr':'Corrediça (par)', 'artic':'Articulador',
           'puls':'Pulsador fecho toque', 'cava':'Cava 35° usinada',
           'puxador':'Puxador Sottile dourado ★', 'cabide':'Cabideiro'}
    for x, n in tot.items():
        if not n: continue
        if x in FER:
            print(f'  {rot[x]:<28}{n:>4} un   Blum R$ {br(FER[x]["blum"]):>4}'
                  f'   ×   Häfele R$ {br(FER[x]["haf"]):>4}'
                  + ('   ⛔ fica Blum nos dois' if FER[x]['blum']==FER[x]['haf'] else ''))
        else:
            print(f'  {rot[x]:<28}{n:>4} un   R$ {br(FER_FIXA[x]):>4}')
    print(f'\n  Terceiros        R$ {br(sum(TER.values()))}')
    print(f'    · {N_PORTAS} folhas de vidro reflecta bronze do closet, '
          f'{L_PORTA*100:.0f} × {H_PORTA*100:.0f}')
    print('    · tampa de vidro reflecta bronze da penteadeira')
    print(f'    · espelho prata 118 × 201,5 ({1.18*2.015:.2f} m²)')
    print('    · 2 portas de vidro da torre da cozinha')
    print('    · pé metálico das duas mesas de cabeceira ★')
    print(f'  Iluminação       R$ {br(sum(LED.values())*LED_M)}  '
          f'({br1(sum(LED.values()))} m de LED COB em perfil)')
    print(f'  Ripado           {N_RIP_CAB + N_RIP_PAR + N_RIP_FX} ripas de 4 cm '
          f'(cabeceira {N_RIP_CAB} · painel {N_RIP_PAR} · faixa {N_RIP_FX})')

    print(f'\n{"═"*W}')
    print('⚠ SENSIBILIDADE — O QUE ACONTECE SE ESTE PROJETO TIVER RT')
    print(f'{"═"*W}')
    print(f'  {"cenário":<34}{"base":>9}{"sobra p/ custo":>16}{"Häfele 40%":>14}{"Blum 50%":>13}')
    print('  ' + '─'*(W-2))
    for rot_c, kw in (('sem RT e sem vendedor',            dict(rt=False,  vendedor=False)),
                      ('RT de 5%, sem vendedor  ← adotado', dict(rt=0.05,  vendedor=False)),
                      ('RT de 10%, sem vendedor',           dict(rt=True,  vendedor=False)),
                      ('RT de 10% e com vendedor',          dict(rt=True,  vendedor=True))):
        b = M.base(parcelas=0, **kw)
        ok40, ok50 = b - MC_HAF, b - MC_BLUM
        p40 = (f'R$ {br(round(cdm_h/ok40/10)*10 + sum(PV_HAF[k] for k in REVENDA))}'
               if ok40 > 0.05 else 'não cabe')
        p50 = (f'R$ {br(round(cdm_b/ok50/10)*10 + sum(PV_BLUM[k] for k in REVENDA))}'
               if ok50 > 0.05 else 'não cabe')
        print(f'  {rot_c:<34}{b*100:>8.2f}%{ok50*100:>14.1f} pt{p40:>14}{p50:>13}')
    print('  ⛔ Com RT de 10% E comissão de vendedor, a MC de 50% deixaria 17,3')
    print('     pontos para o custo e o preço viraria quase 6 × o custo direto.')
    print('     A RT de 5% sem vendedor é o que o Jonathan cravou em 03/12.')

    print(f'\n{"═"*W}')
    print('★ OS PREÇOS QUE SÃO MEUS, NÃO DA BASE DE CUSTOS')
    print(f'{"═"*W}')
    print(f'  pé metálico da mesa de cabeceira (serralheiro) ...... R$ {br(SERRALHA)}/mesa')
    print(f'  margem fixa por folha de vidro revendida ............ R$ {br(MARG_FOLHA)}/folha')
    print('  ⛔ Antes de a proposta sair, vale pedir o preço real dos dois, e')
    print('     o do vidro reflecta bronze no tamanho 42 × 267 (12 folhas).')
    print('  ⛔ Articulador e pulsador ficam Blum nos DOIS cenários: a casa não')
    print('     tem Häfele Free Flap nem push-to-open Häfele cotados.')
    print('  ⬜ FRETE NÃO ESTÁ NESTE NÚMERO. Alphaville/MG é Nova Lima, Grande')
    print('     BH; são 4 ambientes e dá mais de uma viagem. O Jonathan crava.')
    print('  ⬜ O puxador Sottile slim 160 dourado (Zen Design) da cozinha já vem')
    print('     NO PREÇO DO VIDRO: a Base de Custos registra a porta de giro')
    print('     reflecta bronze com perfil, puxador sottile e furo de dobradiça.')
